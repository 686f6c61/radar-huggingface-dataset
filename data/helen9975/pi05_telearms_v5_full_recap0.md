# helen9975/pi05_telearms_v5_full_recap0

## Resumen

`pi05_telearms_v5_full_recap0` es un checkpoint de robotica bimanual del autor `helen9975`, entrenado como post-entrenamiento de la ronda 0 de RECAP (segun la model card, "advantage-conditioned post-training"), partiendo de `helen9975/pi05_telearms_v5_full` (paso 195.313). El modelo recibe una instruccion de tarea seguida de una etiqueta textual de ventaja (`, Advantage: positive` o `, Advantage: negative`) y produce segmentos de accion de 50 pasos para dos brazos YAM, con garras absolutas y acciones relativas.

Se trata de un fine-tuning completo (LLM, vision y action expert) en bf16 sobre 864.347 episodios (1.050 millones de fotogramas a 30 Hz, tres camaras con letterbox a 224x224) del dataset `mliu48/telearms-yam-cube-v5-realistic`, con 314.951.852 fotogramas etiquetados como positivos y 734.968.528 como negativos, omitiendo la etiqueta en el 30% de las muestras. El checkpoint final (paso 20.000) alcanza un 90,0% de exito (180/200, intervalo de Wilson al 95%: 85-93%) en la evaluacion en simulacion sobre 10 tareas, lo que lo hace relevante como referencia reproducible de condicionamiento por ventaja en politicas robóticas Lerobot.

El modelo pesa 4.143.404.816 parametros (4,14B) y el repositorio ocupa 9,4 GB en formato safetensors. Es un modelo de investigacion con 22 descargas y sin licencia declarada, orientado a manipulacion de cubos y bloques en simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (politica robotica basada en LLM + modulo de vision + action expert; framework LeRobot 0.6.1, familia pi05) |
| Parametros totales | 4.143.404.816 (4,14B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (se especifican chunks de accion de 50 pasos; 25 pasos en evaluacion) |
| Tipos de cuantizacion | No disponible (el entrenamiento se realizo en bf16; el repo contiene safetensors) |
| Idiomas soportados | No disponible (las instrucciones de tarea se dan en texto, con sufijo en ingles `, Advantage: positive`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (contenido de `pretrained_model/`) |

## Arquitectura y entrenamiento

La model card describe el modelo como una politica pi05 de LeRobot con tres componentes entrenados conjuntamente (LLM, vision y action expert) mediante fine-tuning completo. No se detalla la topologia interna (capas, atencion, dimensiones del action expert), por lo que la arquitectura concreta figura como no disponible. La salida son chunks de accion de 50 pasos, con acciones relativas y garras absolutas, y el prompt se compone de la instruccion de la tarea seguida de `, Advantage: positive` (o `negative`), con omision en el 30% de las muestras.

El entrenamiento parte de `helen9975/pi05_telearms_v5_full` en el paso 195.313 con optimizador y planificador nuevos: 20.000 pasos con precision bf16 y gradient checkpointing sobre 16 x H100 (2 nodos x 8), batch de 64 por GPU (global 1.024), lo que suma 20,48 millones de muestras. Se usa AdamW (beta 0,9 y 0,95, weight decay 0,01), LR maximo 2,5e-5, 1.000 pasos de warmup y decaimiento coseno. Las etiquetas de ventaja provienen de un critico de estado y ventaja Monte Carlo sobre la revision `a5a03058` del dataset derivado, seleccionando el 30% superior de fotogramas como positivos. El codigo de entrenamiento es `frodobots-org/telearms-roboplayground` rama `v5-realistic` en el commit `1f331e0` (`train_v5.sh full-recap`) sobre LeRobot 0.6.1 (`e40b58a8`) con parches locales de carga de mil millones de fotogramas. El control equivalente sin etiquetas de ventaja es `helen9975/pi05_telearms_v5_full_recap0_bc`.

## Capacidades

- Manipulacion robotica bimanual (dos brazos YAM) de cubos y bloques sobre mesa, con tres camaras de entrada a 224x224.
- Generacion de chunks de accion de 50 pasos (25 pasos en la evaluacion) con acciones relativas y garras absolutas.
- Condicionamiento por ventaja: acepta `, Advantage: positive` y `, Advantage: negative` tras la instruccion para modular el comportamiento; la etiqueta se omitio en el 30% de las muestras de entrenamiento.
- Ejecucion de tareas de colocacion, alineacion, apilado y empuje secuencial: se evaluaron 10 tareas (Cube Patch Placement, Front Edge Cube Row, Front To Back Cube Line, L Cube Arrangement, Letter Face Alignment, Red Cube In Front Of Blue Cube, Red Left Of Blue Placement, Semantic Cube On Red Patch A Up, Sequential Push Block to Target, Three Cube Wall Row).
- Seguimiento de instrucciones textuales por tarea con variantes de prompt por tarea.
- Capacidades de tool calling, agentes, razonamiento conversacional, matematicas o vision general: no disponibles; el modelo no esta orientado a esos usos.
- Capacidades multilingues: no disponibles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluacion comparativa de condicionamiento por ventaja: usado junto a `helen9975/pi05_telearms_v5_full_recap0_bc` como control para medir el efecto de las etiquetas `, Advantage: positive` en la tasa de exito, con el mismo conjunto de 10 tareas y 20 episodios por tarea.
- Investigacion en manipulacion bimanual con cubos: reproduce las 10 tareas del conjunto v5 (colocacion de parches, filas de cubos, alineacion de caras con letras) y sirve como politica de referencia en simulacion.
- Post-entrenamiento de politicas con ventaja: funciona como punto de partida para nuevas rondas RECAP o para cambiar la seleccion de fotogramas positivos (umbrales distintos del 30% superior).
- Generacion de trayectorias de demostracion en simulacion: con chunk de 50 pasos y entrada de tres camaras, permite producir secuencias para analizar el comportamiento de una politica condicionada por ventaja.
- Depuracion de la interfaz de prompt: al requerir exactamente `, Advantage: positive` tras la instruccion (sufijo `TELEARMS_PROMPT_SUFFIX`), sirve para validar pipelines de inferencia frente a un caso de sensibilidad a la etiqueta de texto.
- Estudio de acciones relativas con garras absolutas: el formato de accion (relativo y gripper absoluto) se puede analizar en tareas de colocacion precisa como Semantic Cube On Red Patch A Up (19/20) o Cube Patch Placement (20/20).
- Referencia de coste para entrenamiento a escala: los datos de 16 x H100, batch global 1.024 y 20.000 pasos (20,48M muestras) sirven para planificar recursos de fine-tuning similar.

## Benchmarks y rendimiento

Evaluacion en simulacion con `training/evaluate_pi.py suite`, 10 tareas, 20 episodios por tarea con semillas fijas 900000001+, hasta 5.400 pasos, chunks de 25 pasos y prompt seguido de `, Advantage: positive`. Exito = la tarea se completa en cualquier momento. Total: 180/200 = 90,0 % (intervalo de Wilson al 95 %: 85-93 %).

| Tarea | Exito |
|---|---|
| Cube Patch Placement | 20/20 |
| Front Edge Cube Row | 14/20 |
| Front To Back Cube Line | 18/20 |
| L Cube Arrangement | 14/20 |
| Letter Face Alignment | 17/20 |
| Red Cube In Front Of Blue Cube | 19/20 |
| Red Left Of Blue Placement | 20/20 |
| Semantic Cube On Red Patch A Up | 19/20 |
| Sequential Push Block to Target | 20/20 |
| Three Cube Wall Row | 19/20 |

No se han publicado resultados de benchmarks en la informacion disponible para metricas de tipo MMLU, HumanEval o GSM8K, ni para el control `recap0_bc`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 4,14B parametros en bf16 el peso ronda los 8,3 GB, a lo que habria que sumar activaciones y las tres camaras de 224x224. El repositorio completo ocupa 9,4 GB.
- GPU recomendadas: no disponibles para inferencia; el entrenamiento se ejecuto en 16 x H100 (2 nodos x 8) con batch 64 por GPU.
- Consumidor: no confirmado; el modelo probablemente pueda ejecutarse en GPUs de 24 GB (por ejemplo, RTX 4090) en bf16 o fp16, pero no hay dato publicado de consumo real.
- Opciones de despliegue: LeRobot 0.6.1 (`e40b58a8` con el parche del repositorio) y `frodobots-org/telearms-roboplayground` rama `v5-realistic`; compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible, y poco probable dado que es una politica robotica con action expert.
- Latencia y throughput: no disponibles. En evaluacion se generan chunks de 25 pasos con hasta 5.400 pasos por episodio, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `helen9975/pi05_telearms_v5_full_recap0` | 4,14B | No disponible | 180/200 (90,0 %) en 10 tareas v5 | No disponible | Hub, LeRobot |
| `helen9975/pi05_telearms_v5_full_recap0_bc` | No disponible | No disponible | No disponible | No disponible | Hub (control sin etiquetas de ventaja) |
| `helen9975/pi05_telearms_v5_full` | No disponible | No disponible | No disponible | No disponible | Hub (base, paso 195.313) |

Alternativas externas comparables: no disponible.

## Limitaciones y advertencias

- La evaluacion es solo en simulacion; no se reportan resultados sobre robots reales.
- Sensibilidad al prompt: la model card indica que debe inferirse con `, Advantage: positive` tras la instruccion; omitir la etiqueta o escribirla mal puede degradar el comportamiento.
- La etiqueta de ventaja procede de un critico de estado y ventaja Monte Carlo con una seleccion del 30% superior de fotogramas; el rendimiento depende de esa definicion y puede no transferir a otras distribuciones de datos o tareas.
- No se mantuvieron episodios fuera del entrenamiento (del conjunto de 864.347 episodios participaron todos), lo que limita la confianza en la generalizacion a escenas no vistas.
- Las tareas con menor exito (Front Edge Cube Row y L Cube Arrangement, 14/20 cada una) indican fragilidad en colocaciones con requisitos precisos de posicion u orientacion.
- Licencia no disponible: imposible confirmar condiciones para uso comercial o redistribucion.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion en el sentido de salidas de texto: no disponible; en robotica el equivalente seria ejecutar acciones no validas, sin datos publicados al respecto.
- Idiomas: no disponibles; la interfaz de prompt documentada esta en ingles.
- Repositorio con 22 descargas y 0 likes: no hay validacion comunitaria independiente.
- Los pesos no incluyen el flujo de evaluacion ni los datos de calibracion de camaras; dependen del framework LeRobot y del repositorio de codigo enlazado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_full_recap0
- Modelo base: https://huggingface.co/helen9975/pi05_telearms_v5_full
- Control de entrenamiento (sin etiquetas de ventaja): https://huggingface.co/helen9975/pi05_telearms_v5_full_recap0_bc
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-realistic
- Dataset con etiquetas de ventaja (RECAP): https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-realistic-recap
- Codigo de entrenamiento: repositorio `frodobots-org/telearms-roboplayground`, rama `v5-realistic`, commit `1f331e0` (no se proporciona URL directa en la informacion disponible)
- Framework: LeRobot 0.6.1, commit `e40b58a8` (no se proporciona URL directa en la informacion disponible)
