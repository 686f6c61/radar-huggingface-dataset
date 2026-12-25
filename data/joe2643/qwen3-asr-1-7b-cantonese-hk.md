# joe2643/Qwen3-ASR-1.7B-Cantonese-HK

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos especializado en cantonés coloquial de Hong Kong (yue-HK) con mezcla de inglés (code-switching). Lo desarrolla el usuario joe2643 (proyecto Koelony) como un ajuste fino de parámetros completos sobre Qwen/Qwen3-ASR-1.7B (revisión 7278e1e), y se publica bajo licencia Apache-2.0 en Hugging Face.

El modelo resuelve un problema concreto: la transcripción fiable de habla cantonesa de Hong Kong con vocabulario coloquial y alternancia de idiomas, produciendo de forma nativa chino tradicional de Hong Kong (con caracteres como 係, 喺, 嘅, 咗) y manteniendo las palabras en inglés sin traducirlas. Es relevante porque los modelos ASR multilingües genéricos, incluido whisper-large-v3, obtienen tasas de error de carácter (CER) muy superiores en cantonés (20,97%-41,76% en los conjuntos evaluados frente a 2,47%-5,02% de este ajuste).

La versión actual es la v2.1 (2026-11-14), que añade alineación para sesgo de contexto/hotwords y mejora 5 de los 6 benchmarks estándar de cantonés respecto a la v2. Los pesos se distribuyen en formato BF16 de Transformers, con variantes adicionales en GGUF, FP8 y NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (basada en transformer; detalles internos de capas no disponibles) |
| Parametros totales | 2.038.052.480 (~2,04 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF Q4_K_M, Q6_K, Q6_K_H (recomendado), Q8_0 + mmproj; GGUF single-file para transcribe.cpp (Q8_0/Q6_K/Q4_K_M); FP8 W8A8 (compressed-tensors); NVFP4A16 (compressed-tensors) |
| Idiomas soportados | yue (cantonés), zh (chino), en (inglés); salida nativa en chino tradicional de Hong Kong |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, formato Transformers: config.json + model.safetensors); GGUF; compressed-tensors (FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos (full fine-tune, sin adaptador LoRA/PEFT separado) de Qwen/Qwen3-ASR-1.7B, revisión 7278e1e, con 2.038.052.480 parámetros de pesos según los metadatos del Hub. La arquitectura subyacente es la de Qwen3-ASR, un modelo de reconocimiento del habla de la familia Qwen3; la model card no detalla el número de capas, la dimensión oculta ni la composición exacta del codificador de audio. El entrenamiento se orientó a cantonés coloquial de Hong Kong (yue-HK) con alternancia de códigos con inglés, y el modelo admite sesgo de contexto/vocabulario (hotword biasing) mediante prompts de glosario.

La v2.1 incorpora alineación específica para el sesgo de contexto, lo que redujo el CER en el escenario de enunciado corto con glosario largo de 21,88% (v2) a 7,19% (v2.1), con un 0,0% de "prompt parroting" (el modelo repite indebidamente el glosario). En la sonda de entidades de Hong Kong (entity_probe_v1, 220 enunciados, 271 menciones, 20 distractores por enunciado), la v2.1 alcanza un recall de entidades de 94,83% (frente a 89,67% de la v2), una tasa de corrección del 53,57% (15/28) y una tasa de falsa copia de distractores del 0,00% (0/4.400). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en cantonés de Hong Kong, chino e inglés, con especial énfasis en cantonés coloquial.
- Salida nativa en chino tradicional de Hong Kong con caracteres coloquiales (係, 喺, 嘅, 咗, 㗎, 閂) y preservación de palabras en inglés sin traducir.
- Manejo de code-switching cantonés-inglés (evaluado en el conjunto MCE).
- Sesgo de contexto y vocabulario (hotword/domain-vocabulary biasing): permite aportar glosarios de términos para favorecer su transcripción.
- Compatibilidad con el pipeline automatic-speech-recognition de Hugging Face (librería transformers) y con qwen-asr, vLLM, llama.cpp (llama-server), Munia y transcribe.cpp.
- Integración con ComfyUI-Drama3 mediante el layout específico incluido en el subdirectorio comfyui/.
- Salida controlada de porcentaje de chino simplificado: 0,20% en la suite de prueba, frente a la salida eminentemente simplificada del modelo base.
- No se documentan capacidades de visión, audio generativo, tool calling o razonamiento agéntico; el pipeline es exclusivamente ASR.

## Casos de uso

- Transcripción de contenido audiovisual en cantonés de Hong Kong: subtitulado de vídeos de YouTube, entrevistas y podcasts con habla coloquial, aprovechando el CER de 10,05%-18,47% en la suite de test T1 (1.292 segmentos) y la preservación de términos en inglés.
- Atención al cliente en centros de contacto de Hong Kong: conversión a texto de llamadas en cantonés con mezcla de inglés, con glosarios de nombres de productos y entidades para reducir errores en marcas y terminología (reducción de CER de 21,88% a 7,19% en enunciados cortos con glosario largo).
- Actas de sesiones legislativas y administrativas: transcripción del corpus LegCo (Consejo Legislativo de Hong Kong) con CER de 7,16%, adecuado para documentación institucional en chino tradicional.
- Reconocimiento de entidades y vocabulario específico (nombres propios, lugares, organizaciones): mediante hotword biasing, con un recall de entidades del 94,83% en la sonda entity_probe_v1 y 0% de falsa copia de distractores.
- Despliegue en local en macOS o entornos sin GPU: para ello está la variante GGUF con transcribe.cpp/Hex (single-file GGUF) y llama.cpp (llama-server), que permite transcripción offline en ordenadores personales.
- Automatización de flujos en ComfyUI: uso del layout ComfyUI-Drama3 (subdirectorio comfyui/) con el cargador nativo de Qwen3-ASR para pipelines de procesamiento de audio en estudios de creación de contenido.
- Servicios de transcripción con vLLM a escala: mediante las variantes FP8 W8A8 o NVFP4A16 (compressed-tensors), para maximizar el espacio de caché KV y el rendimiento en servidores.
- Adaptación a dominios concretos: al ser un ajuste fino completo con pesos BF16 en Transformers, sirve de punto de partida para nuevos ajustes en jergas o dominios específicos de Hong Kong.

## Benchmarks y rendimiento

CER (Character Error Rate), decodificación greedy, BF16 en Transformers. La fila "v2.1 (this)" es la versión actual.

| Conjunto de prueba | Qwen3-ASR-1.7B base | v1 | v2 | v2.1 (este) | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (yue_hant_hk) | 4,20% | 4,00% | 3,95% | 3,89% | 20,97% |
| Common Voice yue | 5,46% | 3,80% | 3,86% | 3,94% | 36,44% |
| Common Voice 23 zh-HK | 7,65% | 5,18% | 5,09% | 5,02% | 41,76% |
| MDCC | 4,25% | 2,53% | 2,49% | 2,47% | 34,52% |
| LegCo (Consejo Legislativo de HK) | 7,22% | 7,17% | 7,16% | 7,16% | 32,15% |
| MCE (code-switching cantonés-inglés) | 11,74% | 5,61% | 5,62% | 5,52% | 24,00% |

Suite de YouTube held-out (T1, 1.292 segmentos), métrica MER neutral al guion L1_PURE_NEUTRAL (normaliza variante pura de Hong Kong y aplica t2s uniforme, manteniendo errores léxicos como 的/嘅 y 是/係):

| Arm (BF16, language="Cantonese") | T1 Pooled (1.292) | legacy (279) | jimpae (431) | unseen (582) | code_switch | EN Word Recall | Simplified % |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-ASR-1.7B base | 14,28% | 12,26% | 19,80% | 12,25% | 14,95% | 63,53% | (simplificado) |
| v2.1 (este) | 12,33% | 10,05% | 18,47% | 10,09% | 12,66% | 76,22% | 0,20% |

Benchmark de sesgo de contexto/hotwords (suite de 210 clips, 70 por condición):

| Condición | CER v2 | CER v2.1 | Prompt parroting v2.1 |
|---|---:|---:|---:|
| Short command + long glossary (short_long_prompt) | 21,88% | 7,19% | 0,0% |
| Homophone / domain target hit (hit_homo) | 7,50% | 6,54% | 0,0% |
| Pure distractor glossary (pure_distractor) | 10,14% | 10,02% | 0,0% |

Sonda de entidades de Hong Kong (entity_probe_v1: 220 enunciados, 271 menciones, 20 distractores por enunciado): recall de entidades 89,67% -> 94,83%, fix-rate 53,57% (15/28), break-rate 0,41%, falsa copia de distractores 0,00% (0/4.400).

## Requisitos de hardware

- VRAM estimada: en BF16, unos 4-5 GB de pesos (2,038 mil millones de parámetros a 2 bytes por parámetro) más memoria para el codificador de audio y caché de activaciones; el tamaño del repo (20,4 GB) no es representativo del uso en inferencia porque incluye formatos y archivos de ComfyUI.
- En cuantización GGUF Q6_K_H o Q8_0, la huella baja a aproximadamente 2-3 GB; GGUF Q4_K_M, a aproximadamente 1,5-2 GB.
- En FP8 W8A8 y NVFP4A16 (compressed-tensors), alrededor de 2 GB y 1-1,5 GB respectivamente, con más margen para la caché KV.
- GPU recomendadas: no se indican en la información disponible; por tamaño, el modelo cabe en GPU de consumo con 8-16 GB (por ejemplo, RTX 3060/4060 de 8-12 GB, RTX 4090) y en GPU de servidor (A100, H100) sobradamente.
- Opciones de despliegue: transformers y qwen-asr (formato BF16 principal), vLLM (BF16, FP8, NVFP4), llama.cpp/llama-server y Munia (GGUF con mmproj), transcribe.cpp/Hex en macOS (GGUF single-file), ComfyUI-Drama3 (subdirectorio comfyui/).
- Latencia y throughput: no se han publicado métricas de latencia ni de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER cantonés (MDCC / FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK v2.1 | 2,04 B | no disponible | 2,47% / 3,89% | Apache-2.0 | Hugging Face (BF16, GGUF, FP8, NVFP4) |
| Qwen3-ASR-1.7B (base) | 1,7 B (nominal) | no disponible | 4,25% / 4,20% | no disponible en esta ficha | Hugging Face |
| whisper-large-v3 | no disponible | no disponible | 34,52% / 20,97% | MIT (según el proyecto Whisper; no verificado en esta ficha) | Hugging Face / OpenAI |

El ajuste especializado reduce el CER en MDCC de 4,25% (base) a 2,47% y de 11,74% a 5,52% en code-switching MCE, y mejora el recall de palabras en inglés del 63,53% al 76,22% en la suite T1.

## Limitaciones y advertencias

- Es un modelo especializado en cantonés de Hong Kong; su rendimiento fuera de yue-HK, zh y en no se documenta y probablemente sea menor que el de modelos multilingües generales.
- Riesgo de alucinación y de repetición de prompts: el autor mide "prompt parroting" precisamente porque fue un problema en la v2; en la v2.1 es 0,0% en la suite de evaluación, pero puede reaparecer con glosarios mal construidos.
- El rendimiento en la suite T1 depende de la métrica L1_PURE_NEUTRAL; parte de la mejora respecto al base proviene de la normalización a chino tradicional (0,20% de simplificado frente a la salida en simplificado del base), no solo de errores léxicos reales.
- Riesgo de sesgo en la evaluación: los conjuntos de prueba son mayoritariamente de Hong Kong y pueden no representar acentos, jerga o registros de otros hablantes de cantonés (Guangdong, Macao, diáspora).
- Licencia Apache-2.0: permite uso comercial con atribución; no obstante, los datos de audio no se redistribuyen y la responsabilidad sobre la privacidad de las transcripciones recae en el usuario.
- No se documenta la longitud máxima de audio soportada ni la ventana de contexto del decodificador; las transcripciones de audio muy largo requieren segmentación externa.
- Los pesos BF16 requieren transformers; el uso en producción a escala exige vLLM o las variantes cuantizadas, con una posible pérdida de precisión (no medida en la información disponible en FP8/NVFP4/GGUF).
- El repositorio pesa 20,4 GB porque incluye múltiples formatos y el layout de ComfyUI; para bajar solo los pesos BF16 conviene seleccionar archivos concretos.

## Enlaces

- Hugging Face: https://huggingface.co/joe2643/Qwen3-ASR-1.7B-Cantonese-HK
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Demo en vivo: https://demo.koelony.com
- Página del proyecto: https://koelony.com/asr/
- GitHub (código, cliente y scripts de evaluación): https://github.com/koelony/qwen3-asr-cantonese-hk
- Repositorio GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Repositorio FP8: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-FP8
- Repositorio NVFP4: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-NVFP4
- ComfyUI-Drama3: https://github.com/PedroMarinhoDev/ComfyUI-Drama3
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Revisión v2 (5c1df898): https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK/tree/5c1df898
