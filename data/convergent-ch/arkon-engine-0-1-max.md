# Convergent-ch/Arkon-Engine-0.1-Max

## Resumen

Arkon Engine 0.1 Max es un motor de ajedrez neuronal desarrollado por AlpinaAI (publicado bajo la organizacion Convergent-ch en Hugging Face). No es un modelo de lenguaje: es una red neuronal entrenada desde inicializacion aleatoria que, dada una posicion de tablero de ajedrez estandar, predice una politica de movimientos (move policy) y un valor de posicion (position value). Cuenta con 20.202.322 parametros y se distribuye en formato safetensors (FP32) junto con un paquete de juego para navegador y un wrapper UCI.

Su relevancia radica en que es un ejemplo de entrenamiento from-scratch para un dominio acotado (ajedrez) con supervision de Stockfish 18 combinada con posiciones de mate generadas. El checkpoint publicado proviene de la epoca 4 de 24, seleccionada por menor perdida de validacion. El modelo se presenta como la variante "Max" de la familia Arkon 0.1, con mejoras medibles frente a Arkon 0.1 Pro en duelo directo y en tareas de mate en uno y mate en dos.

La ficha se centra en lo que la model card documenta; muchos datos propios de fichas de LLM (idiomas, contexto, cuantizacion) no aplican o no estan disponibles para este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para ajedrez (predice politica de movimientos y valor de posicion); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 20.202.322 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la entrada es una posicion de tablero) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`arkon-0.1-max.safetensors`), mas paquete de juego en ZIP |

Datos adicionales del Hub: tamano del repositorio 0.2 GB, creado el 2026-11-14, actualizado el 2026-11-30, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La model card describe una red neuronal que opera sobre un tablero de ajedrez estandar y produce dos salidas: una politica de movimientos y una estimacion de valor de la posicion. No se detalla en la informacion proporcionada el tipo concreto de capas (por ejemplo, si usa convoluciones, atencion o un esquema residual), por lo que ese dato queda como no disponible. Los pesos se entrenaron desde inicializacion aleatoria, sin preentrenamiento en otro dominio.

El dataset contiene 600.000 posiciones distintas, de las cuales 539.339 se usaron para entrenamiento y 60.661 se reservaron para validacion separadas por partida. Las etiquetas combinan salidas de Stockfish 18 con posiciones de mate generadas. El entrenamiento duro 24 epocas y el checkpoint FP32 publicado corresponde a la epoca 4, la de menor perdida de validacion. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el motor incluye una busqueda con profundizacion iterativa (iterative deepening) para el modo de duelo con tiempo por jugada.

## Capacidades

- Prediccion de politica de movimientos en posiciones de ajedrez estandar.
- Estimacion de valor de posicion (evaluacion).
- Juego interactivo en navegador mediante un tablero local servido en `http://127.0.0.1:8793/` (el jugador lleva blancas; se selecciona pieza y destino).
- Integracion con interfaces graficas de ajedrez mediante protocolo UCI (`python arkon.py uci`).
- Consulta puntual de movimiento para una posicion dada en formato FEN (`python arkon.py move "<FEN>"`).
- Duelos opcionales contra Stockfish mediante la variable de entorno `ARKON_STOCKFISH` y los modos `/?match=1` y `/?match=max`.
- Busqueda con profundizacion iterativa en el modo `max` (requiere PyTorch con CUDA), con limite de tiempo por jugada configurable (`--search-seconds`, 5 segundos por defecto).
- Ejecucion en CPU para el juego local en navegador, sin necesidad de Stockfish.
- No dispone de generacion de texto, codigo, vision, audio, tool calling ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Juego interactivo en local: el paquete ZIP incluye pesos, tablero de navegador y arte de piezas; el usuario ejecuta `python play.py --open` y juega contra el motor en CPU sin conexion una vez instaladas las dependencias.
- Integracion en interfaces graficas de ajedrez: configurando el comando `python arkon.py uci` como motor UCI, el modelo puede usarse como oponente o analizador en GUIs compatibles con UCI.
- Analisis de posiciones concretas: mediante `python arkon.py move "<FEN>"` se obtiene un movimiento sugerido para una posicion dada, util en scripts de analisis por lotes.
- Evaluacion comparativa de motores: el modo de duelo contra Stockfish (`/?match=1` y `/?match=max`) permite medir el rendimiento relativo del motor frente a un referente clasico bajo condiciones controladas de tiempo.
- Investigacion en aprendizaje supervisado de ajedrez: el dataset de 600.000 posiciones y los informes `evaluation.json` y `training-report.json` sirven para reproducir o comparar curvas de entrenamiento por epoca.
- Benchmark de tareas tacticas: las puntuaciones de mate en uno (97/113) y mate en dos (21/37) permiten usar el modelo como referencia en pruebas de resolucion tactica de primer movimiento.
- Demostraciones educativas: el despliegue en navegador con servidor local facilita mostrar el funcionamiento de un motor neuronal en charlas o clases sin infraestructura adicional.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas del autor, no benchmarks estandar de la literatura:

| Evaluacion | Arkon Engine 0.1 Max | Arkon 0.1 Pro |
|---|---|---|
| Duelo directo (12 aperturas emparejadas, colores invertidos, misma busqueda corta) | 22 victorias, 2 tablas | derrotas y tablas correspondientes |
| Mate en uno (primer movimiento de la politica) | 97 de 113 | 81 de 113 |
| Mate en dos (primer movimiento de la politica) | 21 de 37 | 10 de 37 |

No se han publicado resultados de benchmarks estandar (por ejemplo, Elo frente a Stockfish, MMLU, HumanEval o GSM8K) en la informacion disponible. Los resultados anteriores son especificos de la evaluacion del autor; los detalles estan en `evaluation.json` y `training-report.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 20,2 millones de parametros en FP32, el peso del modelo ronda los 80 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican. El modo de duelo `max` con profundizacion iterativa requiere una instalacion de PyTorch con CUDA; el juego en navegador funciona en CPU.
- Cabe en GPU de consumo: si, con margen amplio, dado el tamano del modelo; no se indican modelos concretos (RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: paquete de juego local con servidor en Python (`play.py`), wrapper UCI (`arkon.py uci`), consulta por FEN (`arkon.py move`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El modo `max` fija por defecto 5 segundos por jugada, configurable con `--search-seconds`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arkon Engine 0.1 Max | 20.202.322 | no aplica (entrada de tablero) | 22-2 en duelo vs Pro; 97/113 mate en uno | no disponible | Hugging Face (Convergent-ch) |
| Arkon 0.1 Pro | no disponible | no aplica | 81/113 mate en uno; 10/37 mate en dos | no disponible | referenciado en la model card |
| Stockfish 18 | no aplica (motor clasico) | no aplica | usado como fuente de etiquetas y como rival opcional | no disponible en la informacion | descarga desde stockfishchess.org |

No se dispone de datos de otros motores neuronales comparables (por ejemplo, variantes tipo AlphaZero o Leela Chess Zero) en la informacion proporcionada, por lo que la comparativa se limita a los elementos citados en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero la politica puede elegir movimientos suboptimos; en mate en dos solo acierta 21 de 37 posiciones.
- Limitaciones de contexto o idioma: no aplica; el modelo opera sobre posiciones de ajedrez, no sobre texto.
- Restricciones de licencia: la licencia no esta indicada en la informacion disponible, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- El checkpoint publicado es de la epoca 4 de 24 (la de menor perdida de validacion), no la ultima; el rendimiento puede diferir del de otras epocas no publicadas.
- El modo de duelo `max` con profundizacion iterativa requiere PyTorch con CUDA; en CPU el comportamiento es el de la busqueda corta del oponente de navegador.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa limitada.
- Los resultados de duelo y de mate provienen de evaluaciones del propio autor y no de benchmarks independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Arkon-Engine-0.1-Max
- Paquete de juego (ZIP): https://huggingface.co/Convergent-ch/Arkon-Engine-0.1-Max/resolve/main/Arkon-Engine-0.1-Max-play.zip
- Pesos safetensors: `arkon-0.1-max.safetensors` (en el repositorio)
- Informe de evaluacion: `evaluation.json` (en el repositorio)
- Informe de entrenamiento: `training-report.json` (en el repositorio)
- Stockfish (rival opcional): https://stockfishchess.org/download/
