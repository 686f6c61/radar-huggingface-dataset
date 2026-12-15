# douinc/cohere-transcribe-2.0-coreml

## Resumen

Cohere Transcribe 2.0 · Core ML es la conversión a Core ML del modelo de reconocimiento automático de voz Cohere Transcribe 2.0 de CohereLabs, realizada por el usuario douinc para su uso con FluidAudio. Se trata de un sistema ASR encoder-decoder (FastConformer de 48 capas como encoder y un decoder autorregresivo de 8 capas con atención agrupada por consultas y caché KV estática de 256 posiciones) que transcribe audio en ventanas de 35 segundos en 14 idiomas, con detección de idioma y opción de transcripción literal o limpia.

El modelo es relevante porque lleva un ASR de calidad de servidor a dispositivos Apple (iOS 17 / macOS 14 o superiores) mediante Core ML, con soporte de Neural Engine, GPU y CPU, y porque añade cabezas de alineamiento temporal (marcas de tiempo por palabra a 80 ms y fronteras de palabra a 10 ms) que permiten generar subtítulos sincronizados localmente sin depender de la nube. Los pesos son los originales de Cohere, sin cambios salvo la precisión (FP16), y se distribuyen bajo licencia Apache 2.0.

La versión Core ML ocupa 4,6 GB en el repositorio y está pensada para integrarse en la librería FluidAudio (clase `CoherePipeline` con `model: .transcribe2`), con un contrato de entrada/salida documentado para cada submodelo (encoder, decoder, cabezas de alineamiento y caché de atención cruzada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: FastConformer de 48 capas (encoder) + decoder autorregresivo de 8 capas con GQA y caché KV estática de 256 posiciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 35 s (entrada mel de 128 bins × 3500 frames; 438 frames de salida del encoder) |
| Tipos de cuantizacion | FP16 en encoder y decoder; FP32 en las cabezas de alineamiento (los logits CTC exceden el rango FP16) |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc` y `.mlpackage`), vocabulario en `vocab.json` (SentencePiece, 16.384 entradas) y `alignment_tokenizer.json` (BPE) |
| Repositorio base | CohereLabs/cohere-transcribe-2.0 (Apache 2.0, publicado el 2026-12-07) |
| Tamaño del repositorio | 4,6 GB |
| Sistema operativo minimo | iOS 17 / macOS 14 |
| Libreria | Core ML / FluidAudio |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema encoder-decoder típico de los sistemas ASR modernos tipo Whisper/Conformer. El encoder es un FastConformer de 48 capas que recibe características log-mel de 128 bins (ventana de 25 ms, salto de 10 ms, preénfasis 0,97, normalización por característica sobre los frames válidos, con relleno a 35 s) en una entrada de forma `[1, 128, 3500]` y produce `hidden_states` de forma `[1, 438, 1024]` proyectados al ancho del decoder. El decoder es un transformer de 8 capas con atención agrupada por consultas (GQA) y caché KV estática de 256 posiciones, que genera tokens autorregresivamente a partir del token anterior.

Además del flujo principal, el repositorio incluye variantes del encoder (`cohere_encoder_v2` y `cohere_encoder_v3`) que exponen los estados de las capas 8 y 24 para alimentar las cabezas de alineamiento temporal, y un submodelo `cohere_cross_kv` que precalcula las claves y valores de atención cruzada una vez por ventana para acelerar la decodificación. Las cabezas de alineamiento (`cohere_alignment_head`) producen logits CTC sobre un vocabulario de alineamiento de 14.965 clases a 80 ms y logits de frontera de palabra a 10 ms; el host aplica log-softmax y log-sigmoid y ejecuta un alineamiento forzado (`torchaudio.functional.forced_align`) seguido de programación dinámica para obtener marcas de tiempo por palabra.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada. La conversión a Core ML no modifica los pesos, solo la precisión (FP16) y la estructura de los grafos; se documenta un parche específico (`cohere_encoder_v3` y `cohere_decoder_cache_external_v4`) que sustituye la operación `pow` por `mul` en la normalización RMS para evitar un fallo de precisión en el Neural Engine de algunos chips Apple (reportado en un M2 Pro con macOS 15.6).

## Capacidades

- Reconocimiento automático de voz en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Detección automática de idioma.
- Transcripción literal (verbatim) o limpia (clean), seleccionable por el usuario.
- Marcas de tiempo por palabra a resolución de 80 ms y fronteras de palabra a 10 ms mediante cabezas CTC y de frontera dedicadas.
- Procesamiento de audio en ventanas de 35 segundos con relleno a longitud fija.
- Ejecución local en dispositivos Apple mediante Core ML, con soporte de Neural Engine, GPU y CPU.
- Integración con FluidAudio (`CoherePipeline` con `model: .transcribe2`) y carga directa de los submodelos mediante el contrato documentado.
- No se menciona soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido, ya que es un modelo exclusivamente ASR.

## Casos de uso

- Subtitulado automático local en aplicaciones iOS y macOS: el modelo genera transcripciones con marcas de tiempo por palabra a 80 ms y fronteras de palabra a 10 ms, lo que permite construir archivos SRT o VTT sincronizados sin enviar audio a servidores externos.
- Transcripción de reuniones y notas de voz en el dispositivo: con ventanas de 35 s y soporte de 14 idiomas, encaja en apps de productividad que procesan grabaciones largas por segmentos y mantienen privacidad al no requerir conexión.
- Accesibilidad en tiempo real: la ejecución en Neural Engine o GPU de Apple permite integrar el modelo en aplicaciones de subtitulado en vivo para personas con discapacidad auditiva, con latencia controlada por la ventana de 35 s.
- Archivado y búsqueda de contenido audiovisual: la transcripción literal con marcas de tiempo facilita indexar podcasts, clases o entrevistas y permitir búsquedas por palabra con salto directo al instante exacto.
- Atención al cliente y análisis de llamadas: el modelo puede transcribir grabaciones de soporte en varios idiomas y alimentar pipelines de análisis de sentimiento o extracción de entidades, ejecutándose localmente para cumplir requisitos de privacidad.
- Investigación en procesamiento de voz: el contrato documentado de entradas y salidas (encoder, decoder, cabezas de alineamiento, caché de atención cruzada) permite reutilizar los submodelos en experimentos de alineamiento forzado, evaluación de ASR o entrenamiento de cabezas adicionales.
- Aplicaciones offline en dispositivos sin conectividad: al ser un paquete Core ML autocontenido, puede distribuirse dentro de una app y funcionar en modo avión, útil en entornos de campo, sanidad o defensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 4,6 GB; el encoder FP16 pesa 3,7 GB, el decoder entre 269 y 289 MB según la variante, las cabezas de alineamiento 81 MB y la caché de atención cruzada 34 MB. La memoria en tiempo de ejecución debe cubrir al menos el encoder más el decoder y las cachés, por lo que se recomienda un dispositivo con 8 GB o más de memoria unificada.
- GPU recomendadas: chips Apple con Neural Engine o GPU integrada (series M1, M2, M3, M4 y superiores). No se proporcionan requisitos para GPU NVIDIA o AMD, ya que el formato es Core ML.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 8 GB o más de memoria unificada. No aplica a GPUs NVIDIA de consumo porque el formato Core ML no es compatible.
- Opciones de despliegue: Core ML en iOS 17 / macOS 14 o superiores, a través de FluidAudio (`CoherePipeline` con `model: .transcribe2`) o cargando directamente los `.mlmodelc` con el contrato documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles. La model card menciona que la variante v5 del decoder es más rápida por paso que la v4 al recibir las claves y valores de atención cruzada precalculados, pero no se publican cifras concretas.
- Nota sobre Neural Engine: en algunos chips (reportado en un M2 Pro con macOS 15.6), las variantes antiguas que usan `pow` en la normalización RMS decodifican basura en el Neural Engine; FluidAudio carga por defecto las variantes v3/v4 con `mul`, que son correctas en ANE, GPU y CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Core ML (este) | no disponible | 35 s | 14 | Apache 2.0 | Core ML | Hugging Face (douinc) |
| Cohere Transcribe 2.0 Nano Core ML | 450 M | 35 s | no disponible | Apache 2.0 | Core ML | Hugging Face (FluidInference) |
| Cohere Transcribe 03-2026 Core ML | no disponible | no disponible | no disponible | no disponible | Core ML | Hugging Face (FluidInference) |
| CohereLabs/cohere-transcribe-2.0 (original) | no disponible | 35 s | 14 | Apache 2.0 | no disponible | Hugging Face (CohereLabs) |

La comparativa se limita a las variantes de la misma familia Cohere Transcribe, ya que la información proporcionada no incluye datos de modelos ASR de otros fabricantes (Whisper, Parakeet, etc.). El modelo Nano de 450 M es la alternativa ligera de la misma familia, pensada para dispositivos con menos memoria; la versión completa aquí descrita es el hermano de mayor tamaño. Los tres repositorios Core ML comparten nombres de archivo para que un mismo host pueda cargar los tres checkpoints.

## Limitaciones y advertencias

- Solo se distribuye en FP16 (y FP32 para las cabezas de alineamiento); no hay versión INT8, lo que limita la reducción de memoria en dispositivos con poca RAM.
- Requiere iOS 17 o macOS 14 como mínimo; no funciona en versiones anteriores ni en plataformas no Apple.
- El fallo conocido de `pow` en el Neural Engine de algunos chips obliga a usar las variantes v3/v4 del encoder y decoder; las variantes antiguas pueden producir transcripciones incorrectas en ANE.
- El modelo procesa audio en ventanas fijas de 35 s con relleno; audios más largos deben segmentarse en el host, lo que puede introducir errores en las fronteras entre segmentos.
- No se han publicado benchmarks en la información disponible, por lo que no es posible comparar su precisión con otros sistemas ASR sin evaluaciones propias.
- Riesgo de alucinación inherente a los modelos generativos de ASR, especialmente en audio con ruido, música o silencios largos.
- Sesgos conocidos: no disponibles en la información proporcionada; al cubrir 14 idiomas, el rendimiento puede variar entre ellos y no se documenta la distribución del entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de CohereLabs y la conversión es de un tercero (douinc); conviene verificar los términos del modelo original antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La integración con FluidAudio es la vía recomendada; cargar los submodelos directamente exige implementar en el host el postprocesado de alineamiento (log-softmax, log-sigmoid, alineamiento forzado y programación dinámica de fronteras de palabra).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/douinc/cohere-transcribe-2.0-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante Nano Core ML: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Variante 03-2026 Core ML: https://huggingface.co/FluidInference/cohere-transcribe-03-2026-coreml
- Librería FluidAudio: https://github.com/FluidInference/FluidAudio
