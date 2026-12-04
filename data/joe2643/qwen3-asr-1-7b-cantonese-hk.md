# joe2643/Qwen3-ASR-1.7B-Cantonese-HK

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK es un ajuste fino de parametros completos del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B, desarrollado por el usuario joe2643 bajo el paraguas del proyecto Koelony. Su objetivo es especializar el ASR base de Qwen en cantonés coloquial de Hong Kong (yue-HK) con conmutacion de codigo con ingles, un escenario que los modelos multilingues genericos cubren con tasas de error muy superiores. El modelo resuelve el problema de la transcripcion fiel del cantonés hablado, incluyendo caracteres coloquiales propios del cantonés escrito de Hong Kong y la preservacion de terminos en ingles dentro de una misma frase.

La relevancia actual del modelo radica en que reduce el Character Error Rate (CER) de forma drastica frente a alternativas como whisper-large-v3 en todos los conjuntos de evaluacion publicados (por ejemplo, 3,89 % frente a 20,97 % en FLEURS yue_hant_hk, o 5,52 % frente a 24,00 % en el conjunto de conmutacion de codigo MCE). Ademas incorpora sesgo por contexto y vocabulario de palabras clave (hotword biasing), lo que permite adaptar la transcripcion a glossarios de dominio sin reentrenar.

El modelo tiene 2.038.052.480 parametros (aproximadamente 2,04 mil millones), se distribuye en BF16 con pesos safetensors en formato Transformers, y cuenta con variantes GGUF, FP8 y NVFP4 publicadas por el mismo autor. La version actual es la v2.1, fechada el 14 de noviembre de 2026, que mejora a la v2 en cinco de los seis benchmarks estandar de cantonés y anade la alineacion del sesgo por contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR; arquitectura de ASR de Qwen3, sin detalle en la informacion proporcionada) |
| Parametros totales | 2.038.052.480 (aproximadamente 2,04 mil millones) |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF Q4_K_M, Q6_K, Q6_K_H (recomendada), Q8_0 con mmproj; GGUF de fichero unico en transcribe-cpp (Q8_0, Q6_K, Q4_K_M sin mmproj); FP8 W8A8; NVFP4A16 |
| Idiomas soportados | yue (cantonés, yue-HK), zh (chino), en (ingles); especializado en conmutacion de codigo cantonés-ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, Transformers); GGUF; FP8 y NVFP4 en compressed-tensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos (full fine-tune) del checkpoint Qwen/Qwen3-ASR-1.7B en la revision 7278e1e. Al ser un ajuste completo, no existe adaptador LoRA ni PEFT separado: los pesos publicados son los del modelo final. El autor no detalla en la informacion disponible la composicion exacta del dataset de ajuste, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; unicamente se especifica que el entrenamiento se orienta a cantonés coloquial de Hong Kong con conmutacion de codigo con ingles.

La innovacion tecnica destacable es el soporte de sesgo por contexto y vocabulario de palabras clave (context / hotword vocabulary biasing), alineado en la version v2.1. Segun los datos del autor, esta alineacion reduce el CER en el escenario de comando corto con glossario largo del 21,88 % al 7,19 %, con un 0,0 % de parroting del prompt (el modelo no copia literalmente el glossario en la salida). En la sonda de entidades de Hong Kong (entity_probe_v1, 220 enunciados y 271 menciones con 20 distractores por enunciado), la v2.1 alcanza una recuperacion de entidades del 94,83 % (frente al 89,67 % de la v2), con una tasa de correccion del 53,57 % (15 de 28), una tasa de ruptura del 0,41 % y un 0,00 % de falsa copia de distractores (0 de 4.400).

El modelo emite de forma nativa chino tradicional de Hong Kong con caracteres coloquiales (係, 喺, 嘅, 咗, 㗎, 閂) y conserva las palabras en ingles en ingles. Antes de puntuar los benchmarks estandar, el texto se convierte a simplificado (OpenCC t2s), se normalizan los numeros y se eliminan los espacios, forzando el idioma a cantonés.

## Capacidades

- Reconocimiento automatico del habla (ASR) especializado en cantonés de Hong Kong, con salida en chino tradicional y caracteres coloquiales propios del cantonés escrito.
- Conmutacion de codigo cantonés-ingles: mantiene los terminos en ingles dentro de la transcripcion sin traducirlos.
- Sesgo por contexto y vocabulario de palabras clave (hotword biasing) para adaptar la transcripcion a glossarios de dominio, nombres propios y entidades de Hong Kong.
- Salida en chino tradicional de Hong Kong de forma nativa, con porcentaje de simplificado del 0,20 % en el conjunto de prueba T1.
- Capacidad multilingue limitada a yue, zh y en segun la model card.
- Integracion con ComfyUI mediante el layout ComfyUI-Drama3 (carpeta comfyui/ del repo).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio mas alla del propio ASR.

## Casos de uso

- Transcripcion de reuniones y actas legislativas en Hong Kong: el modelo obtiene un CER del 7,16 % en el conjunto LegCo (Consejo Legislativo de Hong Kong), lo que lo hace adecuado para generar actas y transcripciones de sesiones parlamentarias con terminologia institucional y nombres propios.
- Subtitulado de contenido de YouTube y creadores de contenido: el conjunto de prueba T1 (1.292 segmentos de YouTube) muestra un MER agrupado del 12,33 % y una recuperacion de palabras en ingles del 76,22 %, adecuado para subtitulado automatico de videos con habla coloquial y mezcla de ingles.
- Atencion al cliente en centros de contacto de Hong Kong: la conmutacion de codigo cantonés-ingles y el sesgo por contexto permiten transcribir conversaciones donde el cliente alterna idiomas y menciona nombres de productos o entidades locales.
- Dictado y transcripcion de comandos cortos con glossarios de dominio: la mejora de la v2.1 en el escenario short_long_prompt (CER del 7,19 % con 0,0 % de parroting) lo hace util para asistentes de voz que deben reconocer terminos especificos de un sector sin copiar el glossario en la salida.
- Investigacion linguistica y corpus de cantonés: la salida nativa en caracteres coloquiales (係, 喺, 嘅, 咗, 㗎, 閂) facilita la construccion de corpus anotados de cantonés escrito de Hong Kong.
- Despliegue en produccion con llama.cpp o vLLM: las variantes GGUF Q6_K_H, FP8 y NVFP4 permiten servir el modelo en infraestructura con distintos presupuestos de memoria y latencia, incluyendo entornos de escritorio mediante transcribe.cpp o Hex en macOS.
- Integracion en flujos de ComfyUI-Drama3 para generacion de video o audio con transcripcion nativa de cantonés.

## Benchmarks y rendimiento

Character Error Rate (CER) en modo greedy con BF16 y transformers:

| Conjunto de prueba | Qwen3-ASR-1.7B original | v1 | v2 | v2.1 (actual) | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (yue_hant_hk) | 4,20 % | 4,00 % | 3,95 % | 3,89 % | 20,97 % |
| Common Voice yue | 5,46 % | 3,80 % | 3,86 % | 3,94 % | 36,44 % |
| Common Voice 23 zh-HK | 7,65 % | 5,18 % | 5,09 % | 5,02 % | 41,76 % |
| MDCC | 4,25 % | 2,53 % | 2,49 % | 2,47 % | 34,52 % |
| LegCo | 7,22 % | 7,17 % | 7,16 % | 7,16 % | 32,15 % |
| MCE (conmutacion cantonés-ingles) | 11,74 % | 5,61 % | 5,62 % | 5,52 % | 24,00 % |

Suite de prueba de YouTube retenida (T1, 1.292 segmentos, MER neutral respecto al sistema de escritura, L1_PURE_NEUTRAL):

| Variante (BF16, language="Cantonese") | T1 agrupado (1.292) | legacy (279) | jimpae (431) | unseen (582) | code_switch | Recuperacion de palabras EN | Porcentaje simplificado |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-ASR-1.7B original | 14,28 % | 12,26 % | 19,80 % | 12,25 % | 14,95 % | 63,53 % | (simplificado) |
| v2.1 (actual) | 12,33 % | 10,05 % | 18,47 % | 10,09 % | 12,66 % | 76,22 % | 0,20 % |

Benchmark de sesgo por contexto y vocabulario (suite de 210 clips, 70 por condicion):

| Condicion | CER v2 | CER v2.1 | Parroting del prompt v2.1 |
|---|---:|---:|---:|
| Comando corto con glossario largo (short_long_prompt) | 21,88 % | 7,19 % | 0,0 % |
| Acierto de homofono o dominio (hit_homo) | 7,50 % | 6,54 % | 0,0 % |
| Glossario de distractores puro (pure_distractor) | 10,14 % | 10,02 % | 0,0 % |

Sonda de entidades de Hong Kong (entity_probe_v1: 220 enunciados, 271 menciones, 20 distractores por enunciado): la v2.1 en BF16 alcanza una recuperacion de entidades del 94,83 % (frente al 89,67 % de la v2), una tasa de correccion del 53,57 % (15 de 28), una tasa de ruptura del 0,41 % y un 0,00 % de falsa copia de distractores (0 de 4.400).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB solo para pesos (2,04 mil millones de parametros a 2 bytes), mas la memoria del codificador de audio, el KV-cache y el overhead del runtime; en la practica se recomienda reservar entre 6 y 8 GB para BF16.
- En cuantizacion GGUF Q6_K_H (recomendada por el autor): aproximadamente 1,5 a 2 GB de pesos, con margen para contexto y mmproj; en Q4_K_M baja de 1,5 GB.
- FP8 W8A8 y NVFP4A16: reducen el espacio de pesos y liberan KV-cache, pensados para vLLM.
- GPU recomendadas: A100 o H100 para despliegues de produccion con vLLM y alto throughput; RTX 4090 y RTX 3090 para inferencia en BF16 o FP8 con holgura; GPUs consumer de gama media (RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB) suficientes en GGUF Q6_K_H o Q4_K_M.
- Cabe en GPU consumer: si, en todas las cuantizaciones GGUF y en BF16 en tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers y qwen-asr (BF16); vLLM (BF16, FP8, NVFP4); llama.cpp con llama-server (GGUF); transcribe.cpp y Hex en macOS (GGUF de fichero unico); ComfyUI-Drama3 (layout comfyui/); Munia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en FLEURS yue_hant_hk | CER en MCE (code-switching) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK v2.1 | 2,04 mil millones | no disponible | 3,89 % | 5,52 % | Apache 2.0 | Hugging Face (BF16, GGUF, FP8, NVFP4) |
| Qwen3-ASR-1.7B original | 2,04 mil millones | no disponible | 4,20 % | 11,74 % | no disponible | Hugging Face |
| whisper-large-v3 | no disponible | no disponible | 20,97 % | 24,00 % | no disponible | Hugging Face |

El modelo supera al Qwen3-ASR-1.7B original en todos los conjuntos de prueba publicados y reduce el CER de whisper-large-v3 en un orden de magnitud en los conjuntos de cantonés evaluados. No se dispone de datos de otros modelos ASR especializados en cantonés en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en cantonés de Hong Kong (yue-HK) con conmutacion de codigo con ingles; su rendimiento fuera de ese dominio linguistico no esta documentado y no debe asumirse.
- La model card indica que solo se evaluaron habla en cantonés y cantonés-ingles; no hay datos de rendimiento en mandarin puro, otros dialectos chinos ni otras lenguas.
- Riesgo de alucinacion y de sustitucion de palabras no documentado de forma explicita; la sonda de entidades reporta un 0,00 % de falsa copia de distractores, pero no se detalla el comportamiento en audio con ruido, solapamiento de hablantes o acentos no nativos.
- El sesgo por contexto y vocabulario puede inducir a errores si el glossario contiene terminos homofonos o distractores; el autor reporta un CER del 10,02 % en el escenario pure_distractor.
- La evaluacion estandar convierte la salida a simplificado (OpenCC t2s) y normaliza numeros y espacios antes de puntuar; los CER publicados no reflejan directamente la fidelidad al sistema de escritura tradicional en todos los casos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-ASR-1.7B, cuya licencia no se detalla en la informacion disponible.
- La version actual es la v2.1; las revisiones v1 (399c5ef) y v2 (5c1df898) estan disponibles pero son inferiores en los benchmarks publicados.
- No se documentan limitaciones de longitud de contexto ni de duracion maxima de audio en la informacion proporcionada.

## Enlaces

- Hugging Face (repo principal, BF16): https://huggingface.co/joe2643/Qwen3-ASR-1.7B-Cantonese-HK
- Hugging Face (repositorio del autor en la organizacion koelony): https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Variante GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Variante FP8: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-FP8
- Variante NVFP4: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- Sitio del autor: https://koelony.com
- ComfyUI-Drama3: https://github.com/PedroMarinhoDev/ComfyUI-Drama3
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Apoyo al autor: https://buymeacoffee.com/joe2643
