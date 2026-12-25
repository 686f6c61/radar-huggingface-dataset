# koelony/Qwen3-ASR-1.7B-Cantonese-HK-NVFP4

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-NVFP4 es una version cuantizada a 4 bits (NVFP4A16, solo pesos) del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B-Cantonese-HK, un ajuste fino de Qwen3-ASR-1.7B orientado a cantonés coloquial de Hong Kong con mezcla de ingles (code-switching) y salida en chino tradicional de Hong Kong. Lo publica el usuario koelony (joe2643) bajo licencia Apache 2.0.

El modelo resuelve transcripcion de voz a texto para audio en cantonés de Hong Kong (tag `yue-HK`), incluyendo conversaciones informales y frases con palabras en ingles insertadas, un escenario habitual en YouTube, podcasts y atencion al cliente hongkonesa. La cuantizacion NVFP4 reduce el peso de 4,08 GB en BF16 a 2,05 GB y, segun los datos del autor, acelera la inferencia en vLLM sobre RTX 4090 (1,4x en lote y 1,7x en clips individuales frente a BF16).

Es relevante ahora porque permite ejecutar un ASR especializado en cantonés en GPUs de consumo con la mitad de memoria de pesos, a costa de una perdida medida de precision (CER de 4,49% en FLEURS `yue_hant_hk` frente a 3,96% en BF16). La arquitectura es `qwen3_asr` de tipo encoder-decodificador multimodal (torre de audio + decodificador de texto), con 1,7B de parametros nominales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_asr`: torre de audio (`thinker.audio_tower.*`) + decodificador de texto (`thinker.model.layers.*`), familias Transformers |
| Parametros totales | 1,7B (segun nombre del modelo base; recuento de parametros sin verificar en el repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; `max_model_len=4096` en el ejemplo de uso con vLLM |
| Tipos de cuantizacion | NVFP4A16: pesos FP4 E2M1 con escala FP8 por cada 16 valores y escala global FP32; activaciones en 16 bits. Encoder de audio, embeddings y `lm_head` se mantienen en BF16 |
| Idiomas soportados | `yue` (cantonés, Hong Kong), `zh` (chino), `en` (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (repo `transformers`), 2,1 GB en disco; existe variante GGUF en otro repo |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3-ASR-1.7B con 1,7B de parametros, orientado a ASR en cantonés de Hong Kong. Conserva la estructura original de `qwen3_asr` (torre de audio seguida de un modelo de lenguaje tipo Qwen3 que genera la transcripcion), pero el ajuste se ha especializado en cantonés coloquial con mezcla de ingles y salida en chino tradicional de Hong Kong. La cuantizacion afecta solo a las capas `Linear` del decodificador de texto; la torre de audio, los embeddings y el `lm_head` permanecen en BF16 para no degradar la codificacion acustica.

La cuantizacion se realizo con `llm-compressor` 0.11.0 y `compressed-tensors` 0.16.0, en modo data-free (sin calibracion). El autor indica que podria publicar una version calibrada para reducir la perdida de precision. No se han publicado datos sobre el recurso de entrenamiento del fine-tune: numero de tokens de audio, composicion del dataset, si hubo RLHF/DPO o tecnicas de alineacion, ni innovaciones como decodificacion especulativa. No hay informacion disponible sobre esos puntos.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) para cantonés de Hong Kong (`yue-HK`), con transcripcion en chino tradicional de Hong Kong.
- Soporte de code-switching cantones-ingles, pensado para conversacion informal real.
- Reconocimiento tambien en chino y en ingles, segun los idiomas declarados.
- Inferencia por lotes y por clips individuales: el autor reporta 2,65 h de audio procesadas en 8,4 s en lote y 0,13 s de mediana por clip en RTX 4090.
- Forzado de idioma en la llamada (`language="Cantonese"`), que mejora la consistencia de la salida.
- Ejecucion en vLLM mediante el paquete `qwen-asr[vllm]` 0.0.6.
- Integracion en aplicaciones de escritorio: el modelo se usa en Munia, un teclado de voz gratuito y de codigo abierto para macOS y Windows.
- No se declaran capacidades de vision, audio generativo, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Transcripcion de videos de YouTube en cantonés de Hong Kong: el modelo esta ajustado sobre 279 clips conversacionales de YouTube (1,75 h) segun la evaluacion del autor, por lo que es adecuado para subtitulado de contenido informal con mezcla de ingles.
- Teclado de voz de escritorio: Munia lo integra para dictado en macOS y Windows; la latencia de 0,13 s por clip en RTX 4090 encaja con dictado interactivo.
- Subtitulado de podcasts y entrevistas: el procesado por lotes a 8,4 s para 2,65 h de audio permite generar subtitulos de archivos largos en una sola pasada.
- Atencion al cliente en Hong Kong: transcripcion de llamadas o mensajes de voz en cantonés coloquial con terminos en ingles de negocio, usando el forzado de idioma para evitar derivas a mandarin.
- Archivado y busqueda de reuniones: convertir grabaciones mixtas cantonés-ingles a texto en chino tradicional para indexacion y busqueda posterior.
- Evaluacion comparativa de ASR cantonés: los CER publicados del autor sobre FLEURS `yue_hant_hk` y sobre el conjunto conversacional sirven como referencia para comparar variantes BF16, FP8 y NVFP4.
- Despliegue en hardware de consumo: al ocupar 2,05 GB de pesos, cabe en GPUs de gama media y permite transcripcion local sin dependencia de la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor (RTX 4090, vLLM 0.14.0 via `qwen-asr[vllm]` 0.0.6, decodificacion greedy, idioma forzado a cantonés). CER tras normalizacion OpenCC t2s, normalizacion de numeros y eliminacion de espacios.

| Modelo | FLEURS `yue_hant_hk` (819 clips) | YouTube HK conversacional (279 clips, 1,75 h) | Tiempo lote FLEURS (2,65 h) | p50 por clip |
|---|---:|---:|---:|---:|
| BF16 | 3,96% | 11,40% | 11,6 s | 0,22 s |
| FP8 | 4,05% | 11,23% | 41,8 s | 0,50 s |
| NVFP4A16 (este repo) | 4,49% | 12,52% | 8,4 s | 0,13 s |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Peso en disco y en memoria de pesos: 2,05 GB en NVFP4, frente a 4,08 GB del original en BF16. Es el dato de referencia; la VRAM total durante la ejecucion no se ha publicado.
- El ejemplo de uso configura `gpu_memory_utilization=0.5` en vLLM, sin especificar la VRAM del dispositivo de referencia.
- GPUs validadas por el autor: RTX 4090 (Ada), donde vLLM ejecuta el modelo como FP4 solo de pesos mediante el kernel Marlin y emite un aviso al respecto.
- GPUs con nucleos tensoriales FP4 nativos (Blackwell: RTX 50 series, RTX PRO 6000, B200, DGX Spark) permiten computo FP4 nativo, segun el autor.
- En GPUs Ampere y Ada no hay nucleos FP4, por lo que se usa la ruta de pesos FP4 con kernel Marlin.
- Opciones de despliegue: vLLM via `qwen-asr[vllm]`, y `llama.cpp`/Munia con la variante GGUF. El repo usa `compressed-tensors` y no es directamente compatible con cargadores sin esa capa.
- Latencia y throughput medidos en RTX 4090: 8,4 s para 2,65 h de audio en lote y 0,13 s de mediana por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / pesos | Contexto | CER FLEURS `yue_hant_hk` | CER conversacional HK | Licencia |
|---|---|---:|---|---:|---:|---|
| Qwen3-ASR-1.7B-Cantonese-HK-NVFP4 (este) | 1,7B | NVFP4A16, 2,05 GB | no disponible | 4,49% | 12,52% | Apache 2.0 |
| Qwen3-ASR-1.7B-Cantonese-HK (BF16) | 1,7B | BF16, 4,08 GB | no disponible | 3,96% | 11,40% | Apache 2.0 |
| Variante FP8 del mismo fine-tune | 1,7B | FP8 | no disponible | 4,05% | 11,23% | Apache 2.0 |

El repo se comparo tambien con la receta usada en `UrocyonF/Qwen3-ASR-1.7B-NVFP4` para el modelo base, aunque no se han publicado numeros comparativos en la informacion disponible. Existe una variante GGUF (`koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF`) para `llama.cpp` y Munia. No se han publicado comparativas con Whisper, FunAudioLLM u otros ASR en la informacion disponible.

## Limitaciones y advertencias

- Es la opcion de velocidad y tamano, no la de precision: el autor reporta +0,5 puntos de CER en FLEURS y +1,1 puntos en cantonés conversacional (10-13% relativo) frente a BF16.
- La cuantizacion es data-free (sin calibracion), lo que explica parte de la perdida; el autor contempla publicar una version calibrada.
- En RTX 4090 y GPUs Ampere/Ada no hay computo FP4 nativo; vLLM usa Marlin con pesos FP4 y emite un aviso. Los numeros publicados corresponden a esa ruta.
- El modelo esta especializado en Hong Kong: el cantonés de Canton o Macao, otros dialectos y mandarin podrian tener un rendimiento notablemente peor. No hay datos de CER fuera de `yue_hant_hk` y del conjunto conversacional propio.
- Riesgo de alucinacion relevante para ASR en audio ruidoso, musica de fondo o habla superpuesta: hay que validar con transcripcion bajo demanda y confianza.
- El CER conversacional de 12,52% indica que en audio informal y solapado comete errores frecuentes; no es apto para transcripcion verbatim de calidad sin revision humana.
- Licencia Apache 2.0: permite uso comercial, pero el repo hereda las obligaciones de atribucion de la licencia.
- La model card pide comprobaciones del recuento de parametros no verificado; no se deben inferir tamanos de VRAM de ese dato.
- No se han documentado sesgos por acento, genero o edad dentro de la model card; se recomienda evaluar con un conjunto propio antes de produccion.
- El ejemplo de uso fija `max_new_tokens=256`, insuficiente para audios largos si se trocea mal; hay que gestionar segmentacion con cuidado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-NVFP4
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Variante GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Munia (teclado de voz): https://koelony.com/munia/
- Pagina del autor: https://koelony.com
- Perfil del autor en Hugging Face: https://huggingface.co/joe2643
- Repositorio de referencia de la receta NVFP4: https://huggingface.co/UrocyonF/Qwen3-ASR-1.7B-NVFP4
