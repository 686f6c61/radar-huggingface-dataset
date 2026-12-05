# balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4

## Resumen

LFM3-1.7B-Abliterated-Arete-NVFP4 es un modelo de generacion de texto de 1.728.801.536 parametros (aproximadamente 1,7 mil millones) publicado por el usuario balllvin en Hugging Face. Se trata de un fine-tuning del modelo balllvin/LFM3-1.7B-Abliterated-NVFP4, que a su vez deriva de la familia LFM3 (Liquid Foundation Models, version 3) de Liquid AI. El modelo combina tres intervenciones sucesivas: una "abliteracion" (eliminacion de la direccion de rechazo en el espacio de activaciones, tecnica habitual para reducir los comportamientos de negativa del modelo), un ajuste fino sobre el dataset NousResearch/arete-data-pairs, y una cuantizacion en formato NVFP4 (4 bits en coma flotante, tecnologia de NVIDIA) realizada con ModelOpt.

La relevancia de esta ficha es doble. Por un lado, documenta un ejemplo practico de la cadena de transformaciones que la comunidad aplica sobre modelos abiertos pequenos: abliteracion, fine-tuning de estilo conversacional y cuantizacion agresiva para despliegue. Por otro lado, el resultado es un modelo de 1,7 B de parametros cuantizado a 4 bits que ocupa 1,8 GB en el repositorio, lo que lo situa en el rango de modelos desplegables en GPU de consumo.

No obstante, conviene advertir desde el principio: la informacion publica disponible es muy limitada. No se han publicado resultados de benchmarks, ni detalles sobre el numero de tokens de entrenamiento, ni la composicion exacta del dataset Arete. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. La licencia declarada es lfm1.0, heredada del modelo base de Liquid AI, con restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI); detalles exactos no disponibles |
| Parametros totales | 1.728.801.536 (~1,7 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits en coma flotante, via NVIDIA ModelOpt); el repo incluye tambien variantes en 8 bits |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (licencia de Liquid AI, con condiciones de uso) |
| Formato de pesos | safetensors (con codigo personalizado, custom_code) |
| Tamano del repositorio | 1,8 GB |
| Pipeline | text-generation |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM3 de Liquid AI, descrita en la model card como "lfm3" y con soporte de codigo personalizado en Transformers (custom_code), lo que implica que la carga requiere confiar en codigo remoto o instalar dependencias especificas. No se dispone de informacion publica sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones propias de la familia LFM (como atencion lineal o capas hibridas). Tampoco se detalla la longitud de contexto nativa.

El proceso de entrenamiento consta de tres etapas identificables a partir de los metadatos. Primero, una abliteracion sobre el modelo LFM3 base: una tecnica que identifica y elimina la direccion de activacion asociada a los rechazos, reduciendo la tendencia del modelo a negarse a responder. Segundo, un ajuste fino supervisado sobre el dataset NousResearch/arete-data-pairs, orientado a un estilo conversacional y probablemente a reforzar el formato de dialogo. Tercero, una cuantizacion a NVFP4 mediante NVIDIA ModelOpt, que reduce los pesos a 4 bits en coma flotante con bloques de escala, manteniendo (segun el autor) la compatibilidad con endpoints y con la libreria transformers. No se especifica si hubo RLHF, DPO ni el volumen de tokens empleado en el fine-tuning.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de dialogo multi-turno.
- Reduccion de rechazos gracias a la abliteracion: el modelo tiende a responder a peticiones que un modelo alineado convencional rechazaria.
- Fine-tuning orientado a pares de datos estilo Arete, lo que sugiere capacidad de respuesta en formato pregunta-respuesta y estilo instructivo.
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Inferencia eficiente en 4 bits (NVFP4) con soporte de ModelOpt.

## Casos de uso

- Experimentacion con tecnicas de abliteracion: el modelo sirve como caso de estudio para investigadores que quieran reproducir o comparar el efecto de eliminar la direccion de rechazo sobre un modelo LFM3 pequeno, midiendo cambios en tasas de negativa y calidad de respuesta.
- Despliegue en GPU de consumo: con 1,8 GB en NVFP4, cabe en tarjetas con 4-8 GB de VRAM, lo que permite prototipar asistentes conversacionales en equipos modestos (RTX 3050, RTX 4060, etc.) sin infraestructura dedicada.
- Generacion de dialogos sinteticos en ingles: util para crear datasets de conversacion o aumentar datos de entrenamiento en tareas donde se requiere un modelo permisivo y de bajo coste computacional.
- Pruebas de robustez y red teaming: al ser un modelo abliterado, es adecuado para evaluar filtros de seguridad, clasificadores de contenido y sistemas de moderacion antes de desplegarlos en produccion.
- Fine-tuning posterior sobre dominios especificos: su tamano reducido permite reentrenar o adaptar el modelo (LoRA, QLoRA) en una sola GPU para tareas de nicho en ingles, como clasificacion de texto o extraccion de informacion.
- Evaluacion de cuantizacion NVFP4: sirve para medir la degradacion de calidad frente a los pesos originales en 16 bits, comparando perplejidad y coherencia en tareas de generacion corta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en NVFP4 (pesos) mas overhead de activaciones y cache KV; en la practica, entre 2,5 y 4 GB para contextos moderados. La variante en 8 bits del repo base requeriria del orden de 2-3 GB solo para pesos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de FP4 (arquitecturas Blackwell, como B200 o RTX 50) para aprovechar NVFP4 de forma nativa; en GPUs Ampere o Ada (A100, RTX 3090, RTX 4090) la cuantizacion puede requerir de-cuantizacion o kernels especificos de ModelOpt.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores, siempre que el runtime soporte NVFP4 o realice la conversion.
- Opciones de despliegue: transformers con custom_code y ModelOpt; compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada en la informacion disponible. El tag "endpoints_compatible" sugiere uso en Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Abliterated-Arete-NVFP4 (este) | ~1,7 B | no disponible | lfm1.0 | gated en HF | Fine-tuning comunitario, abliterado, NVFP4 |
| LFM3-1.7B (base de Liquid AI) | ~1,7 B | no disponible | lfm1.0 | HF (segun disponibilidad oficial) | Modelo original alineado |
| balllvin/LFM3-1.7B-Abliterated-NVFP4 | ~1,7 B | no disponible | lfm1.0 | gated en HF | Version intermedia sin fine-tuning Arete |
| Modelos ~1,5-2 B de la familia Qwen o Llama | 1,5-2 B | variable | Apache 2.0 / Llama | abiertos | Alternativas generalistas; comparacion de rendimiento no disponible |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion: modelo pequeno (1,7 B) con fine-tuning sobre un dataset no documentado, sin benchmarks que validen su fiabilidad factual.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia lfm1.0: debe revisarse con detalle antes de uso comercial; puede imponer restricciones de atribucion, uso o redistribucion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y el despliegue automatizado.
- Requiere codigo personalizado (custom_code) para cargarse en transformers, lo que implica riesgos de seguridad y compatibilidad con versiones futuras.
- La cuantizacion NVFP4 puede degradar la calidad respecto a los pesos originales; no se han publicado mediciones de perplejidad ni de rendimiento comparativo.
- El dataset Arete y el proceso de fine-tuning no estan documentados publicamente, lo que dificulta auditar sesgos o procedencia de los datos.
- No se ha confirmado soporte en runtimes populares (llama.cpp, Ollama, vLLM), lo que puede complicar el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4
- Modelo base intermedio: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-NVFP4
- Dataset de fine-tuning: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Liquid AI (familia LFM): https://www.liquid.ai/
- NVIDIA ModelOpt: https://github.com/NVIDIA/TensorRT-Model-Optimizer
