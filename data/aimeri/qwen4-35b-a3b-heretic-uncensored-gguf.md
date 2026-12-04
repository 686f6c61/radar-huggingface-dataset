# aimeri/Qwen4-35B-A3B-heretic-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-heretic-uncensored-GGUF es la versión cuantizada en formato GGUF del modelo aimeri/Qwen4-35B-A3B-heretic-uncensored, un derivado de la familia Qwen4-35B-A3B de Alibaba en el que se ha aplicado una edición de pesos orientada a eliminar el comportamiento de rechazo (abliteration). El autor, aimeri, parte del build Heretic y le superpone la edición de pesos de OpenUncensored, generando un modelo que responde a peticiones que el original rechazaría.

El modelo mantiene la arquitectura original de Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) y capacidad multimodal image-text-to-text. El repositorio GGUF incluye además un proyector de visión (mmproj) y cabezas de predicción multi-token (MTP) para decodificación especulativa, lo que lo hace apto para despliegue en llama.cpp con aceleración de inferencia.

La relevancia de esta ficha reside en que el modelo está empaquetado para llama.cpp (requiere un build con soporte Qwen4, PR #33626) e incluye cuantizaciones desde Q8_0 hasta IQ2_M con métricas de divergencia (KLD) frente al BF16, lo que permite elegir el equilibrio entre calidad y huella de memoria. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (image-text-to-text) |
| Parámetros totales | 55.518.065.792 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parámetros activos | no disponible (el nombre sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_M; BF16 de referencia (111,1 GB, no subido); sidecars mmproj BF16, MTP Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) según la etiqueta `moe` de la model card, con capacidad multimodal image-text-to-text. Incluye una tabla de embeddings n-gram de 20B parámetros (`per_layer_token_embd`) que, con el modo `--lazy-mode auto` por defecto de llama.cpp, permanece en disco y solo se leen las filas necesarias, por lo que la memoria residente de los pesos es menor que el tamaño del archivo. El repositorio incorpora un proyector de visión (`mmproj-`, 0,9 GB) para imágenes y vídeo, y cabezas de predicción multi-token (`mtp-`) para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable es la edición de pesos para eliminar el comportamiento de rechazo (aplicada por OpenUncensored sobre el build Heretic) y el soporte de decodificación especulativa MTP, con tasas de aceptación medidas del 78 % (1 token borrador) y 58 % (2 tokens borrador) sobre el modelo principal Q4_K_M.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Procesamiento de imágenes y vídeo mediante el proyector de visión (`mmproj`), con pipeline image-text-to-text.
- Razonamiento con modo thinking configurable: `--reasoning off`, `--reasoning-effort low`, `high` (por defecto) o `xhigh`.
- Decodificación especulativa MTP para acelerar la generación.
- Respuestas sin comportamiento de rechazo (modelo abliterated/uncensored): responde a peticiones que el original rechazaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo con el rechazo eliminado frente al original, comparando respuestas en escenarios sensibles dentro de un entorno controlado.
- Generación de código en local: con el archivo Q4_K_M (36,0 GB, 21,9 GB residentes) y decodificación MTP, se puede integrar en un flujo de llama.cpp para autocompletado y generación de tests; las mediciones del autor sobre código Python con tests muestran 1,59× de velocidad frente a sin MTP.
- Asistencia conversacional con contexto multimodal: el proyector de visión permite describir imágenes y vídeo en conversaciones multi-turno, útil para prototipos de análisis de contenido visual.
- Despliegue en estaciones de trabajo con GPU única: el Q4_K_M residente (21,9 GB) más la caché KV cabe en una GPU de 24 GB como la RTX 4090 para contextos moderados, lo que permite servir el modelo sin infraestructura de clúster.
- Generación de texto creativo sin restricciones de contenido: para proyectos editoriales o de ficción que requieran respuestas que el modelo original rechazaría, asumiendo la responsabilidad de uso que advierte el autor.
- Evaluación de cuantizaciones: los archivos con métricas KLD y acuerdo de top-token permiten a un equipo medir el impacto de la cuantización en su propia carga de trabajo antes de fijar un tamaño de despliegue.
- Aceleración de inferencia con MTP: en servicios de generación de texto con H100, la decodificación especulativa con 2 tokens borrador alcanza 1,59× de velocidad en código y explicaciones técnicas, reduciendo el coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente al BF16 y de velocidad con MTP.

| Métrica | Q8_0 | Q6_K | Q5_K_M | Q4_K_M | IQ4_XS | Q3_K_M | IQ2_M |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tamaño (GB) | 59,4 | 51,0 | 40,8 | 36,0 | 31,0 | 29,0 | 24,0 |
| Residentes (GB) | 37,6 | 29,2 | 25,5 | 21,9 | 19,5 | 17,5 | 12,4 |
| KLD medio vs BF16 | 0,0197 | 0,0301 | 0,0458 | 0,0873 | 0,1033 | 0,1905 | 0,4454 |
| Mismo top token | 94,6 % | 92,5 % | 91,5 % | 88,1 % | 86,9 % | 84,0 % | 72,9 % |

KLD y acuerdo de top-token medidos sobre 20 fragmentos de 512 tokens del test de wikitext-2.

| Configuración MTP (modelo principal Q4_K_M) | Tokens borrador | Aceptación | Velocidad vs. sin MTP (relato / código / explicación) |
|---|---:|---:|---:|
| MTP Q8_0 | 1 | 78 % | 1,19× / 1,53× / 1,47× |
| MTP Q8_0 | 2 | 58 % | 1,19× / 1,59× / 1,59× |

Sin MTP, la decodificación en una H100 NVL alcanzó 142 / 137 / 136 tokens/s (relato / código / explicación), con decodificación greedy y thinking desactivado.

## Requisitos de hardware

- VRAM/RAM residente de pesos: desde 12,4 GB (IQ2_M) hasta 37,6 GB (Q8_0); el Q4_K_M requiere 21,9 GB residentes, más la caché KV del contexto.
- La tabla de embeddings n-gram de 20B parámetros (incluida en el tamaño de archivo) queda en disco con `--lazy-mode auto`, por lo que no consume RAM/VRAM completa.
- GPU recomendadas: H100 NVL para las mediciones del autor; A100 40/80 GB para Q5_K_M y superiores con contexto amplio; RTX 4090 (24 GB) para Q4_K_M o inferiores con contexto moderado.
- Cabe en GPU de consumo: sí, con IQ4_XS (19,5 GB residentes) o Q3_K_M (17,5 GB) en tarjetas de 24 GB; IQ2_M (12,4 GB) en tarjetas de 16 GB.
- Opciones de despliegue: llama.cpp (`llama-server`) con build que incluya el PR #33626 (probado con el commit `a4e5552`); el flag `-hf` descarga automáticamente el mmproj y el MTP correspondiente. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Throughput medido: 136-142 tokens/s sin MTP en H100 NVL, una petición a la vez, greedy; hasta 1,59× con MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic-uncensored-GGUF (este) | 55,5B totales (MoE) | no disponible | Apache 2.0 | GGUF | Cuantizaciones con métricas KLD, MTP y visión |
| aimeri/Qwen4-35B-A3B-heretic-uncensored | no disponible | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este repo |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 (según license_link) | no disponible | Modelo original de Alibaba, con rechazo intacto |
| ggml-org/Qwen4-35B-A3B-GGUF | no disponible | no disponible | no disponible | GGUF | Cuantizaciones oficiales de referencia de las que se copia el layout |

## Limitaciones y advertencias

- El modelo tiene eliminado el comportamiento de rechazo: responderá a peticiones dañinas que el original rechaza. El autor declara explícitamente que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingüe.
- Longitud de contexto no disponible; la caché KV se suma a la memoria residente indicada.
- Requiere un build específico de llama.cpp con soporte Qwen4 (PR #33626); versiones anteriores no cargarán los archivos.
- El flag `--reasoning-effort off` no es válido: la plantilla de chat rechaza `reasoning_effort: off` junto con `enable_thinking: true`; para desactivar el razonamiento hay que usar `--reasoning off` o `chat_template_kwargs: {"enable_thinking": false}`.
- Las cuantizaciones bajas pierden fidelidad de forma notable: IQ2_M presenta KLD 0,4454 y solo 72,9 % de acuerdo de top-token, lo que puede degradar tareas de razonamiento y código.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad puede incumplir políticas de plataformas o normativa aplicable según el caso de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic-uncensored-GGUF
- Modelo base (safetensors): https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic-uncensored
- Build Heretic: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic
- Edición de pesos OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Layout de cuantizaciones de referencia: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
