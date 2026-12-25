# joe2643/Qwen3-ASR-0.6B-Cantonese-HK

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK es un ajuste fino de parametros completos del modelo de reconocimiento automatico del habla (ASR) Qwen3-ASR-0.6B, desarrollado por el usuario joe2643 bajo el proyecto Koelony. Su objetivo es la transcripcion de cantonés coloquial de Hong Kong (yue-HK) con mezcla de codigo ingles (code-switching), un escenario mal cubierto por los modelos ASR generalistas y por Whisper, que obtienen tasas de error muy elevadas en esta variante linguistica.

El modelo nativo emite chino tradicional de Hong Kong con caracteres coloquiales (係, 喺, 嘅, 咗, 㗎, 閂) y preserva las palabras inglesas en ingles, manteniendo un tamano aproximado de un tercio del modelo Qwen3-ASR-1.7B. Ademas incorpora dos caracteristicas tecnicas diferenciadoras: entrenamiento especifico para comandos de voz cortos y un mecanismo de sesgo por hotwords en el contexto disenado para evitar que el modelo repita literalmente terminos del prompt (anti-parroting).

Con licencia Apache 2.0, pesos BF16 en formato Transformers y variantes GGUF publicadas en repositorios hermanos, es relevante ahora porque permite desplegar ASR de calidad en cantonés de Hong Kong en GPU de consumo o en edge, algo inviable con modelos de mayor tamano o con Whisper-large-v3, cuyo CER en los mismos conjuntos de prueba se situa entre 20,97 % y 41,76 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Network de reconocimiento automatico del habla basada en el encoder-decoder de Qwen3-ASR (no se detalla la interna en la model card) |
| Parametros totales | 782.426.112 segun metadatos del Hub |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en este repositorio; GGUF Q4_K_M, Q6_K y Q8_0 en el repositorio hermano (con mmproj y tambien single-file en transcribe-cpp) |
| Idiomas soportados | Cantonés (yue, yue-HK), chino (zh) e ingles (en), con mezcla de codigo cantones-ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers: config.json + model.safetensors); GGUF en repositorio hermano |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos (full fine-tune) de Qwen/Qwen3-ASR-0.6B, base de arquitectura Qwen3-ASR orientada a speech-to-text. El autor no detalla en la model card la composicion interna de la arquitectura, el numero de tokens de entrenamiento ni la composicion del dataset; los metadatos indican 782,4 millones de parametros totales en BF16 y un tamano de repositorio de 1,6 GB.

El entrenamiento se centro en dos objetivos especificos: transcripcion de cantonés coloquial de Hong Kong con mezcla de codigo en ingles, y sesgo por hotwords condicionado por contexto. Para esto ultimo se empleo un curriculo 75/15/7/3 de condicionamiento por contexto que incluye trampas de homofonos, distractores puros y enunciados ultra cortos de 1 a 4 caracteres, con el fin de que el modelo use los hotwords relevantes sin repetir los terminos no utilizados del prompt (parrot rate de 0,0 % en las pruebas publicadas). El modelo tambien se entrena de forma especifica para comandos de voz cortos como 閂燈, 閂冷氣 o 開燈.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en cantonés de Hong Kong coloquial, con salida nativa en chino tradicional y caracteres coloquiales.
- Manejo de code-switching cantones-ingles, manteniendo las palabras en ingles en ingles.
- Sesgo por hotwords o vocabulario de dominio mediante el parametro `context`, que se inyecta en el system prompt.
- Anti-parroting: el modelo evita repetir terminos del prompt que no aparecen en el audio.
- Reconocimiento de comandos de voz cortos (1-4 caracteres), entrenado explicitamente para ello.
- Seleccion de idioma forzada, p. ej. `language="Cantonese"`.
- Compatible con la libreria `transformers` mediante qwen-asr y con despliegue en vLLM (segun la tabla de repos relacionados) y llama.cpp / llama-server a traves de los GGUF.
- No se documentan en la model card capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Dictado por voz en cantonés para escritorio: integrado en una aplicacion de teclado vocal (el propio autor lo usa en Munia, teclado vocal open source para macOS y Windows), el modelo transcribe dictado en yue-HK con salida en chino tradicional listo para insertar en cualquier campo de texto.
- Control por voz de dispositivos domesticos o automocion: los comandos cortos (閂燈, 閂冷氣, 開燈) estan estudiados en el entrenamiento, lo que permite un pipeline de wake-word + transcripcion en edge con latencia baja.
- Reconocimiento de voz para atencion al cliente en Hong Kong: el soporte de code-switching cubre interlocutores que mezclan cantonés con terminologia tecnica o de marca en ingles, un patron frecuente en el mercado hongkones.
- Transcripcion de reuniones y actas legislativas o corporativas: los datos de LegCo muestran un CER del 7,62 %, adecuado para generar borradores que despues se revisan, junto con hotword biasing para nombres propios, siglas o jerga del sector.
- Subtitulado y transcripcion de contenido audiovisual en redes sociales: el modelo cabe en GPU de consumo y puede procesar por lotes audio de podcasts o videos de creadores hongkoneses, generando subtitulos en chino tradicional.
- Evaluacion de calidad de datos ASR: el curriculo anti-parroting y las pruebas de distractor permiten usarlo como referencia para medir la robustez de otros modelos ASR en cantonés o para generar conjuntos de prueba sinteticos con hotwords.
- Integracion en pipelines de accesibilidad: transcripcion en tiempo real de conversaciones para personas con discapacidad auditiva en entornos donde los modelos genericos fallan por el bajo recurso del cantonés de Hong Kong.
- Despliegue en dispositivos edge o moviles: las variantes GGUF Q4_K_M y Q6_K minimizan el consumo de memoria y permiten ejecucion en CPU o en GPU integrada con llama.cpp.

## Benchmarks y rendimiento

Tasa de error de caracter (CER) en modo greedy con BF16 y `transformers`:

| Conjunto de prueba | Qwen3-ASR-0.6B base | Este modelo (0.6B-Cantonese-HK) | Qwen3-ASR-1.7B base | 1.7B-Cantonese-HK v2.1 | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (`yue_hant_hk`) | 6,10 % | 5,70 % | 4,20 % | 3,89 % | 20,97 % |
| Common Voice `yue` | 6,84 % | 5,12 % | 5,46 % | 3,94 % | 36,44 % |
| Common Voice 23 `zh-HK` | 9,55 % | 6,44 % | 7,65 % | 5,02 % | 41,76 % |
| MDCC | 5,45 % | 3,29 % | 4,25 % | 2,47 % | 34,52 % |
| LegCo (Consejo Legislativo de Hong Kong) | 8,81 % | 7,62 % | 7,22 % | 7,16 % | 32,15 % |
| MCE (mezcla cantones-ingles) | 15,52 % | 6,98 % | 11,74 % | 5,52 % | 24,00 % |

Prueba de estres de 210 clips con sesgo por hotwords y anti-parroting:

| Condicion | Qwen3-ASR-0.6B base | Este modelo | Parrot rate |
|---|---:|---:|---:|
| Hotwords relevantes + distractores homofonos | 11,23 % | 8,14 % | 0,0 % |
| Lista de distractores 100 % irrelevantes | 15,69 % | 11,92 % | 0,0 % |
| Audio ultra corto + lista larga de hotwords | 14,38 % | 12,50 % | 0,0 % |

Nota metodologica del autor: antes de puntuar, el texto se convierte a simplificado (OpenCC `t2s`), se normalizan numeros y se eliminan espacios; el idioma se fuerza a cantonés y solo se evaluaron audio en cantonés y cantonés-ingles.

## Requisitos de hardware

- En BF16, los 782,4 M de parametros ocupan unos 1,6 GB de pesos, por lo que la inferencia completa precisa del orden de 2 a 3 GB de VRAM dependiendo de la longitud de audio y del buffer de activaciones.
- Las cuantizaciones GGUF (Q4_K_M, Q6_K, Q8_0) reducen el consumo a aproximadamente 0,4-0,9 GB para los pesos, mas el proyector de audio (mmproj-Q8_0), lo que permite ejecucion en CPU y en dispositivos edge.
- Cabe con holgura en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090; tambien en GPUs de memoria reducida (8 GB o menos) y, en cuantizacion GGUF, en Apple Silicon y en CPU.
- Opciones de despliegue documentadas: `transformers` con la libreria qwen-asr, vLLM (segun la tabla de repos relacionados), llama.cpp / llama-server con los GGUF, y transcribe.cpp / Hex en macOS.
- Latencia y throughput no se publican; con un modelo de este tamano y BF16 en GPU moderna el procesamiento puede ser mas rapido que tiempo real, pero la cifra no esta disponible de forma oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Formatos | CER MCE (code-switching) | CER FLEURS yue-HK | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-ASR-0.6B (base) | 782 M | safetensors | 15,52 % | 6,10 % | No indicada en esta ficha | Hugging Face |
| **Qwen3-ASR-0.6B-Cantonese-HK** | 782 M | safetensors, GGUF | 6,98 % | 5,70 % | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B-Cantonese-HK v2.1 | aprox. 1,7 B | BF16, GGUF | 5,52 % | 3,89 % | No indicada en esta ficha | Hugging Face (koelony) |
| whisper-large-v3 | no disponible | safetensors / bin | 24,00 % | 20,97 % | MIT (modelo de OpenAI, no confirmado en la ficha) | OpenAI / Hugging Face |

La comparativa muestra que el modelo de 0,6 B ajustado obtiene un CER de 6,98 % en code-switching frente al 15,52 % del 0.6 B base, un 55 % de reduccion relativa, y supera a whisper-large-v3 en todos los conjuntos evaluados, con una diferencia de masa de parametros de aproximadamente un orden de magnitud.

## Limitaciones y advertencias

- El modelo solo fue evaluado en audio en cantonés y cantonés-ingles; en otros idiomas puede degradarse respecto al modelo base Qwen3-ASR-0.6B.
- La evaluacion fuerza el idioma a cantonés; no se documenta la robustez ante deteccion automatica de idioma.
- Sesgos: no se publica analisis de sesgos por genero, edad, acento o habla de personas con discapacidad; el entrenamiento es un fine-tune sobre datos seleccionados por el autor, sin detalle de composicion.
- Riesgo de alucinacion acustica: como todo modelo ASR, puede producir texto plausible en segmentos de silencio o ruido; el sesgo por hotwords mitiga la repeticion, pero no se documenta una evaluacion en audio ruidoso.
- La cuantizacion GGUF puede degradar el CER respecto a BF16; no se publican cifras de CER para las versiones cuantizadas.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero al ser un derivado de Qwen3-ASR-0.6B conviene verificar las condiciones de la licencia del modelo base (no detalladas en esta ficha).
- El repositorio tiene 1575 descargas y 0 likes en el momento de la redaccion; la comunidad de usuarios es pequena, por lo que el soporte y el mantenimiento pueden ser limitados.
- No se documenta la longitud de contexto maxima ni la duracion maxima de audio aceptada por el modelo.
- En la documentacion no se aclara la variante de la arquitectura Qwen3-ASR que subyace al ajuste ni el numero de tokens de entrenamiento, lo que dificulta estimar el coste de un reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joe2643/Qwen3-ASR-0.6B-Cantonese-HK
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio GGUF: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Modelo 1.7B hermano: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Modelo 1.7B GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- Repositorio GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Proyecto Munia (teclado vocal): https://koelony.com/munia/
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Perfil del autor: https://huggingface.co/joe2643
- Perfil GitHub del autor: https://github.com/joe2643
- Apoyo al proyecto: https://buymeacoffee.com/joe2643
