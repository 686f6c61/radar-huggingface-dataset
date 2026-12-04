# aimeri/Qwen4-35B-A3B-heretic-GGUF

## Resumen

Qwen4-35B-A3B-heretic GGUF es la distribucion en formato GGUF del modelo aimeri/Qwen4-35B-A3B-heretic, una version "decensored" (sin comportamiento de rechazo) del Qwen/Qwen4-35B-A3B original de Alibaba. La modificacion se realizo con la herramienta Heretic v2.1.0 (variante ARA, trial 98), que elimina las respuestas de negativa del modelo alineado. Esta distribucion la publica el usuario aimeri y esta pensada para su uso con llama.cpp.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 55.518.065.792 parametros totales y 35B de parametros activos (la nomenclatura A3B indica aproximadamente 3B activos por token en el modelo original, aunque el conteo real de safetensors indica 55,5B totales). Incorpora una tabla de embeddings n-gram de 20B parametros (`per_layer_token_embd`) que llama.cpp mantiene en disco con `--lazy-mode auto`, ademas de un proyector de vision para entradas image-text-to-text y cabezas de prediccion multi-token (MTP) para decodificacion especulativa.

La relevancia de esta ficha es doble: por un lado documenta una de las primeras cuantizaciones GGUF del ecosistema Qwen4 con soporte de vision y MTP en llama.cpp (PR #33626, commit `a4e5552`); por otro, advierte de que se trata de un modelo con el comportamiento de rechazo eliminado, lo que traslada toda la responsabilidad de uso al desplegador. La licencia declarada es Apache 2.0, heredada del modelo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla de embeddings n-gram (`per_layer_token_embd`) y cabezas MTP |
| Parametros totales | 55.518.065.792 (incluye tabla de embeddings n-gram de 20B) |
| Parametros activos | 35B-A3B segun nomenclatura del modelo base (aproximadamente 3B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_M; sidecar mmproj BF16 y cabezas MTP en Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecar mmproj BF16 para vision; imatrix incluida |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts. La distribucion GGUF conserva la estructura completa, incluida una tabla de embeddings n-gram de 20B parametros (`per_layer_token_embd`) que en llama.cpp se mantiene en disco con `--lazy-mode auto` y se lee bajo demanda, de modo que el tamano "residente" de cada fichero (entre 12,4 GB en IQ2_M y 37,6 GB en Q8_0) excluye esa tabla. Ademas, incorpora un proyector de vision (`mmproj`) que habilita entradas de imagen y video, y cabezas de prediccion multi-token (MTP) que permiten decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada. La unica innovacion tecnica documentada es la modificacion "heretic" (Heretic v2.1.0, ARA, trial 98), que elimina el comportamiento de rechazo del modelo alineado; el autor no detalla la metodologia exacta ni el impacto en capacidades distintas del rechazo. La cuantizacion se realizo con una importance matrix (`imatrix-Qwen4-35B-A3B-heretic.gguf`, 0,4 GB) y se evaluo con KLD y acuerdo de top-token frente al GGUF BF16 (111,1 GB, no publicado) sobre 20 fragmentos de 512 tokens de wikitext-2.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Razonamiento con modo "thinking" configurable: desactivado, `low`, `high` (por defecto) o `xhigh` mediante `--reasoning-effort`; por peticion con `chat_template_kwargs: {"enable_thinking": false}`.
- Entrada image-text-to-text: procesa imagenes y video a traves del proyector `mmproj` (0,9 GB, BF16).
- Decodificacion especulativa con cabezas MTP (`--spec-type draft-mtp`), con aceleraciones medidas de hasta 1,54x en generacion de codigo.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo thinking y el contexto conversacional lo permiten.
- Comportamiento sin rechazo: responde a peticiones que el modelo original rechaza (ver limitaciones).

## Casos de uso

- Generacion de codigo en local con llama.cpp: el modelo Q4_K_M (36,0 GB, 21,9 GB residentes) permite ejecutar generacion de codigo con tests unitarios en una sola GPU; la decodificacion MTP con 2 tokens borrador alcanza 1,54x de velocidad frente a la decodificacion sin MTP en prompts de codigo.
- Asistente conversacional con contexto largo: el formato chat y el modo thinking configurable permiten ajustar el coste de razonamiento por peticion, util en atencion al cliente o asistentes tecnicos donde se prioriza latencia (`--reasoning-effort low`).
- Analisis de imagenes y video: el proyector `mmproj` habilita tareas de image-text-to-text, como descripcion de capturas, extraccion de informacion de documentos escaneados o resumen de fotogramas, todo dentro de llama.cpp.
- Investigacion sobre alineacion y seguridad: el modelo es un caso de estudio para medir el efecto de la ablacion de rechazo (Heretic ARA) sobre capacidades y sesgos, comparandolo con el Qwen4-35B-A3B original.
- Despliegue en hardware de gama alta con cuantizacion agresiva: IQ2_M (24,0 GB, 12,4 GB residentes) permite servir el modelo en GPUs de 16-24 GB con perdida de calidad medible (KLD 0,4697, 72,5% de acuerdo de top-token).
- Generacion creativa sin rechazos: escritura de ficcion, guiones o contenido narrativo donde el modelo alineado bloquearia temas sensibles, asumiendo la responsabilidad editorial del operador.
- Evaluacion de cuantizaciones: la tabla de KLD y acuerdo de top-token publicada por el autor permite seleccionar el nivel de cuantizacion segun el compromiso calidad/memoria para un pipeline concreto.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). La unica evaluacion disponible es la comparacion de cuantizaciones frente al GGUF BF16 sobre wikitext-2:

| Fichero | Tamano | Residente | KLD medio vs BF16 | Mismo top token |
|---|---:|---:|---:|---:|
| Q8_0 | 59,4 GB | 37,6 GB | 0,0222 | 93,9% |
| Q6_K | 51,0 GB | 29,2 GB | 0,0316 | 93,3% |
| Q5_K_M | 40,8 GB | 25,5 GB | 0,0483 | 91,3% |
| Q4_K_M | 36,0 GB | 21,9 GB | 0,0883 | 88,1% |
| IQ4_XS | 31,0 GB | 19,5 GB | 0,1067 | 87,1% |
| Q3_K_M | 29,0 GB | 17,5 GB | 0,1875 | 83,1% |
| IQ2_M | 24,0 GB | 12,4 GB | 0,4697 | 72,5% |

Rendimiento de decodificacion especulativa MTP (H100 NVL, una peticion, greedy, thinking off, 400 tokens nuevos; sin MTP: 140/151/144 tokens/s):

| Modelo principal | Cabeza borrador | Tokens borrador | Aceptacion | Velocidad vs sin MTP (relato/codigo/explicacion) |
|---|---|---:|---:|---:|
| Heretic Q4_K_M | Q8_0 | 1 | 75% | 1,20x / 1,44x / 1,31x |
| Heretic Q4_K_M | Q8_0 | 2 | 56% | 1,14x / 1,54x / 1,38x |
| Heretic Q4_K_M | Q8_0 | 3 | 41% | 1,03x / 1,44x / 1,33x |
| Heretic Q4_K_M | Q4_K_M | 3 | 41% | 0,96x / 1,39x / 1,27x |
| Qwen4-35B-A3B original Q4_K_M | Q8_0 | 1 | 78% | 1,11x / 1,50x / 1,34x |
| Qwen4-35B-A3B original Q4_K_M | Q8_0 | 2 | 60% | 1,14x / 1,63x / 1,41x |
| Qwen4-35B-A3B original Q4_K_M | Q8_0 | 3 | 43% | 0,99x / 1,53x / 1,29x |
| Qwen4-35B-A3B original Q4_K_M | Q4_K_M | 3 | 41% | 1,06x / 1,56x / 1,40x |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (residente, sin KV cache): IQ2_M 12,4 GB; Q3_K_M 17,5 GB; IQ4_XS 19,5 GB; Q4_K_M 21,9 GB; Q5_K_M 25,5 GB; Q6_K 29,2 GB; Q8_0 37,6 GB. El KV cache se suma aparte.
- GPU recomendadas: H100 NVL (referencia de las mediciones MTP), A100 80 GB y GPUs profesionales de 48-80 GB para Q6_K/Q8_0. Para Q4_K_M o IQ4_XS son viables GPUs de 24-32 GB.
- Cabe en GPU de consumo: IQ2_M (12,4 GB) e IQ4_XS/Q4_K_M rozando el limite en RTX 4090 (24 GB) si se limita el contexto; Q3_K_M (17,5 GB) es la opcion mas holgada en 24 GB.
- Opciones de despliegue: llama.cpp (llama-server) con soporte Qwen4 (PR #33626, commit `a4e5552`); `-hf` descarga automaticamente el mmproj y la cabeza MTP correspondiente. No se documenta soporte en vLLM, TGI ni Ollama en la informacion disponible.
- Throughput medido (H100 NVL, Q4_K_M, una peticion, greedy, thinking off): 140-151 tokens/s sin MTP; con MTP y 2 tokens borrador hasta 1,54x en codigo (aproximadamente 232 tokens/s).
- Latencia: no disponible de forma independiente; depende del hardware y del modo thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| aimeri/Qwen4-35B-A3B-heretic-GGUF | 55,5B totales (35B-A3B) | no disponible | Q8_0 a IQ2_M + mmproj + MTP | Apache 2.0 | Sin rechazo; vision; MTP |
| Qwen/Qwen4-35B-A3B (original) | 55,5B totales (35B-A3B) | no disponible | BF16 y GGUF oficial (ggml-org) | Apache 2.0 | Alineado; vision; MTP; aceptacion MTP ligeramente superior (78% vs 75% con 1 token) |
| aimeri/Qwen4-35B-A3B-heretic (BF16) | 55,5B totales (35B-A3B) | no disponible | safetensors/BF16 | Apache 2.0 | Modelo padre de esta cuantizacion |

No se dispone de datos de benchmarks estandar para comparar rendimiento de tarea con alternativas de la misma categoria.

## Limitaciones y advertencias

- El comportamiento de rechazo ha sido eliminado: el modelo respondera a peticiones que el original rechaza, incluidas daninas. El autor declara explicitamente que la responsabilidad de uso recae en el desplegador.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la eliminacion de la alineacion puede aumentar la confianza en respuestas incorrectas.
- Sesgos conocidos: no documentados; la modificacion heretic no corrige sesgos del modelo base y puede alterar su calibracion.
- Perdida de calidad por cuantizacion: IQ2_M presenta KLD 0,4697 y solo 72,5% de acuerdo de top-token, lo que lo hace inadecuado para tareas de precision; Q3_K_M tambien degrada de forma notable (83,1%).
- Dependencia de una version concreta de llama.cpp: requiere el PR #33626 (fusionado el 2026-12-03) y se probo con el commit `a4e5552`; versiones anteriores no cargaran el modelo.
- El flag `--reasoning-effort off` no es valido: llama-server pasa `enable_thinking: true` por defecto y la plantilla de chat rechaza la combinacion; debe usarse `chat_template_kwargs`.
- Idiomas soportados y longitud de contexto no documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad legal del contenido generado sin rechazos.
- Cero descargas y cero likes en el momento de la ficha: no hay validacion comunitaria independiente del comportamiento del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic-GGUF
- Modelo padre (BF16): https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Herramienta Heretic: https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- GGUF oficial de referencia: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
