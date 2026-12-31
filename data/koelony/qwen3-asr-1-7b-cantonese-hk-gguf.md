# koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-GGUF es la version cuantizada en formato GGUF para llama.cpp de un modelo de reconocimiento automatico del habla (ASR) especializado en cantonés coloquial de Hong Kong con mezcla de ingles (code-switching). Lo desarrolla el autor independiente koelony como fine-tuning de Qwen3-ASR-1.7B, un modelo de 1.720.574.976 parametros (1,7B) orientado a transcripcion de voz y publicado bajo licencia Apache 2.0.

El modelo resuelve un problema concreto: el Qwen3-ASR-1.7B original tiende a generar caracteres en chino simplificado o vocabulario cantonés de China continental, mientras que esta variante produce de forma nativa chino tradicional de Hong Kong con vocabulario coloquial autentico y mantiene las palabras en ingles sin traducir. La version actual v2.1 (14 de noviembre de 2026, con el tensor protegido Q6_K_H anadido el 21 de noviembre de 2026) incorpora alineamiento para sesgo por contexto y vocabulario de hotwords, y mejora cinco de los seis conjuntos de test estandar de cantonés.

Su relevancia actual radica en que los pesos GGUF permiten ejecutar el modelo en `llama-server` y en Munia, con cuantizaciones de entre 1,06 y 1,83 GB, lo que lo hace viable en hardware modesto. El repositorio acumula unas 12.103 descargas y 7 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (fine-tuning de Qwen3-ASR-1.7B; incluye encoder de audio mmproj) |
| Parametros totales | 1.720.574.976 (1,7B) segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q6_K_H (protegida), Q8_0; encoder de audio mmproj en Q8_0 |
| Idiomas soportados | cantonés `yue` (concretamente `yue-HK`), chino `zh` y ingles `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existen pesos originales BF16 en Transformers en el repo base) |

Tamano de cada fichero:

| Fichero | Cuantizacion | Tamano |
|---|---|---:|
| `Qwen3-ASR-1.7B-Cantonese-HK.Q4_K_M.gguf` | Q4_K_M | 1.107.404.736 bytes (1,06 GB) |
| `Qwen3-ASR-1.7B-Cantonese-HK.Q6_K.gguf` | Q6_K | 1.417.750.464 bytes (1,42 GB) |
| `Qwen3-ASR-1.7B-Cantonese-HK.Q6_K_H.gguf` | Q6_K_H (recomendada) | 1.507.332.032 bytes (1,51 GB) |
| `Qwen3-ASR-1.7B-Cantonese-HK-Q8_0.gguf` | Q8_0 | 1.834.422.208 bytes (1,83 GB) |
| `Qwen3-ASR-1.7B-Cantonese-HK.mmproj-Q8_0.gguf` | Q8_0 (encoder de audio) | 355.709.216 bytes (356 MB) |

## Arquitectura y entrenamiento

No se proporcionan detalles sobre la arquitectura interna (tipo de transformer, configuracion de capas, mecanismo de atencion) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico que el autor indica es que se trata de un fine-tuning de Qwen3-ASR-1.7B especializado en cantonés coloquial de Hong Kong (`yue-HK`) con code-switching ingles, y que la exportacion a GGUF se hace para `llama.cpp` (`llama-server`) y Munia.

La innovacion tecnica documentada es la cuantizacion protegida `Q6_K_H`: en la cuantizacion `Q6_K` estandar, los tensores `token_embd.weight` y `attn_v` se cuantizan de forma agresiva, lo que provocaba ocasionalmente bucles repetitivos en la transcripcion de voz real (`12,98 %` MER en el conjunto completo `T1 (1.292)`, `+0,65 puntos` respecto a BF16). Con la configuracion `--output-tensor-type f16 --token-embedding-type q8_0 --tensor-type attn_v=q8_0` (es decir, `token_embd=Q8_0`, `attn_v=Q8_0` y salida `F16`) se elimina la mayor parte de estos bucles con apenas unos 90 MiB adicionales, sin necesidad de la huella de memoria de `Q8_0`. La v2.1 anade ademas alineamiento para sesgo por contexto y vocabulario de dominio, con una reduccion de CER en comandos cortos con glosarios largos del `21,88 %` al `7,19 %` y `0,0 %` de parroting.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) para cantonés de Hong Kong y chino con grabaciones en cantonés y ingles mezclados.
- Salida nativa en chino tradicional de Hong Kong con vocabulario coloquial autentico (`係`, `喺`, `嘅`, `咗`, `㗎`, `閂`, `撚`, `屌`), a diferencia del Qwen3-ASR original que suele producir chino simplificado o caracteres de cantonés continental.
- Preservacion de palabras en ingles dentro de la transcripcion (code-switching), sin traducirlas al chino.
- Sesgo por contexto y vocabulario de hotwords: se le puede pasar un glosario o vocabulario de dominio para mejorar la transcripcion de nombres propios y terminos especificos.
- Uso conversacional segun los metadatos del Hub (tag `conversational`).
- Compatibilidad con inference endpoints del Hub (tag `endpoints_compatible`).
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, vision ni tool calling; el pipeline es exclusivamente `automatic-speech-recognition`.

## Casos de uso

- Transcripcion de reuniones y actas en cantonés de Hong Kong: con los ficheros `Q6_K_H` o `Q8_0` en `llama-server` y el encoder `mmproj-Q8_0`, se transcribe audio de conversaciones mixtas cantonés-ingles obteniendo chino tradicional y terminos en ingles en su idioma original, adecuado para actas de juntas y notas internas.
- Subtitulado de medios cantoneses: la ventana de idiomas `yue`, `zh` y `en` y el code-switching permiten generar subtitulos para videos, series o retransmisiones de Hong Kong sin postprocesar caracteres simplificados.
- Atencion al cliente en centros de contacto de Hong Kong: un sistema de ASR local con esta variante procesa llamadas reales en cliente y servidor y evita la deriva hacia chino simplificado del modelo base, manteniendo fidelidad al habla coloquial del usuario.
- Dictado y transcripcion de comandos de voz con vocabulario de dominio: gracias a la alineacion de sesgo por contexto de la v2.1 (CER del `7,19 %` en comandos cortos con glosarios largos), el modelo funciona para introduccion de ordenes en apps con campos especificos (nombres de pacientes, productos, direcciones) cargando el glosario en el prompt de contexto.
- Despliegue en entornos sin GPU dedicada: el fichero `Q4_K_M` de 1,06 GB permite ejecutar transcripcion en portatiles o mini-PC con `llama.cpp`, lo que encaja en proyectos de documentacion y accesibilidad con presupuesto reducido.
- Corpus linguistico y analisis de discurso politico: el modelo mantiene `7,16 %` de CER en el corpus LegCo (Consejo Legislativo de Hong Kong), por lo que resulta util para transcribir sesiones parlamentarias y analizar terminologia politica.
- Integracion en flujos de evaluacion de calidad del habla: el repositorio GitHub del autor incluye scripts de evaluacion y un cliente que pueden reutilizarse para medir CER sobre audio propio antes de integrar el modelo en produccion.

## Benchmarks y rendimiento

CER en los seis conjuntos de test en cantonés, con pesos BF16 y decodificacion greedy en `transformers` (revision de benchmark fijada `koelony/qwen3-asr-cantonese-hk@4d272ac`):

| Conjunto de test | Qwen3-ASR-1.7B original | v1 | v2 | v2.1 (esta version) | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (`yue_hant_hk`) | 4,20 % | 4,00 % | 3,95 % | **3,89 %** | 20,97 % |
| Common Voice `yue` | 5,46 % | **3,80 %** | 3,86 % | 3,94 % | 36,44 % |
| Common Voice 23 `zh-HK` | 7,65 % | 5,18 % | 5,09 % | **5,02 %** | 41,76 % |
| MDCC | 4,25 % | 2,53 % | 2,49 % | **2,47 %** | 34,52 % |
| LegCo (Consejo Legislativo de Hong Kong) | 7,22 % | 7,17 % | **7,16 %** | **7,16 %** | 32,15 % |
| MCE (Code-Switching Cantonés-Ingles) | No disponible | No disponible | No disponible | No disponible | No disponible |

Evaluacion de las cuantizaciones GGUF con `llama-server` sobre Vulkan (metrica L1_PURE_NEUTRAL en T1, oratype_v2 en T3 y t3_real):

| Modelo / cuantizacion | T1 Pooled (1.292) | Δ vs v2.1 Q6_K | Δ vs v2.1 BF16 | gold_core_400 | T3 (200) | t3_real (118) |
|---|---:|---:|---:|---:|---:|---:|
| v2.1 PyTorch BF16 (referencia) | 12,33 % | -0,65 pt | ref | 11,64 % | 1,00 % | 5,08 % |
| v2.1 GGUF Q6_K (heredada) | 12,98 % | ref | +0,65 pt | 12,69 % | **0,00 %** | 4,24 % |
| v2.1 GGUF Q6_K_H (recomendada) | **12,52 %** | **-0,46 pt** | +0,19 pt | **11,64 %** | 0,50 % | 4,24 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que el pipeline es exclusivamente ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos GGUF ocupan entre 1,06 GB (`Q4_K_M`) y 1,83 GB (`Q8_0`); hay que sumar el encoder de audio `mmproj-Q8_0` de 356 MB y la KV cache y buffers de `llama.cpp`. Con `Q6_K_H` (1,51 GB) mas el mmproj la huella de pesos ronda los 1,87 GB.
- GPU recomendadas: por la "Informacion de Hugging Face" solo hay datos de una evaluacion en `llama-server` con Vulkan; no se especifican modelos de GPU concretos (A100, H100, RTX 4090, etc.). Cualquier GPU con al menos 3-4 GB de VRAM deberia bastar con `Q4_K_M` o `Q6_K_H`; no hay datos publicados de latencia o throughput.
- Cabe en GPU de consumo: si, con toda probabilidad en cualquier tarjeta con 4 GB o mas de VRAM (p. ej. GTX 1650, RTX 3050 y superiores) usando `Q4_K_M` o `Q6_K_H`; tambien es ejecutable en CPU con `llama.cpp`.
- Opciones de despliegue: `llama.cpp` con `llama-server` (documentado en el README con `--output-tensor-type f16 --token-embedding-type q8_0 --tensor-type attn_v=q8_0` para `Q6_K_H`), Munia, e inference endpoints del Hub (tag `endpoints_compatible`). Para los pesos BF16 originales, `transformers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | CER FLEURS `yue_hant_hk` | CER Common Voice `yue` | Formato GGUF |
|---|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK v2.1 (este) | 1,7B | yue-HK, zh, en | Apache 2.0 | 3,89 % | 3,94 % | Si |
| Qwen3-ASR-1.7B original | 1,7B | no disponible | Apache 2.0 | 4,20 % | 5,46 % | No disponible en la informacion |
| whisper-large-v3 | no disponible | no disponible | MIT (segun conocimiento general; no consta en la informacion) | 20,97 % | 36,44 % | No disponible en la informacion |

El modelo base Qwen3-ASR-1.7B obtiene peores cifras en los cuatro conjuntos estandar (FLEURS, Common Voice `yue`, Common Voice 23 `zh-HK`, MDCC), y en Common Voice `zh-HK` la diferencia es de mas de dos puntos (`7,65 %` frente a `5,02 %`). Frente a `whisper-large-v3`, la mejora es de un orden de magnitud en cantonés (3,89 % frente a 20,97 % en FLEURS). La ventaja adicional de esta variante frente a ambas es la salida nativa en chino tradicional de Hong Kong con vocabulario coloquial y code-switching.

## Limitaciones y advertencias

- Solo se ha evaluado en cinco de los seis conjuntos anunciados: no hay resultados publicados para MCE (code-switching cantonés-ingles) en la informacion disponible.
- El modelo esta especializado en cantonés de Hong Kong; su comportamiento en mandarín estandar u otras variantes del chino no esta documentado.
- La cuantizacion `Q6_K` estandar (heredada) puede producir bucles repetitivos ocasionales en voz real; se recomienda `Q6_K_H` o `Q8_0` y evitar `Q6_K` en produccion.
- Los benchmarks de cuantizacion GGUF indican una degradacion de `+0,19 pt` respecto a BF16 en la metrica T1 incluso con `Q6_K_H`; si la precision es critica, el peso BF16 original en Transformers es la referencia.
- El repositorio ocupa 19,4 GB, aunque los ficheros individuales son pequenos; conviene descargar solo la cuantizacion necesaria.
- Riesgo de alucinacion: en tareas ASR esto se manifiesta como bucles repetitivos o parroting del glosario de sesgo por contexto; el autor reporta `0,0 %` de parroting con la configuracion v2.1 en sus pruebas, pero no hay evaluacion independiente.
- No hay informacion sobre sesgos de genero, acento o edad en los datos de entrenamiento, ni sobre el numero de horas o composicion del corpus de fine-tuning.
- No hay informacion sobre context length maxima de audio; se desconoce el limite de duracion de las grabaciones.
- La licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones de atribucion y avisos correspondientes; no se indica ninguna restriccion adicional.
- El autor es un desarrollador individual y no hay evaluacion independiente del modelo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Repositorio base BF16 (Transformers): https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Repositorio GitHub del proyecto: https://github.com/koelony/qwen3-asr-cantonese-hk
- Pagina del proyecto: https://koelony.com/asr/
- Demo en vivo: https://demo.koelony.com
- Web del autor: https://koelony.com
- Perfil del autor en Hugging Face: https://huggingface.co/joe2643
- Revision v2 del modelo: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF/tree/b1c3dc91
- Revision v1 del modelo: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF/tree/1afe540def044173f7412dc72584f803b92bfa96
