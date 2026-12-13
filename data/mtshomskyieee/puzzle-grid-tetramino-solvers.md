# mtshomskyieee/puzzle-grid-tetramino-solvers

## Resumen

PuzzleGrid Tetromino Solvers es una coleccion de modelos preentrenados en Keras 3 (formato `.keras`) desarrollados por el autor mtshomskyieee como parte de un estudio de investigacion y docencia sobre aprendizaje por refuerzo aplicado a un juego tipo Tetris. El entorno es un tablero de 10x20 con los siete tetrominos clasicos, sin pieza de reserva, sin cola de previsualizacion y sin gravedad temporizada. El objetivo del estudio no es construir un agente competitivo, sino comparar empiricamente distintas familias de modelos generativos y discriminativos a la hora de seleccionar movimientos.

La conclusion central del trabajo es que clasificar o puntuar movimientos legales funciona mucho mejor que generarlos. El modelo mas capaz de la coleccion es un scorer basado en transformer que evalua cada colocacion legal (rotacion, columna) y elige la de mayor puntuacion, alcanzando mas de 150 lineas eliminadas en partidas mixtas. Frente a el, las alternativas generativas (VAE condicional y GAN) se quedan en torno a 6 lineas, y la politica destilada del scorer apenas llega a 5, lo que ilustra el desajuste entre entrenamiento y juego en los enfoques generativos.

El repositorio ocupa 0,2 GB e incluye tambien cuadernos didacticos paso a paso para VAE, GAN y transformer. Todos los modelos se ejecutan en CPU y dependen de capas personalizadas y del codigo del motor del juego, por lo que deben usarse desde el repositorio de GitHub asociado. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples: transformer scorer, transformer policy (destilada), VAE condicional y GAN condicional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada basada en representacion del tablero y colocaciones, no en texto) |
| Tipos de cuantizacion | no disponible (pesos Keras en coma flotante; ejecucion en CPU) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.keras` (TensorFlow/Keras 3) |

## Arquitectura y entrenamiento

La coleccion agrupa cuatro aproximaciones. El transformer scorer puntua cada colocacion legal usando la forma de la superficie del tablero, el encaje de la pieza en huecos y las lineas eliminadas resultantes; es el componente con mejor rendimiento. La transformer policy (soft) es una destilacion con etiquetas suaves al estilo Hinton desde el scorer, mas una ronda de DAgger. El VAE v2 es un VAE condicional con `latent_dim` 64, β = 0,05, peso de perdida de posicion 10 y peso de lineas eliminadas 2; el VAE v1 se incluye como ejemplo de mal comportamiento por desajuste entre el muestreo de la prior en juego y el entrenamiento. El GAN v2 combina un generador con `noise_dim` 32 y un discriminador que tambien predice lineas eliminadas, condicionado al tablero tras la colocacion, con peso de perdida de posicion 10 y peso de recompensa por lineas 6.

Los datos de entrenamiento provienen del dataset `mtshomskyieee/puzzle-grid-tetramino-games`. El subconjunto `heuristic_clean` contiene 191 partidas generadas por un jugador heuristico escrito a mano, con la garantia de que cada colocacion es alcanzable desde el spawn (verificado con BFS sobre movimientos legales). Los subconjuntos `policy_distill_*` contienen registros de autojuego del transformer scorer y de DAgger. El reentrenamiento se realiza con los comandos `train-vae`, `train-gan`, `train-transformer`, `distill` y `train-policy` del repositorio.

## Capacidades

- Seleccion de movimientos en un juego tipo Tetris (tablero 10x20, siete tetrominos) mediante puntuacion de colocaciones legales.
- Puntuacion de learning-to-rank sobre pares (rotacion, columna) con senales de superficie, huecos y lineas eliminadas.
- Generacion condicional de colocaciones mediante VAE y GAN (con rendimiento limitado).
- Politica destilada que predice directamente el movimiento, entrenada con etiquetas suaves y DAgger.
- Ejecucion en CPU con TensorFlow/Keras 3, sin necesidad de GPU.
- Visualizacion de partidas en el navegador en `http://localhost:8000/` mediante los scripts `play-transformer`, `play-gan`, `play-vae` y `play-policy`.
- No soporta tool calling, agentes multi-paso, multilingue, vision ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: los cuadernos del repositorio permiten recorrer paso a paso el entrenamiento de VAE, GAN y transformer, comparando por que el ranking supera a la generacion.
- Investigacion sobre learning-to-rank en juegos: el scorer sirve como referencia reproducible para estudiar la puntuacion de acciones legales frente a la generacion directa de acciones.
- Estudio de destilacion de politicas: la transformer policy soft, con etiquetas Hinton y DAgger, es un caso practico para medir la brecha entre un scorer fuerte y una politica directa.
- Analisis de desajuste entrenamiento-juego en modelos generativos: el VAE v1 se incluye expresamente como ejemplo de fallo por muestreo de la prior en tiempo de juego.
- Prototipado de agentes de juego en CPU: al ejecutarse sin GPU, los modelos permiten experimentar en portatiles o entornos sin acelerador.
- Generacion de datos de autojuego: el scorer puede producir partidas etiquetadas para alimentar posteriores rondas de destilacion o DAgger.
- Comparacion de arquitecturas generativas (VAE frente a GAN) en un dominio discreto y acotado como el tablero de Tetris.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son las lineas maximas eliminadas en partidas mixtas:

| Solver | Enfoque | Mejor lineas eliminadas |
|---|---|---|
| VAE v1 | VAE condicional que muestrea de la prior en juego | ≈ 0 (desajuste entrenamiento-juego) |
| VAE v2 | ranking de colocaciones legales por `z_mean` posterior | bajo |
| GAN v2 | generador mas discriminador que predice lineas | ≈ 6 |
| Transformer scorer | puntua cada colocacion legal y elige la mejor | 150+ |
| Transformer policy (soft) | scorer destilado que predice el movimiento | ≈ 5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es esperable al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: todos los modelos estan disenados para ejecutarse en CPU con TensorFlow/Keras 3.
- VRAM estimada: no disponible; no se requiere GPU.
- GPU recomendadas: no aplica; el autor indica ejecucion en CPU.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso previsto.
- Opciones de despliegue: scripts del repositorio de GitHub (`play-transformer`, `play-gan`, `play-vae`, `play-policy`) con servidor web local en el puerto 8000. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| PuzzleGrid Transformer scorer | Scorer de colocaciones (Keras) | no disponible | no aplica | 150+ lineas | MIT |
| PuzzleGrid GAN v2 | GAN condicional | no disponible | no aplica | ≈ 6 lineas | MIT |
| PuzzleGrid VAE v2 | VAE condicional | no disponible | no aplica | bajo | MIT |
| Alternativas externas de agentes Tetris | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de terceros en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un estudio de investigacion y docencia, no un agente competitivo de Tetris.
- El entorno simplifica el juego: sin pieza de reserva, sin cola de previsualizacion y sin gravedad temporizada.
- Los modelos generativos (VAE y GAN) y la politica destilada juegan mal; se incluyen para demostrar por que el ranking de movimientos funciona mejor.
- Los modelos dependen de capas personalizadas (`SamplingLayer`, `PositionIndicesLayer`) y del codigo de caracteristicas del motor, por lo que no funcionan de forma aislada fuera del repositorio de GitHub.
- Los ficheros de configuracion almacenan rutas relativas a la estructura `models/` del repositorio.
- Los scripts de agentes pueden invocar un LLM de OpenAI como respaldo cuando falla el movimiento del scorer; ese LLM no forma parte del repositorio ni de la licencia MIT del proyecto.
- No hay datos publicados sobre sesgos, tasas de alucinacion (no aplica al no ser un modelo de lenguaje) ni rendimiento en otros dominios.
- La licencia MIT permite uso comercial, pero el alcance practico del modelo esta acotado al dominio del juego.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mtshomskyieee/puzzle-grid-tetramino-solvers
- Repositorio de GitHub (codigo, motor y scripts): https://github.com/mtshomskyieee/puzzle-grid-tetramino-solvers
- Dataset de partidas: https://huggingface.co/datasets/mtshomskyieee/puzzle-grid-tetramino-games
- Articulo divulgativo: https://medium.com/@mtshomsky/6a0b847a522f
