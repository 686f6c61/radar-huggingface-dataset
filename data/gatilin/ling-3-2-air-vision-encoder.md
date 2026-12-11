# gatilin/ling-3.2-air-vision-encoder

## Resumen

Ling 3.2 Air vision encoder es un componente extraído de forma no oficial del modelo multimodal inclusionAI/Ling-3.2-air, publicado por el usuario gatilin en Hugging Face. No se trata de un modelo completo, sino de un paquete que contiene exclusivamente el codificador visual (329 tensores bajo el prefijo `model.visual.*`) y el proyector que conecta la visión con el modelo de lenguaje (cuatro tensores `linear_proj.*`). El modelo de lenguaje y el pipeline de inferencia multimodal completo no están incluidos.

El codificador sigue una arquitectura derivada de Qwen3-VL, con 27 bloques, anchura de 1152 y un tamaño de fusión espacial de 2. El proyector mapea características de 4608 dimensiones a 2560 dimensiones del espacio del lenguaje mediante una red de dos capas con activación GELU. El total de parámetros del paquete asciende a 415.893.744, con un tamaño de repositorio de 0,9 GB en formato safetensors.

Su relevancia es acotada: sirve para investigación sobre componentes multimodales, para reutilizar el codificador visual en pipelines propios o para estudiar la separación entre visión y lenguaje en arquitecturas MoE multimodales. No es un modelo listo para producción: el propio autor advierte que la adaptación `visual_model.py` incluida es experimental y no ha sido validada para inferencia, y que carece de la implementación de atención en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual derivado de Qwen3-VL (27 bloques, anchura 1152, fusión espacial 2) + proyector lineal de dos capas con GELU |
| Parametros totales | 415.893.744 |
| Parametros activos | no disponible (no es un MoE en este paquete; el modelo base sí lo es) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | MIT (según la model card original; el código de modelado incluido conserva cabecera Apache-2.0) |
| Formato de pesos | safetensors (`model.safetensors` y `projector/model.safetensors`) |

## Arquitectura y entrenamiento

El paquete contiene únicamente el codificador visual y el proyector de un modelo multimodal mayor, Ling-3.2-air, cuyo backbone de lenguaje es un MoE (según la nomenclatura `modeling_bailing_moe_v3_vl.py` referenciada). El codificador visual es de tipo transformer con 27 bloques y anchura 1152, con un mecanismo de fusión espacial de tamaño 2. La proyección hacia el espacio del lenguaje se realiza con un `linear_proj` independiente de dos capas y activación GELU que transforma 4608 características visuales en 2560 características de lenguaje. El merger interno del codificador está desactivado en esta exportación.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El autor indica que los tensores conservan nombres y valores originales del checkpoint fuente en la revisión `d2c0f18ceafe47b3f7e5a894cc26ddc975f6668b`, y que la comparación byte a byte de los 329 tensores visuales frente a otra variante de Ling 3.2 arroja 329 diferencias y 0 coincidencias, sin que ello implique diferencias de precisión o comportamiento de atención. La validación numérica de un forward pass está pendiente.

## Capacidades

- Extracción de características de imagen: es la función principal del paquete, orientada al pipeline `image-feature-extraction`.
- Codificación visual para integración en modelos multimodales: genera representaciones que, tras el proyector, se alinean con el espacio de 2560 dimensiones del modelo de lenguaje de Ling-3.2-air.
- No incluye generación de texto, razonamiento, código ni matemáticas por sí mismo: esas capacidades residen en el modelo de lenguaje, que no forma parte de este repositorio.
- No soporta tool calling ni function calling de forma nativa en este paquete.
- No soporta agentes ni razonamiento multi-paso de forma autónoma.
- Capacidades multilingües: no disponibles en este componente.
- No incluye modo thinking, audio ni otras modalidades.

## Casos de uso

- Investigación sobre arquitecturas multimodales: permite estudiar el codificador visual de Ling-3.2-air de forma aislada, sin cargar el modelo de lenguaje completo, facilitando experimentos sobre representaciones visuales y proyecciones.
- Reutilización del codificador en pipelines propios: un equipo puede integrar los tensores `model.visual.*` y `linear_proj.*` en su propia implementación para conectar visión con un LLM distinto, siempre que respete las dimensiones (4608 a 2560) y la arquitectura Qwen3-VL derivada.
- Análisis de diferencias entre variantes: la comparación byte a byte incluida permite auditar divergencias entre checkpoints de la familia Ling 3.2, útil para tareas de forense de modelos o control de versiones.
- Extracción de embeddings visuales para búsqueda o recuperación: el codificador puede emplearse para generar vectores de imagen en sistemas de similitud visual, aunque requiere validación previa del forward pass.
- Docencia y formación: sirve como ejemplo práctico de separación entre codificador visual, proyector y backbone de lenguaje en un modelo multimodal MoE.
- Base para fine-tuning de la torre visual: investigadores pueden partir de estos pesos para adaptar el codificador a dominios específicos (médico, industrial, satelital) antes de reintegrarlo en un pipeline completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la validación numérica de un forward pass está pendiente y que la adaptación `visual_model.py` no ha sido validada para inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 415,9 millones de parámetros en safetensors sin cuantizar, los pesos ocupan aproximadamente 0,83 GB en FP32 (0,9 GB de repositorio). En FP16 o BF16 bajaría a unos 0,42 GB, aunque no se distribuyen versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede alojar los pesos; para experimentación cómoda se recomienda una RTX 3060 o superior. Para producción con el pipeline completo de Ling-3.2-air se necesitarían GPUs de clase A100 u H100, pero eso excede este paquete.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas, dado el reducido tamaño del componente.
- Opciones de despliegue: no hay soporte directo en vLLM, llama.cpp, Ollama o TGI para este paquete aislado, ya que no es un modelo generativo completo. La integración requiere el código de modelado upstream (`modeling_bailing_moe_v3_vl.py`) o la adaptación experimental `visual_model.py`, que carece de atención CUDA.
- Latencia y throughput: no disponibles; dependen de la implementación de atención utilizada y de la integración con el resto del pipeline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gatilin/ling-3.2-air-vision-encoder | 415,9 M (solo vision + proyector) | no disponible | MIT | Hugging Face, extracción no oficial | Componente aislado, sin validación de inferencia |
| inclusionAI/Ling-3.2-air | no disponible en esta ficha | no disponible | MIT (según model card original) | Hugging Face, oficial | Modelo multimodal completo con backbone MoE |
| Codificadores visuales tipo Qwen3-VL (upstream) | variable | no disponible | Apache-2.0 (cabecera del código) | Hugging Face | Arquitectura de referencia del codificador aquí exportado |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: carece del modelo de lenguaje y del pipeline de inferencia multimodal, por lo que no puede generar texto ni responder preguntas de forma autónoma.
- La adaptación `visual_model.py` incluida es experimental, no ha sido validada para inferencia y no incluye la implementación de atención en CUDA; el autor recomienda usar la implementación upstream para producción o investigación.
- La validación numérica de un forward pass está pendiente; solo se han realizado comprobaciones estructurales de tensores, formas y offsets.
- No se ha descargado ni verificado el shard completo del checkpoint fuente de forma independiente; solo se han verificado rangos seleccionados por lectura local.
- La comparación con otra variante de Ling 3.2 muestra 329 tensores diferentes y 0 idénticos, pero el autor advierte que esto no establece diferencias de precisión ni de comportamiento de atención.
- Licencia: los pesos se marcan como MIT según la model card original, pero el código de modelado incluido conserva cabecera Apache-2.0; conviene revisar los términos upstream antes de uso comercial.
- Riesgo de alucinación y sesgos: no aplicable directamente a este componente, pero heredables del modelo base si se integra en un pipeline completo.
- Sin cuantizaciones publicadas ni versiones GGUF, lo que limita su uso en herramientas de inferencia ligeras.
- Idiomas soportados no disponibles; al ser un codificador visual, la dimensión lingüística depende del LLM asociado.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/ling-3.2-air-vision-encoder
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Revisión del checkpoint fuente: `d2c0f18ceafe47b3f7e5a894cc26ddc975f6668b`
