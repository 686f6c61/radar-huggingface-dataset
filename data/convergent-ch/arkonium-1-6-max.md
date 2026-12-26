# Convergent-ch/Arkonium-1.6-Max

## Resumen

Arkonium 1.6-Max es la red neuronal de mayor tamaño de la familia Arkonium 1.6, un motor de ajedrez desarrollado desde cero por Convergent, un laboratorio independiente con sede en Suiza. Se trata de una ResNet con bloques squeeze-and-excitation de 58,3 millones de parámetros que se emplea junto a una búsqueda PUCT Monte Carlo tree search (MCTS) para seleccionar jugadas y evaluar posiciones.

El modelo se entrenó con inicialización aleatoria sobre 437 millones de posiciones de Lichess anotadas con evaluaciones de Stockfish, sin reutilizar pesos de ningún otro modelo. Su relevancia radica en que alcanza una fuerza estimada de 3096 en la escala `UCI_Elo` de Stockfish 18 —medida en 36 partidas con 1,5 s por jugada— y en que entabla 10 de 12 partidas contra Stockfish en su nivel máximo (3190), además de mejorar de forma clara a la red anterior Arkonium 0.9 en precisión de política y valor.

La arquitectura es una ResNet de 30 bloques y 320 canales sobre 18 planos de entrada de 8x8 (desde el punto de vista del bando que mueve), con una cabeza de política con atención de tipo from-to que produce 4.168 logits de jugada (incluidas las subpromociones) y una cabeza de valor cuya logit proporciona la puntuación esperada como `tanh(logit / 2)`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet con squeeze-and-excitation (30 bloques x 320 canales), cabeza de política con atención from-to y cabeza de valor; búsqueda PUCT MCTS |
| Parámetros totales | 58.311.785 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (posición de tablero de 18 planos 8x8, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible (el autor solo publica pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; dominio exclusivamente ajedrecístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (233 MB) |
| Tamaño del repositorio | 0,2 GB |
| Biblioteca | PyTorch |
| Pipeline declarado | reinforcement-learning |
| Protocolo de comunicación | UCI |
| Dataset de entrenamiento | Lichess/chess-position-evaluations (CC0), 17 de 20 shards |
| Fuerza estimada | 3096 `UCI_Elo` (intervalo del 95 %: 3034 a 3163) |

## Arquitectura y entrenamiento

La red emplea la misma arquitectura que Arkonium 0.9: una ResNet con bloques squeeze-and-excitation que toma 18 planos de entrada de 8x8 orientados desde el lado que mueve. La cabeza de política usa una atención de tipo from-to para emitir 4.168 logits (casillas origen-destino más las cuatro subpromociones en las casillas de promoción) y la cabeza de valor devuelve una única logit de la que se obtiene la puntuación esperada mediante `tanh(logit / 2)`. La búsqueda es PUCT MCTS; el motor Arkonium 1.6 incorpora una optimización de solapamiento por la cual, mientras la GPU evalúa un lote de posiciones, la CPU ya prepara el siguiente, sin cambiar las reglas de búsqueda.

El entrenamiento partió de inicialización aleatoria, sin usar pesos de otro modelo. Se utilizó el dataset `Lichess/chess-position-evaluations` (CC0), excluyendo por completo los shards 0, 6 y 13 para preservar las posiciones de test empleadas con Arkonium 0.9; se entrenó con los 17 shards restantes. El objetivo de política son las jugadas candidatas de Stockfish ponderadas por sus diferencias de evaluación, y el objetivo de valor es la puntuación esperada de la mejor línea. La ejecución totalizó 213.293 pasos de 2.048 posiciones (436,8 millones de posiciones, aproximadamente 1,2 pasadas sobre los 17 shards) en una NVIDIA B200 a través de Modal durante 231 minutos. Se usó AdamW con weight decay 0,01, tasa de aprendizaje 2e-3 con 1.500 pasos de warmup, constante y después decaimiento lineal en el último 25 % de los pasos, con autocast en bf16 y `torch.compile`. Las row groups parquet se descargaron por streaming desde Hugging Face en orden aleatorio y se codificaron al vuelo.

La progresión sobre posiciones held-out (200.000 posiciones, mismo split que Arkonium 0.9) fue: 50,34 % de top-1 y MSE 0,0468 en el paso 26.496 (54 M de posiciones); 55,15 % y 0,0316 en el paso 194.423 (398 M); y 56,69 % y 0,0268 en el paso final 213.293 (437 M). El autor señala que el último cuarto del entrenamiento, con decaimiento de la tasa de aprendizaje, aportó la mayor ganancia.

## Capacidades

- Evaluación de posiciones de ajedrez mediante una cabeza de valor con salida de puntuación esperada (`tanh(logit / 2)`).
- Predicción de jugadas mediante política sobre 4.168 movimientos legales, incluidas las subpromociones.
- Búsqueda de árbol con PUCT Monte Carlo tree search integrada en el motor, con solapamiento CPU-GPU por lotes.
- Funcionamiento sin búsqueda (red pura) o con búsqueda a número fijo de visitas o a tiempo fijo por jugada.
- Interfaz UCI para integrarse en GUI de ajedrez y en herramientas compatibles con este protocolo.
- Resolución de problemas tácticos y de mate; en la batería de puzzles publicada resuelve 906/1050 con 400 visitas y 679/1050 solo con la red.
- Fortaleza calibrada en la escala `UCI_Elo` de Stockfish 18.
- No dispone de generación de texto, visión, audio ni llamadas a herramientas: es un motor de ajedrez especializado.

## Casos de uso

- Análisis de partidas en producción: el motor puede integrarse en una GUI de ajedrez (por ejemplo, mediante su interfaz UCI) y analizar posiciones a tiempo fijo por jugada; con 1,5 s por jugada alcanza una fuerza estimada de 3096 `UCI_Elo`, suficiente para análisis de nivel de club y de estudio.
- Generación de puzzles y problemas tácticos: la red resuelve 679/1050 puzzles sin búsqueda y 906/1050 con 400 visitas, por lo que puede usarse para filtrar posiciones de calidad táctica o para clasificar dificultad según las visitas necesarias.
- Etiquetado de datos ajedrecísticos: combinada con la búsqueda, la red produce valores y jugadas candidatas consistentes, útil para anotar conjuntos de posiciones sin depender de Stockfish en cada paso.
- Entrenamiento de otras redes o agentes de ajedrez: los pesos safetensors (233 MB) y el código en `training/` permiten usarla como referencia o inicialización en experimentos de aprendizaje por refuerzo en ajedrez.
- Investigación en combinación red-búsqueda: la comparación publicada entre Arkonium 1.6-Max y Arkonium 0.9 ejecutados sobre el mismo motor 1.6 con igual tiempo de pensamiento (3090 frente a 3126 Elo en las mismas 31 partidas) sirve de estudio de caso sobre cuándo la capacidad bruta de la red compensa la velocidad de búsqueda según el hardware disponible.
- Ejecución en perfil de baja potencia: con 58,3 millones de parámetros y 233 MB de pesos, puede ejecutarse en la GPU de un portátil (el autor mide 2.090 visitas/s en una RTX 3060 Ti), con la advertencia de que en CPU el rendimiento cae a 52 visitas/s con 8 hilos.
- Evaluaciones offline reproducibles contra Stockfish: el protocolo UCI permite replicar las mediciones de `UCI_Elo` con aperturas emparejadas y control de tiempo para validar mejoras de versión antes de publicarlas.

## Benchmarks y rendimiento

Posiciones held-out (200.000 posiciones, mismo split que Arkonium 0.9):

| Métrica | Arkonium 1.6-Max | Arkonium 0.9 | Arkonium 1.6-Lite |
|---|---:|---:|---:|
| Top-1 move (coincidencia con la mejor jugada de Stockfish) | 56,69 % | 51,82 % | 48,96 % |
| Error de valor (MSE) | 0,0268 | 0,0387 | 0,0477 |
| Cross-entropy de política | 1,4136 | 1,5635 | 1,6598 |

Puzzles: 906/1050 con 400 visitas y 679/1050 solo con la red (Arkonium 0.9: 874 y 583).

Fuerza contra Stockfish 18, 1,5 s por jugada, una partida a la vez:

| Stockfish `UCI_Elo` | Victorias | Tablas | Derrotas | Inacabadas (límite de plies) |
|---:|---:|---:|---:|---:|
| 2800 | 7 | 1 | 1 | 3 |
| 3000 | 4 | 5 | 2 | 1 |
| 3190 | 0 | 10 | 2 | 0 |
| **Rating** | | | | **3096 (3034 a 3163)** |

Comparación en las mismas 31 partidas (ejecución detenida tras 31 de 36 partidas en el caso de 0.9):

| Motor | Rating en esas 31 partidas | Visitas por segundo |
|---|---:|---:|
| Arkonium 1.6-Max | 3090 (3019 a 3168) | ~1.700 |
| Arkonium 0.9 sobre motor 1.6 | 3126 (3044 a 3212) | ~2.400 |

Con 0,5 s por jugada y tres partidas compartiendo GPU: 2865 (2785 a 2938), con unas 826 visitas/s para 1.6-Max.

Enfrentamiento directo a igual número de visitas frente a Arkonium 0.9: 27 victorias, 32 tablas y 1 derrota (43:17), aproximadamente +161 Elo. La métrica de rating es `UCI_Elo` de Stockfish y no una puntuación FIDE.

## Requisitos de hardware

- Pesos de 233 MB en safetensors: caben en cualquier GPU consumer con holgura de memoria (una RTX 3060 Ti los ejecuta a 2.090 visitas/s en promedio sobre tres posiciones tras 3 s de búsqueda).
- GPU recomendadas: el autor midió en RTX 3060 Ti; el entrenamiento se realizó en una NVIDIA B200 (Modal) durante 231 minutos. No se publican cifras para A100 ni H100.
- El modelo está pensado para GPU: en CPU con 8 hilos el motor cae a 52 visitas/s, lo que lo hace poco práctico con búsqueda profunda.
- Al compartir GPU entre varias partidas, el rendimiento por partida cae (con tres partidas simultáneas a 0,5 s por jugada, unas 826 visitas/s).
- Latencia: 1,5 s por jugada produce el rating de 3096 publicado; 0,5 s por jugada con tres partidas en la misma GPU da 2865 `UCI_Elo`.
- Opciones de despliegue: el autor no documenta vLLM, llama.cpp, Ollama ni TGI (son herramientas irrelevantes para un motor de ajedrez); el formato de integración es el motor propio del repositorio con interfaz UCI y los pesos safetensors cargados con PyTorch.
- Cuantizaciones: no disponible; no se han publicado variantes cuantizadas, por lo que el coste de memoria es el de los pesos en safetensors (233 MB).

## Comparativa con modelos similares

| Modelo | Bloques x canales | Parámetros | Pesos (safetensors) | Top-1 held-out | MSE de valor | Rating `UCI_Elo` | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| Arkonium 1.6-Max | 30 x 320 | 58.311.785 | 233 MB | 56,69 % | 0,0268 | 3096 (3034-3163) | Apache 2.0 |
| Arkonium 0.9 | 20 x 256 | 25.234.441 | 101 MB | 51,82 % | 0,0387 | 3126 en las mismas 31 partidas sobre motor 1.6 (protocolo de 36 partidas interrumpido) | Apache 2.0 |
| Arkonium 1.6-Lite | 10 x 128 | 3.655.753 | 14,7 MB | 48,96 % | 0,0477 | no disponible | Apache 2.0 |

Frente a Stockfish 18 no existe comparación directa de parámetros ni de licencia en la información disponible: Stockfish es un motor de búsqueda clásico y aquí solo se utiliza como referencia de fuerza mediante `UCI_Elo`. No se dispone de datos de otros motores neuronales de ajedrez (por ejemplo, redes tipo Leela) en la información proporcionada.

## Limitaciones y advertencias

- El rating de 3096 es una estimación en la escala `UCI_Elo` de Stockfish 18 con un intervalo del 95 % de 3034 a 3163 y no equivale a una puntuación FIDE; se obtuvo en 36 partidas con 1,5 s por jugada contra Stockfish con `UCI_LimitStrength`, un hilo y 16 MB de hash.
- La ventaja sobre Arkonium 0.9 depende del hardware: en una RTX 3060 Ti la red es 2,3 veces mayor y busca menos posiciones por segundo, de modo que a igual tiempo de pensamiento la diferencia no es significativa (3090 frente a 3126 en las mismas 31 partidas). En GPUs más rápidas o con búsqueda más eficiente el margen debería crecer, pero no se han publicado mediciones.
- La comparación con Arkonium 0.9 no se completó: el run se detuvo tras 31 de 36 partidas, por lo que las cifras de 0.9 sobre el motor 1.6 tienen menor base estadística.
- En la medición con tres partidas compartiendo GPU el rendimiento cayó a unas 826 visitas/s y el rating a 2865; en despliegues multiusuario la fuerza efectiva dependerá del reparto de cómputo.
- Sesgos conocidos y riesgo de alucinación en sentido lingüístico: no disponible (modelo sin componente de lenguaje ni generación de texto). Como red de política puede errar en posiciones fuera de la distribución del dataset Lichess, no se han publicado análisis de sesgo de estilo de juego ni de cobertura.
- Restricción de idioma: no es un modelo multilingüe ni procesa texto; la única interfaz documentada es UCI.
- Licencia Apache 2.0: permite uso comercial con obligación de conservar avisos de licencia y cambios; el dataset auxiliar `Lichess/chess-position-evaluations` se declara CC0.
- Exclusión de shards: el entrenamiento omite los shards 0, 6 y 13 del dataset para mantener el test de Arkonium 0.9, lo que implica que esas posiciones no influyeron en los pesos publicados.
- No hay cuantizaciones ni formatos alternativos de pesos; el despliegue en entornos sin PyTorch o sin GPU no está documentado más allá de la ejecución de red pura a 52 visitas/s en CPU de 8 hilos.
- El repositorio tiene 61 descargas y 0 likes en el momento de la consulta, lo que no constituye una comunidad de usuarios consolidada ni garantiza soporte a largo plazo por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-1.6-Max
- Página del modelo del autor: https://convergent-web.vercel.app/models/arkonium-1-6-max
- Sobre Convergent: https://convergent-web.vercel.app/about
- Índice de modelos: https://convergent-web.vercel.app/models
- Dataset: https://huggingface.co/datasets/Lichess/chess-position-evaluations
- Código de entrenamiento en el repositorio: carpeta `training/` (`max_core.py`, `modal_max.py`, `prep.py`)
