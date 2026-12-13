# alexpospekhov/Nemotron-3.5-Vision-Apple-Silicon-ANE

## Resumen

Nemotron-3.5-Vision-Apple-Silicon-ANE es una conversión nativa para Apple Core AI del torre de visión Pixtral de 24 capas y del proyector multimodal con fusión espacial (413,79 millones de parámetros) que forman parte del modelo base nvidia/Nemotron-3.5-Embed-1B-BF16 de NVIDIA. No es un modelo generativo: es un codificador de características visuales que transforma una página de documento de 448x448 píxeles en 256 tokens visuales fusionados de 2048 dimensiones, que posteriormente alimentan al backbone Ministral3 del sistema de embeddings multimodal original.

El trabajo lo publica el desarrollador independiente alexpospekhov bajo el paraguas de su proyecto nemo-retriever-apple-silicon, cuyo objetivo es llevar el pipeline de recuperación documental de NVIDIA al silicio de Apple sin dependencia de la GPU Metal. La relevancia práctica está en que demuestra una ruta de ejecución 100% sobre el Neural Engine (ANE) con 0% de contención de la GPU Metal, lo que permite ejecutar el codificador visual en paralelo con otras tareas gráficas o de cómputo en máquinas Apple Silicon.

Técnicamente, el port reescribe las 24 capas de atención y SwiGLU de Pixtral en un layout BC1S de convolución 1x1 nativo de ANE, con embeddings rotatorios axiales 2D precalculados para la rejilla de parches de 32x32, y sustituye el `unfold` del Mistral3PatchMerger por una equivalencia exacta de reshape y permute. El resultado se distribuye como paquetes compilados `.h15c.aimodelc` para Core AI, no como pesos en safetensors o GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer Pixtral de 24 capas con proyector multimodal Mistral3PatchMerger (fusión espacial 2x2) |
| Parametros totales | 413,79 M (torre de visión + proyector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base es de embeddings; el encoder procesa una imagen fija de 448x448) |
| Tipos de cuantizacion | FP16 calibrado (Core AI); se documenta un intento descartado de paletización LUT8 de 8 bits en Core ML 9 |
| Idiomas soportados | Multilingüe (heredado del modelo base) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Paquetes compilados Core AI `.h15c.aimodelc` (no safetensors ni GGUF) |
| Tamano en disco | 832,4 MB (variante ANE FP16); 828,1 MB (variante GPU FP16) |
| Resolucion de entrada | Fija 448x448 (32x32 parches, fusionados 2x2 en 256 tokens) |
| Dimension de salida | 256 tokens visuales de 2048 dimensiones |
| Libreria | coreai (coreai-core 1.0.0) |
| Modelo base | nvidia/Nemotron-3.5-Embed-1B-BF16 (relación: quantized) |

## Arquitectura y entrenamiento

El componente portado es la torre de visión Pixtral de 24 capas más el proyector Mistral3PatchMerger con fusión espacial. La entrada es una imagen de 448x448 que se divide en una rejilla de 32x32 parches; tras la fusión 2x2 se obtienen 256 tokens visuales de 2048 dimensiones. Cada bloque de atención y SwiGLU se ha reescrito en el layout BC1S de convolución 1x1 nativo del Neural Engine, con embeddings rotatorios axiales 2D precalculados para la rejilla de parches. El `torch.nn.functional.unfold` original del proyector se sustituyó por una equivalencia exacta de reshape y permute que coincide con el proyector upstream de Hugging Face con un error absoluto máximo de 2,91e-5.

El proceso de conversión aplica un casting calibrado de FP32 a FP16 mediante Core AI y compila ahead-of-time tanto para el objetivo 100% Neural Engine como para el objetivo Metal GPU con coreai-build 3610.5.4. No se ha entrenado ni ajustado ningún peso: se trata exclusivamente de una conversión de inferencia del modelo base de NVIDIA. Los pesos originales proceden de nvidia/Nemotron-3.5-Embed-1B-BF16, cuyo paper asociado es arXiv:2612.02850; los detalles de composición del dataset y de alineación (RLHF/DPO) del modelo base no se recogen en la información disponible.

## Capacidades

- Extracción de características visuales de páginas de documento a 448x448, produciendo 256 tokens visuales de 2048 dimensiones.
- Codificación de documentos multicolumna, incluidos documentos científicos con maquetación compleja (caso medido en los benchmarks del autor).
- Generación de embeddings visuales para pipelines de recuperación multimodal (RAG documental) junto al backbone Ministral3 del sistema Nemotron-3.5-Embed.
- Ejecución nativa en el Neural Engine de Apple Silicon con 0% de contención de la GPU Metal, lo que permite paralelizar con otras cargas gráficas.
- Ejecución alternativa sobre Metal GPU mediante el mismo paquete compilado (objetivo GPU).
- Soporte multilingüe heredado del modelo base (la salida son embeddings, no texto generado).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un codificador de características, no un modelo de lenguaje generativo.
- No soporta modo thinking, audio ni generación de texto.

## Casos de uso

- Recuperación documental aumentada (RAG) en local: el codificador transforma cada página de un PDF en 256 tokens visuales que se indexan junto a los embeddings de texto del backbone Ministral3, permitiendo búsqueda semántica sobre documentos escaneados sin enviar datos a la nube.
- Procesamiento por lotes de archivos científicos en un Mac: con 4,0 páginas/s en ANE y 5,7 a 7,2 páginas/s en GPU, un corpus de miles de páginas se vectoriza en horas en un M3 Max sin ocupar la GPU.
- Indexación de documentación técnica interna con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo sobre el Neural Engine, los documentos sensibles no salen del equipo.
- Extracción de características para clasificación o clustering de páginas: los embeddings de 2048 dimensiones sirven como entrada a clasificadores ligeros de tipo de página (factura, artículo, formulario) entrenados sobre las representaciones.
- Búsqueda visual de figuras y tablas: al codificar la página completa con atención sobre la rejilla de parches, el modelo captura estructura de tablas y figuras que luego se recuperan por similitud vectorial.
- Pipeline híbrido CPU/ANE/GPU en aplicaciones de escritorio: al no usar Metal, el codificador puede convivir con renderizado gráfico o con el propio LLM en GPU, repartiendo la carga entre unidades.
- Prototipado de sistemas de embeddings multimodales en Apple Silicon: sirve como bloque de visión de referencia para validar arquitecturas de recuperación antes de desplegar en servidores con GPU NVIDIA.

## Benchmarks y rendimiento

Mediciones del autor sobre Apple M3 Max (48 GB de memoria unificada, macOS 27.3 RC) con una página científica multicolumna de 448x448, verificadas contra un oráculo independiente en FP64 sobre 524.288 elementos de salida.

| Variante | Tamano (MB) | p10 (ms) | Mediana (ms) | Coseno FP64 |
|---|---:|---:|---:|---:|
| Core AI ANE FP16 | 832,4 | 239,65 | 247,57 | 0,999792 |
| Core AI GPU FP16 | 828,1 | 138,54 | 174,00 | 0,999996 |

| Metrica adicional | ANE FP16 | GPU FP16 |
|---|---:|---:|
| SNR | 33,79 dB | 51,44 dB |
| phys_footprint | 782 MB | 461 MB |
| Swap | 0 B | 0 B |
| Throughput | 4,0 páginas/s | 5,7 a 7,2 páginas/s |
| Region ANE fusionada | 1 | No aplica |
| Contencion GPU | 0% | No aplica |

El autor documenta además un intento descartado de paletización LUT8 de 8 bits en Core ML 9: reduce el tamaño a 419,9 MB y la latencia a 189,9 ms (1.123 operaciones ANE y 51 GPU), pero el casting FP16 sin calibrar desborda las activaciones profundas de las 24 capas de Pixtral hasta un error absoluto máximo de 316,8, con -29,57 dB de SNR y coseno de 0,1709. Por eso el FP16 calibrado de Core AI se considera obligatorio para este ViT.

## Requisitos de hardware

- Memoria: 782 MB de phys_footprint en ANE y 461 MB en GPU; el paquete en disco ocupa unos 830 MB.
- Plataforma: Apple Silicon con Neural Engine. El autor valida en M3 Max (identificador h15c) con macOS 27.3 o superior.
- Cabe en equipos de consumo Apple Silicon con memoria unificada suficiente (el M3 Max de 48 GB es el banco de pruebas; no se documentan pruebas en configuraciones menores).
- No hay soporte para GPU NVIDIA ni para CUDA: los paquetes `.h15c.aimodelc` son específicos de Core AI en Apple Silicon.
- Opciones de despliegue: runtime coreai (coreai-core 1.0.0) con `AIModel.load` y `SpecializationOptions` para seleccionar Neural Engine o GPU; variable de entorno `USE_OS_COREAI=1`.
- No se contemplan vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje con pesos estándar.
- Latencia y throughput medidos: 247,57 ms de mediana en ANE (4,0 páginas/s) y 174,00 ms en GPU (5,7 a 7,2 páginas/s) sobre M3 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este port (Pixtral vision tower ANE) | 413,79 M | 448x448 fijo | 256 tokens de 2048 dim | OpenMDW-1.1 | Apple Silicon (Core AI) |
| nvidia/Nemotron-3.5-Embed-1B-BF16 (original) | 1B (sistema completo) | Multimodal | Embeddings unificados texto+documento | OpenMDW-1.1 | GPU NVIDIA (BF16) |
| Core ML 9 LUT8 (variante descartada del mismo autor) | 413,79 M | 448x448 fijo | 256 tokens de 2048 dim | OpenMDW-1.1 | Apple Silicon (Core ML) |

La comparación con otros codificadores visuales de propósito general (CLIP ViT, SigLIP) no está disponible en la información proporcionada, ya que no se aportan sus métricas en este contexto ni resultados comparables sobre el mismo banco de pruebas.

## Limitaciones y advertencias

- El bucket de entrada está fijado a 448x448; resoluciones superiores como 896x896 requieren una exportación estática separada.
- Es imprescindible normalizar las entradas RGB en el host con las estadísticas CLIP de Pixtral (media 0,48145, 0,45783, 0,40821; desviación 0,26863, 0,26130, 0,27578) antes de la inferencia; omitirlo degrada la salida.
- La paletización LUT8 de 8 bits sin calibrar desborda las activaciones de las 24 capas (error absoluto máximo 316,8, coseno 0,1709) y no es apta para producción.
- El paquete solo incluye los compilados `.h15c.aimodelc` y `processor_config.json`, sin ficheros pickle; no es portable a otros runtimes.
- Dependencia estricta de plataforma: Core AI, coreai-core 1.0.0, macOS 27.3 o superior y un identificador de chip compatible (validado en h15c).
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes; su uso está limitado a extracción de características.
- El SNR en ANE (33,79 dB) es notablemente inferior al de la variante GPU (51,44 dB); si la precisión numérica es crítica, conviene usar el objetivo GPU.
- La licencia OpenMDW-1.1 impone condiciones propias que deben revisarse antes de uso comercial; los pesos originales son de NVIDIA Corporation y este port solo cambia el formato de ejecución.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados del autor.
- No se han publicado datos sobre sesgos del codificador en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexpospekhov/Nemotron-3.5-Vision-Apple-Silicon-ANE
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Paper (arXiv:2612.02850): https://huggingface.co/papers/2612.02850
- Repositorio de código y scripts: https://github.com/alexpospekhov/nemo-retriever-apple-silicon
- Colección en Hugging Face: https://huggingface.co/collections/alexpospekhov/nvidia-nemotron-retriever-on-apple-neural-engine-6b1e413f1c25be2686605b4d
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
