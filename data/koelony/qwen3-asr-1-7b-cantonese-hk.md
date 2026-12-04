# koelony/Qwen3-ASR-1.7B-Cantonese-HK

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK es un ajuste fino de parametros completos (full fine-tune) del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B, desarrollado por el usuario koelony. Su objetivo es especializar el modelo base en cantonés coloquial de Hong Kong (yue-HK) con alternancia de codigo (code-switching) con ingles, un escenario muy frecuente en la vida real de la region y que los modelos genericos suelen resolver mal.

El modelo nativo emite caracteres tradicionales de Hong Kong, incluyendo caracteres coloquiales como 係, 喺, 嘅, 咗, 㗎 o 閂, y mantiene las palabras en ingles en ingles. Ademas incorpora soporte de sesgo de vocabulario por contexto (hotword biasing), lo que permite mejorar el reconocimiento de entidades y terminos de dominio mediante un glosario en el prompt.

La version actual es v2.1 (2026-11-14), que anade alineamiento de biasing por contexto y mejora cinco de las seis pruebas estandar de cantonés respecto a la v2. El modelo cuenta con 2.038.052.480 parametros y se distribuye bajo licencia Apache 2.0, con pesos BF16 en formato Transformers y variantes GGUF, FP8 y NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo base Qwen/Qwen3-ASR-1.7B, revision 7278e1e) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original), GGUF Q4_K_M / Q6_K / Q6_K_H (recomendada) / Q8_0, FP8 W8A8, NVFP4A16 |
| Idiomas soportados | yue (cantonés), zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers BF16), GGUF, FP8 compressed-tensors, NVFP4 compressed-tensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-1.7B, un modelo de reconocimiento automatico del habla de la familia Qwen3, y se ha sometido a un ajuste fino de parametros completos (no hay adaptador LoRA ni PEFT separado). El repositorio principal contiene los pesos BF16 originales en formato Hugging Face Transformers (config.json + model.safetensors). El ajuste se orienta a cantonés coloquial de Hong Kong con alternancia de codigo con ingles, y anade alineamiento de biasing por contexto y vocabulario de dominio.

La version v2.1 introduce el alineamiento de biasing por contexto, que reduce el CER en el escenario de comando corto con glosario largo del 21,88% al 7,19% con un 0,0% de "prompt parroting" (repeticion del prompt). Ademas, en una prueba de entidades de Hong Kong (entity_probe_v1) mejora el recall de entidades del 89,67% al 94,83% con una tasa de correccion del 53,57% y una tasa de ruptura del 0,41%, sin copias falsas de distractores (0 de 4.400). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se empleo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) en cantonés coloquial de Hong Kong (yue-HK).
- Transcripcion con salida nativa en chino tradicional de Hong Kong, incluyendo caracteres coloquiales (係, 喺, 嘅, 咗, 㗎, 閂).
- Manejo de alternancia de codigo (code-switching) cantonés-ingles, manteniendo las palabras en ingles en ingles.
- Soporte de sesgo de vocabulario por contexto (context / hotword vocabulary biasing) mediante glosario en el prompt.
- Capacidad multilingue limitada a yue, zh y en.
- Integracion con ComfyUI mediante el layout ComfyUI-Drama3 (carpeta comfyui/).
- Compatibilidad con vLLM, llama.cpp (llama-server), Munia, transcribe.cpp y Hex (macOS).
- No se documentan en la informacion disponible capacidades de vision, audio generativo, tool calling ni agentes multi-paso.

## Casos de uso

- Transcripcion de reuniones y actas en Hong Kong: el modelo puede transcribir conversaciones coloquiales en cantonés con salida en caracteres tradicionales, adecuado para equipos que documentan en chino de Hong Kong y necesitan conservar el registro oral.
- Subtitulado de contenido audiovisual: util para generar subtitulos de videos de YouTube u otras plataformas donde los hablantes alternan cantonés e ingles, manteniendo los terminos en ingles sin traducir.
- Atencion al cliente en centros de llamadas de Hong Kong: permite transcribir llamadas con mezcla de cantonés e ingles y aplicar biasing de vocabulario para nombres de productos o entidades de la empresa.
- Dominios especializados con glosario: el biasing por contexto es adecuado para transcripcion legal, medica o financiera donde aparecen terminos de dominio poco frecuentes; el benchmark muestra un CER del 7,19% en comandos cortos con glosario largo.
- Integracion en ComfyUI: para flujos de trabajo creativos que requieren transcripcion de audio en cantonés dentro de la interfaz ComfyUI-Drama3.
- Despliegue en produccion con vLLM: las variantes FP8 y NVFP4 permiten servir el modelo con mayor espacio de cache KV y menor latencia en GPU, adecuado para APIs de transcripcion.
- Ejecucion local en macOS o equipos sin GPU dedicada: la variante GGUF Q6_K_H (recomendada) o Q4_K_M permite usar llama.cpp o transcribe.cpp en equipos de escritorio.

## Benchmarks y rendimiento

Resultados de Character Error Rate (CER) en modo greedy con BF16 y transformers:

| Conjunto de prueba | Qwen3-ASR-1.7B base | v1 | v2 | v2.1 (este) | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (yue_hant_hk) | 4,20% | 4,00% | 3,95% | 3,89% | 20,97% |
| Common Voice yue | 5,46% | 3,80% | 3,86% | 3,94% | 36,44% |
| Common Voice 23 zh-HK | 7,65% | 5,18% | 5,09% | 5,02% | 41,76% |
| MDCC | 4,25% | 2,53% | 2,49% | 2,47% | 34,52% |
| LegCo (Consejo Legislativo de HK) | 7,22% | 7,17% | 7,16% | 7,16% | 32,15% |
| MCE (code-switching cantonés-ingles) | 11,74% | 5,61% | 5,62% | 5,52% | 24,00% |

Suite de prueba en YouTube (T1, 1.292 segmentos, MER neutral al sistema de escritura):

| Variante (BF16, language="Cantonese") | T1 agrupado | legacy (279) | jimpae (431) | unseen (582) | code_switch | Recall de palabras en ingles | % simplificado |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-ASR-1.7B base | 14,28% | 12,26% | 19,80% | 12,25% | 14,95% | 63,53% | simplificado |
| v2.1 (este) | 12,33% | 10,05% | 18,47% | 10,09% | 12,66% | 76,22% | 0,20% |

Benchmark de biasing por contexto y vocabulario (210 clips):

| Condicion (70 clips cada una) | CER v2 | CER v2.1 | Prompt parroting v2.1 |
|---|---:|---:|---:|
| Comando corto + glosario largo | 21,88% | 7,19% | 0,0% |
| Homofono / objetivo de dominio | 7,50% | 6,54% | 0,0% |
| Glosario solo de distractores | 10,14% | 10,02% | 0,0% |

Prueba de entidades de Hong Kong (entity_probe_v1, 220 enunciados, 271 menciones, 20 distractores por enunciado): recall de entidades del 89,67% al 94,83%, tasa de correccion del 53,57% (15 de 28), tasa de ruptura del 0,41% y copia falsa de distractores del 0,00% (0 de 4.400).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4 GB solo para pesos (2.038 millones de parametros), mas el coste del cache KV y del procesamiento de audio.
- Variante FP8 W8A8: reduce el uso de memoria de pesos a la mitad y libera espacio de cache KV en vLLM.
- Variante NVFP4A16: la mas pequena y rapida en vLLM.
- GPU recomendadas: A100, H100 para despliegues de produccion con vLLM; RTX 4090 para inferencia en BF16 o FP8 en un solo equipo.
- Cabe en GPU de consumo: si, dado el tamano de 1,7B parametros; una RTX 4090 o similar es suficiente en BF16, y GPUs con menos VRAM pueden usar GGUF Q4_K_M o Q6_K_H.
- Opciones de despliegue: transformers, qwen-asr, vLLM (FP8/NVFP4), llama.cpp (llama-server) con GGUF, Munia, transcribe.cpp y Hex en macOS, ComfyUI-Drama3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en yue (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK v2.1 | 2.038.052.480 | no disponible | 3,89% FLEURS / 5,52% MCE | apache-2.0 | Hugging Face (BF16, GGUF, FP8, NVFP4) |
| Qwen3-ASR-1.7B (base) | no disponible | no disponible | 4,20% FLEURS / 11,74% MCE | no disponible | Hugging Face |
| whisper-large-v3 | no disponible | no disponible | 20,97% FLEURS / 24,00% MCE | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en cantonés de Hong Kong y alternancia con ingles; su rendimiento en otros dialectos del chino o en otros idiomas no esta documentado.
- La salida nativa es en chino tradicional de Hong Kong; los pipelines que esperen chino simplificado necesitaran conversion (OpenCC t2s), que puede introducir artefactos.
- Riesgo de alucinacion y de "prompt parroting" en el biasing por contexto: aunque la v2.1 reporta 0,0% en las pruebas, el uso de glosarios mal disenados puede degradar el reconocimiento.
- El CER en LegCo (7,16%) es el mas alto de la suite, lo que sugiere margen de mejora en discurso formal o parlamentario.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3-ASR-1.7B y de los datasets de evaluacion utilizados.
- No se dispone de informacion sobre sesgos demograficos, acentos regionales o robustez ante ruido de fondo.
- La informacion sobre contexto maximo, tokens de entrenamiento y composicion del dataset no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Variante GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Variante FP8: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-FP8
- Variante NVFP4: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-NVFP4
- Repositorio GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- ComfyUI-Drama3: https://github.com/PedroMarinhoDev/ComfyUI-Drama3
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Revision v2: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK/tree/5c1df898
