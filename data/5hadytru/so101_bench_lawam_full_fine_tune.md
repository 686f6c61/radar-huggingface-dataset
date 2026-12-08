# 5hadytru/so101_bench_LaWAM_full_fine_tune

## Resumen

LaWAM (latent-action world-action model) es una arquitectura de politica robotica que combina un backbone vision-lenguaje Qwen3-VL-2B-Instruct con un cabezal de flow matching para generar acciones de robot. Este checkpoint concreto, `so101_bench_LaWAM_full_fine_tune`, es un ajuste fino completo del modelo preentrenado `jialei02/lawam-pretrain-lerobot` realizado por el usuario 5hadytru sobre el conjunto de datos de teleoperacion simulado SO-101 Bench.

El modelo resuelve el problema de control visuomotor de un brazo robotico SO-101 en tareas de manipulacion espacial (clasificacion en contenedores, ordenacion de objetos, tareas de posicionamiento relativo). La innovacion principal es el uso de acciones latentes: un modelo de accion latente genera objetivos latentes futuros que el backbone predice y un cabezal de flow matching transforma en trayectorias de articulaciones concretas.

Es relevante porque forma parte del benchmark SO-101 Bench, que busca hacer accesible la manipulacion espacial en robotica de bajo coste, y porque demuestra la aplicacion de tecnicas de world models con backbone VLM a politicas de robot reales desplegables via LeRobot. El checkpoint tiene 2.555.179.360 parametros y ocupa 7,2 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model con backbone Qwen3-VL-2B + cabezal de flow matching sobre acciones latentes |
| Parametros totales | 2.555.179.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea son lenguaje natural, idioma no especificado) |
| Licencia | MIT (backbone Qwen3-VL-2B-Instruct bajo Apache-2.0) |
| Formato de pesos | safetensors (carpeta `pretrained_model` de LeRobot) |

## Arquitectura y entrenamiento

LaWAM es un modelo de accion-mundo latente. Un backbone Qwen3-VL-2B-Instruct procesa las observaciones visuales (camara cenital y camara de muneca, redimensionadas a 256x256) junto con la instruccion de tarea en lenguaje natural, y predice acciones latentes. Los objetivos latentes futuros provienen de un modelo de accion latente independiente, y un cabezal de flow matching convierte esas representaciones latentes en acciones de robot concretas. El modelo no utiliza estado del robot como entrada.

El ajuste fino se realizo sobre el dataset simulado `5hadytru/so101_bench_sim` (3.629 episodios, 1.996.120 fotogramas) durante 49.000 actualizaciones en 4x A100-80GB, con batch global 256 (32 por GPU x 4 GPUs x 2 de acumulacion), optimizador AdamW con learning rate 1e-4, 1.500 actualizaciones de warmup y decaimiento coseno hasta 5e-7, lo que supone aproximadamente 6,3 epocas. El checkpoint oficial publicado corresponde a la actualizacion 45.000. Las acciones se emiten en fragmentos de 36 objetivos de articulacion absolutos (6-D, unidades LeRobot) a 30 Hz, ejecutados en su totalidad antes de replanificar.

## Capacidades

- Generacion de acciones de robot para un brazo SO-101 de 6 grados de libertad a partir de observaciones visuales e instrucciones en lenguaje natural.
- Procesamiento multimodal: dos camaras (cenital como camara principal y de muneca), con la cenital tambien usada por el modelo de accion latente.
- Comprension de instrucciones de tarea en lenguaje natural mediante el backbone Qwen3-VL-2B.
- Planificacion de trayectorias en fragmentos de 36 pasos a 30 Hz con replanificacion tras cada fragmento.
- Tareas de manipulacion espacial: clasificacion en contenedores nombrados, ordenacion de cuatro objetos, posicionamiento relativo (next-to, between) y movimiento.
- Generalizacion a objetos vistos y no vistos en el conjunto de validacion.
- Integracion con el ecosistema LeRobot mediante el adaptador `lerobot.policies.lawam`.
- Servidor de inferencia incluido en el repositorio de codigo (`scripts/lawam_server.py`).

## Casos de uso

- Investigacion en manipulacion robotica de bajo coste: el modelo sirve como referencia reproducible para experimentar con politicas visuomotoras sobre el brazo SO-101 en simulacion Isaac Sim, usando el benchmark SO-101 Bench como base de evaluacion.
- Clasificacion de objetos en contenedores: el modelo recibe una instruccion como "coloca el objeto en el contenedor X" y genera la trayectoria completa de 36 pasos para depositar el objeto, aprovechando la camara cenital para localizar tanto objeto como destino.
- Tareas de ordenacion multiobjeto: con cuatro objetos sobre la mesa, el modelo puede ejecutar secuencias de recogida y colocacion guiadas por instruccion, util para estudiar planificacion a medio plazo en politicas de imitacion.
- Posicionamiento relativo entre objetos: las tareas next-to y between del benchmark permiten evaluar la capacidad del modelo de razonar sobre relaciones espaciales a partir de la imagen y la instruccion.
- Base para ajuste fino en nuevos entornos: al ser un fine-tune completo con licencia MIT, sirve como punto de partida para adaptar LaWAM a otros brazos o tareas con datasets propios en formato LeRobot.
- Evaluacion de world-action models: investigadores que comparan arquitecturas de accion latente frente a politicas de imitacion clasicas pueden usar este checkpoint como linea base reproducible con sus resultados de validacion publicados.
- Despliegue en pipelines de robotica educativa: la integracion con LeRobot y el servidor de inferencia incluido facilitan montar demos de manipulacion en laboratorios docentes con hardware SO-101.

## Benchmarks y rendimiento

Conjunto de validacion SO-101 Bench (`real_gr00t_val_v2`, 39 episodios en bucle cerrado en Isaac Sim, tareas named-bin, four-object bin, next-to, between y move, con objetos vistos y no vistos):

| Actualizacion | 5k | 10k | 15k | 20k | 25k | 30k | 35k | 40k | **45k** | 49k |
|---|---|---|---|---|---|---|---|---|---|---|
| Exitos /39 | 10 | 15 | 18 | 20 | 20 | 20 | 17 | 20 | **21** | 19 |

El checkpoint publicado (actualizacion 45.000) obtiene 21/39 exitos, un 53,8%, el mejor resultado de la curva de validacion. No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2.555 millones de parametros, en precision completa (fp32) el modelo ronda los 10 GB de pesos, en bf16 unos 5,1 GB, y en cuantizacion de 8 bits unos 2,6 GB, sin contar activaciones ni buffers de vision.
- GPU recomendadas: el entrenamiento se realizo en 4x A100-80GB; para inferencia una unica GPU con al menos 16 GB de VRAM (A100, H100, RTX 4090, RTX A6000) es un punto de partida razonable.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 5070 Ti) en bf16 o cuantizacion; no confirmado oficialmente.
- Opciones de despliegue: LeRobot con el adaptador `lerobot.policies.lawam`, cargando via `LaWAMPolicy.from_pretrained`; servidor de inferencia propio del repositorio (`scripts/lawam_server.py`). Soporte en vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles; las acciones se emiten a 30 Hz y se ejecutan en fragmentos de 36 pasos antes de replanificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_bench_LaWAM_full_fine_tune | 2.555.179.360 | no disponible | World-action model con acciones latentes y flow matching | MIT | Hugging Face, 39 descargas |
| jialei02/lawam-pretrain-lerobot (modelo base) | no disponible | no disponible | LaWAM preentrenado en LeRobot | no disponible | Hugging Face |
| Politicas de imitacion clasicas de LeRobot (ACT, Diffusion Policy) | no disponible | no disponible | Imitacion supervisada sin world model | Apache-2.0 (tipicamente) | LeRobot |

La comparacion cuantitativa de rendimiento frente a alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion (Isaac Sim) sobre el dataset SO-101 Bench; el rendimiento en robot real no esta validado en la informacion disponible.
- Tasa de exito del 53,8% en validacion: casi la mitad de los episodios fallan, por lo que no es adecuado para produccion sin supervision.
- No utiliza estado del robot como entrada, lo que puede limitar la precision en tareas que requieran realimentacion propioceptiva.
- Solo soporta un brazo SO-101 de 6 grados de libertad y acciones en unidades LeRobot; no es un modelo general de robotica.
- El idioma de las instrucciones de tarea no esta especificado; el backbone Qwen3-VL soporta multiples idiomas, pero el ajuste fino se realizo sobre un dataset concreto cuyo reparto linguistico se desconoce.
- Riesgo de alucinacion y de generalizacion deficiente fuera de la distribucion del benchmark (objetos, posiciones e iluminacion del simulador).
- La licencia MIT permite uso comercial, pero el backbone Qwen3-VL-2B-Instruct esta bajo Apache-2.0 y el modelo base preentrenado tiene licencia no especificada en la informacion disponible; conviene verificar la cadena de licencias antes de un uso comercial.
- El checkpoint publicado no es el de mayor numero de actualizaciones (45.000 de 49.000), sino el de mejor validacion; conviene usar exactamente esa revision y sus pre/post-procesadores de normalizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/5hadytru/so101_bench_LaWAM_full_fine_tune
- Modelo base preentrenado: https://huggingface.co/jialei02/lawam-pretrain-lerobot
- Paper SO-101 Bench: https://huggingface.co/papers/2610.36420
- Pagina del proyecto: https://so101-bench.github.io/
- Codigo: https://github.com/5hadytru/so101_bench
- Dataset de teleoperacion simulado: https://huggingface.co/datasets/5hadytru/so101_bench_sim
