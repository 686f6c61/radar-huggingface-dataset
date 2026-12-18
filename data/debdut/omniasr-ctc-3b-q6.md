# debdut/omniasr-ctc-3b-q6

## Resumen

omniasr-ctc-3b-q6 es una conversión cuantizada a 6 bits en formato MLX del modelo de reconocimiento automático del habla facebook/omniASR-CTC-3B, publicada por el usuario debdut en Hugging Face. Se trata de un modelo CTC (Connectionist Temporal Classification) orientado a transcripción multilingüe, con soporte declarado para más de 1.600 idiomas y un vocabulario SentencePiece de 9.812 tokens. La cuantización emplea `q6` con `group_size=64`, lo que da una media de 6,62 bits por peso y reduce el repositorio a 2,5 GB en disco.

El modelo está pensado para ejecutarse en Apple Silicon mediante el framework MLX, e incluye utilidades para troceado de audio largo, streaming por fragmentos y marcas de tiempo a nivel de token CTC con un paso de 20 ms. Su relevancia radica en que permite desplegar un sistema ASR multilingüe de tamaño 3B en hardware de consumo con memoria unificada, a costa de una pérdida de precisión derivada de la cuantización y de una cobertura de idiomas evaluada solo parcialmente.

Los metadatos del Hub reportan 704.609.108 parámetros en los pesos, una cifra que no coincide con la denominación "3B" del nombre del modelo; esta discrepancia no se explica en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC ASR (reconocimiento automático del habla con Connectionist Temporal Classification), conversión MLX del modelo base facebook/omniASR-CTC-3B |
| Parametros totales | 704.609.108 según metadatos del Hub; el nombre del modelo indica 3B (discrepancia no aclarada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el audio se procesa por fragmentos con `--chunk-sec` y `--overlap-sec` |
| Tipos de cuantizacion | 6 bits MLX (`q6`, `group_size=64`, media de 6,62 bits por peso) |
| Idiomas soportados | Más de 1.600 idiomas declarados; evaluación publicada en 8 idiomas (bn, en, hi, kn, ml, mr, ta, te) |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible describe el modelo como una conversión cuantizada a MLX del checkpoint facebook/omniASR-CTC-3B. La arquitectura subyacente es un sistema ASR con decodificación CTC, que emite distribuciones por fotograma sobre un vocabulario SentencePiece de 9.812 tokens y permite obtener marcas de tiempo a nivel de token con un paso de 20 ms. No se detallan en la información proporcionada el tipo de backbone (transformer, convolucional o híbrido), el número de capas, la dimensión oculta ni la composición del dataset de entrenamiento del modelo original.

Tampoco se documentan en esta ficha el número de tokens de audio utilizados en el preentrenamiento, si hubo etapas de ajuste supervisado o preferencias, ni innovaciones técnicas más allá de las funcionalidades de inferencia añadidas en la conversión: troceado de audio largo con solapamiento, streaming fragmento a fragmento y extracción de timestamps CTC. La cuantización `q6` con `group_size=64` es la única modificación técnica explícita respecto al modelo base.

## Capacidades

- Transcripción de voz a texto multilingüe con cobertura declarada de más de 1.600 idiomas y vocabulario SentencePiece de 9.812 tokens.
- Decodificación CTC con marcas de tiempo a nivel de token (paso de 20 ms) mediante la opción `--timestamps`.
- Procesamiento de audio largo mediante troceado configurable (`--chunk-sec`, `--overlap-sec`).
- Streaming de transcripción fragmento a fragmento con `--stream`.
- Interfaz de línea de comandos (`infer_mlx.py`) y API de Python (`OmniAsrCTCMLX`) con método `transcribe` que devuelve texto y spans temporales.
- Ejecución en Apple Silicon mediante MLX, con carga del modelo en 1,36 s y pico de memoria Metal de 3.396,8 MB.
- No se documentan capacidades de traducción, diarización de hablantes, detección de idioma, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y entrevistas en Apple Silicon: el modelo procesa audio largo mediante troceado con solapamiento y devuelve marcas de tiempo por token, lo que permite generar actas con referencias temporales en un portátil con memoria unificada.
- Subtitulado automático de vídeo: la salida de timestamps a 20 ms de paso facilita la alineación de subtítulos con el audio, y el streaming permite emitir texto conforme llega el audio en lugar de esperar al final del fichero.
- Archivado y búsqueda de grabaciones multilingües: con más de 1.600 idiomas declarados, el modelo puede transcribir contenido en idiomas minoritarios para indexarlo y hacerlo buscable, siempre que se valide la calidad en el idioma concreto.
- Atención al cliente con grabaciones telefónicas: la combinación de streaming y troceado permite transcribir llamadas de forma incremental en un servidor Apple Silicon, reduciendo la latencia frente a un procesado por lotes.
- Evaluación de calidad de audio y datasets de ASR: el modelo sirve como referencia para medir WER y CER en corpus propios, con la ventaja de ejecutarse localmente sin enviar datos a terceros.
- Prototipado de aplicaciones de voz en macOS/iOS: la API de Python y el formato MLX permiten integrar la transcripción en herramientas de escritorio o en pipelines de desarrollo sin depender de servicios en la nube.
- Investigación en idiomas de bajos recursos: el vocabulario de 9.812 tokens y la cobertura declarada permiten explorar el rendimiento en idiomas indios y otros poco representados, aunque la evaluación publicada solo cubre ocho.

## Benchmarks y rendimiento

Evaluación sobre 64 muestras en 8 idiomas, según la model card:

| Metrica | Valor |
|---|---|
| Tamaño en disco (`model.safetensors`) | 2.549,8 MB |
| Pico de memoria Metal | 3.396,8 MB |
| Tiempo de carga | 1,36 s |
| RTFx | 6,8x |
| WER global | 24,03 % |
| CER global | 7,62 % |

Desglose por idioma (WER % / CER %):

| bn | en | hi | kn | ml | mr | ta | te |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 18,4 / 5,1 | 11,5 / 4,7 | 14,4 / 4,2 | 24,6 / 5,5 | 26,7 / 4,7 | 40,0 / 8,5 | 47,2 / 23,6 | 18,3 / 3,3 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible, ni métricas del modelo base sin cuantizar que permitan aislar la pérdida introducida por la cuantización `q6`.

## Requisitos de hardware

- VRAM o memoria unificada: pico de 3.396,8 MB en Metal según la model card; el fichero de pesos ocupa 2.549,8 MB en disco.
- GPU recomendadas: hardware Apple Silicon con Metal y memoria unificada suficiente para alojar el pico de 3,4 GB más el sistema operativo; no se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada, aunque el margen real depende del audio procesado y del tamaño de los fragmentos.
- Opciones de despliegue: MLX con el script `infer_mlx.py` incluido en el repositorio, o la clase `OmniAsrCTCMLX` desde Python. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 6,8x en la evaluación publicada, es decir, aproximadamente 6,8 segundos de audio transcritos por segundo de cómputo; tiempo de carga de 1,36 s.
- Descarga: la model card propone un endpoint LocalHub (`HF_ENDPOINT=http://127.0.0.1:8080`) con `hf download local/omniasr-ctc-3b-q6`; también puede descargarse desde el Hub estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omniasr-ctc-3b-q6 | 704.609.108 según Hub (nombre indica 3B) | Troceado configurable, streaming | Más de 1.600 declarados | No disponible | Hugging Face (debdut) |
| facebook/omniASR-CTC-3B | No disponible en la información proporcionada | No disponible | Más de 1.600 declarados (modelo base) | No disponible | Hugging Face (facebook) |
| Whisper large-v3 | No disponible en la información proporcionada | 30 s por ventana | ~99 | MIT (según conocimiento general, no verificado aquí) | Hugging Face (openai) |
| MMS (Meta) | No disponible en la información proporcionada | No disponible | Más de 1.000 | No disponible | Hugging Face (facebook) |

La comparación se limita a señalar alternativas de la misma categoría; no se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada, por lo que no se establece un ranking.

## Limitaciones y advertencias

- La licencia no está indicada en el repositorio; no puede asumirse uso comercial sin consultar la licencia del modelo base facebook/omniASR-CTC-3B.
- El rendimiento es muy desigual entre idiomas: el WER publicado va del 11,5 % en inglés al 47,2 % en tamil, con un CER del 23,6 % en tamil, lo que desaconseja su uso en producción en esos idiomas sin evaluación propia.
- La evaluación se realizó sobre 64 muestras y 8 idiomas; no hay evidencia publicada del rendimiento en el resto de los más de 1.600 idiomas declarados.
- La cuantización a 6 bits introduce pérdida de precisión frente al modelo base; no se publica la comparación con el checkpoint original.
- Existe una discrepancia entre el nombre del modelo (3B) y los parámetros reportados por el Hub (704,6 M) que debe verificarse antes de planificar recursos.
- El modelo está orientado a Apple Silicon y MLX; no se documenta soporte para CUDA ni para frameworks de inferencia estándar en servidor.
- No se documentan mecanismos de mitigación de sesgos, detección de alucinaciones en transcripción ni filtrado de contenido.
- El modelo no incluye diarización de hablantes ni detección de idioma, por lo que en audio multilingüe o con varios hablantes se requiere procesamiento adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado pipeline en el Hub; la madurez y el mantenimiento del proyecto no están contrastados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/omniasr-ctc-3b-q6
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-3B
