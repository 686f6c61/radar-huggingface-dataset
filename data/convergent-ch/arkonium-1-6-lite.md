# Convergent-ch/Arkonium-1.6-Lite

## Resumen

Arkonium 1.6-Lite es una red neuronal para ajedrez desarrollada por Convergent, un laboratorio independiente de IA con sede en Suiza. Con 3,7 millones de parametros, es la version reducida de la familia Arkonium 1.6 y se presenta como aproximadamente 7 veces mas pequena que Arkonium 0.9 (25,2 millones de parametros). El modelo se utiliza como evaluador de posiciones dentro de una busqueda PUCT Monte Carlo tree search (MCTS) y expone una interfaz compatible con el protocolo UCI.

Fue entrenada desde cero con inicializacion aleatoria sobre 55,4 millones de posiciones de Lichess con evaluaciones de Stockfish. Su objetivo declarado es operar en hardware debil: en CPU alcanza unas 721 visitas por segundo, frente a las 139 de Arkonium 0.9, lo que la hace adecuada para entornos sin GPU.

Su relevancia actual radica en que demuestra hasta donde puede llegar una red de apenas 14,7 MB de pesos en safetensors cuando se combina con una busqueda bien optimizada: una puntuacion estimada de unos 2790 Elo en la escala `UCI_Elo` de Stockfish 18 a 0,5 segundos por jugada, aunque esa cifra es una estimacion indirecta y no una medida directa contra Stockfish.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet con squeeze-and-excitation (18 planos de entrada 8x8 desde el lado que mueve), cabeza de politica con atencion from-to (4.168 logits de jugada, incluidas subpromociones) y cabeza de valor con `tanh(logit / 2)` |
| Parametros totales | 3.655.753 (10 bloques residuales x 128 canales) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (red de evaluacion para ajedrez, no procesa secuencias de texto) |
| Tipos de cuantizacion | no disponible (el autor solo publica pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el modelo no es linguistico; opera sobre posiciones de ajedrez) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (14,7 MB) |
| Tamano del repositorio | 0,0 GB (segun la ficha de Hugging Face) |
| Biblioteca / pipeline | PyTorch / reinforcement-learning |
| Busqueda asociada | PUCT Monte Carlo tree search, motor con protocolo UCI (motor de Arkonium 1.6) |
| Fecha de creacion | 28 de noviembre de 2026 |
| Ultima actualizacion | 25 de diciembre de 2026 |

## Arquitectura y entrenamiento

La red sigue la arquitectura de Arkonium 0.9: un ResNet de 10 bloques residuales con 128 canales y modulos de squeeze-and-excitation. La entrada son 18 planos de 8x8 orientados desde el punto de vista del bando que mueve. La cabeza de politica emplea atencion from-to y produce 4.168 logits, uno por jugada legal posible incluyendo las subpromociones; la cabeza de valor devuelve una puntuacion esperada mediante `tanh(logit / 2)`. La inferencia de la red se integra en una busqueda PUCT MCTS.

El entrenamiento partio de inicializacion aleatoria, sin reutilizar pesos de otro modelo, sobre 55,4 millones de posiciones de Lichess con evaluaciones de Stockfish del dataset `Lichess/chess-position-evaluations` (fragmentos 0, 6 y 13, con licencia CC0). El objetivo de politica son las jugadas candidatas de Stockfish ponderadas por la diferencia de evaluacion entre ellas, y el objetivo de valor es la puntuacion esperada de la mejor linea. Se ejecutaron 53.710 pasos de 1.024 posiciones cada uno (un total de 55,0 millones de posiciones, aproximadamente una pasada sobre los datos) con AdamW, tasa de aprendizaje inicial de 2e-3 con warmup y decaimiento lineal al final, en una unica RTX 3060 Ti durante aproximadamente una hora.

La innovacion practica de la version 1.6 no esta en la red sino en el motor: mientras la GPU evalua un lote de posiciones, la CPU ya selecciona el siguiente lote, lo que se traduce en aproximadamente 1,5 veces mas visitas por segundo que el motor de Arkonium 0.9 en la misma GPU. Las reglas de la busqueda no cambian.

## Capacidades

- Evaluacion de posiciones de ajedrez: produce una estimacion de puntuacion esperada entre -1 y 1 y una distribucion de probabilidad sobre jugadas legales.
- Seleccion de jugada mediante busqueda PUCT MCTS, no mediante muestreo directo de la politica.
- Cumplimiento del protocolo UCI, mediante el motor de Arkonium 1.6, lo que permite integrarlo en interfaces de tablero y arneses de prueba existentes.
- Funcionamiento en CPU: 721 visitas por segundo con 8 hilos, y 3.527 visitas por segundo en una RTX 3060 Ti.
- Juego tactico y capacidad de resolucion de puzzles: 771 aciertos de 1.050 a 400 visitas por jugada.
- Gestion de subpromociones dentro del espacio de acciones de la cabeza de politica.
- Capacidades linguisticas, de vision, de tool calling o de agentes: no disponibles; el modelo esta especializado exclusivamente en ajedrez.

## Casos de uso

- Ajedrez en hardware sin GPU: al alcanzar 721 visitas por segundo con 8 hilos de CPU, el modelo permite jugar partidas a 0,5 segundos por jugada en ordenadores modestos, Raspberry Pi de gama alta o servidores sin acelerador, donde Arkonium 0.9 solo consigue 139 visitas por segundo.
- Integracion en interfaces de tablero y apps web: al responder por UCI, puede conectarse a clientes como arneses de analisis o GUIs de ajedrez para ofrecer un motor ligero con un unico fichero de pesos de 14,7 MB, ideal para distribucion en clientes.
- Analisis por lotes de posiciones para investigacion: la cabeza de politica y la de valor permiten extraer probabilidades de jugada y puntuaciones esperadas para estudios de comportamiento ajedrecistico o generacion de datasets derivados, con un coste computacional muy bajo.
- Entrenamiento de agentes y pipelines de reinforcement learning: el pipeline `reinforcement-learning` declarado por el autor encaja con el uso del modelo como inicializacion o como evaluador de referencia en experimentos de MCTS con poco presupuesto de computo.
- Generacion de aperturas equilibradas para pruebas de motores: los openings usados en las partidas de la model card se filtraron con Stockfish a profundidad 18 con ventaja maxima de 0,8 peones, un procedimiento reproducible para construir suites de prueba homogeneas.
- Motores de reserva o fallback en granjas de inferencia: cuando el presupuesto de GPU se agota o la latencia importa mas que la fuerza, el modelo ofrece una caida de calidad acotada (unos -120 Elo respecto a Arkonium 0.9 a tiempo fijo) con una huella de memoria minima.
- Demostraciones educativas de MCTS y redes de politica-valor: el tamano reducido (10 bloques x 128 canales) y el entrenamiento reproducible en una hora con una RTX 3060 Ti lo hacen adecuado para ilustrar el ciclo completo de una red de ajedrez con busqueda.

## Benchmarks y rendimiento

Evaluacion en 200.000 posiciones reservadas (el mismo split que Arkonium 0.9):

| Metrica | Arkonium 1.6-Lite | Arkonium 0.9 |
|---|---:|---:|
| Top-1 de jugada (coincide con la mejor jugada de Stockfish) | 48,96 % | 51,82 % |
| Error de valor (MSE) | 0,0477 | 0,0387 |
| Entropia cruzada de politica | 1,6598 | 1,5635 |

Enfrentamientos directos contra Arkonium 0.9 (cada motor con su propia busqueda; aperturas filtradas con Stockfish a profundidad 18 y ventaja maxima de 0,8 peones):

| Ajuste | Partidas | Victorias Lite | Tablas | Derrotas Lite | Puntuacion | Diferencia Elo (intervalo del 95 %) |
|---|---:|---:|---:|---:|---:|---:|
| 400 visitas por jugada | 59 | 3 | 33 | 23 | 19,5 : 39,5 | -123 (-187 a -66) |
| 0,5 s por jugada | 60 | 9 | 22 | 29 | 20 : 40 | -120 (-207 a -53) |
| 0,5 s por jugada, solo CPU | 60 | 5 | 24 | 31 | 17 : 43 | -161 (-241 a -95) |

Velocidad de busqueda, una partida a la vez, media sobre tres posiciones tras 3 segundos de busqueda (visitas por segundo):

| Configuracion | RTX 3060 Ti | CPU (8 hilos) |
|---|---:|---:|
| Arkonium 1.6-Lite con motor Arkonium 1.6 | 3.527 | 721 |
| Arkonium 0.9 con motor Arkonium 1.6 | 3.386 | 139 |
| Arkonium 0.9 con motor Arkonium 0.9 (publicado) | 2.058 | no disponible |

Puntuacion estimada en la escala `UCI_Elo` de Stockfish 18 a 0,5 segundos por jugada:

| Motor | Puntuacion | Metodo |
|---|---:|---|
| Arkonium 0.9 | 2910 (intervalo del 95 %: 2827 a 2990) | medida: 96 partidas contra Stockfish 18 a niveles `UCI_Elo` fijos |
| Arkonium 1.6-Lite | aproximadamente 2790 | estimada a partir del enfrentamiento a 0,5 s (-120; intervalo del 95 %: -207 a -53) |

Puzzles: 771 de 1.050 a 400 visitas por jugada (Arkonium 0.9: 874 de 1.050).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita, pero los pesos en safetensors ocupan 14,7 MB, por lo que la red cabe en cualquier GPU y en RAM convencional; el cuello de botella es la busqueda, no la memoria.
- GPU recomendadas: la model card solo reporta mediciones en una RTX 3060 Ti (3.527 visitas por segundo con el motor de Arkonium 1.6). No se publican cifras para A100, H100 u otras GPU.
- CPU: funciona exclusivamente en CPU con 721 visitas por segundo usando 8 hilos. En las partidas de prueba en CPU se usaron 4 hilos por motor y dos partidas simultaneas.
- Cabe en GPU de consumo: si; la RTX 3060 Ti es el caso medido y no se requieren aceleradores de gama alta.
- Opciones de despliegue: motor propio de Arkonium 1.6 con protocolo UCI (no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje).
- Latencia y rendimiento: el autor detalla visitas por segundo en GPU y CPU, y resultados a tiempo fijo de 0,5 s por jugada; en GPU el motor esta limitado por el codigo de busqueda, de modo que la red pequena apenas aporta visitas extra (3.527 frente a 3.386).

## Comparativa con modelos similares

| Modelo | Parametros | Bloques x canales | Pesos | Visitas/s RTX 3060 Ti | Visitas/s CPU 8 hilos | Elo estimado/medido a 0,5 s | Licencia |
|---|---:|---|---:|---:|---:|---:|---|
| Arkonium 1.6-Lite | 3.655.753 | 10 x 128 | 14,7 MB | 3.527 | 721 | ~2790 (estimado) | Apache 2.0 |
| Arkonium 0.9 | 25.234.441 | 20 x 256 | 101 MB | 3.386 (motor 1.6) / 2.058 (motor 0.9) | 139 | 2910 (medido) | no disponible en la informacion suministrada |
| Stockfish 18 | no disponible | no disponible | no disponible | no disponible | no disponible | referencia de la escala `UCI_Elo` usada en las mediciones | no disponible |

Arkonium 1.6-Lite pierde frente a Arkonium 0.9 tanto a numero de visitas fijo (-123 Elo) como a tiempo fijo en GPU (-120 Elo), pero estrecha la brecha en CPU (-161 Elo) gracias a su velocidad cinco veces mayor. Frente a Stockfish 18 no hay enfrentamiento directo publicado: la puntuacion de ~2790 se deriva de la diferencia medida contra Arkonium 0.9.

## Limitaciones y advertencias

- La puntuacion de ~2790 Elo es una estimacion indirecta: se obtiene restando la diferencia medida contra Arkonium 0.9 a la puntuacion medida de Arkonium 0.9, y arrastra la incertidumbre de ambas cifras. El modelo no se ha enfrentado directamente a Stockfish.
- La estimacion de Elo solo es valida con GPU; en CPU ambos motores juegan peor y Lite obtuvo una diferencia de -161 Elo frente a Arkonium 0.9, por lo que el rendimiento real en CPU es inferior al cifrado en la cifra estimada.
- En GPU la ganancia de velocidad del motor 1.6 no se traduce en fuerza: Arkonium 1.6-Lite consigue unas 1,7 veces las visitas de Arkonium 0.9 publicado y aun asi pierde con claridad porque la red mayor evalua mejor.
- Precisión de la politica limitada: 48,96 % de coincidencia top-1 con la mejor jugada de Stockfish y error de valor (MSE) de 0,0477, frente a 51,82 % y 0,0387 en Arkonium 0.9.
- La model card no documenta sesgos, riesgos de alucinacion en sentido estricto, limitaciones de contexto ni restricciones de licencia adicionales a Apache 2.0; el aviso sobre licencia se limita a la declarada por el autor.
- El dataset de entrenamiento es `Lichess/chess-position-evaluations` (CC0), con 55,4 millones de posiciones y objetivo de politica y valor derivados de Stockfish: el modelo hereda los sesgos y preferencias de estilo de ese evaluador.
- El repositorio aparece con un tamano de 0,0 GB en Hugging Face y con 80 descargas y 0 me gusta, por lo que la adopcion y el mantenimiento externo aun no estan contrastados.
- Las partidas de prueba son de tamano reducido (59 y 60 partidas por configuracion, con intervalos de confianza amplios para la diferencia Elo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-1.6-Lite
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/arkonium-1-6-lite
- Todos los modelos de Convergent: https://convergent-web.vercel.app/models
- Acerca de Convergent: https://convergent-web.vercel.app/about
- Arkonium 0.9 en Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-0.9
- Dataset de entrenamiento: https://huggingface.co/datasets/Lichess/chess-position-evaluations
