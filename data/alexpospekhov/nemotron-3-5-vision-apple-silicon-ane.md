# alexpospekhov/Nemotron-3.5-Vision-Apple-Silicon-ANE

## Resumen

Nemotron-3.5-Vision-Apple-Silicon-ANE es una conversión nativa para Apple Core AI de la torre de visión Pixtral (24 capas) y del proyector multimodal con fusión espacial del modelo nvidia/Nemotron-3.5-Embed-1B-BF16. La publica el usuario alexpospekhov y está pensada para ejecutar la codificación visual en el Neural Engine (ANE) de los chips Apple Silicon sin competir por la GPU Metal. El componente convertido suma 413,79 millones de parámetros y transforma una página de documento de 448x448 píxeles en 256 tokens visuales fusionados de 2048 dimensiones.

El interés de esta ficha radica en que demuestra una vía práctica de despliegue on-device de un codificador visual multimodal de calidad documental en hardware de consumo, con paquetes compilados ahead-of-time (.h15c.aimodelc) y verificación SHA256. No es un modelo generativo: su pipeline es image-feature-extraction, es decir, produce embeddings visuales que alimentan a un backbone Ministral3 (S=256) también portado al ANE.

La relevancia actual está en la combinación de tres factores: cuantización calibrada FP16 obligatoria para ViT profundos, layout BC1S nativo de ANE y mediciones reproducibles frente a un oráculo FP64. El repositorio ocupa 1,7 GB y se distribuye bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer Pixtral de 24 capas con atención y bloques SwiGLU en layout BC1S 1x1, más proyector Mistral3PatchMerger con fusión espacial 2x2 |
| Parametros totales | 413,79 M (torre de visión + proyector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 448x448 píxeles, rejilla de 32x32 parches) |
| Tipos de cuantizacion | FP16 calibrado (FP32 a FP16 vía Core AI); se descartó palettization 8 bits sin calibrar por desbordamiento |
| Idiomas soportados | multilingüe (el modelo base es multilingüe; el codificador visual no depende del idioma) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | paquetes compilados Core AI .h15c.aimodelc, processor_config.json y SHA256SUMS |

## Arquitectura y entrenamiento

La torre de visión procede de nvidia/Nemotron-3.5-Embed-1B-BF16 y consta de 24 bloques Pixtral con atención y SwiGLU. En esta conversión se reescribieron todos los bloques en layout BC1S de convolución 1x1 nativo de ANE, con embeddings rotatorios axiales 2D precalculados para la rejilla de parches de 32x32. El Mistral3PatchMerger sustituye `torch.nn.functional.unfold` por una equivalencia exacta de reshape y permute que coincide con el proyector original de Hugging Face con un error absoluto máximo de 2,91e-5. La conversión aplica casting calibrado de FP32 a FP16 mediante Core AI y se compila ahead-of-time con coreai-build 3610.5.4 para dos objetivos: 100 % Neural Engine y GPU Metal.

La entrada se fija en 448x448 píxeles (32x32 parches que se fusionan 2x2 en 256 tokens) y produce 256 tokens visuales fusionados de 2048 dimensiones en formato [1, 2048, 1, 256]. La normalización RGB debe hacerse en el host con las estadísticas CLIP de Pixtral (media 0,48145, 0,45783, 0,40821; desviación 0,26863, 0,26130, 0,27578). No se documentan en la información disponible los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset ni si hubo RLHF o DPO).

## Capacidades

- Codificación de imágenes de documento en embeddings visuales de 2048 dimensiones (256 tokens por página de 448x448).
- Extracción de características de imagen (pipeline image-feature-extraction) para tareas de recuperación multimodal.
- Fusión espacial 2x2 de parches mediante el proyector Mistral3PatchMerger.
- Ejecución en Neural Engine de Apple Silicon con 0 % de contención sobre la GPU Metal.
- Ejecución alternativa en GPU Metal del mismo paquete compilado.
- Integración con un backbone Ministral3 (S=256) portado al ANE para formar un pipeline de recuperación completo.
- Soporte multilingüe heredado del modelo base (el codificador visual es independiente del idioma).
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión generativa, audio ni modo de pensamiento.

## Casos de uso

- Recuperación documental on-device (RAG local): el codificador transforma cada página de 448x448 en 256 tokens de 2048 dimensiones que se indexan y comparan por similitud coseno en un almacén vectorial local, sin enviar documentos a la nube.
- Búsqueda visual en aplicaciones de escritorio para macOS: al ejecutarse en ANE con 0 % de GPU, la indexación de documentos puede convivir con otras tareas gráficas del usuario sin degradar la interfaz.
- Digitalización de archivos científicos multi-columna: el modelo está validado sobre páginas de documento científico de varias columnas, lo que lo hace adecuado para corpus técnicos y académicos.
- Clasificación y agrupamiento de imágenes por embeddings: los vectores de 2048 dimensiones permiten clustering y deduplicación de páginas escaneadas en pipelines de gestión documental.
- Filtrado previo en sistemas de atención al cliente: como etapa de recuperación de capturas o documentos adjuntos antes de pasar el resultado a un modelo de lenguaje.
- Prototipado de investigación en Apple Silicon: los runners y benchmarks incluidos en el repositorio permiten reproducir latencias y precisión frente a un oráculo FP64 para validar despliegues on-device.
- Procesamiento por lotes en portátiles con memoria unificada: el build ANE usa 782 MB de phys_footprint y 0 B de swap, lo que permite procesar lotes de páginas en equipos de 48 GB sin presión de memoria.

## Benchmarks y rendimiento

Mediciones registradas de forma síncrona en Apple M3 Max (48 GB de memoria unificada, macOS 27.3 RC) sobre una página científica multi-columna de 448x448 y verificadas contra un oráculo IEEE-754 FP64 sobre 524.288 elementos de salida.

| Variante | Tamaño (MB) | p10 (ms) | Mediana (ms) | Coseno FP64 |
|---|---:|---:|---:|---:|
| Core AI ANE FP16 | 832,4 | 239,65 | 247,57 | 0,999792 |
| Core AI GPU FP16 | 828,1 | 138,54 | 174,00 | 0,999996 |

El build ANE alcanza 33,79 dB de SNR con 0 B de swap, 782 MB de phys_footprint y una región ANE fusionada, a 4,0 páginas/s con 0 % de GPU. El build GPU Metal alcanza 51,44 dB de SNR con 23 MB de IOAccelerator, 461 MB de phys_footprint y 0 B de swap, a 5,7-7,2 páginas/s. El intento de palettization 8 bits de Core ML 9 sin calibrar reduce el tamaño a 419,9 MB y la latencia a 189,9 ms, pero desborda las activaciones del ViT de 24 capas con un error absoluto máximo de 316,8, -29,57 dB de SNR y coseno de 0,1709; por ello se descartó.

## Requisitos de hardware

- VRAM/memoria: 782 MB de phys_footprint en el build ANE y 461 MB en el build GPU Metal, con 0 B de swap en ambos casos.
- GPU recomendadas: Apple M3 Max (h15c) es el hardware de referencia medido; no se documentan otras configuraciones.
- Cabe en GPU de consumo: sí, en Apple Silicon con Neural Engine (M3 Max validado); no se reportan pruebas en GPUs NVIDIA o AMD.
- Opciones de despliegue: runtime Core AI (coreai-core 1.0.0, USE_OS_COREAI=1) con paquetes .h15c.aimodelc; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 247,57 ms de mediana y 4,0 páginas/s en ANE; 174,00 ms de mediana y 5,7-7,2 páginas/s en GPU Metal.
- Requisitos de sistema: macOS 27.3 o superior para el chip h15c.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros codificadores visuales portados a Apple Silicon. Como referencia interna del propio repositorio, la tabla siguiente compara las dos variantes compiladas y el intento descartado:

| Variante | Tamaño (MB) | Mediana (ms) | Coseno FP64 | Estado |
|---|---:|---:|---:|---|
| Core AI ANE FP16 | 832,4 | 247,57 | 0,999792 | Publicada |
| Core AI GPU FP16 | 828,1 | 174,00 | 0,999996 | Publicada |
| Core ML 9 LUT8 sin calibrar | 419,9 | 189,9 | 0,1709 | Descartada |

## Limitaciones y advertencias

- La entrada está fija en 448x448 píxeles; resoluciones superiores como 896x896 requieren una exportación estática separada.
- La cuantización FP16 calibrada es obligatoria: el casting FP16 sin calibrar sobre el ViT de 24 capas produce desbordamiento y degradación severa (coseno 0,1709).
- La normalización RGB debe realizarse en el host con las estadísticas CLIP de Pixtral antes de la inferencia; omitirla invalida los embeddings.
- El modelo no genera texto ni razona: es exclusivamente un codificador visual, por lo que debe combinarse con un backbone y un índice vectorial para tareas de recuperación.
- Solo se ha validado en Apple M3 Max con macOS 27.3 RC y coreai-core 1.0.0; el comportamiento en otros chips o versiones de sistema no está documentado.
- La licencia OpenMDW-1.1 impone condiciones específicas de uso; conviene revisar el enlace de licencia antes de un despliegue comercial.
- No se documentan sesgos conocidos, tasas de alucinación ni cobertura idiomática detallada del codificador visual en la información disponible.
- El repositorio tiene pocas descargas (38) y ningún like, lo que indica un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexpospekhov/Nemotron-3.5-Vision-Apple-Silicon-ANE
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Repositorio GitHub: https://github.com/alexpospekhov/nemo-retriever-apple-silicon
- Colección en Hugging Face: https://huggingface.co/collections/alexpospekhov/nvidia-nemotron-retriever-on-apple-neural-engine-6b1e413f1c25be2686605b4d
- Paper: https://huggingface.co/papers/2612.02850
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- DOI: 10.57967/hf/12397
