# koelony/Qwen3-ASR-0.6B-Cantonese-HK

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK es un ajuste fino completo (*full-parameter fine-tune*) del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B, publicado por el usuario koelony y orientado a cantones coloquial de Hong Kong (`yue-HK`) con alternancia de codigos (*code-switching*) cantones-ingles. El modelo convierte voz en texto y devuelve de forma nativa caracteres tradicionales de Hong Kong con vocabulario coloquial (`係`, `喺`, `嘅`, `咗`, `㗎`, `閂`) y mantiene las palabras en ingles sin traducir.

El problema que resuelve es concreto: los sistemas genericos de ASR suelen degradarse con cantones coloquial, con mezcla de ingles y con nombres propios o comandos cortos de voz. Ademas, los modelos de la familia Qwen3-ASR admiten sesgo por *hotwords* mediante prompt de contexto, pero pueden caer en el fenomeno de "loro" (*parroting*), es decir, transcribir palabras del prompt que no aparecen en el audio. Este ajuste incorpora entrenamiento especifico anti-parroting con una tasa medida del 0,0 % en las condiciones evaluadas.

Es relevante ahora porque alcanza un Error de Caracteres (CER) claramente inferior a Whisper large-v3 en todos los conjuntos de evaluacion y mejora al modelo base Qwen3-ASR-0.6B en cada uno de ellos, con un tamano de 782 millones de parametros (aproximadamente un tercio del modelo de 1,7B) y licencia Apache-2.0. El repositorio contiene pesos BF16 en formato Hugging Face Transformers y tiene versiones GGUF asociadas para despliegue en llama.cpp y en entornos de borde, ademas de usarse en Munia, un teclado de voz gratuito y de codigo abierto para macOS y Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo de reconocimiento automatico del habla de la familia Qwen3, tipo transformer multimodal con codificador de audio); no disponible el detalle interno de capas |
| Parametros totales | 782.426.112 (segun metadatos del Hub) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repositorio; GGUF `Q4_K_M`, `Q6_K` y `Q8_0` en el repositorio gemelo `Qwen3-ASR-0.6B-Cantonese-HK-GGUF` |
| Idiomas soportados | `yue` (cantonés coloquial de Hong Kong), `zh` (chino, con enfoque `zh-HK`) y `en` (ingles); evaluado solo con voz en cantonés y cantonés-ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` + `config.json` (Hugging Face Transformers); GGUF y `mmproj` en el repositorio GGUF; GGUF de archivo unico (`transcribe-cpp/`) sin `mmproj` |

Otros datos del Hub: `pipeline_tag` automatic-speech-recognition, libreria `transformers`, tamano del repositorio 1,6 GB, 1575 descargas, creado el 13 de noviembre de 2026 y actualizado el 25 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de todos los parametros sobre el checkpoint base `Qwen/Qwen3-ASR-0.6B`. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni la existencia de fases de RLHF o DPO. La biblioteca indicada es `transformers` con backend `qwen-asr`, y el modelo conserva las capacidades de la familia Qwen3-ASR, incluida la condicionacion por prompt de contexto para sesgar el vocabulario mediante *hotwords*.

La innovacion tecnica principal es el entrenamiento de condicionacion por contexto con un curriculum 75/15/7/3 que incluye trampas de homofonos, distractores puros y locuciones ultracortas de uno a cuatro caracteres, para que el modelo aproveche los *hotwords* relevantes sin repetir terminos no usados del prompt. Ademas hay entrenamiento dedicado para comandos de voz cortos (`閂燈`, `閂冷氣`, `開燈`) y salida nativa en chino tradicional de Hong Kong con caracteres coloquiales. No se documentan tecnicas como decodificacion especulativa o attention linear.

## Capacidades

- Reconocimiento automatico del habla en cantonés coloquial de Hong Kong (`yue-HK`) y en chino (`zh`), con salida en caracteres tradicionales de Hong Kong y vocabulario coloquial.
- Alternancia de codigos cantones-ingles (*code-switching*): mantiene las palabras inglesas en ingles en lugar de traducirlas o transliterarlas.
- Sesgo por *hotwords* y vocabulario de dominio mediante el parametro `context`, que se envia en el prompt de sistema.
- Comportamiento anti-parroting: tasa de parroting reportada del 0,0 % en las tres condiciones de la suite de estres de 210 clips.
- Reconocimiento de comandos de voz cortos (una o pocas palabras), incluidos los relacionados con domotica.
- Seleccion de idioma explicita en la inferencia (`language="Cantonese"`).
- No se documentan capacidades de vision, audio generativo, razonamiento multietapa ni agentes en la informacion disponible.

## Casos de uso

- **Dictado por voz en escritorio**: en un teclado de voz como Munia (macOS y Windows) el modelo permite dictar en cantonés coloquial con salida correcta en caracteres tradicionales; se puede desplegar con el GGUF `Q6_K` y el `mmproj-Q8_0` en equipos de usuario final, sin GPU dedicada.
- **Comandos de voz para domotica y dispositivos**: utiles para frases de una o dos palabras como `閂燈`, `開燈` o `閂冷氣`; el entrenamiento especifico para comandos cortos y la baja tasa de parroting reducen falsas activaciones cuando el prompt contiene listas largas de terminos.
- **Transcripcion de contenido mediatico de Hong Kong**: subtitulado de podcasts, videos, entrevistas y sesiones del Consejo Legislativo (conjunto LegCo evaluado, CER 7,62 %), donde el habla mezcla cantonés e ingles con normalidad.
- **Sesgo de vocabulario de dominio**: pasar como `context` nombres propios, marcas, jerga sectorial o toponimos para mejorar la transcripcion de audios que se alejan del cantonés estandar, aprovechando el curriculum anti-homofonos.
- **Transcripcion de reuniones y atencion al cliente**: procesamiento de grabaciones donde los participantes alternan entre cantonés y terminos tecnicos en ingles; el modelo evita traducir el ingles y conserva los terminos tal cual.
- **Despliegue en el borde y movil**: las conversiones GGUF `Q4_K_M`, `Q6_K` y `Q8_0`, junto con las variantes de archivo unico de `transcribe-cpp`, permiten inferencia local en llama-server, Munia o transcribe.cpp/Hex sin depender de la nube.
- **Investigacion en ASR multilingue con cambios de codigo**: util como punto de partida para estudiar tecnicas de condicionacion por prompt y para experimentar con conjuntos de evaluacion de alternancia de codigos como MCE (CER 6,98 %).

## Benchmarks y rendimiento

Resultados publicados por el autor: Error de Caracteres (CER) en decodificacion greedy con `transformers` en BF16. Antes de puntuar, el texto se convierte a simplificado (OpenCC `t2s`), se normalizan numeros y se eliminan espacios; el idioma se fuerza a cantonés.

| Conjunto de prueba | Qwen3-ASR-0.6B base | Este modelo (0.6B-Cantonese-HK) | Qwen3-ASR-1.7B base | 1.7B-Cantonese-HK v2.1 | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (`yue_hant_hk`) | 6,10 % | 5,70 % | 4,20 % | 3,89 % | 20,97 % |
| Common Voice `yue` | 6,84 % | 5,12 % | 5,46 % | 3,94 % | 36,44 % |
| Common Voice 23 `zh-HK` | 9,55 % | 6,44 % | 7,65 % | 5,02 % | 41,76 % |
| MDCC | 5,45 % | 3,29 % | 4,25 % | 2,47 % | 34,52 % |
| LegCo (Consejo Legislativo de Hong Kong) | 8,81 % | 7,62 % | 7,22 % | 7,16 % | 32,15 % |
| MCE (alternancia cantones-ingles) | 15,52 % | 6,98 % | 11,74 % | 5,52 % | 24,00 % |

Suite de estres de 210 clips para *hotword biasing* y anti-parroting:

| Condicion | Qwen3-ASR-0.6B base CER | Este modelo CER | Tasa de parroting |
|---|---:|---:|---:|
| Hotwords relevantes + distractores homofonos | 11,23 % | 8,14 % | 0,0 % |
| Lista de distractores 100 % irrelevante | 15,69 % | 11,92 % | 0,0 % |
| Audio ultracorto + lista larga de hotwords | 14,38 % | 12,50 % | 0,0 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K son tareas no aplicables a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: los pesos BF16 suman 782 millones de parametros, aproximadamente 1,6 GB en disco; se recomienda reservar alrededor de 2 a 3 GB de VRAM en BF16 en funcion de la longitud del audio y de `max_new_tokens=256`. Con cuantizacion GGUF `Q4_K_M` el peso baja a la fraccion habitual de un modelo de ~0,8B, siendo apto para CPU.
- **GPU recomendadas**: cualquier GPU con 4 GB o mas de VRAM sirve para BF16 sin cuantizar; RTX 3060, RTX 4070, RTX 4090, L4, A10, A100 y H100 son opciones sobradas para un modelo de esta escala.
- **Cabe en GPU de consumo**: si, en practicamente cualquier GPU de consumo con 4 GB o mas de VRAM en BF16 y en GPUs integradas o equipos de baja memoria mediante GGUF `Q4_K_M` o `Q8_0`.
- **Opciones de despliegue**: `transformers` con `qwen_asr.Qwen3ASRModel` (`pip install qwen-asr`), vLLM, llama.cpp (`llama-server`) con los GGUF y el `mmproj`, transcribe.cpp y Hex (macOS) con las variantes de archivo unico, y Munia como cliente de escritorio que descarga un build `Q6_K` fijado.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada. El autor indica que el modelo ocupa aproximadamente un tercio del tamano del modelo de 1,7B, sin aportar cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en Cantonés (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koelony/Qwen3-ASR-0.6B-Cantonese-HK | 782M | no disponible | 5,12 % en Common Voice `yue`; 6,98 % en MCE | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| Qwen/Qwen3-ASR-0.6B | 0,6B | no disponible | 6,84 % en Common Voice `yue`; 15,52 % en MCE | no disponible en la informacion | Hugging Face |
| koelony/Qwen3-ASR-1.7B-Cantonese-HK v2.1 | 1,7B | no disponible | 3,94 % en Common Voice `yue`; 5,52 % en MCE | Apache-2.0 (segun el repositorio enlazado; no confirmado) | Hugging Face (BF16 + GGUF) |
| openai/whisper-large-v3 | no disponible | no disponible | 36,44 % en Common Voice `yue`; 24,00 % en MCE | no disponible en la informacion | Hugging Face / diversas |

Nota: las cifras de CER provienen de la model card del autor y corresponden a una evaluacion comun; no son mediciones independientes.

## Limitaciones y advertencias

- **Alcance linguistico**: el autor advierte explicitamente de que solo se evaluaron voz en cantonés y cantonés-ingles; en otros idiomas el rendimiento puede ser peor que el del modelo base.
- **Degradacion frente al 1.7B**: en FLEURS (`yue_hant_hk`) este modelo obtiene 5,70 % frente al 4,20 % del 0.6B base, es decir, empeora ligeramente en ese conjunto concreto; el 1.7B ajustado esta por delante en todos los conjuntos (3,89 % en FLEURS).
- **Formato de salida y evaluacion**: la evaluacion se realizo forzando el idioma a cantonés y normalizando la salida a simplificado con OpenCC `t2s`; en produccion la salida es chino tradicional de Hong Kong, por lo que los CER no son directamente comparables con sistemas que emiten simplificado sin normalizar.
- **Riesgo de alucinacion y parroting**: la tasa de parroting reportada es del 0,0 % solo en las condiciones de la suite de 210 clips; fuera de esas condiciones no hay garantia. Como todo modelo ASR, puede generar texto plausible en audio ruidoso, silencioso o con musica.
- **Datos insensibles no documentados**: no hay informacion sobre sesgos de genero, acento o edad, ni sobre la composicion de los datos de entrenamiento (fuentes, duracion, consentimiento).
- **Licencia**: Apache-2.0, permisiva y compatible con uso comercial; el modelo base es de Qwen y el ajuste lo publica koelony. Deben respetarse las condiciones de atribucion de ambos.
- **Caveat de produccion**: es un ajuste comunitario realizado por un autor individual, sin proceso de revision ni soporte formal; conviene validar sobre el dominio real (comandos, jerga, acentos) antes de desplegarlo. El repositorio de pesos BF16 no incluye las variantes GGUF, que estan en repositorios separados y pueden estar desactualizadas respecto al BF16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- GGUF de 0.6B: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Modelo de 1.7B: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- GGUF de 1.7B: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Demo en directo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- Repositorio GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Perfil del autor en Hugging Face: https://huggingface.co/joe2643
- Teclado de voz Munia: https://koelony.com/munia/
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
