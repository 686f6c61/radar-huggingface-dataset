# chiyao/swm_ckpt

## Resumen

Spatial World Model (SWM) es un modelo de mundo (world model) orientado a planificacion visual y control en entornos de robotica, desarrollado por Chi-Yao Huang en el contexto del manuscrito *Spatial World Model: Spatially Structured Latent Dynamics and Planning*. El repositorio `chiyao/swm_ckpt` no contiene un modelo de lenguaje, sino un conjunto de diez checkpoints de inferencia exportados para tareas concretas de refuerzo y planificacion (PointMaze en tres tamanos, OGBench Cube, Panda Cube, Panda Reach, PushT, Reacher, Reacher std y TwoRoom), con un total de 723 446 454 bytes (aproximadamente 0,7 GB).

El modelo aprende dinamicas latentes estructuradas espacialmente: codifica observaciones visuales, predice la evolucion del estado latente condicionada por acciones y utiliza "direcciones espaciales" aprendidas para guiar la planificacion (CEM y SLP). Cada checkpoint incluye encoder, predictor, action encoder, proyectores y las direcciones espaciales aprendidas, pero omite optimizadores, logs y datasets, de modo que es un export exclusivamente de inferencia.

Es relevante ahora porque publica pesos reproducibles y verificables (con manifiesto SHA-256 y revision upstream fijada) para una linea de investigacion de world models espaciales aplicada a robotica, aunque el propio autor advierte que no son los pesos verificados de las tablas del paper y que la reproduccion numerica de dichas tablas no esta establecida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model latente con encoder, predictor, action encoder, proyectores y direcciones espaciales aprendidas (clases `jepa` y `module` del repo fuente) |
| Parametros totales | No disponible (tamano agregado de los 10 checkpoints: 723 446 454 bytes) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica en el sentido de LLM; ventana de planificacion definida por el protocolo de evaluacion) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch serializados, no cuantizados) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.ckpt`) serializados con objetos Python; requiere el repo fuente para cargar |

## Arquitectura y entrenamiento

SWM se construye sobre LeWorldModel y el runtime de world models del repositorio fuente. La arquitectura es un modelo de mundo latente de tipo JEPA: un encoder procesa observaciones visuales, un action encoder incorpora las acciones, un predictor modela la dinamica latente y unos proyectores mapean hacia el espacio de representacion. La innovacion destacada son las "direcciones espaciales" aprendidas (5 en `cube` y `panda_cube`, 3 en `panda_reach`, 2 en el resto), que estructuran el espacio latente para la planificacion con planificadores CEM y SLP.

Los registros upstream indican semilla de entrenamiento 3072, dos GPU, batch size 256 por GPU, 20 epocas para tareas no Panda y 100 epocas para Panda. El manuscrito, sin embargo, declara semilla 42 y 20 epocas en todas las tareas, y el Apendice A.6 describe tres direcciones XYZ frente a las cinco exportadas para Cube y Panda Lift; el autor senala que las configuraciones de entrenamiento del repo fuente son las autoritativas para esta release. `reacher_std` usa la misma grabacion que `reacher`, cambiando el peso de domain-loss de 0,05 a 0,1 y la temperatura de ranking de 2,0 a 1,5. No se detalla el numero de tokens ni la composicion del dataset en la informacion disponible; los datos de entrenamiento se publican por separado en `chiyao/swm_dataset`.

## Capacidades

- Prediccion de dinamicas latentes condicionadas por acciones en entornos visuales de robotica y navegacion.
- Planificacion visual mediante planificadores CEM (Cross-Entropy Method) y SLP sobre el espacio latente aprendido.
- Representacion espacial estructurada mediante direcciones espaciales aprendidas por tarea.
- Evaluacion nativa en simulador Panda con coste `dwm` espacialmente aumentado para SWM+CEM.
- Soporte de tareas de control y navegacion: PointMaze (medium, large, giant), OGBench Cube, Panda Lift (`panda_cube`), Panda Reach, PushT, Reacher, Reacher std y TwoRoom.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes conversacionales ni capacidades multilingues mas alla de la etiqueta `en` declarada.

## Casos de uso

- Planificacion de trayectorias en laberintos 2D (PointMaze): usar los checkpoints `pointmaze_medium`, `pointmaze_large` o `pointmaze_giant` con CEM o SLP a presupuestos/offsets de 150/50, 300/100 y 450/150 para generar planes de navegacion en el espacio latente.
- Manipulacion robotica en simulador Panda: emplear `panda_cube` (Panda Lift) con CEM a 100/50 y el evaluador nativo con coste `dwm` espacialmente aumentado para planificar agarres y elevaciones.
- Control de alcance en robotica (Panda Reach): usar `panda_reach` con CEM y SLP a 100/50 para tareas de reaching con 3 direcciones espaciales.
- Navegacion en entornos de dos habitaciones (TwoRoom): aplicar el checkpoint `tworoom` con CEM a 50/25 para planificacion de rutas entre habitaciones.
- Tareas de empuje de objetos (PushT): usar `pusht` con CEM a 50/25 como banco de pruebas adicional de planificacion latente.
- Experimentos de reaching simple (Reacher y Reacher std): comparar ambas variantes (distinto peso de domain-loss y temperatura de ranking) con CEM a 50/25 para estudiar el efecto de esos hiperparametros.
- Investigacion reproducible en world models: cargar los checkpoints con el repo fuente y el manifiesto SHA-256 para replicar o extender experimentos de planificacion latente espacial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se incluyen salidas de evaluacion ni puntuaciones del paper, y que los resultados deben reportarse como mediciones nuevas de estos pesos, ya que la reproduccion numerica de las tablas del manuscrito no esta establecida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano agregado de los 10 checkpoints es de 723 446 454 bytes (aproximadamente 0,7 GB), por lo que cada checkpoint individual es del orden de decenas de MB.
- GPU recomendadas: el comando de envio del autor solicita `gpu:a100:1` (A100 completa) para renderizado EGL; se advierte que `gpu:1` generico puede asignar slices MIG de A100 que fallan la comprobacion EGL nativa de Panda.
- GPU consumer: no disponible; la evaluacion Panda requiere el simulador nativo fijado y entorno CUDA documentado en el repo fuente.
- Opciones de despliegue: carga mediante el repositorio `huang-chiyao/swm` (clases `jepa` y `module`), scripts `scripts/download_checkpoints.py` y `scripts/eval_pretrained.sh`, o descarga directa con `hf download chiyao/swm_ckpt <tarea>/swm_object.ckpt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Entorno de export: Python 3.10, PyTorch 2.12.0, torchvision 0.27.0, Transformers 5.9.0, stable-pretraining 0.1.6.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWM (`chiyao/swm_ckpt`) | World model latente espacial | No disponible (0,7 GB en 10 checkpoints) | No aplica | MIT | Hugging Face + repo GitHub |
| LeWorldModel | World model (base de SWM) | No disponible | No aplica | No disponible | Referenciado en el repo fuente |
| Alternativas de world models para robotica | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada solo identifica LeWorldModel como base sobre la que se construye SWM; no se ofrecen datos comparativos de parametros, contexto ni rendimiento frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Los pesos son exports de release, no los pesos verificados de las tablas del paper; la reproduccion numerica de dichas tablas no esta establecida.
- Discrepancias documentadas entre registros upstream y manuscrito: semilla (3072 frente a 42), epocas (100 en Panda frente a 20 en el manuscrito) y numero de direcciones espaciales (5 frente a 3 XYZ en el Apendice A.6).
- Los checkpoints son objetos Python serializados; solo deben cargarse desde fuentes confiables.
- Requieren un clon del repositorio fuente con las clases `jepa` y `module`; no son autocontenidos.
- La evaluacion Panda necesita el simulador nativo fijado y un entorno CUDA concreto, y una GPU completa con capacidad grafica para EGL (los slices MIG de A100 fallan).
- Los scripts de reproduccion deben publicarse en el repo fuente antes de que funcionen en un clon publico limpio; el evaluador existente usa valores por defecto experimentales.
- El modelo esta orientado a tareas de robotica y planificacion visual en entornos simulados; no es un modelo de lenguaje y no ofrece generacion de texto ni capacidades conversacionales.
- Licencia MIT: permite uso comercial, pero la atribucion y las licencias de dependencias (LeWorldModel, runtime de world models) deben revisarse en el README, LICENSE y NOTICE del repo fuente.
- No se incluyen datasets, logs de entrenamiento ni salidas de evaluacion en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chiyao/swm_ckpt
- Repositorio de codigo fuente: https://github.com/huang-chiyao/swm
- Dataset de entrenamiento: https://huggingface.co/datasets/chiyao/swm_dataset
- Dataset OGBench (espejo de los exports): https://huggingface.co/datasets/assa8945/OGbench/tree/01289cfa4d52b4a7c248796206af0eb0d1673f30/swm
