# Convergent-ch/Arkonium-0.9

## Resumen

Arkonium 0.9 es un motor de ajedrez neuronal desarrollado por Convergent, un laboratorio de IA independiente con sede en Suiza. Se trata de una red entrenada desde inicialización aleatoria (no es un fine-tune de otro modelo) que se utiliza dentro de una búsqueda en árbol Monte Carlo (MCTS) al estilo de AlphaZero y Leela Chess Zero. Pertenece a la línea Arkon (de Arkon 0.1 a Arkon-AoM 1.0 Maximum) y presenta arquitectura, datos y búsqueda nuevos.

La red es un ResNet con bloques squeeze-and-excitation de 20 bloques por 256 canales, con 25.234.441 parámetros. Incluye una cabeza de política con atención de casilla origen por casilla destino (4.096 movimientos más 72 subpromociones) y una cabeza de valor que estima la puntuación esperada para el bando que mueve. Los pesos ocupan 101 MB en safetensors.

Su relevancia radica en el salto de rendimiento respecto a los motores anteriores de la línea: según la estimación del autor con el protocolo de prueba contra Stockfish 18 con fuerza limitada, Arkonium 0.9 alcanza 2910 en la escala `UCI_Elo` (intervalo del 95 %: 2827-2990), frente a 1574 de Arkon 1.0 Maximum y 1941 de Arkon-AoM 1.0 Maximum.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet con bloques squeeze-and-excitation, 20 bloques x 256 canales, con cabezas de política y valor |
| Parametros totales | 25.234.441 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (motor de ajedrez; opera sobre posiciones individuales) |
| Tipos de cuantizacion | No disponible (los pesos publicados son safetensors en el formato entregado) |
| Idiomas soportados | No disponible (motor de ajedrez, sin interfaz en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (101 MB) y config.json |

## Arquitectura y entrenamiento

Arkonium 0.9 es una red neuronal de tipo squeeze-and-excitation ResNet con 20 bloques de 256 canales y 25.234.441 parámetros. La cabeza de política emplea atención de casilla origen por casilla destino sobre 4.096 movimientos más 72 subpromociones; la cabeza de valor estima la puntuación esperada para el bando que mueve. Durante la inferencia se integra en una búsqueda Monte Carlo en árbol con PUCT y evaluación GPU batched (32 posiciones, CUDA graphs).

El entrenamiento utilizó 55.559.925 posiciones extraídas de tres de los veinte ficheros (0, 6 y 13) de la base de datos `Lichess/chess-position-evaluations` (licencia CC0), evaluadas por usuarios de Lichess con Stockfish, a menudo hasta profundidad 40 o más. Para cada posición se tomó la evaluación más profunda con hasta cinco variantes principales; el objetivo de política son los primeros movimientos de esas variantes ponderados por su diferencia en centipeones (softmax con temperatura de 60 cp) y el objetivo de valor es la puntuación esperada de la mejor línea según la fórmula de probabilidad de victoria de Lichess (mate = 1). El entrenamiento consistió en una sola pasada sobre los datos (54.062 pasos de 1.024 posiciones) con AdamW, tasa de aprendizaje 2e-3 y un calendario de warm-up, fase estable y decaimiento, en bf16 sobre una única RTX 3060 Ti durante aproximadamente 6,5 horas. Por tanto, Arkonium aprendió de evaluaciones de Stockfish y no mediante auto-juego. En 200.000 posiciones retenidas, la primera elección de la red coincide con el mejor movimiento de Stockfish en el 51,8 % de los casos y el error cuadrático medio de la cabeza de valor es 0,0387 en la escala [-1, 1].

## Capacidades

- Generación de movimientos, evaluación de posiciones y búsqueda MCTS con política PUCT.
- Protocolo UCI para integración con interfaces de ajedrez estándar.
- Búsqueda batched en GPU con 32 posiciones evaluadas simultáneamente y CUDA graphs.
- Funcionamiento sin búsqueda (solo red) o con presupuestos de visitas configurables (400 y 1600 visitas evaluadas en los benchmarks).
- Evaluación específica de subpromociones mediante 72 entradas dedicadas en la cabeza de política.
- Sin capacidades de texto, visión, código, tool calling ni multilingües: es un motor de ajedrez exclusivamente.

## Casos de uso

- Análisis de partidas y posiciones: con 1600 visitas por jugada resuelve el 90,4 % del conjunto de prueba de 1.050 puzzles de Lichess, incluidos puzzles de 2800+ puntos (90/150), lo que lo hace adecuado para análisis táctico en interfaces UCI.
- Entrenamiento de jugadores y estudio de aperturas: la búsqueda con evaluación GPU ofrece análisis reproducible (latencia media de 97 ms por jugada en las pruebas head-to-head) apto para revisar partidas propias o de estudio.
- Integración en aplicaciones de ajedrez con interfaz UCI: la inclusión de un protocolo UCI estándar permite conectarlo a GUIs populares sin desarrollo adicional, y su licencia Apache 2.0 facilita su distribución.
- Investigación sobre búsqueda neuronal en juegos: al ser una red entrenada desde cero con arquitectura y datos publicados, sirve como banco de pruebas para experimentar con MCTS, presupuestos de visitas y evaluación batched en GPU.
- Motores de análisis en servidores con GPU consumer: con 101 MB de pesos y 1800–2200 visitas por segundo en una RTX 3060 Ti, puede desplegarse en hardware modesto para tareas de análisis por lotes.
- Comparación de políticas de entrenamiento supervisado con evaluaciones de Stockfish: el diseño (objetivo de política con softmax a 60 cp sobre variantes principales y objetivo de valor con la fórmula de Lichess) constituye una referencia reproducible para estudiar aprendizaje supervisado en ajedrez sin auto-juego.
- Tests de regresión ajedrecísticos en pipelines: los conjuntos de puzzles por bandas de rating (400-799 a 2800+) y los protocolos contra Stockfish limitado documentados por el autor pueden replicarse como batería de evaluación continua.

## Benchmarks y rendimiento

Contra Stockfish 18 con fuerza limitada (`UCI_LimitStrength`, `UCI_Elo` fijo, Threads 1, Hash 16 MB, 0,5 s por jugada, aperturas emparejadas, máximo 200 plies tras la apertura; 96 partidas, 3 sin terminar no contadas):

| Ajuste de Stockfish | Victorias | Tablas | Derrotas | Sin terminar |
|---:|---:|---:|---:|---:|
| 1800 | 12 | 0 | 0 | 0 |
| 2000 | 12 | 0 | 0 | 0 |
| 2200 | 11 | 0 | 1 | 0 |
| 2400 | 8 | 3 | 1 | 0 |
| 2600 | 9 | 3 | 0 | 0 |
| 2800 | 7 | 3 | 0 | 2 |
| 3000 | 3 | 2 | 6 | 1 |
| 3190 (máximo) | 0 | 5 | 7 | 0 |

Estimación: 2910 en la escala `UCI_Elo` de Stockfish (intervalo del 95 %: 2827-2990).

Comparación con motores anteriores de la línea, mismo protocolo:

| Motor | Estimación |
|---|---:|
| Arkon 1.0 Maximum | 1574 |
| Arkon-AoM 1.0 Maximum | 1941 |
| Arkonium 0.9 | 2910 |

Enfrentamiento directo contra Arkon-AoM 1.0 Maximum (20 partidas, 0,1 s por jugada, 10 aperturas emparejadas, ambos motores en una RTX 3060 Ti con cinco partidas en paralelo):

| | Victorias | Tablas | Derrotas | Puntuación |
|---|---:|---:|---:|---:|
| Arkonium 0.9 | 16 | 4 | 0 | 18 : 2 |

Todas las victorias terminaron en jaque mate. Tiempo medio de pensamiento: 97 ms por jugada para Arkonium y 89 ms para Arkon-AoM; la jugada más larga de Arkonium bajo carga GPU paralela fue de 229 ms.

Puzzles de Lichess (1.050 puzzles, 150 por banda de 400 puntos, popularidad mínima 80 y 500 partidas, semilla fija):

| Rating del puzzle | Solo red (sin búsqueda) | Búsqueda, 400 visitas | Búsqueda, 1600 visitas |
|---|---:|---:|---:|
| 400-799 | 147/150 | 150/150 | 150/150 |
| 800-1199 | 133/150 | 149/150 | 150/150 |
| 1200-1599 | 116/150 | 147/150 | 148/150 |
| 1600-1999 | 96/150 | 147/150 | 148/150 |
| 2000-2399 | 58/150 | 129/150 | 138/150 |
| 2400-2799 | 28/150 | 104/150 | 125/150 |
| 2800+ | 5/150 | 48/150 | 90/150 |
| Total | 583/1050 (55,5 %) | 874/1050 (83,2 %) | 949/1050 (90,4 %) |

Excluyendo los 11 puzzles cuyas posiciones iniciales aparecen en los datos de entrenamiento, los resultados son 577/1039 (55,5 %) sin búsqueda, 866/1039 (83,3 %) con 400 visitas y 940/1039 (90,5 %) con 1600 visitas.

Posiciones retenidas (200.000): la primera elección de la red coincide con el mejor movimiento de Stockfish en el 51,8 % de las posiciones; el error cuadrático medio de la cabeza de valor es 0,0387 en la escala [-1, 1].

## Requisitos de hardware

- Pesos de 101 MB en safetensors; el repositorio completo ocupa 0,1 GB.
- Se recomienda GPU CUDA: 1800 a 2200 visitas por segundo en una RTX 3060 Ti; en CPU la velocidad cae a unas 130 visitas por segundo y, según el autor, el motor es mucho más débil.
- La búsqueda batched evalúa 32 posiciones simultáneamente con CUDA graphs, por lo que una GPU consumer como la RTX 3060 Ti es suficiente para el máximo rendimiento documentado.
- No se especifican requisitos mínimos de VRAM en la información disponible; el tamaño de la red (101 MB) y el entrenamiento en bf16 sobre una RTX 3060 Ti indican que cualquier GPU CUDA moderna debería poder cargarla.
- Requisitos de software: Python 3.10+, PyTorch con soporte CUDA instalado previamente y las dependencias de `requirements.txt`. Se recomienda `hf download Convergent-ch/Arkonium-0.9 --local-dir Arkonium-0.9` para descargar el repositorio.
- Latencia observada: 97 ms de media por jugada en el duelo a 0,1 s por jugada con cinco partidas en paralelo; máximo de 229 ms bajo carga GPU.
- Opciones de despliegue: el paquete Python propio con cliente UCI; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no aplicables a este motor).

## Comparativa con modelos similares

| Motor | Tipo | Parámetros | Búsqueda | Rendimiento documentado | Licencia |
|---|---|---|---|---|---|
| Arkonium 0.9 | Red ResNet SE entrenada con evaluaciones de Stockfish | 25.234.441 | MCTS PUCT en GPU | 2910 estimado en escala `UCI_Elo` | Apache 2.0 |
| Arkon 1.0 Maximum | Motor de la línea Arkon anterior | No disponible | No disponible | 1574 estimado en escala `UCI_Elo` | No disponible |
| Arkon-AoM 1.0 Maximum | Motor de la línea Arkon anterior | No disponible | No disponible | 1941 estimado; 2:18 ante Arkonium 0.9 | No disponible |

Stockfish 18 con fuerza limitada se emplea como referencia de calibración en los benchmarks, pero no es un modelo comparable en arquitectura. No se dispone en la información proporcionada de comparativas con Leela Chess Zero u otros motores neuronales.

## Limitaciones y advertencias

- Las estimaciones `UCI_Elo` no son ratings FIDE ni de Lichess: Stockfish calibra `UCI_Elo` frente a listas de motores a controles de tiempo más largos, mientras que aquí ambos bandos disponen de 0,5 s por jugada.
- La muestra es pequeña: 12 partidas por ajuste de Stockfish; el intervalo del 95 % (2827-2990) refleja esa incertidumbre.
- Las comparaciones con Arkon 1.0 se midieron en CPU, mientras que Arkonium 0.9 buscó en GPU (RTX 3060 Ti), lo que introduce una diferencia de condiciones.
- Arkonium aprendió de evaluaciones de Stockfish y no mediante auto-juego, por lo que hereda sesgos y errores de las evaluaciones de Stockfish y de la ventana de profundidad de las variantes (hasta cinco variantes principales).
- Fuga leve de datos en la evaluación: 11 de los 1.050 puzzles de prueba tienen posiciones iniciales en el conjunto de entrenamiento; sin ellos las puntuaciones cambian ligeramente.
- En CPU el rendimiento baja a unos 130 visitas por segundo y el autor advierte que el motor es mucho más débil; el uso en producción debe contemplar una GPU CUDA.
- Sin búsqueda (solo red), la tasa de acierto en puzzles cae al 55,5 % global y al 5/150 en la banda 2800+, por lo que la red sola no es adecuada para análisis de alto nivel.
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución y aviso de cambios; no se documentan restricciones adicionales.
- El repositorio tiene 55 descargas y 0 likes en el momento de la consulta, y la documentación de uso está incompleta en la model card (la sección de uso se corta en "Play in t..."), sin guía completa de la interfaz UCI incluida en la información disponible.
- No hay información sobre sesgos de idioma ni restricciones lingüísticas porque el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-0.9
- Ficha del modelo en el sitio de Convergent: https://convergent-web.vercel.app/models/arkonium-0-9
- Catálogo de modelos de Convergent: https://convergent-web.vercel.app/models
- Sobre Convergent: https://convergent-web.vercel.app/about
- Dataset de entrenamiento: https://huggingface.co/datasets/Lichess/chess-position-evaluations
