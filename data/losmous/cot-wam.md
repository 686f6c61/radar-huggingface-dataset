# LosMous/CoT-WAM

## Resumen

CoT-WAM es un checkpoint de investigacion para robotica que combina un modelo de vision-lenguaje (VLM) con un modelo de mundo y accion (world-action model) mediante latentes de planificacion. Lo desarrolla un equipo academico encabezado por Jinhao Zhang y Yushen Zuo, y se presenta en el articulo "CoT-WAM: Collaborative Training of Vision-Language Models and World-Action Models via Plan Latents" (arXiv 2611.23803, cs.RO). El modelo resuelve el problema de generar politicas de imitacion para manipulacion robotica a partir de observaciones visuales e instrucciones en lenguaje natural.

Tecnicamente parte de dos modelos base: Qwen/Qwen3-VL-4B-Instruct como planificador VLM y Wan-AI/Wan2.2-TI2V-5B como modelo de video y accion. El checkpoint empaquetado ocupa 21 GB e incluye los expertos de video y accion de la etapa 2, el planificador VLM, el proyector de latentes y el codificador de propiocepcion. No es un modelo Transformers cargable con `from_pretrained`: requiere la implementacion de politica del repositorio de codigo.

Su relevancia actual reside en los resultados reportados sobre el benchmark LIBERO, con un 99,0 % de exito medio en 40 tareas y 50 estados iniciales oficiales por tarea (1.980 episodios correctos de 2.000). La licencia es Apache-2.0, lo que facilita su reutilizacion en investigacion y desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: planificador VLM (Qwen3-VL-4B-Instruct) + modelo de mundo y accion (Wan2.2-TI2V-5B) acoplados por latentes de planificacion |
| Parametros totales | no disponible (los modelos base suman aproximadamente 4B y 5B, pero el recuento exacto del conjunto no se publica) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt` sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (las instrucciones de LIBERO son en ingles) |
| Licencia | Apache-2.0 (pesos); el repositorio de codigo mantiene su propia licencia |
| Formato de pesos | `model.pt` (PyTorch), con `dataset_stats.json`, `train_config.yaml`, `configs/eval.yaml`, `release.json` y `SHA256SUMS` |
| Tamano del repositorio | 21,0 GB |
| Modelos base | Qwen/Qwen3-VL-4B-Instruct y Wan-AI/Wan2.2-TI2V-5B |
| Dataset de entrenamiento | yuanty/LIBERO-fastwam |

## Arquitectura y entrenamiento

CoT-WAM es un sistema de dos etapas que entrena de forma colaborativa un VLM y un world-action model. El planificador VLM, derivado de Qwen3-VL-4B-Instruct, interpreta la observacion visual y la instruccion de la tarea y produce un plan latente. Ese latente se proyecta mediante un proyector dedicado hacia los expertos de video y accion, construidos sobre Wan2.2-TI2V-5B, que generan las acciones del robot. Un codificador de propiocepcion aporta el estado del robot al bucle de control. La innovacion central es el uso de latentes de planificacion como interfaz entre ambos modelos, lo que permite entrenarlos conjuntamente sin descartar el conocimiento del VLM.

El entrenamiento es de imitacion (imitation learning) sobre el dataset LIBERO-fastwam, una version preprocesada de LIBERO, con el marco de trabajo FastWAM como referencia. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si se emplearon RLHF o DPO. La receta de inferencia por defecto predice 32 acciones, replanifica cada 10 acciones ejecutadas y aplica cinco pasos de denoising de objetivo terminando en sigma 0,5, seguidos de diez pasos de denoising de accion. El checkpoint publicado corresponde a la politica no-EMA seleccionada; el `train_config.yaml` incluido es un registro de procedencia del entrenamiento historico, no una configuracion de lanzamiento del codigo actual.

## Capacidades

- Generacion de politicas de manipulacion robotica a partir de observaciones visuales e instrucciones en lenguaje natural.
- Planificacion de alto nivel mediante el VLM, traducida a acciones de bajo nivel mediante latentes.
- Prediccion de secuencias de acciones (32 acciones por inferencia, replanificacion cada 10).
- Percepcion visual y comprension de instrucciones heredadas de Qwen3-VL-4B-Instruct.
- Modelado de dinamica visual y de accion mediante el componente derivado de Wan2.2.
- Integracion de propiocepcion del robot en el bucle de control.
- Evaluacion en los entornos LIBERO y LIBERO Plus.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion en imitacion robotica: sirve como referencia reproducible para estudiar el acoplamiento entre VLM y world-action models mediante latentes de planificacion, con configuracion de evaluacion autocontenida en `configs/eval.yaml`.
- Evaluacion comparativa en LIBERO: permite reproducir el resultado reportado del 99,0 % de exito medio usando los scripts `experiments/libero/evaluate.py` y el checkpoint con hash verificado.
- Benchmark LIBERO Plus: el mismo checkpoint se evalua con `experiments/libero_plus/evaluate.py` para tareas de mayor dificultad, util para medir generalizacion.
- Base para adaptacion a otros robots: al estar liberado en Apache-2.0, puede servir de punto de partida para reentrenar o ajustar la interfaz de observacion y accion a un manipulador distinto.
- Estudio del uso de latentes como interfaz entre modelos: util para lineas de investigacion que buscan evitar el olvido catastrofico del VLM al entrenar politicas.
- Validacion de infraestructura de despliegue: el informe de smoke test en GPU (`evaluation/gpu_smoke.json`) documenta la carga estricta de componentes y un episodio cerrado, util para verificar pipelines antes de experimentos largos.
- Analisis de reproducibilidad: los ficheros `release.json` y `SHA256SUMS` permiten auditar hashes de artefactos y pasos de entrenamiento en estudios de replicacion.

## Benchmarks y rendimiento

Resultados reportados por el autor en la evaluacion completa de LIBERO (40 tareas, 50 estados iniciales oficiales por tarea):

| Tarea | Tasa de exito |
|---|---:|
| Spatial | 98,6 % |
| Object | 99,4 % |
| Goal | 99,4 % |
| Long | 98,6 % |
| Media | 99,0 % |

El resumen historico (`evaluation/libero_summary.json`) registra 1.980 episodios correctos de 2.000 e identifica el checkpoint evaluado por SHA256. Estos resultados provienen de la implementacion de investigacion; el benchmark completo no se ha vuelto a ejecutar con la limpieza de codigo publica. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 21,6 GiB de memoria GPU asignada en las comprobaciones de inferencia del modelo completo, segun el autor; esta cifra excluye otras asignaciones y no constituye un minimo garantizado.
- GPU recomendadas: NVIDIA con soporte CUDA en Linux; por el consumo de memoria, se requiere al menos una GPU de 24 GB o superior (por ejemplo, A100, H100 o RTX 4090 con margen limitado).
- Cabe en GPU de consumo: tecnicamente en una RTX 4090 de 24 GB, aunque el margen es estrecho y depende de las asignaciones adicionales del sistema.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el checkpoint se carga exclusivamente con la implementacion de politica del repositorio de codigo (`scripts/download_backbones.py`, `experiments/libero/evaluate.py`).
- Latencia y throughput: no disponibles.
- Requisitos adicionales: el VAE de Wan congelado no esta embebido en `model.pt`, y el constructor del planificador necesita el modelo y procesador originales de Qwen antes de aplicar los pesos entrenados; hay que mantener el paso de preparacion de backbones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, CoT-WAM se situa en la categoria de politicas de imitacion para manipulacion que combinan VLM con modelos generativos de accion, frente a enfoques que entrenan una politica unica de extremo a extremo. La tabla siguiente recoge solo los datos conocidos del propio modelo:

| Modelo | Parametros | Contexto | Benchmark LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoT-WAM | no disponible (base 4B + 5B) | no disponible | 99,0 % medio | Apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos estan disenados para la interfaz de observacion y accion documentada de LIBERO; otros robots y benchmarks requieren adaptacion.
- No es un modelo Transformers cargable con `from_pretrained`; depende de la implementacion de politica del repositorio, lo que limita su portabilidad.
- El VAE de Wan congelado no esta incluido en `model.pt` y el planificador necesita los backbones originales de Qwen, lo que anade pasos de preparacion y dependencias externas.
- Los resultados de LIBERO provienen de la implementacion de investigacion y no se han reproducido con el codigo publico limpio; el smoke test de una sola rollout es una comprobacion de compatibilidad, no una nueva puntuacion de benchmark.
- El `train_config.yaml` incluido registra una implementacion anterior (`cot_wam`) y puede contener ajustes de EMA; es procedencia historica, no configuracion de lanzamiento.
- No se documentan sesgos conocidos, riesgo de alucinacion en el sentido de los LLM de proposito general, ni limitaciones de idioma; el modelo opera sobre instrucciones de tareas roboticas y no como asistente conversacional.
- La licencia Apache-2.0 cubre los pesos; el repositorio de codigo mantiene su propia licencia, que debe revisarse por separado para uso comercial.
- El checkpoint no incluye estado de optimizador ni de entrenamiento distribuido, por lo que no sirve para reanudar entrenamiento directamente.
- Requiere Linux y GPU NVIDIA; no se documenta soporte para otros aceleradores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LosMous/CoT-WAM
- Codigo: https://github.com/jhz1192/CoT-WAM
- Paper (arXiv): https://arxiv.org/abs/2611.23803
- PDF: https://arxiv.org/pdf/2611.23803
- Dataset LIBERO-fastwam: https://huggingface.co/datasets/yuanty/LIBERO-fastwam
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
