# AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-GGUF es una recopilación de cuantizaciones GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por AtomicChat. Se trata de un modelo de mezcla de expertos (MoE) con 95.192.439.439 parámetros totales y aproximadamente 7B parámetros activos por token, según indica el sufijo "A7B" del identificador. La variante "Uncensored" es una edición experimental de AtomicChat que elimina o relaja los filtros de rechazo del modelo original.

El interés de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo mediante cuantizaciones agresivas (desde 23,51 GB en IQ1_S hasta 53,38 GB en MXFP4_MOE), usando llama.cpp con un PR específico (PR #35028 de ngxson). No obstante, la model card advierte de limitaciones severas: solo texto, contexto máximo de 2.048 tokens por secuencia, sin visión, sin MTP y sin atención dispersa de contexto largo.

La licencia es la mistral-5-ecosystem-open-weight-license, lo que condiciona el uso comercial. El repositorio ocupa 276,0 GB en total al incluir todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer (detalles de capas no disponibles) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (según sufijo A7B; cifra exacta no disponible) |
| Longitud de contexto | 2.048 tokens por secuencia en estos builds GGUF (el metadata registra el contexto original de entrenamiento, pero la model card indica que se debe fijar explícitamente) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_S, IQ2_M, Q3_K_M, MXFP4_MOE (con imatrix) |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE de Mistral con 95.192.439.439 parámetros totales y aproximadamente 7B activos por token. La model card no proporciona detalles sobre número de capas, dimensión de atención, número de expertos, tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovación técnica específica del modelo base en la información disponible.

La edición de AtomicChat es una cuantización GGUF con imatrix de ese modelo base, con una modificación "uncensored" que no se detalla técnicamente. Los builds requieren llama.cpp PR #35028 de ngxson (probado con el commit 56489a5 en GPUs de Lambda Cloud) y no soportan visión, MTP ni atención dispersa de contexto largo. La model card indica explícitamente que se fije el contexto de forma manual aunque el metadata del GGUF registre el contexto original de entrenamiento.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en los metadatos del Hub).
- Razonamiento y generación de código: capacidades inferidas del modelo base, no documentadas explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Visión: no soportada en estos builds GGUF.
- MTP (multi-token prediction): no soportado en estos builds GGUF.
- Contexto largo: no soportado (límite de 2.048 tokens por secuencia).
- Modo "uncensored": edición experimental que relaja los filtros de rechazo del modelo base.

## Casos de uso

- Inferencia local de un MoE de 95B en equipos de consumo: con la variante IQ1_S (23,51 GB) se puede cargar el modelo en GPUs con 24 GB de VRAM, algo inviable con el modelo en precisión completa. Adecuado para experimentación y pruebas de concepto en local.
- Evaluación de cuantizaciones agresivas: el repositorio ofrece seis variantes (IQ1_S a MXFP4_MOE) con checksums SHA-256 y torrents, lo que permite comparar el impacto de la cuantización en calidad y velocidad dentro de un mismo modelo.
- Generación de texto conversacional de secuencia corta: con el límite de 2.048 tokens, encaja en tareas de respuesta única o diálogos breves donde no se requiere memoria extensa.
- Investigación sobre modelos "uncensored": útil para estudiar el comportamiento de modelos sin filtros de rechazo en entornos controlados de investigación, siempre respetando la licencia.
- Despliegue en pipelines con llama.cpp: al requerir el PR #35028 de ngxson, es adecuado para equipos que ya trabajan con builds personalizados de llama.cpp y quieren integrar un MoE grande en su stack local.
- Pruebas de compatibilidad de endpoints: los metadatos indican "endpoints_compatible", por lo que puede servir para validar integraciones con servidores compatibles con la API de OpenAI en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~24 GB (IQ1_S, 23,51 GB de pesos) hasta ~54 GB (MXFP4_MOE, 53,38 GB de pesos), más overhead de contexto y KV cache (contexto limitado a 2.048 tokens, por lo que el overhead es reducido).
- GPU recomendadas: no especificadas en la model card. Los builds se probaron en GPUs de Lambda Cloud (modelo concreto no disponible).
- Cabe en GPU de consumo: la variante IQ1_S (23,51 GB) es la única que se acerca al límite de una RTX 4090 de 24 GB; las demás variantes requieren GPUs de mayor VRAM o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (obligatorio el PR #35028 de ngxson, commit 56489a5 probado), Atomic Chat (aplicación del autor) y API vía aimlapi.com.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-GGUF (este) | 95,19B totales, ~7B activos | 2.048 tokens (en estos builds) | mistral-5-ecosystem-open-weight-license | Hugging Face, torrent, API |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,19B totales, ~7B activos | No disponible (contexto original de entrenamiento) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| AtomicChat/NemoChonk-Nano-95B-A7B-GGUF (original, sin censura eliminada) | 95,19B totales, ~7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: 2.048 tokens por secuencia en estos builds GGUF, lo que descarta tareas de contexto largo, RAG extenso o conversaciones multi-turno largas.
- Sin visión, sin MTP y sin atención dispersa de contexto largo en estos builds.
- Requiere un PR específico de llama.cpp (PR #35028 de ngxson); no funciona con builds estándar de llama.cpp.
- Edición "uncensored" experimental: elimina o relaja los filtros de rechazo del modelo base, lo que incrementa el riesgo de generar contenido dañino o inapropiado y complica su uso en producción con usuarios finales.
- Riesgo de alucinación: no documentado, pero aplicable a cualquier modelo de lenguaje; la cuantización agresiva (IQ1_S, IQ2_XXS) puede degradar la calidad adicionalmente.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license; es necesario revisar el LICENSE.md del repositorio antes de cualquier uso comercial.
- El repositorio ocupa 276,0 GB en total; descargar todas las variantes es costoso en almacenamiento.
- La model card indica que se debe fijar el contexto explícitamente aunque el metadata del GGUF registre el contexto original de entrenamiento.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF originales sin edición uncensored: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF
- llama.cpp PR #35028: https://github.com/ggml-org/llama.cpp/pull/35028
- Commit probado de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/56489a569ded577e5420cedb839c47f0b338a17a
- Atomic Chat: https://atomic.chat/
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de AtomicChat: https://x.com/atomic_chat_hq
- API vía aimlapi: https://aimlapi.com/models/aimlapi-nemochonk-nano-95b-a7b-uncensored
