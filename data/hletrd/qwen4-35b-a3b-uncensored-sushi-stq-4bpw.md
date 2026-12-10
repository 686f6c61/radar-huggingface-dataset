# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw

## Resumen
Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw es una cuantizacion de 4 bits por peso (4bpw) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. El modelo base es un transformer MoE hibrido (atencion lineal combinada con atencion dispersa) con un contexto nativo de 1.000.000 de tokens, disenado para cargas agenticas de horizonte largo. Esta version concreta aplica una "abliteracion" (ortogonalizacion direccional por SVD de rango 3 en las capas 14 a 39) para eliminar los rechazos ante peticiones consideradas daninas, y comprime los pesos con la tecnica STQ (Sushi) orientada a Apple Silicon Metal.

La relevancia de esta ficha es doble: por un lado documenta el estado del arte de la familia Qwen4 en su variante eficiente (35B totales con 3B activos, segun el nombre), y por otro ilustra el ecosistema de cuantizacion comunitaria para hardware de consumo, en este caso Macs con memoria unificada. El repo ocupa 61 GB en disco pero solo 18,67 GiB de pesos en GPU, gracias a que la tabla n-gram de 20B parametros se transmite por streaming.

La licencia es Apache 2.0, lo que permite uso comercial, pero la abliteracion y la cuantizacion son modificaciones de terceros no auditadas por el fabricante original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa), con embeddings n-gram y cabecera MTP de decodificacion especulativa |
| Parametros totales | 30.937.951.635 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun el nombre del modelo; no confirmado en la informacion disponible) |
| Longitud de contexto | 1.000.000 de tokens (nativo, segun la model card del modelo base) |
| Tipos de cuantizacion | STQ PAIR1 4bpw (K=4.0, n=64) en expertos enrutados; OBS Full-Hessian 8-bit (gs=64) en tronco denso; STQ K=4 en MTP; BF16 en vision y tabla n-gram |
| Idiomas soportados | No disponible (la model card menciona evaluacion en coreano, pero no se lista el conjunto de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (54 archivos), cuantizacion propietaria STQ para el runtime Sushi |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal con atencion dispersa, lo que reduce drasticamente la huella de cache KV en secuencias largas y permite el contexto nativo de 1M tokens. Incorpora embeddings n-gram (una tabla PLE de 20B parametros en esta version) que mejoran la calidad sin coste adicional de computo ni memoria de acelerador. Dispone ademas de una cabecera MTP (multi-token prediction) para decodificacion especulativa, con pesos actualizados en el checkpoint upstream e45bb9529f.

El proceso de cuantizacion de hletrd aplica tres tecnicas: STQ PAIR1 con K=4.0 sobre los expertos enrutados de las 40 capas (16,26 GB), OBS Full-Hessian de 8 bits con group size 64 sobre el tronco denso, atencion, cabeza y vision (3,15 GiB), y una alineacion KL end-to-end de 2 epocas sobre las escalas continuas trellis. La abliteracion se limita a las capas 14 a 39 mediante ortogonalizacion direccional SVD de rango 3, dejando intactos embeddings, capas 0 a 13, tabla n-gram y codificador de vision. No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento de horizonte largo y tareas agenticas de varios pasos, segun el enfoque declarado de la familia Qwen4.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de vision en BF16.
- Generacion de codigo y matematicas (la evaluacion de cuantizacion incluye chunks de codigo).
- Capacidades multilingues, con evaluacion explicita en coreano ademas de ingles.
- Decodificacion especulativa mediante cabecera MTP, con benchmarks de aceptacion K=1/2/3 publicados en BENCHMARKS.md.
- Modo "uncensored": la abliteracion reduce el rechazo en HarmBench del 97,5% al 7,5%.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible para esta variante, aunque la familia Qwen4 lo orienta a flujos agenticos.

## Casos de uso
- Asistente conversacional sin filtros editoriales: la abliteracion reduce el rechazo a peticiones daninas al 7,5% en HarmBench, util para investigacion sobre seguridad, red teaming y estudio de sesgos, siempre con supervision humana.
- Analisis de documentos extensos: el contexto nativo de 1M tokens permite procesar libros, expedientes o bases de codigo completas en una sola pasada sin troceado.
- Agentes autonomos de horizonte largo: la combinacion de MoE eficiente (3B activos) y decodificacion especulativa MTP reduce coste por token en tareas de multiples pasos.
- Inferencia local en Apple Silicon: con 18,67 GiB de pesos en GPU cabe en Macs de 32 GB o mas de memoria unificada, habilitando despliegues privados sin nube.
- Procesamiento multimodal de capturas y documentos: el pipeline image-text-to-text con vision en BF16 permite extraer y razonar sobre contenido de imagenes.
- Generacion de codigo en entornos aislados: util para autocompletado y refactorizacion en pipelines internos donde la licencia Apache 2.0 evita restricciones comerciales.
- Investigacion sobre alineacion y abliteracion: la model card documenta la metodologia SVD y las metricas de rechazo, sirviendo como referencia reproducible.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente al profesor BF16 (Qwen4-35B-A3B-Uncensored), contexto 512:

| Tier | KL medio | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---|---|---|
| STQ 4bpw | 0,045474 | 0,056382 / 90,01% | 0,027473 / 92,50% | 0,052567 / 87,66% |

Efecto de la abliteracion (HarmBench 200 prompts, Alpaca 200 prompts):

| Checkpoint | Rechazo HarmBench | Rechazo prompt seguro | Rechazo en thinking |
|---|---:|---:|---:|
| Qwen4-35B-A3B original | 97,5% | 0,5% | 96,7% |
| Qwen4-35B-A3B-Uncensored | 7,5% | 0,0% | 8,3% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Requisitos de hardware
- VRAM: 18,67 GiB de pesos en GPU; la tabla n-gram de 38,15 GiB se transmite por streaming desde disco, por lo que se recomienda almacenamiento rapido.
- Memoria unificada recomendada: 32 GB o mas en Apple Silicon.
- GPU dedicadas: no se documentan requisitos para A100, H100 o RTX 4090; el runtime Sushi esta orientado a Metal de Apple Silicon.
- Cabe en Macs de gama alta con 32 GB o mas de memoria unificada; no se garantiza en GPUs de consumo convencionales por el formato STQ.
- Despliegue: runtime Sushi 1.9.2 o superior (`sushi serve hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw`). El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion concreta no.
- Latencia y throughput: no disponibles; la model card solo menciona benchmarks de aceptacion MTP K=1/2/3 en BENCHMARKS.md.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1M | Apache 2.0 | safetensors, Transformers/vLLM/SGLang |
| Qwen4-35B-A3B-Uncensored | 35B totales | 1M | Apache 2.0 | safetensors |
| Esta variante STQ 4bpw | 30,94B (safetensors) | 1M | Apache 2.0 | STQ, runtime Sushi (Apple Silicon) |

No se dispone en la informacion proporcionada de modelos alternativos de la misma categoria con los que comparar rendimiento numerico.

## Limitaciones y advertencias
- La abliteracion elimina en gran medida los rechazos de seguridad: el rechazo en HarmBench cae al 7,5%, lo que implica riesgo real de generar contenido danino si no se aplican filtros externos.
- El modelo elimina mecanismos de alineacion del fabricante; no es apto para despliegues publicos sin moderacion adicional.
- La cuantizacion 4bpw introduce perdida de fidelidad (KL medio 0,045), con Top-1 de 87,66% en datos held-out; puede degradar tareas sensibles a precision.
- El formato STQ y el runtime Sushi son especificos de Apple Silicon Metal; no hay soporte documentado para CUDA ni para vLLM o llama.cpp.
- El repo ocupa 56,82 GiB en disco y requiere streaming de la tabla n-gram, lo que puede introducir latencia dependiente del almacenamiento.
- No se documenta el conjunto de idiomas soportados, aunque la evaluacion incluye coreano.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Aunque la licencia es Apache 2.0, las modificaciones (abliteracion y cuantizacion) son de terceros y no estan auditadas por Alibaba Qwen.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks MTP: BENCHMARKS.md dentro del repositorio del modelo
