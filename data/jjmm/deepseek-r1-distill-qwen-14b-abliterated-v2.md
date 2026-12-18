# jjmm/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2

## Resumen

DeepSeek-R1-Distill-Qwen-14B-abliterated-v2 es una variante "abliterated" (sin mecanismos de rechazo) del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-14B, un modelo de 14.770.033.664 parametros basado en la arquitectura Qwen2 y destilado a partir de DeepSeek-R1. La version subida por el usuario jjmm en Hugging Face replica el trabajo original de huihui-ai, que aplica la tecnica de abliteration para eliminar las respuestas de rechazo del modelo sin recurrir a TransformerLens.

El modelo resuelve el problema de las negativas sistematicas en tareas legitimas de generacion de texto, permitiendo conversaciones sin restricciones autoimpuestas. Es relevante para desarrolladores e investigadores que necesitan un modelo de razonamiento de tamano medio (14B) con capacidad de pensamiento en cadena (etiquetas think) y sin sesgos de refusal, aunque con las advertencias de seguridad que implica.

La ficha se basa en los metadatos del Hub y en la model card del autor original enlazada; no se dispone de informacion detallada sobre datos de entrenamiento, benchmarks o licencia especifica de esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base: DeepSeek-R1-Distill-Qwen-14B) |
| Parametros totales | 14.770.033.664 (14,77B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (formato safetensors; existen versiones GGUF via Ollama) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible en el Hub; la model card original cita MIT para la variante de huihui-ai |
| Formato de pesos | safetensors (tamano del repo: 29,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-14B, un modelo Qwen2 denso de 14,77B parametros obtenido por destilacion de DeepSeek-R1 sobre Qwen2-14B. La variante abliterated-v2 aplica la tecnica de abliteration, que identifica y proyecta fuera la direccion de activacion asociada al rechazo, eliminando la tendencia del modelo a negarse a responder sin reentrenar los pesos completos.

La model card original indica que esta version v2 corrige un problema detectado en la v1 (enlazado en la discusion del repositorio de huihui-ai). La implementacion de abliteration se basa en el proyecto remove-refusals-with-transformers de Sumandora y se describe como una prueba de concepto "cruda" que no emplea TransformerLens. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la destilacion original.

## Capacidades

- Generacion de texto y razonamiento en cadena mediante etiquetas think (modo de pensamiento del modelo original DeepSeek-R1).
- Resolucion de problemas matematicos y logicos, herencia de la destilacion de DeepSeek-R1.
- Generacion de codigo y tareas de programacion.
- Conversacion multi-turno (tag conversational).
- Eliminacion de respuestas de rechazo (uncensored/abliterated), lo que permite abordar solicitudes que el modelo original rechazaria.
- Compatible con text-generation-inference y endpoints compatibles del Hub.
- Capacidad de tool calling y function calling: no confirmada en la informacion disponible.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Vision o audio: no soportados (modelo de texto).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo y comparar sus respuestas con el modelo base para analizar como se manifiestan los sesgos y las negativas.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o narrativa con tematicas sensibles que el modelo base rechazaria, manteniendo el razonamiento en cadena para tramas complejas.
- Analisis de textos controvertidos: clasificacion, resumen o extraccion de informacion de documentos que contienen lenguaje sensible (informes de seguridad, textos legales, contenido historico) sin que el modelo se niegue a procesarlos.
- Desarrollo de red teaming y evaluacion de robustez: generacion de prompts adversarios y escenarios de prueba para evaluar sistemas de moderacion y filtros de contenido en pipelines de seguridad.
- Razonamiento matematico y logico en entornos de investigacion: aprovecha el modo think heredado de DeepSeek-R1 para resolver problemas paso a paso en cuadernos de investigacion o pruebas de concepto.
- Asistente conversacional local sin restricciones: despliegue en Ollama (huihui_ai/deepseek-r1-abliterated:14b) para uso personal o en entornos aislados donde se requiere un asistente que no aplique politicas de rechazo.
- Generacion de codigo en entornos controlados: uso como asistente de programacion en proyectos internos donde se necesita un modelo de 14B ejecutable en hardware consumer y sin filtros que interrumpan tareas tecnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con el modelo base. Se desconoce el impacto cuantitativo de la abliteration sobre el rendimiento del modelo original DeepSeek-R1-Distill-Qwen-14B.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 29,6 GB (coincide con el tamano del repo), por lo que requiere GPU de 32 GB o superior (A100 40GB, H100, RTX A6000).
- Cuantizacion en 8 bits: aproximadamente 15-16 GB de VRAM; cabe en RTX 4090 (24 GB) y RTX 3090.
- Cuantizacion en 4 bits (GGUF Q4): aproximadamente 8-9 GB de VRAM; cabe en RTX 4070, RTX 3080 y GPUs consumer de 12 GB o mas.
- GPU recomendadas: A100 40GB o H100 para FP16; RTX 4090 o RTX 3090 para cuantizacion 8 bits; GPUs de 12-16 GB para cuantizacion 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (tag text-generation-inference), Ollama (huihui_ai/deepseek-r1-abliterated:14b), llama.cpp mediante GGUF, vLLM y TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jjmm/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2 | 14,77B | No disponible | No disponible | No disponible (MIT en la variante original de huihui-ai) | Hugging Face, Ollama |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B (base) | 14,77B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2 (original) | 14,77B | No disponible | No disponible | MIT | Hugging Face, Ollama |
| huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated (v1) | 14,77B | No disponible | No disponible | MIT | Hugging Face |

La diferencia principal entre esta variante y el modelo base es la eliminacion de rechazos mediante abliteration; frente a la v1 de huihui-ai, la v2 corrige el problema documentado en la discusion del repositorio original.

## Limitaciones y advertencias

- Modelo sin filtros de rechazo: puede generar contenido sensible, ofensivo o potencialmente danino; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- La abliteration es una tecnica "cruda" de prueba de concepto segun la propia model card; puede degradar la coherencia o la calidad del razonamiento respecto al modelo base.
- La model card advierte que si las etiquetas think no aparecen o el modelo se niega a responder, puede ser necesario guiar con un ejemplo previo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos destilados de R1 pueden generar cadenas de razonamiento plausibles pero incorrectas.
- Licencia: no disponible en el Hub para esta variante; la model card original cita MIT para el trabajo de huihui-ai, pero la licencia del modelo base de DeepSeek debe verificarse antes de uso comercial.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Longitud de contexto no documentada en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una subida reciente sin validacion comunitaria.
- Uso comercial: requiere verificar la licencia del modelo base DeepSeek-R1-Distill-Qwen-14B y de la variante abliterated original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjmm/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Variante original de huihui-ai (v2): https://huggingface.co/huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2
- Variante original de huihui-ai (v1): https://huggingface.co/huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated
- Discusion del problema corregido en v2: https://huggingface.co/huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated/discussions/1
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Version en Ollama: https://ollama.com/huihui_ai/deepseek-r1-abliterated
