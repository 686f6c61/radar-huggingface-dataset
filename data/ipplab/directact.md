# ipplab/DirectAct

## Resumen

DirectAct es una familia de políticas roboticas de tipo *action expert* desarrollada por iPPLab, orientada a la predicción de *action chunks* en robótica manipulativa y *embodied AI*. Su propuesta central es sustituir el muestreo iterativo con *flow matching* por una única llamada al experto de acción, eliminando el ruido, la integración numérica y la destilación de profesor que requieren los enfoques basados en difusión. Se distribuye como una colección de checkpoints para tres plataformas de evaluación: RoboTwin, LIBERO y Franka.

El modelo se construye sobre dos backbones distintos según la plataforma: Fast-WAM (derivado de Wan-AI/Wan2.2-TI2V-5B) para RoboTwin y Franka, y un VLA de estilo π (derivado de google/paligemma-3b-pt-224-jax) para LIBERO. Ambos emplean *action experts* interpolados. Los checkpoints son de inferencia en BF16 en formato Orbax, pensados para JAX, y el repositorio completo ocupa 106,9 GB.

Su relevancia actual radica en la reducción de coste de inferencia en políticas de acción: pasar de diez llamadas al experto por chunk (como en FlowMatching) a una sola tiene implicaciones directas en latencia de control, un cuello de botella critico en robótica de tiempo real. El modelo está publicado bajo una licencia compuesta que hereda los términos de Wan y de PaliGemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action expert sobre backbone VLA; Fast-WAM (derivado de Wan2.2-TI2V-5B) en RoboTwin y Franka, VLA de estilo pi (derivado de PaliGemma) en LIBERO |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Checkpoints de inferencia en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Otra: per-model-wan-and-gemma-terms (terminos diferenciados para derivados de Wan y de PaliGemma) |
| Formato de pesos | Orbax (JAX) en BF16, con checksums.json por carpeta |

## Arquitectura y entrenamiento

DirectAct es una politica de accion que predice un *action chunk* completo en una sola pasada del experto de accion, sin muestreo de ruido ni integracion de pasos. La model card contrasta este diseno con FlowMatching (diez llamadas al experto por chunk) y MeanFlow, y menciona que no requiere destilacion de profesor. Los expertos de accion son "interpolados" sobre los backbones preentrenados: Fast-WAM parte de Wan2.2 y el VLA de estilo pi parte de PaliGemma. La cabeza de regresion se entrena con pérdida de Huber en los checkpoints principales, y se publican variantes adicionales con MSE para la comparacion de pérdidas de regresión.

El repositorio debe obtenerse por partes: cada checkpoint necesita su VAE, codificador de texto o tokenizador del backbone correspondiente, que se descargan por separado. La model card indica que los checkpoints de inferencia omiten estado de optimizador, muestreador y RNG de entrenamiento, y recomienda usar el preprocesado de cámara, la convencion de acciones y el fichero de normalizacion que acompanan a cada checkpoint, convirtiendo las acciones predichas a FP32 antes de desnormalizar. No se detallan en la informacion disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Predicción de *action chunks* en una sola llamada al experto de accion, sin muestreo de ruido ni integracion iterativa.
- Control robotico multi-plataforma: RoboTwin, LIBERO y Franka, cada uno con su interfaz de politica.
- RoboTwin (Fast-WAM): chunk de 32 acciones, ejecucion de 24 antes de volver a observar; dimensiones de accion/estado 14/14.
- LIBERO (VLA de estilo pi): chunk de 10 acciones, ejecucion de 5; dimensiones de accion/estado 7/8.
- Franka (Fast-WAM): chunk de 32 acciones, ejecucion de 16; dimensiones 8/8, con los siete primeros salidas como objetivos articulares absolutos y el ultimo como control de pinza (0 abrir, 1 agarrar), con ancho de pinza observado continuo y control a 30 Hz.
- Entradas multimodales de cámara y texto, canalizadas a traves de los backbones preentrenados (Wan2.2 / PaliGemma).
- Inferencia en JAX/Orbax, con checkpoints BF16.
- Capacidades de vision, generacion de texto o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Control servo en tiempo real en plataformas Franka: con chunks de 32 acciones y ejecución de 16 a 30 Hz, y una sola llamada al experto por chunk, la politica encaja en bucles de control con presupuesto de latencia ajustado, donde un muestreo iterativo de diez pasos por chunk seria problemático.
- Investigacion en políticas manipulativas sobre LIBERO: los checkpoints de 4,89 GiB y su interfaz definida (chunk 10, ejecución 5, dimensión 7/8) permiten reproducir experimentos de manipulación a partir de observaciones de cámara, utiles para comparativas de políticas de acción.
- Evaluación comparativa de metodos de generación de acciones: la publicación de variantes DirectAct, FlowMatching, MeanFlow y Endpoint FM, con pérdida de Huber y de MSE, permite aislar el efecto del método de generación frente al de la pérdida en las mismas plataformas.
- Simulacion y transferencia en RoboTwin: la interfaz Fast-WAM con dimensión 14/14 y chunk 32/24 esta pensada para tareas de manipulación bimanual o de mayor dimensionalidad; uso en simulacion y reproduccion de experimentos del articulo.
- Investigación en reducción de latencia de flow matching: la eliminación de ruido, integracion y destilacion de profesor en la cabeza de acción convierte a DirectAct en linea base para estudiar alternativas de bajo numero de pasos en *embodied AI*.
- Desacoplamiento de backbone y experto de acciones: el uso de action experts interpolados sobre Wan2.2 y PaliGemma facilita experimentos que reutilizan representaciones de un VLM o modelo de video preentrenado para control, con VAE y tokenizador provistos aparte.
- Verificación de integridad en pipelines de evaluación: cada carpeta incluye `checksums.json`, util para pipelines que descargan checkpoints en entornos de investigacion reproducibles.

## Benchmarks y rendimiento

La informacion disponible no publica resultados numericos de benchmarks (tasa de exito, puntuaciones en RoboTwin, LIBERO o Franka, MMLU, HumanEval u otros). Solo se documentan tamanos de checkpoint e interfaces de politica.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamanos de checkpoint (BF16, Orbax): 8,77 GiB para RoboTwin y Franka; 4,89-4,90 GiB para LIBERO (limitado por el backbone PaliGemma de 3B).
- VRAM estimada: no disponible de forma oficial. Como orientacion derivada del formato BF16, el peso del checkpoint Roughly round 1x en VRAM para los pesos unicamente; el activo de inferencia (VAE, codificador de texto/tokenizador, vision encoder) anade varias unidades de GiB y debe contarse aparte. No hay medidas publicadas.
- GPU recomendadas: no disponible en la informacion proporcionada. El stack es JAX/Orbax, por lo que la compatibilidad de backend debe verificarse con el repositorio de iPPLab.
- GPU de consumo: no se documenta; por el tamano de pesos de 4,89 GiB (LIBERO) puede ser viable en tarjetas de 16-24 GB, pero no hay confirmación oficial.
- Despliegue: checkpoints de inferencia JAX/Orbax en BF16, cargados con `snapshot_download` (huggingface_hub) y normalization/benchmark.json. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La unica cifra relacionada es el control a 30 Hz en Franka y la reduccion de diez llamadas al experto por chunk a una; la model card advierte explicitamente que la animacion comparativa no mide latencia.

## Comparativa con modelos similares

| Modelo | Enfoque de accion | Backbone | Chunks (predict/execute) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DirectAct | Una llamada al experto por chunk | Wan2.2-TI2V-5B / PaliGemma | 32/24 RoboTwin, 10/5 LIBERO, 32/16 Franka | per-model-wan-and-gemma-terms | Hugging Face (ipplab/DirectAct) |
| FlowMatching (checkpoint DirectAct) | 10 llamadas al experto por chunk | mismos backbones | no disponible en detalle | misma licencia | misma repo |
| MeanFlow (checkpoint DirectAct) | No disponible en detalle | mismos backbones | no disponible | misma licencia | misma repo |
| Endpoint FM (checkpoint DirectAct) | No disponible en detalle | mismos backbones | no disponible | misma licencia | misma repo |

No se dispone de comparación cuantitativa con modelos externos de otras familias; los unicos elementos comparables en la informacion son las variantes publicadas en el mismo repositorio.

## Limitaciones y advertencias

- Licencia compuesta (`per-model-wan-and-gemma-terms`): los derivados de Wan y de PaliGemma tienen condiciones distintas; revisar `LICENSE.md` antes de cualquier uso comercial o redistribucion.
- Solo se declara soporte de ingles; el uso en otros idiomas no esta validado.
- Los checkpoints son de inferencia (sin optimizador, muestreador ni RNG); no sirven para reanudar entrenamiento.
- Requieren el VAE, codificador de texto o tokenizador del backbone elegido, descargados por separado, mas el fichero de normalizacion de la plataforma; omitirlos o mezclar plataformas produce salidas invalidas.
- Las acciones deben convertirse a FP32 antes de desnormalizar; la precision no puede asumirse.
- La model card no publica tasas de exito ni metricas de evaluacion que respalden el rendimiento de los checkpoints.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; en politicas roboticas el modo de fallo tipico es accion fuera de distribucion ante observaciones no vistas, sin deteccion documentada.
- La animacion comparativa de llamadas al experto no mide latencia; no debe citarse como evidencia de ganancia de velocidad en tiempo real.
- El repositorio completo ocupa 106,9 GB; conviene descargar carpeta a carpeta y verificar con `checksums.json`.
- No hay documentados metodos de cuantizacion de 8 o 4 bits ni despliegues en runtimes de inferencia estandar (vLLM, llama.cpp, Ollama).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ipplab/DirectAct
- Articulo (arXiv): https://arxiv.org/abs/2612.29037
- Repositorio GitHub: https://github.com/iPPLab/DirectAct
- Dataset Multi-route: https://huggingface.co/datasets/ipplab/DirectAct-MultiRoute
- Indice del modelo: https://huggingface.co/ipplab/DirectAct/blob/main/manifest.json
- Terminos de licencia: https://huggingface.co/ipplab/DirectAct/blob/main/LICENSE.md
- Estadisticas de normalizacion: https://huggingface.co/ipplab/DirectAct/tree/main/normalization
- Ficheros del repositorio: https://huggingface.co/ipplab/DirectAct/tree/main
- Modelo base Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Modelo base PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224-jax
