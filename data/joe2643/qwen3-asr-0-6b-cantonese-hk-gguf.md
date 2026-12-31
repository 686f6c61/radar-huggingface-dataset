# joe2643/Qwen3-ASR-0.6B-Cantonese-HK-GGUF

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK-GGUF es la versión cuantizada en formato GGUF de un modelo de reconocimiento automático del habla (ASR) afinado a partir de Qwen3-ASR-0.6B, especializado en cantonés coloquial de Hong Kong (yue-HK) con mezcla de inglés (code-switching). Lo publica el usuario joe2643 (proyecto Koelony) y deriva de los pesos BF16 originales de koelony/Qwen3-ASR-0.6B-Cantonese-HK. Con 596.049.920 parámetros, el objetivo es ofrecer transcripción precisa de voz a texto en un paquete de ~584 MB (Q4_K_M más el proyector multimodal mmproj), Ejecutable en CPU y GPU domésticas mediante llama.cpp.

Resuelve un problema concreto: la mayoría de los ASR multilingües tienen errores muy altos en cantonés hablado informal y en frases que alternan cantonés e inglés, además de no respetar la ortografía tradicional de Hong Kong (係, 喺, 嘅, 咗, 㗎, 閂). Este modelo se entrenó con soporte explícito para comandos de voz cortos y para sesgo de vocabulario mediante hotwords en el contexto, reduciendo el efecto de "loro" (repetición del prompt) del sesgo.

Es relevante ahora porque el formato GGUF permite desplegarlo con llama-server o Munia sin necesidad de GPUs de gama alta, y porque publica cifras de CER (Character Error Rate) verificadas tanto en BF16 como en las cuantizaciones, con una mejora notable en code-switching (de 15,52 % en el 0.6B estándar a 6,98 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo ASR multimodal basado en Qwen3-ASR-0.6B (transformer con proyector mmproj para audio); detalles de capas y atención no disponibles |
| Parámetros totales | 596.049.920 (~0,6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de llama-server; máximo oficial no disponible) |
| Tipos de cuantización | Q4_K_M, Q6_K, Q8_0; proyector mmproj en Q8_0; también GGUF de archivo único en el subdirectorio `transcribe-cpp/` |
| Idiomas soportados | yue (cantonés), zh (chino), en (inglés); salida nativa en chino tradicional de Hong Kong |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos BF16 originales en koelony/Qwen3-ASR-0.6B-Cantonese-HK |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen3-ASR-0.6B, un modelo ASR que acepta audio como entrada multimodal (a través del proyector mmproj) y emite texto mediante un formato de conversación que devuelve el identificador de idioma y, tras la etiqueta `<asr_text>`, la transcripción. En los GGUF de la raíz del repositorio se distribuye en dos archivos: el GGUF del modelo de lenguaje y un archivo `.mmproj-Q8_0.gguf` separado que contiene el proyector de audio. El autor no detalla el número de tokens de audio utilizados ni la composición exacta del dataset de fine-tuning, aunque sí indica que se entrenó con soporte dedicado para comandos de voz cortos (`閂燈`, `閂冷氣`, `開燈`) y para sesgo de hotwords integrado en el contexto.

La innovación técnica destacable es el mecanismo de "anti-parroting context hotword biasing": los hotwords se pasan en el mensaje de sistema y el modelo los usa como sesgo de decodificación sin copiarlos literalmente en la salida. Según el autor, en una batería de estrés de 210 clips con contexto se midió un 0 % de parroting del prompt. Además, la salida respeta ortografía tradicional de Hong Kong y mantiene las palabras en inglés sin traducir, lo que es crítico para transcripciones de conversaciones reales en Hong Kong.

## Capacidades

- Reconocimiento automático del habla en cantonés de Hong Kong (yue-HK), con soporte de chino e inglés.
- Manejo de code-switching cantonés-inglés dentro de la misma frase.
- Salida nativa en chino tradicional de Hong Kong (係, 喺, 嘅, 咗, 㗎, 閂), manteniendo los términos en inglés en su idioma original.
- Sesgo de vocabulario mediante hotwords pasados en el mensaje de sistema (sin parroting del prompt).
- Reconocimiento de comandos de voz cortos (por ejemplo, `閂燈`, `開燈`, `閂冷氣`).
- Interfaz compatible con la API de chat completions de llama-server (`/v1/chat/completions`) con entrada `input_audio` en base64 (wav).
- Compatible con Munia y con transcribe.cpp / Hex (macOS) mediante los GGUF de archivo único del subdirectorio `transcribe-cpp/`.
- Decodificación determinista recomendada con `temperature 0`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en Hong Kong: el modelo convierte audio de conversaciones informales con mezcla de cantonés e inglés en texto en chino tradicional, manteniendo los términos técnicos en inglés y usando hotwords para nombres propios o de empresa recurrentes.
- Asistentes de voz para domótica: con una ventana de contexto de 4096 tokens y entrenamiento específico en comandos cortos (`閂燈`, `開冷氣`), puede integrarse en un asistente local que recibe audio por la API de llama-server y devuelve el comando transcrito con temperatura 0.
- Subtitulado de vídeo y podcasts en cantonés: el bajo CER en FLEURS y Common Voice (5,70 % y 5,12 % respectivamente) lo hace adecuado para generar subtítulos automáticos en plataformas de contenido local de Hong Kong.
- Transcripción de actas legislativas o administrativas: en el conjunto LegCo su CER es 7,62 %, suficiente como primera pasada de transcripción para revisión humana en documentos oficiales.
- Atención al cliente en call centers hongkoneses: el soporte de code-switching (CER 6,98 % en MCE) permite transcribir llamadas de clientes que hablan cantonés con términos de producto en inglés, con hotwords para nombres de producto o marcas.
- Despliegue en dispositivos con recursos limitados: con ~584 MB en Q4_K_M más mmproj, puede ejecutarse en portátiles sin GPU dedicada o en equipos Mac mediante llama.cpp o transcribe.cpp, útil para transcripción offline en entornos con privacidad de datos.
- Procesamiento por lotes de archivos de audio en pipelines de datos: la compatibilidad con la API de OpenAI en llama-server facilita integrarlo en scripts de Python o en servicios de backend existentes sin cambiar la interfaz de llamada.

## Benchmarks y rendimiento

Los siguientes datos son de CER (Character Error Rate, greedy, pesos BF16 `transformers`, revisión fijada `koelony/qwen3-asr-cantonese-hk@4d272ac`), según la información proporcionada:

| Conjunto de test | Qwen3-ASR-0.6B estándar | Este modelo (0.6B-Cantonese-HK) | Qwen3-ASR-1.7B estándar | 1.7B-Cantonese-HK v2.1 | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (`yue_hant_hk`) | 6,10 % | **5,70 %** | 4,20 % | 3,89 % | 20,97 % |
| Common Voice `yue` | 6,84 % | **5,12 %** | 5,46 % | 3,94 % | 36,44 % |
| Common Voice 23 `zh-HK` | 9,55 % | **6,44 %** | 7,65 % | 5,02 % | 41,76 % |
| MDCC | 5,45 % | **3,29 %** | 4,25 % | 2,47 % | 34,52 % |
| LegCo | 8,81 % | **7,62 %** | 7,22 % | 7,16 % | 32,15 % |
| MCE (code-switching) | 15,52 % | **6,98 %** | 11,74 % | 5,52 % | 24,00 % |

Verificación adicional con `llama-server` (llama.cpp `78ffbaa`) sobre 60 clips de test en `mce`, `cvhk`, `fleurs` y `mdcc` (CER sin normalización de números): Q4_K_M 4,76 %, Q6_K 4,52 %, Q8_0 4,76 %. El comando corto `閂燈` pasa tanto con como sin contexto de hotwords, con 0,0 % de parroting del prompt en una batería de estrés de 210 clips.

## Requisitos de hardware

- VRAM estimada: Q4_K_M 396.700.672 bytes (~397 MB) más mmproj Q8_0 de 214.392.416 bytes (~214 MB), en total ~611 MB de pesos; Q6_K ~495 MB + mmproj; Q8_0 ~639 MB + mmproj. Con overhead de contexto (4096 tokens) el uso total queda por debajo de 1,5 GB en la mayoría de configuraciones.
- GPU recomendadas: al ser un modelo de 0,6B, cualquier GPU con al menos 2 GB de VRAM libre es suficiente (GTX 1050, RTX 3050, RTX 4090, A100, H100, Apple Silicon). En GPUs de gama alta el factor limitante no será la VRAM sino la velocidad de decodificación y el preprocesado de audio.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo reciente con 2-4 GB de VRAM libres, y también en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Munia, transcribe.cpp y Hex (macOS) mediante los GGUF de archivo único del subdirectorio `transcribe-cpp/`. También los pesos BF16 originales con `transformers`.
- Latencia y throughput: no disponibles en la información proporcionada. El autor usa `-np 1` y `-c 4096` en llama-server, lo que sugiere un diseño de baja concurrencia, pero no se publican cifras de latencia ni de real-time factor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER en cantonés (FLEURS yue) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Este modelo (0.6B-Cantonese-HK GGUF) | 596 M | 4096 (ejemplo) | 5,70 % (BF16) | Apache 2.0 | GGUF (cuantizado) |
| Qwen3-ASR-0.6B estándar | 596 M | no disponible | 6,10 % | no disponible | safetensors / GGUF |
| Qwen3-ASR-1.7B-Cantonese-HK v2.1 | ~1,7 B | no disponible | 3,89 % | no disponible (repo del mismo autor) | safetensors / GGUF |
| whisper-large-v3 | ~1,55 B | 448 tokens de audio | 20,97 % | MIT (Whisper) | GGUF / safetensors |

El modelo se sitúa como la opción más ligera del ecosistema Qwen3-ASR afinado al cantonés, con mejor CER que el 0.6B estándar en todos los conjuntos y una ventaja muy clara sobre whisper-large-v3 en cantonés y en code-switching, a pesar de ser prácticamente un tercio del tamaño. La versión de 1,7B v2.1 del mismo autor rinde mejor en todos los conjuntos excepto en LegCo, donde la diferencia es pequeña (7,16 % frente a 7,62 %). No se dispone de comparativas con otros ASR específicos de cantonés como modelos de terceros.

## Limitaciones y advertencias

- El modelo está especializado en cantonés de Hong Kong y code-switching con inglés; el comportamiento en mandarín estándar, otros dialectos chinos o cantón de otras regiones no está documentado y no se debe asumir.
- Riesgo de alucinación y de transcripciones inventadas en audio con ruido extremo, silencios largos o música; como todo ASR, puede confabular texto plausible cuando no hay habla clara.
- Las cifras de CER publicadas son de BF16; las verificadas con llama.cpp se hicieron solo sobre 60 clips, por lo que el rendimiento en otros dominios o acentos puede diferir.
- La salida en chino tradicional de Hong Kong puede no ser deseable si el consumidor espera chino simplificado o transcripción literal en inglés; no se documenta un modo de salida alternativo.
- El contexto de 4096 tokens es el usado en el ejemplo de llama-server, no un máximo publicado oficialmente; audios muy largos deberán trocearse.
- Licencia Apache 2.0 permite uso comercial y redistribución, pero conviene revisar la licencia y los términos de los pesos BF16 base (koelony/Qwen3-ASR-0.6B-Cantonese-HK) y del Qwen3-ASR original, no detallados en la información disponible.
- El autor advierte que transcribe.cpp y Hex son proyectos de terceros no afiliados; el soporte de los GGUF de archivo único depende de que esos proyectos mantengan la compatibilidad.
- El modelo no tiene tool calling ni capacidades de agente; si se necesita razonamiento sobre la transcripción, debe combinarse con un LLM separado.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/joe2643/Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Pesos BF16 originales: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK
- GGUF de la versión 1.7B: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Proyecto y benchmark: https://github.com/koelony/qwen3-asr-cantonese-hk
- Revisión del benchmark: https://github.com/koelony/qwen3-asr-cantonese-hk/blob/4d272acbef710178ef6a8fb710dbf436c9e98d28/README.md#benchmark
- Demo en vivo: https://demo.koelony.com
- Página del proyecto: https://koelony.com/asr/
- Perfil del autor: https://huggingface.co/joe2643
- Subdirectorio de GGUF de archivo único: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF/tree/main/transcribe-cpp
- Apoyo al autor: https://buymeacoffee.com/joe2643
