# debdut/fluid-speech-pro-q8

## Resumen

`fluid-speech-pro-q8` es una variante cuantizada en formato MLX del modelo `FluidVoice-Labs/fluid-speech-pro`, un sistema de reconocimiento automático del habla (ASR) basado en la arquitectura Parakeet TDT (Token-and-Duration Transducer). El autor de esta conversión es el usuario de Hugging Face `debdut`, que publica el modelo con cuantización de 8 bits (avg_bits=8.65) para ejecución en Apple Silicon mediante MLX.

El modelo resuelve transcripción de voz a texto en 25 idiomas europeos, con detección automática de idioma, puntuación y capitalización, marcas de tiempo a nivel de palabra y de segmento, y soporte para audio de larga duración. Su relevancia práctica radica en que, con solo 678 MB en disco y 1.162 MB de memoria pico en Metal, alcanza un RTFx de 88,6x y un WER global del 11,23 %, lo que lo hace apto para transcripción local en portátiles con chip de Apple sin depender de la nube.

El modelo tiene 185.321.918 parámetros según los metadatos del Hub y el repositorio ocupa 0,7 GB. No se dispone de información sobre la licencia ni sobre el pipeline declarado en la ficha del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer) |
| Parametros totales | 185.321.918 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (avg_bits=8.65, formato MLX) |
| Idiomas soportados | 25 idiomas europeos: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | no disponible |
| Formato de pesos | safetensors (variante MLX cuantizada) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet TDT, un transductor (transducer) con decodificación guiada por duración de token. A diferencia de los modelos encoder-decoder clásicos, el transductor predice conjuntamente el token emitido y su duración, lo que permite alinear audio y texto sin un módulo de atención cruzada completo y reduce la latencia en transcripción en streaming. La variante publicada aquí es una conversión a MLX con cuantización de 8 bits (media de 8,65 bits por peso), pensada para inferencia en hardware Apple Silicon.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla innovaciones adicionales más allá de las propias de Parakeet TDT y de las capacidades preservadas tras la cuantización: detección automática de idioma, puntuación y capitalización, marcas de tiempo y audio de larga duración.

## Capacidades

- Transcripción de voz a texto (ASR) en 25 idiomas europeos.
- Detección automática del idioma del audio.
- Puntuación y capitalización automáticas en la salida.
- Marcas de tiempo a nivel de palabra y de segmento mediante la opción `--timestamps`.
- Procesamiento de audio de larga duración.
- Inferencia local en Apple Silicon mediante MLX.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el modelo procesa audio de larga duración con marcas de tiempo por palabra, lo que permite generar actas con referencias temporales sin enviar datos a servicios externos.
- Subtitulado automático de vídeo: las marcas de tiempo por segmento y la puntuación preservada facilitan la generación de ficheros de subtítulos en varios idiomas europeos.
- Dictado y notas de voz en aplicaciones de escritorio para macOS: con 678 MB en disco y 1.162 MB de memoria pico en Metal, cabe en cualquier portátil con chip M1 o superior y funciona sin conexión.
- Atención al cliente con transcripción de llamadas: el soporte de 25 idiomas y la detección automática de idioma permiten transcribir grabaciones multilingües en un mismo pipeline.
- Documentación clínica o legal dictada: el WER bajo en inglés (3,8 %), italiano (0,0 %), ruso (0,0 %) y alemán (3,2 %) lo hace adecuado para dominios donde la precisión de la transcripción es crítica, siempre que el idioma esté entre los mejor evaluados.
- Investigación en procesamiento de voz: al ser una variante cuantizada y ligera, sirve como baseline reproducible para experimentos de ASR en entornos con recursos limitados.
- Procesado por lotes de archivos de audio en servidores con Apple Silicon: el RTFx de 88,6x indica que puede transcribir audio mucho más rápido que en tiempo real, útil para archivado masivo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano en disco | 678,0 MB |
| Memoria pico en Metal | 1162,2 MB |
| Tiempo de carga | 0,02 s |
| RTFx | 88,6x |
| WER global | 11,23 % |
| CER global | 3,04 % |

WER % / CER % por idioma:

| Idioma | WER/CER | Idioma | WER/CER | Idioma | WER/CER |
|---|---|---|---|---|---|
| bg | 13,0 / 2,7 | cs | 10,4 / 2,2 | da | 18,8 / 4,4 |
| de | 3,2 / 0,8 | el | 38,3 / 8,0 | en | 3,8 / 1,1 |
| es | 5,1 / 2,4 | et | 12,4 / 2,7 | fi | 5,6 / 0,6 |
| fr | 7,5 / 1,5 | hr | 7,8 / 2,1 | hu | 10,8 / 3,6 |
| it | 0,0 / 0,0 | lt | 13,6 / 2,3 | lv | 23,1 / 8,6 |
| mt | 17,1 / 3,2 | nl | 4,1 / 0,8 | pl | 12,9 / 4,8 |
| pt | 8,7 / 3,5 | ro | 9,4 / 1,8 | ru | 0,0 / 0,0 |
| sk | 9,6 / 3,5 | sl | 23,0 / 4,4 | sv | 20,8 / 7,9 |
| uk | 0,0 / 0,0 | | | | |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 1.162,2 MB de memoria pico en Metal según la model card.
- GPU recomendadas: chips de Apple Silicon (M1 o superior) con soporte Metal; el modelo está empaquetado para MLX, por lo que no está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip de la serie M; no se documenta soporte para GPUs de consumo NVIDIA o AMD.
- Opciones de despliegue: inferencia MLX mediante el script `scripts/parakeet_tdt_mlx_infer.py` incluido en el repositorio; descarga mediante `hf download` apuntando a un endpoint LocalHub.
- Latencia y throughput: RTFx de 88,6x (más de 88 veces tiempo real) y tiempo de carga de 0,02 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas como Whisper, Canary o Parakeet original. Los únicos datos disponibles son los del propio modelo cuantizado.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada; antes de usar el modelo en producción comercial es necesario verificar los términos de la licencia del modelo original `FluidVoice-Labs/fluid-speech-pro` y de esta conversión.
- El rendimiento varía mucho entre idiomas: el WER llega al 38,3 % en griego, 23,1 % en letón, 23,0 % en esloveno y 20,8 % en sueco, frente a valores cercanos a 0 % en italiano, ruso y ucraniano; no es adecuado para todos los idiomas por igual.
- Los valores de 0,0 % de WER en italiano, ruso y ucraniano deben interpretarse con cautela: probablemente reflejan un conjunto de evaluación pequeño o poco representativo, no una precisión perfecta.
- La cuantización de 8 bits puede introducir degradaciones menores frente al modelo original en dominios ruidosos o con acentos marcados.
- La model card no documenta sesgos conocidos, pero los modelos ASR heredan sesgos de los datos de entrenamiento en cuanto a acentos, dialectos y calidad de audio.
- El modelo está empaquetado en formato MLX, lo que limita su despliegue a hardware Apple Silicon; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Riesgo de alucinación en segmentos de silencio o audio muy degradado, común en modelos transductores.
- No se documenta longitud máxima de audio soportada ni límites de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/fluid-speech-pro-q8
- Modelo original: `FluidVoice-Labs/fluid-speech-pro` (referenciado en la model card, sin URL directa en la información disponible)
