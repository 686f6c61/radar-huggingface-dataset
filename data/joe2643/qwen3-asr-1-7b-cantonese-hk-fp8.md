# joe2643/Qwen3-ASR-1.7B-Cantonese-HK-FP8

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-FP8 es la version cuantizada en FP8 (W8A8) del ajuste fino Qwen3-ASR-1.7B-Cantonese-HK, un modelo de reconocimiento automatico del habla (ASR) centrado en cantonés coloquial de Hong Kong con alternancia de codigo cantones-ingles. Lo publica el usuario joe2643 bajo el proyecto Koelony, a partir del modelo base koelony/Qwen3-ASR-1.7B-Cantonese-HK. Su proposito es transcribir voz en cantonés de Hong Kong y devolver texto en chino tradicional de Hong Kong, cubriendo un nicho mal servido por los sistemas ASR genericos.

El checkpoint se obtiene mediante cuantizacion data-free con `llm-compressor` 0.11.0 y el formato `compressed-tensors` 0.16.0, aplicando el esquema `FP8_DYNAMIC` (pesos FP8 E4M3 por canal, activaciones FP8 por token) unicamente a las capas `Linear` del decodificador de texto. El codificador de audio, los embeddings y `lm_head` se mantienen en BF16. El resultado reduce los pesos de 4,08 GB a 2,67 GB con una degradacion practicamente nula en precision (4,05 % de CER en FLEURS `yue_hant_hk` frente a 3,96 % del BF16 original).

Es relevante ahora porque permite desplegar un ASR especializado en cantonés de Hong Kong con vLLM en GPUs con soporte de tensor cores FP8 (Ada, Hopper o Blackwell), liberando memoria para cache KV y peticiones concurrentes. El propio autor advierte de que en una RTX 4090 el checkpoint FP8 fue mas lento que el BF16 (unas 3,6 veces), por lo que su ventaja principal es el ahorro de memoria, no la velocidad en esa GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR Qwen3-ASR con codificador de audio (`thinker.audio_tower`) y decodificador de texto transformer cuantizado |
| Parametros totales | 2.038.052.480 (2,04 mil millones) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso configura `max_model_len=4096` |
| Tipos de cuantizacion | FP8 (W8A8) con `FP8_DYNAMIC`: pesos FP8 E4M3 por canal, activaciones FP8 por token; resto en BF16 |
| Idiomas soportados | yue (cantonés), zh (chino), en (ingles); transcripcion cantonés de Hong Kong con code-switching |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), biblioteca transformers; existe version GGUF en repo separado |

Otros datos: tamano del repositorio en el Hub de 2,7 GB; herramienta de cuantizacion `llm-compressor` 0.11.0 con `compressed-tensors` 0.16.0, sin datos de calibracion (data-free); incluye `recipe.yaml`. El modelo base es koelony/Qwen3-ASR-1.7B-Cantonese-HK (BF16).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR: un codificador de audio que procesa la senal de voz y un decodificador de texto de tipo transformer que genera la transcripcion. En esta version cuantizada el decodificador concentra el cambio: las capas `Linear` de `thinker.model.layers.*` almacenan pesos en FP8 E4M3 con escala por canal y activaciones cuantizadas dinamicamente por token, mientras que `thinker.audio_tower.*`, los embeddings y `lm_head` permanecen en BF16 para preservar la precision de la entrada de audio y de la proyeccion de salida.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El ajuste fino del modelo original esta orientado a cantonés coloquial de Hong Kong y a frases mixtas con ingles (code-switching), con salida en chino tradicional de Hong Kong. Los autores describen el proyecto como un fine-tune propio sobre Qwen3-ASR-1.7B, con la estrategia de ajuste y la direccion de recogida de datos atribuidas a @sennett-lau. La cuantizacion fue data-free y no requirio dataset de calibracion.

## Capacidades

- Reconocimiento automatico del habla en cantonés de Hong Kong, incluido registro coloquial y conversacional.
- Alternancia de codigo cantones-ingles: transcribe palabras y expresiones inglesas insertadas en una frase en cantonés.
- Salida en chino tradicional de Hong Kong (segun la model card, el modelo base).
- Transcripcion por lotes (batch) de clips de audio largos y de colecciones completas mediante vLLM.
- Seleccion forzada de idioma en inferencia (`language="Cantonese"`).
- Integracion con el paquete `qwen-asr` (extra `vllm`, version 0.0.6) y con el ecosistema `transformers`.
- Produccion de texto listo para normalizacion posterior (OpenCC t2s, normalizacion de numeros, eliminacion de espacios en la evaluacion del autor).
- No se documentan capacidades de vision, audio generativo, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Transcripcion de videos y podcasts de YouTube en cantonés de Hong Kong: con hasta 1,75 horas de audio evaluadas por lotes y una tasa de error de caracter del 11,23 % en habla conversacional, el modelo es adecuado para indexar o subtitular contenido donde los ASR genericos fallan con el cantonés coloquial.
- Teclados de voz de escritorio: el modelo alimenta Munia, un teclado de voz gratuito y de codigo abierto para macOS y Windows, donde la baja latencia por clip (0,50 s de mediana en RTX 4090) es el criterio principal.
- Atencion al cliente en telefono o chat de voz para el mercado de Hong Kong: permite transcribir conversaciones con mezcla natural de cantonés e ingles (terminos tecnicos, nombres de producto) y registrar el resultado en chino tradicional.
- Generacion de subtitulos para medios y formacion: el paquete `qwen-asr` con vLLM permite procesar lotes grandes de audio; un lote de 2,65 horas se transcribio en 41,8 s en la configuracion medida.
- Documentacion clinica o legal dictada en cantonés: la salida en chino tradicional y la capacidad de forzar el idioma reducen la ambiguedad de transcripcion en dominios especializados, siempre con revision humana.
- Investigacion en linguistica y sociolinguistica: permite obtener transcripciones masivas de corpus de habla en Hong Kong para analisis de code-switching y variacion lexica.
- Despliegue en servidores con vLLM y concurrencia: al ocupar menos memoria que el BF16 (2,67 GB frente a 4,08 GB), deja mas espacio para cache KV y peticiones simultaneas en un mismo proceso.

## Benchmarks y rendimiento

Resultados publicados por el autor en RTX 4090 con vLLM 0.14.0 (mediante `qwen-asr[vllm]` 0.0.6), decodificacion greedy, idioma forzado a cantonés. CER calculada tras conversion OpenCC t2s, normalizacion de numeros y eliminacion de espacios.

| Modelo | FLEURS `yue_hant_hk` (819 clips) | Test conversacional YouTube HK (279 clips, 1,75 h) | Tiempo de lote FLEURS (2,65 h de audio) | Mediana por clip |
|---|---:|---:|---:|---:|
| BF16 | 3,96 % | 11,40 % | 11,6 s | 0,22 s |
| FP8 (este repo) | 4,05 % | 11,23 % | 41,8 s | 0,50 s |
| NVFP4A16 | 4,49 % | 12,52 % | 8,4 s | 0,13 s |

Conclusiones que da el autor: la precision es practicamente identica a BF16 (+0,09 puntos en FLEURS, -0,17 puntos en habla conversacional); el beneficio principal es un 35 % menos de peso y mas espacio de cache KV para peticiones concurrentes; en una RTX 4090 con vLLM 0.14.0 el checkpoint FP8 fue unas 3,6 veces mas lento que BF16, porque los tensor cores FP8 estan disponibles en Ada, Hopper y Blackwell (compute capability mayor o igual que 8.9) y el autor no ha medido el comportamiento en Hopper o Blackwell ni con versiones mas recientes de vLLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el ejemplo de uso fija `gpu_memory_utilization=0.5`. Los pesos ocupan 2,67 GB en FP8 (frente a 4,08 GB del BF16).
- GPU recomendadas: GPUs con tensor cores FP8 (compute capability mayor o igual que 8.9), es decir, Ada (RTX 4090, L40S), Hopper (H100, H200) y Blackwell, para aprovechar la ventaja de la cuantizacion. En RTX 4090 la medicion del autor muestra peor rendimiento que BF16.
- Caber en GPU de consumo: si; los pesos de 2,67 GB caben en GPUs con 8 GB o mas de VRAM. El autor recomienda BF16 o la variante NVFP4 si lo prioritario es velocidad en RTX 4090.
- Opciones de despliegue: vLLM mediante `qwen-asr[vllm]` 0.0.6 (probado con vLLM 0.14.0); transformers; para `llama.cpp` existe la version GGUF publicada en koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF.
- Latencia y throughput medidos (RTX 4090, vLLM 0.14.0, FP8): 41,8 s para un lote de 2,65 h de audio en FLEURS y mediana de 0,50 s por clip. Comparativa: BF16 11,6 s y 0,22 s; NVFP4A16 8,4 s y 0,13 s.
- Configuracion de referencia del autor: `gpu_memory_utilization=0.5`, `max_model_len=4096`, `max_new_tokens=256`.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | CER FLEURS yue_hant_hk | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK-FP8 (este) | 2,04 mil millones | FP8 W8A8 (decodificador) | No disponible (ejemplo con `max_model_len=4096`) | 4,05 % | Apache 2.0 | Hub y vLLM |
| Qwen3-ASR-1.7B-Cantonese-HK (BF16) | 2,04 mil millones | BF16 | No disponible | 3,96 % | Apache 2.0 | Hub y transformers |
| Variante NVFP4A16 del autor | 2,04 mil millones | NVFP4 (W4A16) | No disponible | 4,49 % | Apache 2.0 | Hub y vLLM |
| Qwen3-ASR-1.7B-Cantonese-HK-GGUF | 2,04 mil millones | GGUF | No disponible | No disponible | Apache 2.0 | Hub, `llama.cpp` |
| vrfai/Qwen3-ASR-1.7B-fp8 (modelo base Qwen3-ASR) | Aprox. 2 mil millones | FP8 | No disponible | No disponible | No disponible | Hub |

Referencias citadas por el autor con el mismo alcance de cuantizacion para el modelo base: vrfai/Qwen3-ASR-1.7B-fp8 y UrocyonF/Qwen3-ASR-1.7B-NVFP4.

## Limitaciones y advertencias

- En una RTX 4090 este checkpoint FP8 fue unas 3,6 veces mas lento que el BF16 en la medicion del autor; no hay datos de rendimiento en Hopper o Blackwell.
- Riesgo de alucinacion y errores propios de ASR: el CER es del 11,23 % en habla conversacional de YouTube, casi tres veces el de FLEURS en lectura, por lo que la calidad depende del dominio y del registro.
- Salida en chino tradicional de Hong Kong; si el consumidor espera chino simplificado o romanizacion Jyutping hace falta un paso de conversion adicional.
- El ejemplode uso fuerza `language="Cantonese"`; no se documenta el comportamiento con seleccion automatica de idioma ni con otros idiomas distintos de yue, zh y en.
- Code-switching limitado al par cantones-ingles; no se describen capacidades para otros pares de idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base koelony/Qwen3-ASR-1.7B-Cantonese-HK y de Qwen3-ASR.
- La cuantizacion FP8 afecta solo al decodificador de texto; el codificador de audio y `lm_head` siguen en BF16, de modo que el ahorro de memoria no es proporcional al total de los parametros.
- El modelo tiene 88 descargas y 0 likes en el momento de la consulta y esta creado el 11 de noviembre de 2026, por lo que su uso en produccion es reciente y poco contrastado.
- No se documentan sesgos concretos, pero un modelo entrenado para discurso de Hong Kong puede tener peor desempeño con acentos canton de Guangdong, habla formal o audio ruidoso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joe2643/Qwen3-ASR-1.7B-Cantonese-HK-FP8
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Version GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Demo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- Repositorio GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Teclado de voz Munia: https://koelony.com/munia/
- Perfil del autor en Hugging Face: https://huggingface.co/joe2643
- Repositorio de referencia de cuantizacion del modelo base: https://huggingface.co/vrfai/Qwen3-ASR-1.7B-fp8
- Variante NVFP4 de referencia: https://huggingface.co/UrocyonF/Qwen3-ASR-1.7B-NVFP4
