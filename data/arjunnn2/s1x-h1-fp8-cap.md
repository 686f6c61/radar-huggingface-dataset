# Arjunnn2/s1x-h1-fp8-cap

## Resumen

s1x-h1-fp8-cap es un ajuste fino del modelo Qwen3.5-9B, publicado por el usuario Arjunnn2 en Hugging Face, orientado especificamente a la extraccion de JSON guiada por esquema (schema-guided JSON extraction). El modelo parte de un checkpoint intermedio del propio autor (`Arjunnn2/s1x-w70-it2`), que se entreno con LoRA sobre un conjunto de practicas con aumentacion de esquemas y unos 3.000 documentos sinteticos ficticios, y posteriormente se sometio a una pasada corta de QAT (quantization-aware training) para adaptarlo a FP8.

La relevancia del modelo es doble: por un lado, demuestra un flujo completo de especializacion de un modelo base de 9.650 millones de parametros hacia una tarea estructurada muy concreta; por otro, incorpora un formato de cuantizacion FP8 block-wise de 128x128 con activaciones dinamicas, compatible con el formato oficial FP8 de Qwen y cargable directamente en vLLM sin conversion adicional.

El modelo conserva el tower de vision y las capas de atencion lineal del Qwen3.5 original en bf16, lo que sugiere que mantiene capacidades multimodales heredadas del base, aunque su entrenamiento se centra en generacion de texto y extraccion estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion lineal + atencion completa, segun el base Qwen3.5-9B) con tower de vision |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun el entrenamiento del checkpoint intermedio) |
| Tipos de cuantizacion | FP8 block-wise 128x128 (float8_e4m3fn, activaciones dinamicas); capas en bf16: lm_head, embeddings, vision tower, conv1d/in_proj_a/in_proj_b de atencion lineal, MTP fc |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 12,2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B, que combina capas de atencion lineal con capas de atencion completa y un tower de vision, segun los nombres de modulos que el autor mantiene en bf16 (vision tower, linear-attention conv1d, in_proj_a, in_proj_b, MTP fc). El entrenamiento se realizo en dos fases. La primera consistio en un SFT con LoRA de rango 64 sobre el checkpoint `Arjunnn2/s1x-w70-it2`, usando el conjunto de practicas con aumentacion de esquemas y aproximadamente 3.000 documentos sinteticos ficticios de estilo "toy", con contexto de 32K; el resultado se fusiono y se mezclo con el modelo base en proporcion 0,7/0,3. La segunda fase fue una pasada corta de QAT con LoRA consciente de FP8 (estimador straight-through): 36 pasos, learning rate 2e-5 y 1.024 filas del mismo mix de entrenamiento, tras lo cual se fusiono y se cuantizo a FP8.

La innovacion principal es el formato de cuantizacion: FP8 block-wise de 128x128 con escala por bloque y activaciones dinamicas, alineado con el formato oficial FP8 de Qwen, de modo que el modelo se carga en vLLM tal cual (`quantization_config.quant_method = fp8`). La plantilla de chat desactiva el modo thinking por defecto y la salida esperada es un unico objeto JSON. El `generation_config.json` fija decodificacion greedy con `max_new_tokens` por defecto de 1792, un limite pensado para cortar generaciones desbocadas y situado por encima de la salida valida mas larga observada.

## Capacidades

- Extraccion de JSON guiada por esquema: genera un unico objeto JSON conforme al esquema proporcionado.
- Generacion de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Structured output y extraccion de informacion de documentos.
- Capacidades multimodales heredadas del base (tower de vision conservado en bf16), aunque no documentadas como objetivo de entrenamiento.
- Modo thinking desactivado por defecto en la plantilla de chat.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe el texto del documento y un esquema JSON con campos como numero, fecha, importe e IVA, y devuelve el objeto estructurado listo para insertar en una base de datos.
- Procesamiento de curriculum vitae: con un esquema de campos (nombre, experiencia, formacion, habilidades), el modelo convierte CV en texto libre a registros JSON normalizados para un ATS.
- Enriquecimiento de tickets de soporte: extraccion de categoria, prioridad, producto y resumen a partir de conversaciones multi-turno, aprovechando la ventana de 32K para hilos largos.
- Pipelines de ingestion documental: integracion en un ETL donde el modelo actua como paso de parseo estructurado antes de la validacion con JSON Schema, con salida greedy determinista.
- Extraccion de entidades en dominios regulados: contratos o informes donde se necesita una salida estrictamente estructurada y auditable, con el limite de 1792 tokens controlando la longitud de la respuesta.
- Prototipado rapido de APIs de extraccion: despliegue en vLLM con cuantizacion FP8 para servir peticiones concurrentes de extraccion con menor huella de memoria que el modelo en bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 12,2 GB en FP8; para inferencia se recomienda al menos 16 GB de VRAM considerando cache KV y margen de contexto.
- GPU recomendadas: H100 o A100 para produccion con contexto de 32K y concurrencia; L40S o RTX 4090 (24 GB) para despliegues de una sola GPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y previsiblemente en GPUs de 16 GB con contexto reducido; no se garantiza en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM es la via soportada de forma nativa (`quantization_config.quant_method = fp8`); el autor no documenta otros backends (llama.cpp, Ollama, TGI) para este checkpoint FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1x-h1-fp8-cap | 9,65B | 32K | Extraccion JSON guiada por esquema, FP8 | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | Proposito general, multimodal | no disponible | Hugging Face |
| Arjunnn2/s1x-w70-it2 (checkpoint previo) | 9,65B | 32K | Extraccion JSON, bf16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy especializado: su entrenamiento se limita a extraccion JSON con esquemas y documentos sinteticos de estilo "toy"; el rendimiento en dominios reales no esta validado con benchmarks publicos.
- Riesgo de alucinacion: al ser un ajuste fino sobre datos sinteticos, puede inventar valores de campos cuando el documento de entrada no contiene la informacion esperada.
- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3.5-9B, puede heredar los sesgos del modelo base.
- Idiomas soportados: no declarados; no hay garantia de calidad fuera del idioma de entrenamiento.
- Limite de salida: `max_new_tokens` por defecto de 1792 trunca extracciones de esquemas muy grandes.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por terceros.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B.
- El checkpoint intermedio del que parte no declara licencia en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arjunnn2/s1x-h1-fp8-cap
- Checkpoint intermedio: https://huggingface.co/Arjunnn2/s1x-w70-it2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
