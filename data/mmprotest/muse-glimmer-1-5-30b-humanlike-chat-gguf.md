# mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Humanlike-Chat-GGUF es una distribucion en formato GGUF de un ajuste fino del modelo Muse-Glimmer 1.5 30B Uncensored de OpenUncensored, publicado por el usuario mmprotest. El objetivo del ajuste es reducir el "ruido de asistente" y acercar el registro conversacional a un estilo humano y casual, mediante destilacion de las respuestas de Humanlike Chat 2.0 de LessThanThreeAI. La arquitectura subyacente procede de Meta (Muse-Glimmer 1.5 30B).

El modelo cuenta con aproximadamente 27.854.794.240 parametros en los pesos completos segun los metadatos del Hub y se distribuye en siete niveles de cuantizacion GGUF, desde IQ3_XXS (11,14 GB) hasta BF16 (55,73 GB en dos partes). Incluye una matriz de importancia (imatrix) y un proyector de vision en BF16, lo que sugiere capacidad multimodal en la arquitectura base, aunque la model card se centra en chat de texto.

Es relevante para quienes despliegan modelos conversacionales de rol y chat casual en local con llama.cpp o SillyTavern, buscando respuestas breves y naturales sin la verbosidad tipica de un asistente. La licencia restringe el uso a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card indica que la arquitectura procede de Meta, sin detallar el tipo; se infiere transformer con proyector de vision por la presencia de mmproj) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma oficial; los ejemplos de uso emplean `-c 4096` y la prueba de carga se realizo con 4.096 tokens |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | other / see-license-and-notice; upstream Apache 2.0, esta release es solo para investigacion no comercial |
| Formato de pesos | GGUF (llama.cpp); BF16 en dos partes; LoRA combinado en GGUF F32; proyector de vision mmproj BF16 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, mas alla de atribuirla a Meta y de incluir un proyector de vision (mmproj) en BF16, lo que indica que el modelo base es multimodal. Los pesos completos suman 27.854.794.240 parametros.

El ajuste fino se realizo sobre OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored y se destilo a partir de las respuestas de LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0, con el proposito de ensenar un registro conversacional mas casual. Se publica tambien un adaptador LoRA combinado en GGUF F32 que puede cargarse a fuerza 1.0 sobre un GGUF convertido del modelo base de OpenUncensored; los GGUF Humanlike ya lo incorporan. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a chat casual, banter y small talk.
- Roleplay y conversaciones de personaje, con respuestas breves (media de 7,56 palabras por turno en la evaluacion del autor).
- Estilo humano: menor uso de formulas de asistente y de preguntas de seguimiento (14,8% de turnos con signo de interrogacion frente al 11,2% de la referencia).
- Soporte de plantilla de chat Jinja (`--jinja` en llama.cpp).
- Capacidad multimodal potencial: el repositorio incluye un proyector de vision BF16 (mmproj), aunque la model card no documenta su uso.
- Compatibilidad con endpoints OpenAI a traves de llama-server y con SillyTavern (conexion Custom OpenAI-compatible).
- No se documentan tool calling, function calling, modo de razonamiento explicito ni capacidades de agentes multi-paso. La model card menciona "reasoning effort" configurable en la aplicacion cliente, pero sin detallar su funcionamiento.

## Casos de uso

- Chat casual y small talk en local: el modelo esta ajustado para responder en pocas palabras cuando basta con pocas, lo que encaja en interfaces de mensajeria donde se busca naturalidad y no respuestas extensas.
- Roleplay y personajes en SillyTavern: la integracion documentada con llama-server y conexion OpenAI-compatible permite usarlo como backend de personajes con plantilla de chat y prompt de sistema vacio.
- Companero conversacional para investigacion en interaccion persona-ordenador: util para estudiar registros conversacionales humanos y comparar estilos frente a modelos de asistente.
- Evaluacion de tecnicas de destilacion de estilo: al publicarse el LoRA combinado y el modelo base, sirve como caso de estudio reproducible de distilacion de registro conversacional.
- Despliegue en estaciones de trabajo con GPU consumer: con IQ4_XS (15,22 GB) y 4.096 tokens de contexto ocupa unos 13,8 GiB de VRAM, segun la prueba de carga del autor en una RTX 5090.
- Generacion creativa breve: escritura de dialogos y escenas cortas en ingles con tono coloquial, aprovechando la tendencia a respuestas concisas.
- Pruebas de inferencia con llama.cpp: el repositorio ofrece imatrix y manifiesto de checksums, util para validar despliegues y comparar cuantizaciones en pipelines de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de estilo conversacional:

| Metrica | Humanlike Chat (este modelo) | Humanlike Chat 2.0 (referencia) |
|---|---|---|
| Turnos evaluados | 412 (held-out, low reasoning effort) | 412 |
| Media de palabras por respuesta | 7,56 | 7,94 |
| Turnos con signo de interrogacion | 14,8% | 11,2% |
| Distancia de estilo superficial a la referencia | Reduccion del 87,0% frente al base (en 404 turnos validos de los tres modelos) | No aplica |

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos): IQ3_XXS 11,14 GB; IQ4_XS 15,22 GB; Q4_K_M 16,94 GB; Q5_K_M 19,81 GB; Q6_K 22,87 GB; Q8_0 29,61 GB; BF16 55,73 GB.
- Prueba de carga del autor: IQ4_XS con contexto de 4.096 tokens consume aproximadamente 13,8 GiB de VRAM en una RTX 5090.
- Cabe en GPU consumer: IQ3_XXS e IQ4_XS en tarjetas de 16 GB o mas; Q4_K_M y Q5_K_M en tarjetas de 24 GB; Q6_K en 24 GB con margen ajustado; Q8_0 y BF16 requieren GPU de datacenter o configuraciones multi-GPU.
- GPU recomendadas: RTX 5090 (verificada por el autor), RTX 4090 para Q4_K_M/Q5_K_M, A100/H100 para Q8_0 y BF16.
- Despliegue: llama.cpp (build b13468 o posterior con soporte Muse Glimmer 1.5), llama-server con `--jinja`, SillyTavern como cliente. No se documentan vLLM, TGI ni Ollama.
- Parametros de muestreo sugeridos: `--temp 1 --top-p 0.95 --top-k 20 --min-p 0 -c 4096 -ngl 99`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Humanlike-Chat (este) | ~27,85 B | No disponible (ejemplos con 4.096) | Chat casual humanizado, destilado | No comercial (upstream Apache 2.0) | GGUF en HF |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | No disponible | No disponible | Base sin censura | No disponible | HF |
| LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0 | ~27 B (por nombre) | No disponible | Chat humanizado de referencia | No disponible | HF |
| Muse-Glimmer-1.5-30B (base de Meta) | No disponible | No disponible | Modelo base multimodal | No disponible | HF (meta-models) |

## Limitaciones y advertencias

- Licencia: esta release es solo para investigacion no comercial, aunque los componentes upstream sean Apache 2.0. Revisar LICENSE, NOTICE y USAGE_POLICY antes de cualquier uso.
- Idioma: solo ingles; no hay soporte multilingue documentado.
- Modelo "uncensored": el ajuste parte de una base sin censura, lo que implica riesgo de generar contenido inapropiado y necesidad de filtros si se expone a usuarios.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el ajuste prioriza estilo conversacional sobre precision.
- Contexto: no se documenta la longitud maxima oficial; los ejemplos usan 4.096 tokens.
- Estilo: un prompt de sistema generico de asistente puede reintroducir formulaciones de asistente, segun la propia model card.
- Capacidad de vision: existe proyector mmproj, pero no hay documentacion de uso ni evaluacion.
- Sin benchmarks estandar publicados; las metricas del autor son de estilo, no de capacidad.
- El repositorio ocupa 177,1 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat-GGUF
- BF16 safetensors: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Referencia de destilacion: https://huggingface.co/LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0
- Arquitectura base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Documentacion de SillyTavern: https://docs.sillytavern.app/usage/api-connections/openai/
- Licencia: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat-GGUF/blob/main/NOTICE
