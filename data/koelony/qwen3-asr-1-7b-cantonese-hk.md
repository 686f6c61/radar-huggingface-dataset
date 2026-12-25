# koelony/Qwen3-ASR-1.7B-Cantonese-HK

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos especializado en cantonés coloquial de Hong Kong (`yue-HK`) con mezcla de inglés (code-switching), desarrollado por el usuario koelony (joe2643) como fine-tune completo de `Qwen/Qwen3-ASR-1.7B` (revisión `7278e1e`). Resuelve un problema concreto: los modelos ASR generalistas transcriben mal el cantonés hablado y mezclan caracteres simplificados, mientras que este modelo emite de forma nativa chino tradicional de Hong Kong con caracteres coloquiales (`係`, `喺`, `嘅`, `咗`, `㗎`, `閂`) y conserva las palabras en inglés en inglés.

El modelo tiene 2.038.052.480 parámetros de pesos completos y se distribuye en formato safetensors BF16 para Transformers, con variantes adicionales en GGUF, FP8 y NVFP4. La versión actual v2.1 (14 de noviembre de 2026) añade alineación para sesgo de vocabulario contextual (hotwords), reduciendo el CER en el escenario de enunciado corto con glosario largo del 21,88 % al 7,19 % con un 0 % de "parroting" del prompt.

Es relevante ahora porque ofrece una alternativa Apache 2.0, desplegable localmente y compatible con llama.cpp, vLLM y ComfyUI, para transcripción de cantonés de Hong Kong con code-switching, un nicho escasamente cubierto por Whisper y por los modelos ASR multilingües genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la familia Qwen3-ASR, tipo speech-to-text; el repo no detalla la arquitectura interna) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo), GGUF Q4_K_M / Q6_K / Q6_K_H / Q8_0 + mmproj, GGUF single-file en transcribe-cpp (Q8_0 / Q6_K / Q4_K_M), FP8 W8A8 (compressed-tensors), NVFP4A16 (compressed-tensors) |
| Idiomas soportados | yue (cantonés, yue-HK), zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, formato Transformers); GGUF; FP8; NVFP4 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base: se indica únicamente que pertenece a la familia Qwen3-ASR y que la tarea es `automatic-speech-recognition`, con pesos en formato Transformers (`config.json` + `model.safetensors`). Se trata de un fine-tune de parámetros completos (full fine-tune) sobre `Qwen/Qwen3-ASR-1.7B`, revisión `7278e1e`, por lo que no existe adaptador LoRA/PEFT separado.

El entrenamiento se orientó a cantonés coloquial de Hong Kong con code-switching inglés-cantonés y a la alineación con sesgo de vocabulario contextual (context/hotword biasing). La versión v2.1 (2026-11-14) introduce esa alineación de biasing y mejora 5 de los 6 benchmarks estándar de cantonés respecto a v2 (revisión `5c1df898`); v1 corresponde a la revisión `399c5ef`. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Transcripción de voz a texto en cantonés de Hong Kong (`yue-HK`), chino y inglés.
- Manejo nativo de code-switching cantonés-inglés, manteniendo las palabras inglesas en inglés.
- Salida en chino tradicional de Hong Kong con caracteres coloquiales (`係`, `喺`, `嘅`, `咗`, `㗎`, `閂`).
- Sesgo de vocabulario contextual (context/hotword biasing) para dominios y entidades específicas, con 0,0 % de "parroting" del prompt en la suite de evaluación de 210 clips.
- Compatibilidad con el pipeline `automatic-speech-recognition` de Transformers y con `qwen-asr`.
- Integración con vLLM (BF16, FP8, NVFP4) y con llama.cpp (`llama-server`) mediante GGUF; también con Munia y transcribe.cpp / Hex en macOS.
- Carga nativa en ComfyUI-Drama3 mediante el directorio `comfyui/`.
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción de contenido de YouTube en cantonés de Hong Kong: el modelo está evaluado sobre un conjunto held-out de 1.292 segmentos de YouTube (MER agregado del 12,33 % frente al 14,28 % del modelo base), lo que lo hace adecuado para subtitulado automático de vídeos con habla coloquial y mezcla de inglés.
- Actas de organismos públicos: el conjunto LegCo (Consejo Legislativo de Hong Kong) obtiene un CER del 7,16 %, con lo que el modelo sirve para transcribir sesiones parlamentarias y reuniones oficiales con terminología institucional.
- Atención al cliente en comercios y servicios de Hong Kong: la ventana de sesgo de vocabulario permite fijar nombres de producto, direcciones y entidades, reduciendo el CER del 21,88 % al 7,19 % en el escenario de enunciado corto con glosario largo.
- Subtitulado y doblaje en ComfyUI: la carpeta `comfyui/` y el cargador nativo de Qwen3-ASR en ComfyUI-Drama3 permiten integrar la transcripción en flujos de postproducción de vídeo.
- Despliegue local en macOS o equipos de consumo: las variantes GGUF de transcribe.cpp (un solo archivo, Q8_0 / Q6_K / Q4_K_M) permiten transcribir sin GPU, útil para periodistas o archivos con material sensible que no puede salir a la nube.
- Procesamiento a gran escala en servidor: la variante NVFP4A16 o FP8 con vLLM reduce los requisitos de memoria y permite más espacio de caché KV, adecuado para colas de transcripción por lotes (por ejemplo, archivo de radio o pódcast).
- Investigación en ASR cantonés: al ser un full fine-tune con pesos BF16 y licencia Apache 2.0, sirve como punto de partida para nuevos ajustes o para comparativas reproducibles de code-switching.

## Benchmarks y rendimiento

Resultados de Character Error Rate (greedy, BF16 con `transformers`) publicados en la model card:

| Test Set | Qwen3-ASR-1.7B base | v1 | v2 | v2.1 (este) | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (`yue_hant_hk`) | 4,20 % | 4,00 % | 3,95 % | **3,89 %** | 20,97 % |
| Common Voice `yue` | 5,46 % | **3,80 %** | 3,86 % | 3,94 % | 36,44 % |
| Common Voice 23 `zh-HK` | 7,65 % | 5,18 % | 5,09 % | **5,02 %** | 41,76 % |
| MDCC | 4,25 % | 2,53 % | 2,49 % | **2,47 %** | 34,52 % |
| LegCo | 7,22 % | 7,17 % | **7,16 %** | **7,16 %** | 32,15 % |
| MCE (code-switching) | 11,74 % | 5,61 % | 5,62 % | **5,52 %** | 24,00 % |

Suite held-out de YouTube (T1, 1.292 segmentos, MER `L1_PURE_NEUTRAL` con `language="Cantonese"`):

| Variante | T1 Pooled | legacy (279) | jimpae (431) | unseen (582) | code_switch | Recall de palabras en inglés | % simplificado |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-ASR-1.7B base | 14,28 % | 12,26 % | 19,80 % | 12,25 % | 14,95 % | 63,53 % | (simplificado) |
| v2.1 (este) | **12,33 %** | **10,05 %** | **18,47 %** | **10,09 %** | **12,66 %** | **76,22 %** | 0,20 % |

Suite de biasing contextual (210 clips):

| Condicion (70 clips cada una) | CER v2 | CER v2.1 | Parroting v2.1 |
|---|---:|---:|---:|
| Comando corto + glosario largo | 21,88 % | **7,19 %** | **0,0 %** |
| Objetivo homofono / de dominio | 7,50 % | **6,54 %** | **0,0 %** |
| Glosario solo con distractores | 10,14 % | **10,02 %** | **0,0 %** |

Prueba de entidades de Hong Kong (`entity_probe_v1`: 220 enunciados, 271 menciones, 20 distractores por enunciado): recall de entidades del 89,67 % al 94,83 %, fix-rate del 53,57 % (15/28), break-rate del 0,41 % y copia falsa de distractores del 0,00 % (0/4.400).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 4-5 GB para los 2.038.052.480 parámetros de pesos (estimación propia a partir del número de parámetros; el repo no publica cifras de VRAM).
- Variantes cuantizadas: GGUF Q8_0 (aprox. 2 GB), Q6_K_H recomendada y Q4_K_M (aprox. 1-1,5 GB), sin contar el `mmproj` de audio en el formato con encoder separado.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM permite BF16; tarjetas de datacenter como A100 u H100 para FP8; GPUs Blackwell para NVFP4A16. En GPU de consumo (RTX 4090, RTX 3090, RTX 3060 de 12 GB) cabe en BF16 y con holgura en GGUF cuantizado.
- En Apple Silicon y equipos sin GPU: llama.cpp vía GGUF o transcribe.cpp / Hex en macOS con el formato single-file.
- Opciones de despliegue: Transformers y `qwen-asr`, vLLM (BF16, FP8, NVFP4), llama.cpp `llama-server` mediante GGUF, Munia, transcribe.cpp, y ComfyUI-Drama3 con el directorio `comfyui/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | CER FLEURS yue | CER code-switching (MCE) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Qwen3-ASR-1.7B base | 1,7B | yue, zh, en | 4,20 % | 11,74 % | Apache 2.0 (Qwen3-ASR-1.7B) | Hugging Face |
| **Qwen3-ASR-1.7B-Cantonese-HK v2.1** | 2,04B | yue, zh, en | **3,89 %** | **5,52 %** | Apache 2.0 | Hugging Face (BF16, GGUF, FP8, NVFP4) |
| whisper-large-v3 | no disponible en la info | multilingue (en la info, sin desglose completo) | 20,97 % | 24,00 % | MIT (segun la informacion del proyecto Whisper, no detallada en la info proporcionada) | weights publicos |

La comparativa más directa es contra el modelo base: el fine-tune reduce el CER en MCE de 11,74 % a 5,52 % y sube el recall de palabras en inglés del 63,53 % al 76,22 %, manteniendo o mejorando el resto de conjuntos salvo Common Voice `yue` (3,94 % frente a 3,80 % en v1). Frente a whisper-large-v3, la diferencia es de 17 puntos porcentuales en FLEURS y de más de 30 en Common Voice.

## Limitaciones y advertencias

- Sesgos y dominios: el modelo está especializado en cantonés de Hong Kong; el rendimiento en otros dialectos de cantonés (Guangdong, Macao) o en cantonés formal no se documenta.
- Riesgo de alucinación y copia de prompt: la model card reporta 0,00 % de copia de distractores en su suite de biasing, pero esos datos proceden del propio autor y no han sido replicados por terceros.
- Normalización de métricas: las comparativas con el modelo base usan MER con guion normalizado (`L1_PURE_NEUTRAL`) y plegado uniforme `t2s`; comparar cifras publicadas sin aplicar la misma normalización puede llevar a conclusiones erróneas.
- Idioma en inglés puro: no hay evaluación publicada de inglés sin cantonés; el modelo está orientado a code-switching y su desempeño monolingüe en inglés no es fiable por falta de datos.
- Cifras de versiones: los resultados de v1 y v2 aparecen en la model card del repo v2.1; mezclar revisiones no es seguro.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Qwen/Qwen3-ASR-1.7B` y de los pesos del encoder de audio que acompañan a los GGUF.
- Tamaño del repo: 20,4 GB en el Hub, lo que puede suponer costes de descarga considerable si solo se necesita una cuantización; usar los repos `-GGUF`, `-FP8` o `-NVFP4` para inferencia.
- Sin datos sobre sesgos demográficos, de género o de acento; no se han publicado auditorías al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Variante GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Variante FP8: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-FP8
- Variante NVFP4: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Demostracion en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- Perfil del autor: https://huggingface.co/joe2643
- ComfyUI-Drama3: https://github.com/PedroMarinhoDev/ComfyUI-Drama3
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Revisiones: v2 en https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK/tree/5c1df898 ; v1 en revision `399c5ef`
