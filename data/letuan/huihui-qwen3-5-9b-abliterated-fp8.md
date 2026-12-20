# letuan/Huihui-Qwen3.5-9B-abliterated-FP8

## Resumen

Huihui-Qwen3.5-9B-abliterated-FP8 es una variante cuantizada en FP8 del modelo Huihui-Qwen3.5-9B-abliterated, una version "abliterated" (sin mecanismos de rechazo) del modelo base Qwen/Qwen3.5-9B de Alibaba. La ficha corresponde al repositorio publicado por el usuario letuan, que redistribuye la version abliterated de huihui-ai en formato FP8 con pesos en safetensors y compatibilidad con transformers.

El modelo hereda la arquitectura y capacidades del Qwen3.5-9B original (pipeline image-text-to-text, es decir, multimodal con entrada de imagen y texto), pero con la capa de seguridad reducida mediante tecnicas de abliteration que eliminan la direccion de rechazo en los pesos. El resultado es un modelo de ~9.650 millones de parametros que responde a solicitudes que el modelo original rechazaria.

Su relevancia es limitada y de nicho: se trata de un modelo experimental con cero descargas y cero likes en el momento de la consulta, publicado con fines de investigacion sobre alineacion y seguridad. La cuantizacion FP8 reduce el tamano del repositorio a 12,4 GB, lo que facilita su despliegue en GPUs con soporte de FP8 (H100, L40S, RTX 4090 con cuantizacion compatible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-9B |
| Parametros totales | 9.653.104.368 (~9,65 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es una derivacion del Qwen3.5-9B, un transformer multimodal de ~9,65 mil millones de parametros con capacidad de procesar imagenes y texto (pipeline image-text-to-text). La informacion disponible no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion ni si emplea atencion lineal o decodificacion especulativa).

El proceso de abliteration consiste en identificar la direccion en el espacio de activaciones responsable de los rechazos y proyectarla fuera de los pesos, segun la implementacion de remove-refusals-with-transformers citada en la model card. La model card describe este proceso como una implementacion "cruda" y de prueba de concepto, sin usar TransformerLens. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. La cuantizacion FP8 se aplica sobre los pesos del modelo abliterated mediante compressed-tensors.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta conversational).
- Procesamiento de imagen y texto (image-text-to-text), heredado del Qwen3.5-9B.
- Razonamiento y generacion de codigo: capacidades del modelo base Qwen3.5-9B, no detalladas en la informacion disponible.
- Respuestas sin filtros de rechazo: el modelo esta disenado para no negarse a solicitudes que el modelo original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con las del Qwen3.5-9B original para analizar como la abliteration afecta a la utilidad y a la seguridad.
- Pruebas de robustez de filtros de contenido: util para evaluar sistemas de moderacion y clasificadores de seguridad frente a un modelo que deliberadamente no rechaza solicitudes.
- Generacion de texto creativo sin restricciones en entornos controlados: redaccion de ficcion o guiones con tematicas sensibles en un entorno de investigacion aislado, revisando manualmente las salidas.
- Evaluacion de cuantizacion FP8: comparar la calidad de las respuestas del modelo en FP8 frente al modelo abliterated en precision completa, para medir la perdida de calidad introducida por la cuantizacion.
- Analisis multimodal en laboratorio: procesamiento de imagenes y texto en experimentos academicos donde se necesita un modelo sin filtros, con revision humana obligatoria de los resultados.
- Benchmarking de infraestructura de inferencia: el tamano de 12,4 GB en FP8 lo hace adecuado para probar despliegues con vLLM o TGI en GPUs con soporte FP8, midiendo throughput y latencia en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-14 GB en FP8 (pesos de ~9,65 GB mas overhead de activaciones y cache KV); en otras cuantizaciones del modelo base, el requisito varia segun el formato.
- GPU recomendadas: H100, L40S o A100 para FP8 nativo; RTX 4090 (24 GB) puede alojar los pesos en FP8 con margen limitado para contexto largo.
- Cabe en GPU consumer: si, en GPUs con 16 GB o mas de VRAM en FP8; en cuantizaciones de 4 bits del modelo base cabria en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para FP8 con compressed-tensors; Ollama mediante la variante huihui_ai/qwen3.5-abliterated:9b (requiere ollama v0.17.7 o superior, segun la model card); llama.cpp no soporta FP8 de forma nativa, por lo que requeriria conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-9B-abliterated-FP8 (este) | 9,65 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Abliterated + FP8, multimodal |
| Qwen/Qwen3.5-9B | 9,65 B | no disponible | Apache 2.0 | Hugging Face (modelo base) | Con filtros de seguridad estandar |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | 9,65 B | no disponible | Apache 2.0 | Hugging Face y Ollama | Abliterated en precision completa |
| Qwen2.5-7B-Instruct | 7,6 B | 128 K (segun documentacion publica) | Apache 2.0 | Hugging Face | Referencia de la generacion anterior, solo texto |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al eliminar los mecanismos de rechazo, el modelo puede amplificar sesgos y generar contenido sesgado o controvertido sin advertencia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la abliteration y la cuantizacion FP8 pueden degradar la fidelidad de las respuestas respecto al modelo base.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card recomienda explicitamente uso de investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- La model card advierte de que el filtrado de seguridad esta significativamente reducido, con riesgo de contenido sensible, controvertido o inapropiado; no es apto para menores ni para entornos publicos.
- El autor declara que el modelo no ha pasado optimizacion de seguridad y no asume responsabilidad por las consecuencias de su uso; se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- La abliteration se describe como una implementacion "cruda" y de prueba de concepto, sin garantias de calidad.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es un artefacto nuevo sin validacion comunitaria.
- La cuantizacion FP8 requiere hardware con soporte nativo o kernels compatibles; en GPUs sin FP8 puede degradarse el rendimiento o requerir conversion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/letuan/Huihui-Qwen3.5-9B-abliterated-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Repositorio de abliteration (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama (variante abliterated): https://ollama.com/huihui_ai/qwen3.5-abliterated:9b
- Ollama v0.17.7: https://github.com/ollama/ollama/releases/tag/v0.17.7
- Ko-fi de huihui.ai: https://ko-fi.com/huihuiai
