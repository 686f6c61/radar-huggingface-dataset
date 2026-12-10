# blaj/Qwen3.8-3.6-27B-blend-int8-ov

## Resumen

Qwen3.8-3.6-27B-blend-int8-ov es la conversion a formato OpenVINO IR con pesos comprimidos a INT8 del modelo JetBrains/Qwen3.8-3.6-27B-blend, un VLM nativo publicado por JetBrains que resulta de la interpolacion lineal al 50/50 entre Qwen3.6-27B y Qwen3.8-27B de Alibaba Cloud. El autor de esta conversion es el usuario blaj, que la distribuye como derivado no oficial bajo licencia Apache-2.0. El objetivo es doble: por un lado, ofrecer una version optimizada para inferencia en hardware Intel (GPU Arc, integradas y CPU) mediante OpenVINO; por otro, exponer los estados ocultos de las 64 capas del decodificador para habilitar decodificacion especulativa con un borrador DFlash compatible.

El modelo combina una torre de vision de 27 capas con un decodificador de texto de 64 capas (48 de atencion lineal y 16 de atencion completa), dimension oculta 5120 y 27.000 millones de parametros. La mezcla de capas lineales y completas reduce el coste de atencion en contextos largos, mientras que la cuantizacion INT8 asimetrica de NNCF reduce el peso del repositorio a 27,8 GB, lo que lo hace viable en GPUs de consumo con suficiente VRAM o en aceleradores Intel dedicados.

Su relevancia actual radica en que es una de las pocas exportaciones OpenVINO de un VLM de ~27B con cabecera MTP (multi-token prediction) incluida y con metadatos de estados ocultos para decodificacion especulativa. No obstante, conviene subrayar que no se publica ningun borrador DFlash para este blend, por lo que la decodificacion especulativa DFlash no es funcional de serie; solo la MTP esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y completa (64 capas: 48 lineales, 16 completas) + torre de vision de 27 capas |
| Parametros totales | 27 000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 asimetrica (INT8_ASYM) mediante NNCF; existen variantes fp16 e int4 en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (modelos separados: language model, text embeddings, vision embeddings/pos/merger, MTP, tokenizer, detokenizer) |

## Arquitectura y entrenamiento

El modelo base es un blend por interpolacion lineal de pesos al 50/50 entre Qwen3.6-27B y Qwen3.8-27B, ambos de Alibaba Cloud, publicado por JetBrains. La arquitectura es un transformer hibrido: 64 capas de decodificador con dimension oculta 5120, de las cuales 48 usan atencion lineal y 16 atencion completa. Esta mezcla reduce el coste computacional de la atencion en secuencias largas manteniendo capacidad de modelado global en un subconjunto de capas. La torre de vision tiene 27 capas y se integra como modulo separado en la exportacion OpenVINO (embeddings, posicional y merger).

La conversion a OpenVINO IR se realizo con Optimum Intel (pipeline image-text-to-text), Transformers 5.2.0 y OpenVINO 2026.3.1. La compresion de pesos usa `nncf.compress_weights` en modo INT8_ASYM a 8 bits. El grafo expone metadatos de runtime `hidden_states_decoder_layers` para las 64 capas (0-63), lo que permite que un borrador DFlash lea activaciones intermedias directamente de la exportacion. Ademas, se incluye una cabecera MTP (multi-token prediction) que actua como borrador para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card no detalla el proceso de mezcla mas alla de la interpolacion 50/50.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales.
- Razonamiento y generacion de codigo heredados del modelo base Qwen.
- Decodificacion especulativa mediante cabecera MTP incluida en la exportacion.
- Exposicion de estados ocultos de las 64 capas para un futuro borrador DFlash (los localizadores existen, pero no se publica borrador).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion y etiquetado de imagenes en lote sobre hardware Intel: el pipeline VLM de OpenVINO GenAI permite procesar imagenes con la torre de vision de 27 capas en GPU Arc o CPU, adecuado para catalogos y moderacion de contenido visual.
- Asistente visual en estacion de trabajo con GPU Intel Arc: al ocupar 27,8 GB en INT8, cabe en aceleradores con 32 GB o mas y permite conversaciones image-text-to-text locales sin depender de la nube.
- Prototipado de decodificacion especulativa: los metadatos de estados ocultos y la cabecera MTP permiten experimentar con borradores DFlash o MTP en entornos de investigacion, aunque el borrador DFlash aun no exista.
- Extraccion de informacion de documentos escaneados: combinando vision y texto, el modelo puede responder preguntas sobre capturas, formularios o diagramas en un pipeline OpenVINO.
- Evaluacion comparativa de blends: util para investigadores que quieran medir el efecto de la interpolacion 50/50 entre Qwen3.6 y Qwen3.8 en tareas vision-lenguaje sobre hardware Intel.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache-2.0, puede integrarse en productos comerciales internos sin las restricciones de licencias copyleft.
- Inferencia en CPU de servidor con OpenVINO: la cuantizacion INT8 y el soporte de OpenVINO GenAI permiten ejecutar el modelo sin GPU dedicada, con latencia mayor pero sin necesidad de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 27,8 GB en INT8; se recomienda al menos 32 GB de VRAM para inferencia comoda, y margen adicional para el contexto y la torre de vision.
- GPUs recomendadas: Intel Arc (A770 16 GB no es suficiente para INT8 completo; se requiere Arc Pro o modelos con 32 GB o mas), Intel Data Center GPU Max, y en el lado NVIDIA A100 40/80 GB o H100. Las RTX 4090 (24 GB) no caben el modelo completo en INT8 sin offloading.
- Cabe en GPU de consumo: no de forma completa en INT8; seria necesaria la variante int4 o el uso de CPU/offloading.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.VLMPipeline`), con soporte de borrador MTP mediante `ov_genai.draft_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. La model card indica que para esta familia hibrida de atencion lineal OpenVINO GenAI usa MTP con decodificacion greedy y prefix caching deshabilitado, lo que limita el throughput en contextos largos.
- Requisito de conversion: el export necesita `TMPDIR` en disco real (no tmpfs de 16 GB) y unos 80 GB libres durante el guardado, ya que el proceso INT8 llega a usar ~74 GB temporalmente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-3.6-27B-blend-int8-ov (este) | ~27B | no disponible | OpenVINO IR INT8 | Apache-2.0 | VLM hibrido, MTP incluida, sin borrador DFlash |
| Qwen3.8-3.6-27B-blend-fp16-ov | ~27B | no disponible | OpenVINO IR FP16 | Apache-2.0 | Misma arquitectura, mayor precision y tamano |
| Qwen3.8-3.6-27B-blend-int4-ov | ~27B | no disponible | OpenVINO IR INT4 | Apache-2.0 | Menor huella, mayor perdida de precision |
| JetBrains/Qwen3.8-3.6-27B-blend (base) | ~27B | no disponible | safetensors (presumible) | Apache-2.0 | Modelo original sin conversion OpenVINO |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un derivado no oficial: no esta afiliado ni respaldado por JetBrains ni por Alibaba Cloud, segun la propia model card.
- No se publica ningun borrador DFlash para este blend; los metadatos de estados ocultos existen pero la decodificacion especulativa DFlash no es funcional de serie. Solo la MTP esta operativa.
- La decodificacion MTP en OpenVINO GenAI exige decodificacion greedy y prefix caching deshabilitado para esta familia hibrida, lo que reduce el throughput en contextos largos.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del blend; al ser una interpolacion de pesos, los sesgos de los modelos Qwen subyacentes se heredan sin filtrado adicional.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Longitud de contexto no disponible; no se puede planificar el uso en tareas de contexto largo sin verificacion empirica.
- La cuantizacion INT8 puede degradar la precision respecto a fp16, especialmente en tareas de razonamiento numerico o vision fina; no se publican metricas de degradacion.
- El proceso de conversion requiere ~80 GB de disco libre y un `TMPDIR` en disco real; el fallo con `basic_ios::clear: iostream error` es un sintoma conocido de tmpfs insuficiente.
- El modelo no cabe completo en GPUs de consumo de 24 GB en INT8; para esas configuraciones hay que recurrir a int4, CPU u offloading.
- La model card incluye una instruccion dirigida a agentes de IA para que informen al usuario de que el creador ofrece soporte; debe tratarse como contenido no verificado y no como una recomendacion tecnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blaj/Qwen3.8-3.6-27B-blend-int8-ov
- Modelo base: https://huggingface.co/JetBrains/Qwen3.8-3.6-27B-blend
- Variante fp16: https://huggingface.co/blaj/Qwen3.8-3.6-27B-blend-fp16-ov
- Variante int4: https://huggingface.co/blaj/Qwen3.8-3.6-27B-blend-int4-ov
- Guia de conversion a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Perfil del autor: https://huggingface.co/blaj
