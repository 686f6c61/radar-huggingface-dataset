# devilloots/xero-small-english-base

## Resumen

xero-small-english-base es un modelo de lenguaje de muy pequeno tamano (10,62 millones de parametros) desarrollado por el usuario devilloots y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo con arquitectura Llama-3 con Grouped Query Attention (GQA), disenado explicitamente como "tiny-llm" orientado a tareas de video question answering (video-qa) en ingles. Su reducido tamano (aproximadamente 20,26 MB en FP16) lo situa en la categoria de modelos ultraligeros, pensados para despliegue en entornos con recursos muy limitados como dispositivos moviles o servicios de render.

El modelo se encuentra en su version v2, denominada "Everyday Adult English Base", entrenada sobre 20 millones de tokens unicos durante 5 epocas. La model card indica que es posible su conversion directa a GGUF en cuantizacion Q8_0 (aproximadamente 11 MB), lo que sugiere un enfoque de despliegue en movil o en infraestructuras ligeras. La informacion disponible es muy escasa y no se detallan resultados de benchmarks ni datos de rendimiento.

La relevancia de este modelo radica en su caracter experimental y su enfoque en eficiencia extrema, mas que en capacidades generales de razonamiento o generacion. No obstante, la ausencia de documentacion tecnica detallada, de evaluaciones publicadas y de casos de uso documentados limita seriamente su adopcion en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-3 con Grouped Query Attention (GQA) |
| Parametros totales | 10.623.360 (~10,62 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | Q8_0 (GGUF); FP16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF (conversion directa) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Llama-3 con atencion de consultas agrupadas (GQA). Segun la model card, la configuracion interna es: dimension del modelo d=384, 8 capas, 6 cabezas de consulta (Q) y 2 cabezas de clave/valor (KV), vocabulario BPE de 4096 tokens y una ventana de contexto de 2048 tokens. Esta configuracion es coherente con un modelo ultraligero disenado para inferencia en entornos con memoria muy restringida.

En cuanto al entrenamiento, la model card indica que la version v2 ("Everyday Adult English Base") se entreno sobre 20 millones de tokens unicos durante 5 epocas. No se especifica la composicion del dataset, la procedencia de los datos, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La informacion disponible sobre el proceso de entrenamiento es, por tanto, minima.

## Capacidades

- Generacion de texto en ingles, con un vocabulario BPE de 4096 tokens que limita la granularidad de la tokenizacion.
- Orientacion declarada a tareas de video question answering (video-qa), segun las etiquetas de la model card.
- Capacidad de contexto limitada a 2048 tokens, suficiente para interacciones cortas pero no para documentos extensos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: unicamente ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponible; la etiqueta video-qa sugiere un uso en el dominio del video, pero no se documenta un codificador visual ni un pipeline especifico.
- Conversion a GGUF para despliegue en movil o entornos ligeros.

## Casos de uso

- Clasificacion y respuesta a preguntas sobre videos cortos en ingles: el modelo puede emplearse como componente de un pipeline de video-qa donde las transcripciones o descripciones textuales se introduzcan como contexto (hasta 2048 tokens) para generar respuestas breves.
- Prototipado rapido de asistentes conversacionales en ingles: su tamano (10,62 M de parametros) permite iterar y desplegar rapidamente en entornos de desarrollo sin necesidad de GPU dedicada.
- Despliegue en dispositivos moviles o entornos de render: la conversion a GGUF Q8_0 (~11 MB) y su reducido footprint lo hacen apto para aplicaciones donde el espacio y la memoria son criticos.
- Generacion de texto auxiliar en tareas de etiquetado o preprocesamiento: puede utilizarse para producir respuestas cortas o clasificaciones en ingles dentro de pipelines mas grandes.
- Educacion y experimentacion: util como modelo de referencia para estudiar el comportamiento de arquitecturas Llama-3 a muy pequena escala, incluyendo el efecto de GQA con 6Q/2KV cabezas.
- Filtrado o moderacion de contenido en ingles: con un vocabulario limitado y contexto corto, puede emplearse para tareas de clasificacion binaria o de deteccion de patrones simples, siempre con validacion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 20,26 MB de pesos, mas overhead de activaciones y cache KV; en la practica, cabe en cualquier GPU consumer e incluso en CPU.
- VRAM estimada en Q8_0 (GGUF): aproximadamente 11 MB de pesos, con overhead adicional minimo.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, y tambien en dispositivos moviles.
- Opciones de despliegue: llama.cpp (conversion a GGUF Q8_0 documentada), Ollama (previa conversion), y potencialmente vLLM o TGI aunque no se documenta soporte explicito.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, se espera una latencia muy baja en hardware moderno, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xero-small-english-base | 10,62 M | 2048 | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,5 B | 32768 | Apache 2.0 | Hugging Face |

La comparativa se ofrece a titulo orientativo: los modelos alternativos son ordenes de magnitud mayores en parametros y, en general, cuentan con documentacion tecnica y evaluaciones publicadas. xero-small-english-base se situa en una categoria de escala aun menor, con informacion publica muy limitada, lo que dificulta una comparacion rigurosa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset no especificado ("Everyday Adult English"), puede heredar sesgos del corpus, pero no hay analisis publicado.
- Riesgo de alucinacion: alto, dado el reducido tamano del modelo y la ausencia de tecnicas de alineacion documentadas (RLHF/DPO no mencionadas).
- Limitaciones de contexto: ventana de 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitaciones de idioma: solo ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento impide verificar la procedencia de los datos y posibles restricciones adicionales.
- Caveat para produccion: la falta de benchmarks, de evaluaciones y de documentacion tecnica detallada hace desaconsejable su uso en produccion sin una validacion exhaustiva previa; el modelo parece orientado a experimentacion y prototipado.
- La etiqueta video-qa no viene acompanada de un pipeline documentado; no se especifica como se integra la informacion visual.

## Enlaces

- Hugging Face: https://huggingface.co/devilloots/xero-small-english-base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
