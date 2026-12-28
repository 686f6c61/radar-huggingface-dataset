# cstr/parakeet-ctc-1.1b-ja-GGUF

## Resumen

Parakeet CTC 1.1B (japonés) en formato GGUF es una conversión cuantizada del modelo de reconocimiento automático del habla `grider-transwithai/parakeet-ctc-1.1b-ja`, publicada por el usuario `cstr`. Se trata de una adaptación al japonés del modelo inglés `nvidia/parakeet-ctc-1.1b` de NVIDIA, con arquitectura FastConformer-CTC de 42 capas y aproximadamente 1.065 millones de parámetros. El problema que resuelve es la transcripción de audio japonés en entornos donde no se dispone de CUDA ni del pipeline Python de NeMo, mediante un runtime C++ ligero (`crispasr`, del proyecto CrispASR).

Su relevancia actual radica en que permite ejecutar un modelo de ASR de más de mil millones de parámetros en CPU o GPU modesta con ficheros de entre 674 MB (Q4_K) y 2,13 GB (F16), manteniendo el front-end mel de 80 bandas y el subsampling temporal 8x del modelo original. Frente a los decodificadores TDT pequeños para japonés, la cabeza CTC es mucho menos sensible al ruido de cuantización, lo que hace que la versión Q8_0 sea la opción por defecto recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-CTC (encoder de 42 capas, d_model 1024, cabeza CTC lineal) |
| Parametros totales | 1.065.697.665 (~1,1 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible como ventana de tokens; ventana segura de audio de ~12 s por pasada, recomendado chunking con VAD para audios largos |
| Tipos de cuantizacion | F16, Q8_0 (por defecto), Q4_K (cabeza CTC en 8 bits) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 (arquitectura base de NVIDIA bajo CC-BY-4.0) |
| Formato de pesos | GGUF / ggml (compatible con `crispasr`) |

## Arquitectura y entrenamiento

El modelo es un FastConformer-CTC: un encoder convolucional-atención de 42 capas con dimensión de modelo 1024, precedido por un stack de subsampling Conv2d con `dw_striding` que reduce la tasa temporal 8x (de 50 a 12,5 fps). La salida se decodifica con una única cabeza lineal CTC sobre el vocabulario SentencePiece, mediante decodificación voraz, sin predictor RNNT ni TDT. El front-end de audio utiliza 16 kHz mono, 80 bins mel, n_fft=512, hop=160 y ventana de 400 muestras; el filtro mel y la ventana Hann están embebidos en el GGUF para reproducir exactamente el front-end de NeMo.

El repositorio no realiza entrenamiento ni ajuste fino: es únicamente una conversión de formato y cuantización del checkpoint GAL (`parakeet-ja-gal.nemo`) del modelo upstream. Los pesos se remapean de las claves NeMo a nombres compatibles con ggml (tensores de matmul en F16; normas, sesgos y filtro mel en F32) y el F16 resultante se cuantiza a Q8_0 y Q4_K. El GGUF lleva la etiqueta de arquitectura `canary-ctc` y se ejecuta con el backend compartido FastConformer-CTC de CrispASR, no con el backend de transductor `parakeet`. Los datos de entrenamiento originales (número de tokens y composición del dataset japonés) no están documentados en la información disponible.

## Capacidades

- Transcripcion automatica de voz en japones a partir de audio WAV de 16 kHz mono.
- Decodificacion CTC voraz en una sola pasada, sin componente de alineamiento o puntuacion.
- Procesamiento de audio largo mediante chunking con deteccion de actividad de voz (VAD); ventana segura de unos 12 s por pasada.
- Ejecucion en runtime C++ ligero (`crispasr`) sin dependencias de NeMo ni de CUDA.
- No soporta tool calling, function calling ni capacidades de agente.
- No es multimodal: solo entrada de audio y salida de texto.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y llamadas en japones: el modelo procesa audio de 16 kHz mono y, combinado con VAD en `crispasr --vad`, permite segmentar conversaciones largas en bloques seguros de ~12 s y reconstruir la transcripcion completa.
- Subtitulado de contenido audiovisual japones: integrado en un pipeline de extraccion de audio con ffmpeg, el fichero Q8_0 (1,14 GB) genera transcripciones en CPU con calidad cercana a F16, adecuado para prototipado y edicion de subtitulos.
- Servicios de atencion al cliente con grabaciones: el modelo puede transcribir llamadas grabadas en servidores sin GPU dedicada, gracias a la ejecucion en C++ y a un tamano de fichero de 674 MB en Q4_K.
- Investigacion en ASR japones: la conversion reproducible desde el checkpoint GAL permite comparar el comportamiento de cuantizaciones (F16, Q8_0, Q4_K) sobre corpora como FLEURS (`ja_jp`) sin depender del pipeline Python de NeMo.
- Transcripcion en dispositivos con recursos limitados: el fichero Q4_K cabe en un entorno de 1 GB de memoria y permite ejecutar ASR japones en portatiles o mini-PC, aceptando una perdida de precision medida (22,4 % de caracteres erroneos frente al 20,2 % de Q8_0 en 12 grabaciones de FLEURS).
- Archivado y busqueda de audio historico: transcripcion masiva de grabaciones japonesas en servidores CPU mediante hilos (`-t 8`) para indexar texto y habilitar busqueda sobre el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con metricas estandar (WER, CER, MMLU, etc.). El unico dato cuantitativo es la tasa de caracteres erroneos en 12 grabaciones de FLEURS (`ja_jp`):

| Cuantizacion | Caracteres erroneos (12 grabaciones FLEURS ja_jp) |
|---|---|
| Q4_K (anterior, cabeza CTC en 4 bits) | 30,5 % |
| Q4_K (actual, cabeza CTC en 8 bits) | 22,4 % |
| Q8_0 | 20,2 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,2-2,5 GB para F16 (2,13 GB de fichero), ~1,2-1,4 GB para Q8_0 y ~700-900 MB para Q4_K, incluyendo buffers de contexto.
- GPU recomendadas: cualquier GPU con 3 GB o mas de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si; el fichero Q8_0 (1,14 GB) o Q4_K (674 MB) se ejecuta en GPUs de gama media con 2-4 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: `crispasr` (CLI C++ del proyecto CrispStrobe/CrispASR, con backend `fastconformer-ctc` autodetectado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el runtime admite paralelizacion por hilos (`-t 8`).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto audio | Licencia | Formato disponible |
|---|---|---|---|---|---|
| cstr/parakeet-ctc-1.1b-ja-GGUF | ~1,1 B | FastConformer-CTC, japones | ~12 s por pasada (con VAD) | Apache-2.0 | GGUF (F16, Q8_0, Q4_K) |
| grider-transwithai/parakeet-ctc-1.1b-ja | ~1,1 B | FastConformer-CTC, japones | No disponible | Apache-2.0 | Checkpoint NeMo (.nemo) |
| nvidia/parakeet-ctc-1.1b | ~1,1 B | FastConformer-CTC, ingles | No disponible | CC-BY-4.0 | Checkpoint NeMo |
| Decodificadores TDT japoneses pequenos | No disponible | RNNT/TDT, japones | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos referenciados en la informacion disponible; no se han encontrado datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Solo soporta japones; no esta entrenado para otros idiomas.
- El modelo deriva en ventanas single-pass largas: la ventana segura es de aproximadamente 12 s, por lo que es necesario chunking con VAD para audios mas largos.
- La cuantizacion Q4_K introduce perdida de precision medible (22,4 % de caracteres erroneos frente al 20,2 % de Q8_0 en FLEURS); se recomienda Q8_0 para transcripcion general y F16 para maxima fidelidad.
- El checkpoint no-GAL del repositorio upstream tiene pesos F32 corruptos (NaN y valores > 1e38) en las capas 26-28 del encoder; solo el checkpoint GAL es utilizable, un riesgo relevante si se intenta convertir desde el origen.
- El backend de transductor `parakeet` de `crispasr` rechaza este modelo con el error "required tensor 'decoder.embed.weight' not found"; debe usarse el backend `fastconformer-ctc`.
- No se documenta el conjunto de datos de entrenamiento japones, lo que dificulta evaluar sesgos y cobertura de acentos o dialectos.
- Bajo el Reglamento (UE) 2024/1689, los autores upstream siguen siendo los proveedores del modelo; este repositorio solo redistribuye con la misma licencia Apache-2.0 y no otorga derechos adicionales.
- La arquitectura base de NVIDIA esta bajo CC-BY-4.0, por lo que su uso puede requerir atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/parakeet-ctc-1.1b-ja-GGUF
- Modelo base: https://huggingface.co/grider-transwithai/parakeet-ctc-1.1b-ja
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-ctc-1.1b
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
