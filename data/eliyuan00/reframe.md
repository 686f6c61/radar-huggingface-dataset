# EliYuan00/Reframe

## Resumen

Reframe es un modelo multimodal de tipo image-text-to-text desarrollado por EliYuan00, construido como un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B. El modelo se presenta en el articulo "Reframe: Observation-Aligned Multi-Teacher On-Policy Distillation for Agentic Visual Reasoning" (arXiv 2611.12886) y se entrena sobre el conjunto de datos Reframe-100K, tambien publicado por el mismo autor. Su proposito es el razonamiento visual agentico: combinar percepcion de imagenes con razonamiento multi-paso orientado a tareas de agente.

El modelo cuenta con 9.409.813.744 parametros totales (aproximadamente 9.400 millones), lo que lo situa en la gama de modelos de 9B. Hereda la arquitectura del Qwen3.5-9B, un transformer denso (no se dispone de informacion que indique una arquitectura MoE en la informacion proporcionada). El repositorio ocupa 18,8 GB, lo que sugiere pesos en precision bf16/fp16 en formato safetensors.

La relevancia del modelo reside en su enfoque de destilacion on-policy multi-profesor alineada con observaciones, una tecnica orientada a mejorar el razonamiento visual agentico. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo solo declara soporte para ingles y su adopcion actual es muy limitada (150 descargas y 1 like en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Reframe parte del modelo Qwen3.5-9B, un transformer denso de aproximadamente 9.400 millones de parametros con capacidad multimodal (entrada de imagen y texto). El ajuste fino se realiza sobre el dataset Reframe-100K, publicado por el mismo autor. La innovacion tecnica declarada en el titulo del articulo es la "destilacion on-policy multi-profesor alineada con observaciones" (Observation-Aligned Multi-Teacher On-Policy Distillation), una variante de destilacion en la que varios modelos profesores guian el entrenamiento del estudiante sobre trayectorias generadas por el propio modelo (on-policy) y con un alineamiento explicito respecto a las observaciones visuales.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o mecanismos de atencion lineal. Para los detalles completos de entrenamiento, inferencia y evaluacion, el autor remite al repositorio de GitHub del proyecto.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de imagen y texto.
- Razonamiento visual agentico multi-paso (agentic visual reasoning), segun el enfoque del articulo.
- Procesamiento de imagenes combinadas con instrucciones textuales (pipeline image-text-to-text).
- Soporte de conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- Modo thinking, vision adicional o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento sobre documentos visuales: el modelo puede recibir capturas o imagenes de documentos y razonar en varios pasos sobre su contenido, aprovechando su entrenamiento en razonamiento visual agentico.
- Automatizacion de tareas de agente con percepcion visual: integrado en un bucle de agente, el modelo puede interpretar el estado visual de una interfaz o entorno y proponer la siguiente accion.
- Analisis de imagenes en flujos de soporte tecnico: el modelo puede describir y diagnosticar problemas mostrados en capturas de pantalla enviadas por usuarios, en ingles.
- Investigacion en destilacion y razonamiento multimodal: sirve como referencia reproducible para estudiar destilacion on-policy multi-profesor, dado que el dataset y el codigo estan publicados.
- Prototipado de asistentes visuales conversacionales: su soporte de conversacion multi-turno permite construir asistentes que mantienen contexto a lo largo de varios turnos con imagenes intercaladas.
- Evaluacion comparativa de modelos de 9B multimodales: util para investigadores que necesiten un punto de comparacion con licencia Apache 2.0 en tareas de razonamiento visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 19-20 GB solo para los pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para inferencia comoda en precision completa.
- En cuantizacion de 8 bits: en torno a 10-11 GB de VRAM para los pesos.
- En cuantizacion de 4 bits: en torno a 5-6 GB para los pesos, aunque no se confirma que existan pesos cuantizados publicados.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para precision completa; RTX 3090/4090 o GPUs con 12-16 GB para cuantizacion agresiva.
- Cabe en GPU de consumo (RTX 4090, 3090) en bf16 con margen ajustado, y con holgura si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Reframe | 9,4B | no disponible | Apache 2.0 | Fine-tune multimodal de Qwen3.5-9B, solo ingles, 150 descargas |
| Qwen3.5-9B (base) | ~9B | no disponible | no disponible en esta ficha | Modelo base del que deriva Reframe |
| Alternativas multimodales de ~9B | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre Reframe y otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en descripciones de imagenes ambiguas o de baja calidad.
- No se han publicado resultados de benchmarks, por lo que el rendimiento real en tareas concretas es desconocido.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con entradas largas.
- Adopcion muy baja (150 descargas, 1 like) y publicacion reciente: escasa validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base Qwen3.5-9B, que pueden imponer restricciones adicionales.
- No se confirma soporte de tool calling ni de modos de razonamiento extendido, pese a estar orientado a tareas agenticas.
- Para produccion, es necesario consultar el repositorio de GitHub del autor para instrucciones de inferencia y evaluacion, ya que la model card es minima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EliYuan00/Reframe
- Dataset Reframe-100K: https://huggingface.co/datasets/EliYuan00/Reframe-100K
- Articulo (paper): https://huggingface.co/papers/2611.12886
- Repositorio GitHub: https://github.com/EliYuan30/Reframe
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
