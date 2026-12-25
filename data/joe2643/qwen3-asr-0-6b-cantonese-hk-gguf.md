# joe2643/Qwen3-ASR-0.6B-Cantonese-HK-GGUF

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) koelony/Qwen3-ASR-0.6B-Cantonese-HK, un fine-tuning de Qwen3-ASR-0.6B especializado en cantonés coloquial de Hong Kong (yue-HK) con mezcla de codigo ingles (code-switching). Lo publica el usuario joe2643 bajo el proyecto Koelony y esta pensado para su uso en llama.cpp (llama-server) y en la aplicacion Munia, asi como en herramientas de dictado offline como Hex.

El modelo tiene 596.049.920 parametros (~0,6B) y resuelve un problema concreto: la transcripcion fiable de habla cantonesa cotidiana con prestamos del ingles, incluyendo comandos de voz cortos (por ejemplo, "閂燈", "開燈", "閂冷氣") y sesgo por hotwords mediante contexto. Esta entrenado para emitir chino tradicional de Hong Kong de forma nativa (係, 喺, 嘅, 咗, 㗎, 閂) sin traducir los terminos ingleses. Su relevancia actual radica en que ofrece un ASR de ~0,6B ejecutable en CPU o en GPUs de consumo, con un paquete Q4_K_M + mmproj de unos 584 MB, una reduccion drastica frente a alternativas como whisper-large-v3 en tareas de cantonés.

El repo ocupa 3,9 GB e incluye diversas cuantizaciones (Q4_K_M, Q6_K y Q8_0) en la raiz como GGUFs de dos ficheros para llama.cpp, ademas de una subcarpeta transcribe-cpp con GGUFs de un solo fichero para transcribe.cpp y Hex. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Qwen3-ASR (codificador de audio + decoder de lenguaje), convertido a GGUF para llama.cpp; variante con proyector multimodal separado (mmproj) |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de llama-server con `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0; mmproj en Q8_0; GGUFs de un solo fichero para transcribe.cpp/Hex |
| Idiomas soportados | Cantonés (yue / yue-HK), chino (zh), ingles (en); code-switching cantonés-ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el modelo base koelony/Qwen3-ASR-0.6B-Cantonese-HK) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-ASR-0.6B, es decir, una arquitectura transformer multimodal de reconocimiento del habla que empareja un codificador de audio con un decoder de lenguaje Qwen3. La version de este repositorio es una conversion a GGUF del base koelony/Qwen3-ASR-0.6B-Cantonese-HK (pesos originales en BF16 para Transformers). En llama.cpp se despliega como dos ficheros: el GGUF del modelo de lenguaje y un fichero mmproj-Q8_0.gguf que contiene el proyector multimodal. Para transcribe.cpp y Hex se publica una variante de un solo fichero con `general.architecture = "qwen3_asr"` y `stt.variant = "qwen3-asr-0.6b"`, sin mmproj separado.

El fine-tuning se centro en cantonés coloquial de Hong Kong con mezcla de ingles, con soporte dedicado para comandos de voz cortos y un mecanismo de sesgo por hotwords mediante contexto que evita el "parroting" (repeticion literal del prompt de hotwords). No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO. La salida sigue el formato `language Cantonese<asr_text>…`, donde la transcripcion es la parte posterior a la etiqueta `asr_text`.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en cantonés de Hong Kong (variedad yue-HK) y con mezcla de codigo cantonés-ingles.
- Transcripcion en chino tradicional de Hong Kong de forma nativa (係, 喺, 嘅, 咗, 㗎, 閂), manteniendo en ingles los terminos que se pronuncian en ingles.
- Sesgo por hotwords mediante mensaje de sistema, pensado para vocabulario personalizado o comandos habituales (por ejemplo, "閂燈, 開燈, 閂冷氣, 較細聲啲").
- Soporte especifico de comandos de voz cortos (por ejemplo, "閂燈", "閂冷氣", "開燈").
- Mecanismo anti-parroting: en la suite de estres de 210 clips con contexto de hotwords se reporta un 0,0% de parroting del prompt.
- Compatibilidad con la API de `llama-server` (`/v1/chat/completions`), con entrada de audio en base64 (`input_audio`, formato wav).
- Funcionamiento offline y en local (llama.cpp, transcribe.cpp, Munia, Hex).
- Soporte de los idiomas yue, zh y en segun los metadatos del modelo.

## Casos de uso

- Dictado offline en aplicaciones de escritorio: el GGUF de un solo fichero para transcribe.cpp y Hex permite integrar transcripcion continua de cantonés en apps de dictado sin conexion, con un paquete de ~584 MB en Q4_K_M + mmproj que cabe en cualquier portatil.
- Control por voz de domotica en hogar: con soporte nativo de comandos cortos ("閂燈", "閂冷氣", "開燈") y hotwords, el modelo puede alimentar un asistente local que interprete ordenes en cantonés con prestamos del ingles sin depender de la nube.
- Transcripcion de reuniones y actas en empresas de Hong Kong: el modelo gestiona mezcla de codigo cantonés-ingles (ingles tecnico insertado en frases en cantonés), frecuente en entornos profesionales, con una tasa de error reducida en MCE (6,98% CER).
- Subtitulado y archivado de contenido audiovisual local: podcasts, videos de YouTube o material legislativo en cantonés (LegCo) pueden transcribirse en modo batch con llama-server, usando temperatura 0 para maximizar la reproducibilidad.
- Atencion al cliente y grabaciones de call center: el modelo transcribe conversaciones en yue-HK con chino tradicional nativo, lo que reduce la correccion manual de caracteres simplificados y terminos ingleses.
- Investigacion en ASR de lenguas minoritarias: el modelo sirve como referencia reproducible (licencia Apache 2.0, cuantizaciones publicadas con SHA-256) para evaluar mejoras en code-switching y en cantonés coloquial frente a modelos multilingues genericos.
- Integracion en pipelines con API compatible con OpenAI: la exposicion via `/v1/chat/completions` de llama-server facilita conectar el ASR a orquestadores existentes sin reescribir clientes.

## Benchmarks y rendimiento

Tasa de error de caracteres (Character Error Rate, CER) en modo greedy con BF16 en `transformers`, segun la model card:

| Conjunto de test | Qwen3-ASR-0.6B stock | 0.6B-Cantonese-HK | Qwen3-ASR-1.7B stock | 1.7B-Cantonese-HK v2.1 | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (yue_hant_hk) | 6,10% | 5,70% | 4,20% | 3,89% | 20,97% |
| Common Voice yue | 6,84% | 5,12% | 5,46% | 3,94% | 36,44% |
| Common Voice 23 zh-HK | 9,55% | 6,44% | 7,65% | 5,02% | 41,76% |
| MDCC | 5,45% | 3,29% | 4,25% | 2,47% | 34,52% |
| LegCo (Consejo Legislativo de HK) | 8,81% | 7,62% | 7,22% | 7,16% | 32,15% |
| MCE (code-switching cantonés-ingles) | 15,52% | 6,98% | 11,74% | 5,52% | 24,00% |

Verificacion con `llama-server` (llama.cpp commit `78ffbaa`) sobre 60 clips de test de mce, cvhk, fleurs y mdcc, sin normalizacion de numeros:

| Cuantizacion | CER |
|---|---:|
| Q4_K_M | 4,76% |
| Q6_K | 4,52% |
| Q8_0 | 4,76% |

Ademas, el comando corto "閂燈" supera la prueba con y sin contexto de hotwords, y en la suite de estres de contexto de 210 clips se reporta un 0,0% de parroting.

## Requisitos de hardware

- El paquete de inferencia Q4_K_M + mmproj suma aproximadamente 584 MB, por lo que la VRAM necesaria es inferior a 1 GB (mas overhead del runtime y del buffer de audio).
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, portatiles con GPU discreta) y tambien es viable en CPU, dado el tamano del modelo.
- El repo completo ocupa 3,9 GB, pero solo hay que descargar la cuantizacion deseada (Q4_K_M: 396.700.672 bytes; Q6_K: 495.102.976 bytes; Q8_0: 639.442.944 bytes; mmproj Q8_0: 214.392.416 bytes).
- Opciones de despliegue: `llama-server` de llama.cpp con `-m <gguf> --mmproj <mmproj> -c 4096 -np 1`, y GGUFs de un solo fichero para transcribe.cpp y Hex (macOS) en la subcarpeta `transcribe-cpp/`. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER MCE | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| 0.6B-Cantonese-HK (este) | 0,6B | 4096 | 6,98% | Apache 2.0 | GGUF en HF (joe2643 y koelony) |
| Qwen3-ASR-0.6B stock | 0,6B | no disponible | 15,52% | no disponible | Qwen3-ASR original |
| Qwen3-ASR-1.7B stock | 1,7B | no disponible | 11,74% | no disponible | Qwen3-ASR original |
| 1.7B-Cantonese-HK v2.1 | 1,7B | no disponible | 5,52% | no disponible | GGUF en HF (koelony) |
| whisper-large-v3 | no disponible | no disponible | 24,00% | no disponible | pesos publicos en HF |

## Limitaciones y advertencias

- Es un modelo de ~0,6B, por lo que en FLEURS y LegCo queda por detras del tier de 1,7B (5,70% frente a 3,89% en FLEURS; 7,62% frente a 7,16% en LegCo), lo que puede ser relevante en audio ruidoso o vocabulario legislativo.
- El fine-tuning esta orientado a cantonés de Hong Kong y code-switching con ingles; no se garantiza un rendimiento equivalente en mandarin estandar, chino simplificado u otras lenguas aunque aparezcan en los metadatos.
- La salida sigue el formato `language Cantonese<asr_text>…`; los clientes deben parsear la parte posterior a `asr_text` y no consumir el prefijo como transcripcion.
- Los benchmarks publicados son CER sin normalizacion de numeros en algunos conjuntos; las comparaciones con otros modelos pueden variar segun la normalizacion empleada.
- Riesgo de alucinacion o transcripcion inventada en audio con mucho ruido o silencio; se recomienda fijar temperatura 0.
- No se dispone de informacion sobre sesgos especificos ni sobre el dataset de entrenamiento, lo que limita la evaluacion de derivas en acentos, edades o jerga.
- El sweet spot de cuantizacion es Q6_K (4,52% CER en la verificacion), apenas 0,24 puntos mejor que Q4_K_M, con un 25% mas de tamano; en GPU de poca memoria conviene Q4_K_M.
- Los GGUFs de dos ficheros de la raiz requieren cargar el mmproj por separado; los de `transcribe-cpp/` son un solo fichero y estan asociados a herramientas de terceros (transcribe.cpp, Hex) no afiliadas al autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y sin pruebas de seguridad especificas.

## Enlaces

- Repositorio en Hugging Face (esta cuantizacion): https://huggingface.co/joe2643/Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK
- Tier 1.7B GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Subcarpeta de GGUFs de un solo fichero (transcribe-cpp): https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF/tree/main/transcribe-cpp
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- Conversor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicacion Hex: https://github.com/anomalyco/hex
- Repositorio GitHub del proyecto: https://github.com/koelony/qwen3-asr-cantonese-hk
- Pagina del autor en HF: https://huggingface.co/joe2643
