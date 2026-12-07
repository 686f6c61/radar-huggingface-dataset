# gatilin/flora-rewarder-vision-encoder

## Resumen

Flora-rewarder-vision-encoder es un componente extraido del modelo nvidia/Flora-Rewarder, publicado por el usuario gatilin en Hugging Face. No se trata de un modelo completo, sino de un export de investigacion que contiene exclusivamente los 333 tensores `model.visual.*` (torre visual y merger espacial) del modelo original de NVIDIA, con el prefijo eliminado y los bytes, formas y dtype BF16 preservados. El resultado es un encoder visual de 27 capas con anchura 1152 y salida de merger de 5120 dimensiones, con 460,7 millones de parametros.

El modelo base, Flora-Rewarder, es un sistema de recompensa para robotica construido sobre la arquitectura Qwen3.5-27B. Este export elimina el modelo de lenguaje, las cabezas de recompensa, la logica de anotacion robotica y el sistema completo de recompensa de video, dejando solo la torre visual. Su proposito es permitir la investigacion y el analisis del componente visual de forma aislada, sin necesidad de cargar el modelo completo de 27 mil millones de parametros.

La relevancia de esta ficha es doble: por un lado, documenta un caso de extraccion de componentes con validacion de procedencia bastante rigurosa (hashes SHA-256, comparacion con el espejo de ModelScope, auditoria de pesos emparejados); por otro, advierte de que el componente no es funcional de forma autonoma para las tareas del modelo original (recompensa robotica, comprension de video completa). La licencia es Apache-2.0 y el repo ocupa 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (Qwen3.5 vision tower) con spatial merger |
| Parametros totales | 460.730.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (componente visual; sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en BF16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (encoder visual, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

Datos adicionales: 27 capas, anchura 1152, salida de merger 5120, 333 tensores visuales, repo de 0,9 GB. Modelo base: nvidia/Flora-Rewarder, revision `0c0e03a698dc0ecbdba565ff205b0131338b99ef`.

## Arquitectura y entrenamiento

La arquitectura corresponde a la torre visual de Qwen3.5-27B, un vision transformer de 27 capas con anchura 1152 y un merger espacial que proyecta a 5120 dimensiones. El componente incluye los 324 tensores de bloques transformer y los dos de patch embedding, ademas de los seis tensores del merger y el embedding posicional. El export conserva los ficheros de configuracion y de procesador de imagen/video del modelo original.

No se ha entrenado un modelo nuevo: se trata de una extraccion de pesos del modelo Flora-Rewarder de NVIDIA. La model card documenta una auditoria de pesos emparejados contra la base Qwen3.5-27B declarada y contra Flora-Captioner. El Captioner coincide exactamente con la base en 326 tensores (incluidos los 324 de bloques y los dos de patch embedding); sus seis tensores de merger y el embedding posicional difieren. El Rewarder coincide con la base en 59 tensores y difiere en 274; las 27 matrices QKV difieren, con diferencias L2 relativas entre 0,00095 y 0,00134. El autor advierte explicitamente de que la comparacion exacta de pesos no establece cambios en las distribuciones de atencion ni causalidad.

Como innovacion metodologica, la model card incluye un estudio de atencion emparejada sobre 32 imagenes de COCO128 a 224x224 en FP32 CPU. La divergencia Jensen-Shannon media entre distribuciones de atencion recibida por cabeza fue de 0,000235, 0,011600 y 0,033820 bits en las capas 0, 13 y 26, con intervalos bootstrap del 95% de [0,000201, 0,000273], [0,008614, 0,014991] y [0,027186, 0,041119]. Se incluye tambien una tercera referencia (torre base Qwen), con divergencias base vs Captioner de 0,00000263/0,000306/0,001758 y base vs Rewarder de 0,000236/0,011309/0,032433 bits en las mismas capas. El autor subraya que estas observaciones son descriptivas y no demuestran causalidad ni rendimiento downstream.

## Capacidades

- Extraccion de caracteristicas visuales: genera embeddings de imagen a partir de entradas de 224x224 y resoluciones compatibles con el procesador original.
- Procesamiento de video: el componente forma parte de un sistema de comprension de video, aunque el export aislado no incluye la logica de agregacion temporal ni el modelo de lenguaje.
- Integracion con arquitectura Qwen3.5: `component.py` carga la arquitectura visual Qwen3.5 con un state dict estricto, lo que permite reutilizarla en pipelines propios.
- Inferencia en CPU en FP32 validada: dos imagenes COCO reales a 224x224 pasaron carga estricta de estado y forward visual en CPU FP32, con atencion explicita coincidente con SDPA en las capas primera, media y ultima.
- No incluye: modelo de lenguaje, cabezas de recompensa, logica de anotacion robotica ni sistema completo de recompensa de video.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso por si mismo: esas capacidades residian en el modelo completo, no en este componente.
- Capacidades multilingues: no aplicables (encoder visual sin modulo linguistico).

## Casos de uso

- Investigacion de arquitecturas visuales: cargar la torre aislada para estudiar el comportamiento de las 27 capas y el merger espacial sin el coste de un modelo de 27B. Es adecuado porque el state dict estricto y la configuracion original estan incluidos.
- Analisis de attention maps: reproducir el estudio de divergencia Jensen-Shannon entre torres visuales (Rewarder, Captioner, base Qwen) sobre lotes de imagenes COCO, usando los ficheros `attention_comparison_32.json` y `attention_maps_32.json` como referencia.
- Auditoria de procedencia de pesos: verificar la correspondencia entre el export y el modelo original mediante los hashes LFS SHA-256 y los ficheros `extraction.json`, `tensor_mapping.json` y `full_vision_comparison.json`.
- Prototipado de pipelines de robotica: usar el encoder como extractor de caracteristicas visuales en un sistema de recompensa o de percepcion, sabiendo que las cabezas de recompensa deben implementarse aparte.
- Destilacion o adaptacion a tareas visuales: congelar la torre y entrenar cabezas ligeras sobre los embeddings de 5120 dimensiones para clasificacion o regresion visual en dominios acotados.
- Benchmarking de eficiencia: medir latencia y throughput de un vision transformer de 460M parametros en CPU y GPU como referencia frente a otros encoders, dado el reducido tamano del repo (0,9 GB).
- Educacion y divulgacion: ilustrar como se extrae y valida un subcomponente de un modelo multimodal grande, con trazabilidad de revision y hashes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta validaciones de carga estricta, forwards en CPU FP32 y estudios descriptivos de divergencia de atencion (Jensen-Shannon), que no constituyen benchmarks de rendimiento downstream.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en BF16 para los pesos (460,7M parametros); en FP32, en torno a 1,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes o video, se recomienda RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo con 4 GB o mas.
- Opciones de despliegue: transformers con el `component.py` incluido y carga estricta de state dict; tambien es posible exportar a otros runtimes, aunque el autor no documenta soporte para vLLM, llama.cpp, Ollama o TGI (estos estan orientados a modelos de lenguaje y no aplican directamente a un encoder visual).
- Latencia y throughput: no disponibles. La validacion se realizo en CPU FP32 con dos imagenes de 224x224, sin mediciones de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/flora-rewarder-vision-encoder | 460,7M | no aplica | Encoder visual extraido | Apache-2.0 | Hugging Face |
| nvidia/Flora-Rewarder (completo) | no disponible (base Qwen3.5-27B) | no disponible | Modelo de recompensa robotica multimodal | Apache-2.0 (segun model card) | Hugging Face |
| Torre visual Qwen3.5-27B (referencia) | no disponible | no aplica | Vision transformer base | Apache-2.0 (terceros incluidos) | Incluida en el modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica comparacion publicada es la divergencia de atencion descrita en la seccion de arquitectura.

## Limitaciones y advertencias

- El componente no es un modelo funcional autonomo: carece de modelo de lenguaje, cabezas de recompensa y logica de anotacion robotica. No puede realizar las tareas del modelo Flora-Rewarder completo.
- La validacion se hizo con entradas de 224x224, por debajo del minimo del procesador original; no se probo video, precision de recompensa robotica, salida completa del modelo ni inferencia extremo a extremo.
- Los estudios de atencion se basan en 32 imagenes y tres capas seleccionadas; el propio autor advierte que no establecen causalidad ni rendimiento downstream, y que los indices de cabeza emparejados pueden no tener la misma funcion.
- Los shards completos del origen no se descargaron ni hashearon localmente; la procedencia se apoya en rangos de bytes y comparacion con el espejo de ModelScope.
- Riesgo de alucinacion: no aplica directamente al ser un encoder visual, pero cualquier sistema que lo integre hereda los riesgos del modulo linguistico que se anada.
- Sesgos: no documentados en la informacion disponible; al derivar de un modelo entrenado con datos no especificados, pueden persistir sesgos visuales del dataset original.
- Licencia Apache-2.0 permite uso comercial, pero se incluyen las licencias de NVIDIA y de Qwen3.5-27B (`third_party/Qwen3.5-27B/LICENSE`), que deben respetarse en la redistribucion.
- La model card del origen describe Flora como modelo de investigacion y desarrollo en robotica, no como controlador de robot en produccion; esta advertencia se extiende al componente.
- El repo tiene pocas descargas (70) y ningun like en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/flora-rewarder-vision-encoder
- Modelo base: https://huggingface.co/nvidia/Flora-Rewarder
- Runtime oficial de Flora: https://github.com/NVlabs/Flora
- Ficheros de validacion y procedencia citados en la model card: `extraction.json`, `tensor_mapping.json`, `validation.json`, `full_vision_comparison.json`, `all_qkv_comparison.json`, `base_comparison.json`, `attention_comparison_smoke.json`, `attention_comparison_32.json`, `attention_maps_32.json`, `three_tower_comparison_32.json`, `component.py`
