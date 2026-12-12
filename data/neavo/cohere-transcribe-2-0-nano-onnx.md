# neavo/Cohere-Transcribe-2.0-Nano-ONNX

## Resumen

Cohere Transcribe 2.0 Nano ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, realizada por el usuario neavo. El objetivo de esta conversión es permitir la inferencia en dos entornos distintos (CPU y WebGPU) compartiendo un único fichero de pesos cuantizados, de modo que el despliegue en navegador o en aplicaciones de escritorio no requiera duplicar el almacenamiento del modelo.

El modelo resuelve la transcripción de audio en 14 idiomas con detección automática de lengua, dos modos de salida (verbatim y clean) y marcas de tiempo a nivel de palabra basadas en CTC con resolución de 80 ms. La arquitectura subyacente es un encoder-decoder de tipo transformer con atención cruzada en cuatro capas y un cabezal CTC en la capa 8 del encoder, según se desprende de los tensores descritos en la model card.

La relevancia de esta ficha radica en que se trata de una conversión de despliegue, no de un modelo nuevo: el tamaño total del repositorio es de unos 416 MB y la licencia es Apache-2.0, lo que facilita su integración en productos comerciales. No obstante, el autor advierte que no es un formato de inferencia de transformers y que la ruta WebGPU en navegador no ha sido validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con atención cruzada (4 capas en el decoder) y cabezal CTC en la capa 8 del encoder; exportado a ONNX |
| Parametros totales | no disponible (el repositorio no publica el recuento; el peso del encoder cuantizado ocupa 365,04 MB y el decoder 45,69 MB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente del segmentado por VAD; tablas RoPE recortadas a 512 pasos en el decoder) |
| Tipos de cuantizacion | Encoder: QInt8 simétrico por canal con `reduce_range=True`; decoder: 4-bit `MatMulNBits` con `block_size=32` y `accuracy_level=4`; WebGPU: desquantización a FP16 con operaciones sensibles en FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) y detección automática de lengua |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con `external_data` en `encoder.bin`); no compatible con transformers |

## Arquitectura y entrenamiento

La model card describe una estructura de dos grafos ONNX. El encoder emite en una sola pasada las cachés de atención cruzada para las cuatro capas del decoder (`ck0..3`, `cv0..3`), la máscara del encoder y los logits CTC de la capa 8 con forma `[B, S, 14965]`. El decoder opera con caché KV separada por capas (`pk0..3`, `pv0..3` a `nk0..3`, `nv0..3`), proyecta únicamente el último token en cada paso y comparte los pesos de embedding y de proyección de salida en 4 bits, coherente con `tie_word_embeddings: true` del modelo original.

La conversión aplica decisiones de ingeniería orientadas a la portabilidad. En CPU, la cuantización QInt8 con `reduce_range=True` limita los pesos al rango [-63, 63] para evitar desbordamientos de acumulación de 16 bits en CPUs AVX2 antiguas sin VNNI, manteniendo el rendimiento en AVX-VNNI y ARM SDOT. En WebGPU, los mismos pesos se desquantizan a FP16 para las multiplicaciones matriciales, mientras que el subsampler, RMSNorm, RoPE y softmax se mantienen en FP32 para evitar desbordamientos en audios largos. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO, ya que la model card se centra exclusivamente en la exportación.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas con detección automática de lengua mediante el token `<|unklang|>`.
- Dos modos de transcripción: `verbatim` (token 221) para transcripción literal y `clean` (token 222) para salida normalizada.
- Marcas de tiempo a nivel de palabra con resolución de 80 ms generadas por el cabezal CTC del encoder.
- Procesamiento de audio largo mediante segmentado con VAD, con recomendación de añadir ±200 ms de margen en cada segmento para reducir omisiones en los extremos.
- Inferencia en CPU (multihilo y micro-batching) y en WebGPU con decoder en CPU.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera marcas de tiempo por palabra cada 80 ms, lo que permite construir ficheros de subtítulos con sincronización fina a partir de audio de 16 kHz segmentado por VAD.
- Transcripción de reuniones y entrevistas: con una velocidad de 94 a 102 veces el tiempo real en CPU según las pruebas del autor, un audio de una hora se procesa en torno a 35-40 segundos, adecuado para pipelines por lotes.
- Aplicaciones de escritorio sin GPU: la ruta CPU con cuantización QInt8 y bajo consumo de memoria (1,67 GB en configuración de 2×2 hilos) permite integrar la transcripción en equipos sin acelerador dedicado.
- Despliegue en navegador: la ruta WebGPU con encoder en GPU y decoder en CPU está pensada para ONNX Runtime Web, aunque el autor indica que esta ruta aún no ha sido validada en navegador.
- Indexación y búsqueda de archivos de audio: la transcripción con timestamps por palabra facilita la alineación con metadatos y la búsqueda por fragmentos.
- Análisis de contenido multilingüe: la detección automática de idioma entre 14 lenguas sirve para clasificar y transcribir archivos de origen diverso sin configuración previa.
- Transcripción de material audiovisual japonés: las pruebas del autor sobre anime y series en japonés (CER entre 13,86 % y 17,19 %) muestran un comportamiento funcional en ese dominio.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) por tratarse de un modelo ASR. Sí incluye mediciones propias de velocidad y precisión sobre un equipo Intel Core i5-14600K con onnxruntime-node 1.30.0 en Windows:

| Muestra | Configuración | Tiempo ASR | Tiempo con VAD | Factor tiempo real | Memoria pico | CER |
|---|---|---:|---:|---:|---:|---:|
| Anime 24 min (japonés) | CPU 4×1, B=4 | 11,34 s | 15,30 s | 94,1× | 3,45 GB | 13,86 % |
| Anime 24 min (japonés) | CPU 2×2, B=2 (baja memoria) | 15,05 s | 19,00 s | 75,8× | 1,67 GB | 13,97 % |
| Anime 24 min (japonés) | WebGPU FP16 B=4 + decoder CPU | 9,76 s | 13,71 s | 105,0× | 0,80 GB | 14,12 % |
| Serie 68 min (japonés) | CPU 4×1, B=4 | 31,07 s | 40,13 s | 102,1× | 5,14 GB | 17,19 % |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el peso del encoder es de 365,04 MB y el del decoder de 45,69 MB, por lo que la huella en memoria es moderada. En las pruebas del autor el pico de memoria del proceso llegó a 5,14 GB en la configuración de mayor paralelismo.
- GPU recomendadas: no se especifican modelos concretos; la ruta WebGPU está pensada para GPUs compatibles con WebGPU y la ruta CPU para procesadores x86 con AVX2, AVX-VNNI o ARM con SDOT.
- Cabe en GPU de consumo: sí, dado el tamaño reducido de los pesos, aunque el autor no publica pruebas en GPUs de consumo concretas.
- Opciones de despliegue: ONNX Runtime (CPU y WebGPU), onnxruntime-node 1.30.0 validado; ONNX Runtime Web no validado; no es compatible con vLLM, llama.cpp, Ollama ni TGI por ser un modelo ASR y no un LLM.
- Latencia y throughput: entre 75,8× y 105,0× el tiempo real según configuración, con tiempos de 9,76 a 15,05 s para 24 minutos de audio y de 31,07 s para 68 minutos en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo base CohereLabs/cohere-transcribe-2.0-nano es el punto de partida directo de esta exportación, y esta versión añade compatibilidad ONNX y cuantización a costa de perder la integración nativa con transformers.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| neavo/Cohere-Transcribe-2.0-Nano-ONNX | no disponible | no disponible | Apache-2.0 | ONNX | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | Apache-2.0 | safetensors | Hugging Face |
| Alternativas ASR de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un formato de inferencia de transformers; requiere ONNX Runtime y la carga manual de los tensores descritos en la model card.
- La ruta WebGPU en navegador (ONNX Runtime Web) no ha sido validada; solo se ha probado onnxruntime-node 1.30.0 en Windows.
- El decoder debe ejecutarse en CPU según la recomendación del autor, lo que limita el aprovechamiento completo de la GPU.
- La precisión medida en japonés presenta CER de entre 13,86 % y 17,19 % en las pruebas del autor, valores que pueden no ser representativos de otros idiomas o dominios.
- El rendimiento depende del segmentado por VAD; sin el margen de ±200 ms recomendado pueden producirse omisiones en los extremos de cada segmento.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en dominios con ruido, acentos o audio telefónico.
- Riesgo de alucinación: no evaluado en la información disponible; en ASR este riesgo se manifiesta como sustituciones o invenciones de texto en pasajes ambiguos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano en su repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/neavo/Cohere-Transcribe-2.0-Nano-ONNX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Commit del modelo base referenciado: `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`
- ONNX Runtime: https://onnxruntime.ai/
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
