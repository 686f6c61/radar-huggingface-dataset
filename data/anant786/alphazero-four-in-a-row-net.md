# ANANT786/alphazero-four-in-a-row-net

## Resumen

`alphazero-four-in-a-row-net` es una red neuronal de política y valor entrenada desde cero mediante autoaprendizaje (self-play) al estilo AlphaZero para el juego cuatro en raya (cuatro en línea) sobre un tablero de 7 columnas por 6 filas. La desarrolla ANANT786 y se publica bajo licencia MIT en Hugging Face, con pesos en formato safetensors y código de inferencia incluido en el propio repositorio.

El modelo parte de juego aleatorio, sin partidas humanas ni heurísticas escritas a mano, y combina una red residual convolucional de 5 bloques y 64 canales (470.984 parámetros) con búsqueda en árbol de Monte Carlo (MCTS) en el momento de decidir jugada. Tras 120 iteraciones de entrenamiento (30.720 partidas de self-play, unas 2,2 horas en un Apple M4 Pro), la red con 100 simulaciones de búsqueda acierta el 89,0 % de las jugadas en 500 posiciones resueltas exactamente y puntúa 0,838 frente a una búsqueda alfa-beta de profundidad 8 en 40 partidas con aperturas aleatorias.

Es relevante ahora porque emplea un presupuesto mínimo de cómputo (menos de medio millón de parámetros y unas horas de entrenamiento en un portátil) para reproducir el paradigma AlphaZero de principio a fin, lo que lo convierte en una referencia práctica para experimentar con búsqueda y aprendizaje por refuerzo sin infraestructura de gran escala. No es un modelo de lenguaje: no procesa texto ni tiene capacidades multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual: 5 bloques, 64 canales, con cabezas de politica (7 columnas) y valor en [-1, 1] |
| Parametros totales | 470.984 (según la model card); 472.520 según los metadatos del Hub |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; la entrada es un tensor `(n, 2, 6, 7)` que representa el tablero |
| Tipos de cuantizacion | no disponible; pesos distribuidos en safetensors de precisión nativa (se ejecuta en CPU o GPU con PyTorch) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) más `config.json`; librería PyTorch |

## Arquitectura y entrenamiento

La red es una CNN residual con 5 bloques de 64 canales. La entrada es un tensor `(n, 2, 6, 7)` con dos planos binarios: piedras del jugador al que le toca mover y piedras del oponente. La salida consta de dos cabezas: logits de política sobre las 7 columnas y un escalar de valor en el rango [-1, 1] estimado desde la perspectiva del jugador al que le toca mover. En la decisión de jugada se acopla a una búsqueda MCTS que evalúa las posiciones con la red.

El entrenamiento sigue el esquema AlphaZero: 256 partidas de self-play por iteración, 100 simulaciones por jugada y optimizador AdamW con tasa de aprendizaje 0,001. Los pesos publicados corresponden a la iteración 120, con 30.720 partidas acumuladas y aproximadamente 2,2 horas de self-play en un Apple M4 Pro. No se usaron partidas humanas ni estrategias codificadas a mano. El repositorio incluye las curvas de entrenamiento (`training.png`), la curva de Elo (`elo.png`), el código del juego, la búsqueda y la red en la carpeta `az/`, además del buffer de self-play final y 3.000 posiciones resueltas exactamente en el dataset asociado.

## Capacidades

- Seleccion de jugada en cuatro en raya sobre tablero de 7 columnas por 6 filas, mediante politica de red combinada con busqueda MCTS.
- Evaluacion de posicion mediante cabeza de valor que estima el resultado esperado en [-1, 1] desde la perspectiva del jugador que mueve.
- Busqueda con un numero configurable de simulaciones (`n_sims`), con interoperabilidad verificada entre 100 y 400 simulaciones.
- Funcionamiento sin busqueda (solo politica): 79,2 % de acierto en el conjunto de prueba de posiciones resueltas.
- Inferencia en CPU o GPU con PyTorch; el codigo de ejemplo de la model card usa `torch.device("cpu")`.
- Integracion como jugador MCTS (`MCTSPlayer`) y exposicion de interfaces de tablero (`Board`, `play(column)`, `choose_moves`).
- Sin capacidades de herramientas, agentes, texto, visión, audio ni multilingüismo: es un modelo especifico de un unico juego.

## Casos de uso

- **Bot de cuatro en raya en navegador**: el modelo se carga en una Space de Hugging Face y responde a las jugadas del usuario ejecutando MCTS con 100 simulaciones; la ventana de estado es fija (6x7) y la latencia es baja al ser una red de 471 mil parámetros.
- **Banco de pruebas para implementar AlphaZero**: sirve como referencia completa (self-play, buffer, red residual, MCTS) para validar una implementación propia sobre un juego barato de resolver y comparar curvas de Elo.
- **Generador de posiciones etiquetadas**: el buffer de self-play y las 3.000 posiciones resueltas del dataset asociado permiten construir conjuntos de entrenamiento o de evaluación para políticas de juego.
- **Comparativa de algoritmos de búsqueda**: la model card documenta enfrentamientos contra alfa-beta de profundidad 6 y 8 y MCTS con rollouts aleatorios, lo que permite reproducir experimentos de ajedrez de jugadores sintéticos sobre el mismo juego.
- **Jugada en entornos con recursos muy limitados**: al tener menos de medio millón de parámetros y ejecutarse en CPU, se puede integrar en aplicaciones de escritorio, móviles o Raspberry Pi sin GPU.
- **Base para curricula de aprendizaje por refuerzo**: por su coste de entrenamiento (2,2 horas en un Apple M4 Pro), es útil en docencia y talleres para demostrar self-play y MCTS con resultados medibles.
- **Investigacion sobre sesgo del cabezal de valor**: los fallos documentados (signo correcto en el 88,1 % de posiciones ganadas frente al 71,8 % de las perdidas) lo convierten en un caso concreto para estudiar la calibración de la estimación de valor.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados por terceros).

| Prueba | Metrica | Valor |
|---|---|---|
| 500 posiciones resueltas (16-28 piedras) | Acierto de jugada, red + 100 simulaciones | 0,890 |
| 500 posiciones resueltas (16-28 piedras) | Acierto de jugada, red + 400 simulaciones | 0,918 |
| 500 posiciones resueltas (16-28 piedras) | Acierto de jugada, solo red sin busqueda | 0,792 |
| 500 posiciones resueltas (16-28 piedras) | Acierto de alfa-beta profundidad 8 (referencia del autor) | 0,896 |
| 40 partidas contra alfa-beta profundidad 8, aperturas aleatorias, lados intercambiados | Elo (juego aleatorio = 0) | 1042 |
| 40 partidas contra alfa-beta profundidad 8 | Puntuacion (victorias + tablas/2) | 0,838 |

Enfrentamientos de 40 partidas con lados intercambiados (victorias-tablas-derrotas), declarados en la model card:

| Rival | Resultado |
|---|---|
| Juego aleatorio | 40-0-0 |
| MCTS con rollouts aleatorios, 1000 simulaciones | 33-0-7 |
| Alfa-beta profundidad 6 | 28-6-6 |
| Alfa-beta profundidad 8 | 31-5-4 |

Segun el autor, con 100 simulaciones el modelo queda aproximadamente 200 Elo por encima del alfa-beta de profundidad 8 y unos 1040 por encima del juego aleatorio. Cada cifra de Elo procedente de 40 partidas tiene una incertidumbre del orden de ±50. En el conjunto de 3.000 posiciones resueltas del dataset, el autor reporta 80,7 % de acierto con la politica sola (sobre las 1.427 posiciones donde la jugada importa) y 89,6 % con 100 simulaciones.

## Requisitos de hardware

- **VRAM**: no disponible de forma explícita; con 470.984 parámetros y entrada `(n, 2, 6, 7)`, la huella de pesos es de unos pocos megabytes en punto flotante de 32 bits, por lo que cualquier GPU con al menos 1 GB de memoria es suficiente.
- **GPU recomendadas**: no hay recomendaciones publicadas. Cualquier GPU con soporte PyTorch (incluidas GTX 1060 o superiores, RTX 3050/4060 y modelos de datacenter como A100 o H100) ejecuta la red sin cuello de botella; la búsqueda MCTS es la parte dominante y depende de CPU y numero de simulaciones.
- **GPUs de consumo**: cabe en cualquier GPU de consumo, incluso integrada, y la model card documenta ejecución en CPU (`torch.device("cpu")`). El entrenamiento de referencia se hizo en un Apple M4 Pro sin GPU dedicada.
- **Despliegue**: PyTorch con `huggingface_hub.snapshot_download` y `safetensors.torch.load_file`, acompañado del paquete `az/` incluido en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. Existe una Space de demostración en navegador.
- **Latencia y throughput**: no se han publicado medidas de latencia ni de partidas por segundo. Como referencia indirecta, el self-play completo de 30.720 partidas con 100 simulaciones por jugada llevó unas 2,2 horas en un Apple M4 Pro.

## Comparativa con modelos similares

No hay comparativas oficiales con otras redes AlphaZero publicadas en la información disponible. Como referencias de la misma tarea (búsqueda y valor en juegos de tablero) pueden considerarse las siguientes, para las que tampoco hay datos de rendimiento facilitados en este material:

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANANT786/alphazero-four-in-a-row-net | 470.984 | Tablero 6x7 | Elo 1042; 89,0 % con 100 simulaciones | MIT | Hugging Face + Space + GitHub |
| AlphaZero (Silver et al., 2017) | no disponible | no disponible | no disponible en esta ficha | no disponible | artículo publico, sin pesos oficiales |
| Redes AlphaZero de referencia para cuatro en raya | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alfa-beta profundidad 8 (referencia del autor) | no aplicable (sin red) | Tablero 6x7 | 89,6 % en posiciones resueltas; queda detrás del modelo con 100 simulaciones | no aplica | implementacion del autor |

## Limitaciones y advertencias

- **Un solo juego y un solo tamaño de tablero**: el modelo solo conoce el cuatro en raya de 7x6; no generaliza a otros juegos ni a tableros de distinta dimension.
- **Evaluacion limitada**: la fuerza se mide frente a basales fijos y posiciones resueltas, no frente a un solucionador perfecto en partidas completas.
- **Cabezal de valor optimista en posiciones perdidas**: segun la model card, el signo es correcto en el 88,1 % de las posiciones ganadas pero solo en el 71,8 % de las perdidas, lo que puede distorsionar la búsqueda defensiva.
- **Incertidumbre estadistica**: los datos de Elo y de enfrentamientos provienen de 40 partidas por rival y de un conjunto de 500 posiciones; las cifras de Elo tienen una incertidumbre aproximada de ±50 y los resultados están declarados por el autor, sin verificacion externa (`verified: false` en el model-index).
- **Dependencia de la búsqueda**: sin MCTS el acierto baja del 89,0 % al 79,2 %, por lo que el rendimiento reportado exige integrar el `MCTSPlayer` y no solo la red.
- **Sesgos conocidos**: no se documentan sesgos fuera del comportamiento del cabezal de valor descrito.
- **Licencia**: MIT, permisiva para uso comercial y modificaciones; se recomienda conservar el aviso de copyright. No se documentan restricciones adicionales, pero la licencia MIT no incluye garantias.
- **Datos y reproducibilidad**: el entrenamiento se hizo en un Apple M4 Pro con 256 partidas por iteración y 100 simulaciones; no se publican semillas, hiperparametros completos de MCTS ni tiempos por fase, lo que limita la reproduccion exacta.
- **Advertencia sobre el código del repositorio**: la model card indica insertar la ruta del snapshot en `sys.path` para importar `az.*`; en producción conviene instalar el código del repositorio GitHub como paquete en lugar de depender de `sys.path`, y revisar el código antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANANT786/alphazero-four-in-a-row-net
- Demostración en el navegador (Space): https://huggingface.co/spaces/ANANT786/alphazero-four-in-a-row
- Código y entrenamiento en GitHub: https://github.com/Anant-srivastav/alphazero-from-scratch
- Dataset de posiciones: https://huggingface.co/datasets/ANANT786/four-in-a-row-positions
- Paper de referencia de AlphaZero (Silver et al., 2017): no disponible en la información proporcionada
