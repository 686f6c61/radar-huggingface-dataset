# aisingapore/Nemotron-SEA-LION-v5-E4B-INT4

## Resumen

Nemotron-SEA-LION-v5-E4B-INT4 es la variante cuantizada a 4 bits del modelo Nemotron-SEA-LION-v5-E4B, desarrollado por el pilar de productos de IA de AI Singapore (A*STAR) y financiado por el National Research Foundation de Singapur. Forma parte de la familia SEA-LION (Southeast Asian Languages In One Network), una coleccion de modelos disenados especificamente para las lenguas del sudeste asiatico, una region tradicionalmente infrarrepresentada en los grandes modelos genericos.

El modelo parte de una base NVIDIA Nemotron (arquitectura Gemma 4 con capacidades multimodales imagen-texto) y anade adaptacion al dominio linguistico SEA. Esta version INT4 aplica cuantizacion GPTQ simetrica con grupo de 32 sobre la mayoria de las capas lineales, calibrada con datos de instrucciones del sudeste asiatico, reduciendo el peso de 16,0 GB (BF16) a 10,4 GB. Los codificadores de vision y audio, asi como los embeddings por capa, permanecen en BF16.

Con 7.996 millones de parametros totales, una ventana de contexto de 64K tokens y soporte para nueve idiomas (birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita), el modelo se posiciona como una opcion eficiente para despliegues en produccion con vLLM, incluyendo modo de razonamiento (thinking), tool calling y modo conversacional. Su licencia MIT facilita la adopcion comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, base NVIDIA Nemotron) |
| Parametros totales | 7.996.156.490 (aproximadamente 8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 64K tokens |
| Tipos de cuantizacion | INT4 (GPTQ simetrico, group size 32); codificadores de vision/audio y embeddings por capa en BF16 |
| Idiomas soportados | Birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes, vietnamita |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de tipo Gemma 4, heredado del modelo NVIDIA Nemotron-3.5-Bolt-E4B, con codificadores de vision y audio que permiten entrada imagen-texto. AI Singapore anade adaptacion linguistica y de instrucciones para las nueve lenguas del sudeste asiatico. El modelo base BF16 se entreno segun lo descrito en la model card de `aisingapore/Nemotron-SEA-LION-v5-E4B`, aunque los detalles concretos de volumen de tokens, composicion del dataset y fases de alineacion (RLHF/DPO) no se reproducen en esta ficha cuantizada.

La innovacion principal de esta variante es la cuantizacion INT4 mediante `llm-compressor` (proyecto de vLLM), con calibracion sobre datos de instrucciones del sudeste asiatico para preservar el rendimiento en esas lenguas. El tokenizer, la plantilla de chat y los valores por defecto de muestreo se mantienen identicos al modelo BF16. El modelo soporta modo de razonamiento con etiquetas think, activado por defecto, y un modo conversacional para respuestas breves de estilo hablado.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo thinking activable o desactivable.
- Procesamiento de imagen-texto (image-text-to-text) gracias a los codificadores multimodales en BF16.
- Tool calling y function calling nativos, con parser `gemma4` en vLLM.
- Soporte de agentes y razonamiento multi-paso mediante `--enable-auto-tool-choice`.
- Capacidades multilingues en birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita.
- Modo conversacional (`conversational_mode`) para respuestas breves de estilo oral.
- Razonamiento con presupuesto de tokens configurable (runtime thinking budget).
- Inferencia optimizada con vLLM; SGLang 0.5.23 aun no carga esta build cuantizada.

## Casos de uso

- Atencion al cliente en lenguas SEA: el modelo gestiona conversaciones multi-turno con hasta 64K tokens de contexto en indonesio, malayo, tailandes o vietnamita, lo que permite mantener historiales largos y documentacion de referencia en la misma ventana.
- Logistica y comercio transfronterizo: consultas sobre documentacion de exportacion, tiempos de transito y riesgos de cadena de frio en rutas regionales (por ejemplo, Medan-Singapur), aprovechando el conocimiento del dominio y el multilingue.
- Generacion de codigo y automatizacion de pipelines: con tool calling y parser `gemma4`, puede integrarse en flujos de CI/CD para invocar funciones, consultar APIs y ejecutar tareas de varios pasos.
- Asistentes de agentes para pymes regionales: razonamiento multi-paso con presupuesto de thinking configurable para tareas de planificacion y recuperacion de informacion en contextos con recursos limitados.
- Analisis de documentos con imagenes: al conservar los codificadores de vision en BF16, puede procesar capturas, formularios o graficos junto con texto en lenguas SEA.
- Despliegue en hardware de gama media: los 10,4 GB de pesos INT4 permiten servir el modelo en GPUs de 16-24 GB, habilitando pilotos locales en instituciones sin acceso a clusters grandes.
- Moderacion y clasificacion de contenido multilingue: clasificacion de textos en nueve idiomas con contexto largo para revisar hilos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,4 GB solo para pesos; con cache KV para 64K de contexto se recomienda 16-24 GB.
- GPUs recomendadas: A100 40/80 GB, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, 3090, A4000 16 GB), con margen limitado para contextos muy largos.
- Opciones de despliegue: vLLM es la via documentada (con `--reasoning-parser gemma4` y `--tool-call-parser gemma4`); existe una build GGUF oficial para llama.cpp. SGLang 0.5.23 no carga esta build cuantizada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-SEA-LION-v5-E4B-INT4 | ~8B | 64K | INT4 GPTQ | MIT | Version cuantizada, 10,4 GB |
| Nemotron-SEA-LION-v5-E4B (BF16) | ~8B | 64K | BF16 | MIT | Modelo base, 16,0 GB |
| Nemotron-SEA-LION-v5-E4B-FP8 | ~8B | 64K | FP8 | MIT | Variante de 8 bits |
| Nemotron-SEA-LION-v5-E4B-GGUF | ~8B | 64K | GGUF (varias) | MIT | Para llama.cpp |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido alineado para seguridad; los desarrolladores deben aplicar su propio fine-tuning de seguridad y medidas de proteccion.
- No se ha evaluado la robustez frente a prompting adversarial.
- Riesgo de alucinacion: como otros LLM, puede generar contenido irrelevante o ficticio no fundamentado en el contexto.
- Las respuestas pueden presentar inconsistencias; se recomienda validacion humana en produccion.
- La cuantizacion INT4 puede degradar ligeramente la calidad frente al modelo BF16, especialmente en tareas de razonamiento complejo.
- SGLang 0.5.23 no soporta aun esta build; el despliegue esta limitado a vLLM y llama.cpp (via GGUF).
- La licencia MIT permite uso comercial sin restricciones, pero no exime de las responsabilidades sobre el uso de los pesos.
- Para datos de entrenamiento, evaluacion de seguridad y limitaciones del modelo base, se remite a la model card de NVIDIA Nemotron-3.5-Bolt-E4B-BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B-INT4
- Modelo base BF16: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B
- Variante FP8: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B-FP8
- Variante GGUF: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B-GGUF
- Coleccion SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Sitio de SEA-LION: https://sea-lion.ai
- Model card de NVIDIA Nemotron-3.5-Bolt-E4B-BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Repositorio llm-compressor: https://github.com/vllm-project/llm-compressor
- Licencia MIT: https://mit-license.org/
