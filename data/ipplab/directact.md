# ipplab/DirectAct

## Resumen

DirectAct es un metodo de politica robotica (policy) para modelos de accion encarnada (embodied AI) desarrollado por iPPLab. Su propuesta central es sustituir el muestreo iterativo de ruido propio de los modelos de flow matching por una unica llamada al "action expert" que predice directamente el chunk de acciones, sin denoising, sin integracion numerica y sin destilacion de un profesor. El modelo se distribuye como checkpoints de inferencia en BF16 en formato Orbax (JAX) y se apoya en dos backbones: Fast-WAM, derivado de Wan-AI/Wan2.2-TI2V-5B, y un VLA de estilo pi derivado de google/paligemma-3b-pt-224-jax.

La relevancia practica es de latencia: en lugar de las aproximadamente diez llamadas al experto por chunk que requiere flow matching, DirectAct realiza una sola, lo que simplifica el bucle de control y reduce el coste computacional por paso. El repositorio ocupa 106,9 GB e incluye checkpoints para tres plataformas (RoboTwin, LIBERO y Franka), con variantes de perdida Huber y MSE, junto con estadisticas de normalizacion y ficheros de checksums. El modelo esta orientado a investigacion en robotica y solo declara soporte de ingles en sus metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action expert sobre backbone VLA/difusion: Fast-WAM (derivado de Wan2.2-TI2V-5B) y VLA estilo pi (derivado de PaliGemma-3B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints de inferencia en BF16) |
| Idiomas soportados | en |
| Licencia | other (per-model-wan-and-gemma-terms) |
| Formato de pesos | Orbax (JAX), BF16 |

## Arquitectura y entrenamiento

DirectAct se construye sobre dos backbones distintos segun la plataforma. Para RoboTwin y Franka emplea Fast-WAM, derivado de Wan2.2-TI2V-5B; para LIBERO emplea un VLA de estilo pi derivado de PaliGemma-3B. En ambos casos se anaden "action experts" con interpolacion, y el modelo requiere obtener por separado el VAE, el text encoder o el tokenizer correspondientes al backbone elegido.

La innovacion tecnica es la prediccion directa del chunk de acciones: una sola llamada al experto por chunk, en lugar del muestreo de ruido, la integracion y la destilacion de profesor que caracterizan a flow matching. El repositorio incluye comparativas frente a FlowMatching, MeanFlow y Endpoint FM, con perdidas Huber y MSE. Las interfaces de politica varian por plataforma: RoboTwin predice 32 acciones y ejecuta 24 (dimensiones de accion/estado 14/14); LIBERO predice 10 y ejecuta 5 (7/8); Franka predice 32 y ejecuta 16 (8/8). En Franka, las siete primeras salidas son objetivos absolutos de articulacion y la ultima controla la pinza (0 abierto, 1 agarre), con control a 30 Hz. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Prediccion de chunks de acciones para control robotico en tres plataformas: RoboTwin, LIBERO y Franka.
- Generacion de acciones en una sola llamada al experto, sin denoising ni integracion.
- Control de pinza con salida continua y consigna de agarre binaria en Franka.
- Inferencia en JAX/Orbax en BF16, con exportaciones que omiten estado de optimizador, sampler y RNG de entrenamiento.
- Soporte de normalizacion por benchmark mediante ficheros JSON dedicados.
- Verificacion de integridad de parametros mediante `checksums.json`.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Manipulacion robotica en simulacion con RoboTwin: el modelo predice chunks de 32 acciones y ejecuta 24 antes de volver a observar, lo que reduce la frecuencia de replanificacion en tareas bimanuales de 14 dimensiones.
- Evaluacion de politicas en LIBERO: con chunks de 10 acciones y ejecucion de 5, encaja en benchmarks de manipulacion de horizonte largo con observacion frecuente.
- Control de brazo Franka en laboratorio: las siete primeras salidas dan objetivos absolutos de articulacion y la ultima gobierna la pinza a 30 Hz, adecuado para tareas de pick-and-place.
- Investigacion comparativa de metodos de accion: el repositorio incluye FlowMatching, MeanFlow y Endpoint FM con las mismas interfaces, lo que permite ablaciones controladas de perdida (Huber frente a MSE).
- Prototipado de bajo coste computacional: al requerir una sola llamada al experto por chunk, resulta adecuado para entornos con presupuesto de inferencia limitado o para bucles de control con requisitos de latencia estrictos.
- Reproduccion de resultados del paper: los checkpoints, estadisticas de normalizacion y checksums permiten replicar las cifras publicadas en arXiv:2612.29037.
- Integracion en pipelines de investigacion en JAX: al estar en formato Orbax, se integra directamente en flujos de trabajo JAX sin conversion de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica el numero de llamadas al experto por chunk (una en DirectAct frente a diez en FlowMatching) y aclara que la animacion ilustrativa no mide latencia.

## Requisitos de hardware

- Tamano de los checkpoints: 8,77 GiB para RoboTwin y Franka; 4,89 GiB para LIBERO (variantes Huber y MSE), en BF16.
- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, el peso en BF16 ronda los 8,8 GiB en RoboTwin/Franka y 4,9 GiB en LIBERO, a lo que hay que sumar activaciones, VAE, text encoder y tokenizer del backbone.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el peso en BF16 de RoboTwin y Franka supera los 8 GiB, por lo que no cabe en GPUs de consumo de 8 GB sin cuantizacion, que no esta documentada.
- Opciones de despliegue: inferencia en JAX con checkpoints Orbax; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el control en Franka se ejecuta a 30 Hz.

## Comparativa con modelos similares

| Modelo | Enfoque | Llamadas al experto por chunk | Checkpoints | Licencia |
|---|---|---|---|---|
| DirectAct | Prediccion directa del chunk | 1 | RoboTwin, LIBERO, Franka (Huber y MSE) | other (per-model-wan-and-gemma-terms) |
| FlowMatching | Flow matching con denoising iterativo | 10 (segun la model card) | RoboTwin, LIBERO, Franka | other (per-model-wan-and-gemma-terms) |
| MeanFlow | Flow matching con destilacion | no disponible | RoboTwin, LIBERO | other (per-model-wan-and-gemma-terms) |
| Endpoint FM | Flow matching en el punto final | no disponible | RoboTwin, LIBERO | other (per-model-wan-and-gemma-terms) |

Las cuatro variantes comparten backbones e interfaces dentro del mismo repositorio, por lo que la comparativa es directamente controlada. No se dispone de comparacion con modelos externos de la misma categoria.

## Limitaciones y advertencias

- Licencia restrictiva y compuesta: los derivados de Wan y de PaliGemma tienen terminos distintos (per-model-wan-and-gemma-terms), por lo que el uso comercial requiere revisar `LICENSE.md` y los terminos de cada backbone.
- Solo se declara soporte de ingles en los metadatos del modelo.
- Orientado a investigacion en robotica; no es un modelo de proposito general de texto o vision.
- Requiere obtener por separado el VAE, text encoder o tokenizer del backbone elegido, lo que anade dependencias y peso en disco.
- Las acciones predichas deben convertirse a FP32 antes de la desnormalizacion; omitir este paso introduce error.
- Las exportaciones de inferencia no incluyen estado de optimizador, sampler ni RNG de entrenamiento, por lo que no sirven para reanudar entrenamiento.
- No se documentan sesgos, tasas de alucinacion ni comportamiento fuera de distribucion.
- El repositorio completo ocupa 106,9 GB, aunque solo se descarga el checkpoint seleccionado mediante `allow_patterns`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ipplab/DirectAct
- Paper: https://arxiv.org/abs/2612.29037
- Repositorio GitHub: https://github.com/iPPLab/DirectAct
- Dataset Multi-route: https://huggingface.co/datasets/ipplab/DirectAct-MultiRoute
- Ficheros del modelo: https://huggingface.co/ipplab/DirectAct/tree/main
- Indice del modelo: https://huggingface.co/ipplab/DirectAct/blob/main/manifest.json
- Terminos de licencia: https://huggingface.co/ipplab/DirectAct/blob/main/LICENSE.md
- Estadisticas de normalizacion: https://huggingface.co/ipplab/DirectAct/tree/main/normalization
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Modelo base PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224-jax
