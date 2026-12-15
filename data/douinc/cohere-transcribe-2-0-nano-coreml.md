# douinc/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) de 450 millones de parámetros desarrollado por Cohere Labs y publicado bajo licencia Apache-2.0 el 7 de diciembre de 2026. Esta ficha corresponde a la conversión a Core ML realizada por el usuario douinc para su uso con FluidAudio, una librería de inferencia de audio para el ecosistema Apple (iOS 17 / macOS 14 en adelante).

La conversión mantiene los pesos originales de Cohere sin cambios más allá de la precisión, y ofrece variantes en INT8 y FP16 junto con cabezales de alineamiento para marcas de tiempo a nivel de palabra. El modelo cubre 14 idiomas, incluye detección automática de idioma y permite transcripciones literales o limpias sobre ventanas de audio de hasta 35 segundos.

Su relevancia radica en que permite ejecutar un modelo ASR multilingüe de calidad en dispositivos Apple (iPhone, iPad, Mac) aprovechando Neural Engine y GPU, sin depender de servicios en la nube. El repositorio ocupa 1,5 GB e incluye múltiples grafos optimizados para distintos propósitos (timestamps, caché de atención cruzada, compatibilidad con Neural Engine).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + decoder autorregresivo de 4 capas con GQA (cross-attention sobre el encoder) |
| Parametros totales | 450 M (según la model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 35 s (3500 frames mel, 128 bins, hop 10 ms) |
| Tipos de cuantizacion | INT8 per-channel (encoder q8), FP16 (encoder f16, decoder), FP32 (cabezales de alineamiento) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlmodelc y .mlpackage), vocab.json, tokenizer.json |
| Tamano del repositorio | 1,5 GB |
| Libreria | coreml |
| Pipeline | automatic-speech-recognition |
| Sistema minimo | iOS 17 / macOS 14 |
| Vocabulario | 16.384 piezas SentencePiece con byte fallback (`<0xNN>`) |
| Vocabulario de alineamiento (CTC) | 14.965 clases (blank en id 14.964) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder típico de ASR moderno. El encoder es un FastConformer que procesa espectrogramas log-mel de 128 bins (ventana de 25 ms, hop de 10 ms, preénfasis 0,97, normalización por feature sobre los frames válidos) y produce representaciones de 1024 dimensiones proyectadas a la anchura del decoder. El decoder es autorregresivo, de 4 capas con atención de consulta agrupada (GQA), y utiliza atención cruzada sobre la salida del encoder y una caché KV estática de 256 posiciones.

La conversión a Core ML añade varios grafos auxiliares: `cohere_encoder_v2` expone los estados de los bloques 8 y 18 del encoder, que alimentan los cabezales de alineamiento (`cohere_alignment_head`) para producir marcas de tiempo a nivel de palabra (CTC a 80 ms por frame y detección de límites de palabra a 10 ms). También se incluyen variantes `v3`/`v4` que sustituyen la operación `pow` por `mul` en la normalización RMSNorm para evitar un fallo conocido en algunos Neural Engines (reportado en un M2 Pro con macOS 15.6) donde `pow` en fp16 devuelve 1,0 para entradas pequeñas y produce decodificación corrupta. La variante `v5` del decoder consume K/V de atención cruzada precalculados (`cohere_cross_kv`) para acelerar el paso de decodificación.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens de audio utilizados ni si se aplicaron técnicas de RLHF o DPO. Esos detalles pertenecen a la model card del modelo base de Cohere Labs, no incluida en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Detección automática de idioma.
- Transcripción literal (verbatim) o limpia (clean), según la configuración del pipeline.
- Marcas de tiempo a nivel de palabra mediante cabezales CTC y de límites de palabra (resolución de 80 ms y 10 ms respectivamente).
- Procesamiento de ventanas de audio de hasta 35 segundos por pasada.
- Segmentación de palabras compatible con japonés y chino (una pieza por unidad).
- Ejecución local en dispositivos Apple mediante Core ML, con soporte de Neural Engine, GPU y CPU.
- Integración con FluidAudio mediante el pipeline `CoherePipeline` con `model: .transcribe2Nano`.

## Casos de uso

- Transcripción de reuniones y notas de voz en el dispositivo: el modelo procesa ventanas de hasta 35 s con marcas de tiempo por palabra, lo que permite generar actas sincronizadas sin enviar audio a la nube, algo crítico para aplicaciones de privacidad en iOS y macOS.
- Subtitulado automático de vídeo en apps nativas de Apple: los cabezales de alineamiento (CTC a 80 ms y límites de palabra a 10 ms) permiten generar ficheros de subtítulos con tiempos precisos por palabra directamente en el dispositivo.
- Dictado multilingüe en aplicaciones de productividad: la detección automática de idioma y el soporte de 14 lenguas permiten cambiar de idioma sin configuración manual, útil en apps de notas o mensajería.
- Búsqueda por voz en aplicaciones locales: la transcripción con timestamps habilita indexación y búsqueda sobre grabaciones de audio almacenadas en el dispositivo, sin necesidad de backend.
- Accesibilidad para personas con discapacidad auditiva: la conversión a Core ML permite integrar transcripción en tiempo real en apps de accesibilidad para iOS y macOS, aprovechando el Neural Engine para minimizar el consumo energético.
- Análisis de llamadas o entrevistas en apps de investigación cualitativa: el modelo puede transcribir grabaciones en lotes en un Mac, con marcas de tiempo que facilitan la codificación y el análisis posterior.
- Integración en pipelines de agentes de voz locales: el modelo actúa como capa ASR en arquitecturas de asistente conversacional que combinan STT, LLM y TTS ejecutándose íntegramente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del autor de la conversión no incluye métricas de WER, latencia ni throughput, y la model card del modelo base de Cohere Labs no está incluida en el material proporcionado.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el encoder INT8 ocupa 345 MB y el decoder FP16 160 MB, por lo que el conjunto q8 se sitúa en torno a 505 MB de pesos; la variante f16 del encoder añade 685 MB, elevando el total a unos 845 MB. Con los grafos auxiliares (alignment head de 51 MB, cross KV de 17 MB) el pico de memoria se aproxima a 600-900 MB según la variante.
- GPU recomendadas: no se especifican GPU de escritorio; el modelo está diseñado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) y para Neural Engine de iPhone/iPad.
- Compatibilidad con consumer GPU: no aplica en el sentido tradicional; el formato Core ML está orientado a hardware Apple. No hay pesos GGUF ni safetensors publicados en este repositorio.
- Opciones de despliegue: FluidAudio (`CoherePipeline` con `model: .transcribe2Nano`), carga directa de los `.mlmodelc` mediante Core ML, y ejecución en iOS 17+ / macOS 14+.
- Latencia y throughput: no disponibles. La variante `v5` del decoder (con K/V de atención cruzada precalculados) se describe como más rápida por paso que la `v4`, pero sin cifras concretas.
- Nota de compatibilidad: en algunos Neural Engines (reportado en M2 Pro con macOS 15.6), los grafos `v1`/`v2`/`v3` con `pow` en fp16 producen decodificación corrupta; FluidAudio carga por defecto las variantes `v3`/`v4` con `mul`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Core ML, este repo) | 450 M | 35 s por ventana | 14 | Apache-2.0 | Core ML / FluidAudio |
| Cohere Transcribe 2.0 Nano (original) | 450 M | 35 s por ventana | 14 | Apache-2.0 | Hugging Face (formato original de Cohere) |
| cohere-transcribe-03-2026-coreml (FluidInference) | no disponible | no disponible | no disponible | no disponible | Core ML / FluidAudio, mismo contrato de ficheros |
| Whisper (variantes small/medium) | 244 M - 769 M | 30 s por ventana | ~99 | MIT | Múltiples formatos (safetensors, GGUF, Core ML) |

La comparativa con Whisper se ofrece como referencia de categoría (ASR multilingüe de tamaño medio); no se dispone de datos de rendimiento comparativo en la información proporcionada. El repositorio de FluidInference `cohere-transcribe-03-2026-coreml` comparte nombres de fichero con este, lo que permite a un mismo host cargar ambos checkpoints.

## Limitaciones y advertencias

- Ventana máxima de 35 segundos por pasada; audios más largos requieren segmentación externa y concatenación de resultados.
- El modelo está empaquetado exclusivamente en Core ML, por lo que no es ejecutable en Linux, Windows ni GPUs NVIDIA sin una conversión adicional desde el modelo base.
- Fallo conocido en Neural Engine con los grafos `v1`/`v2`/`v3` (operación `pow` en fp16 devuelve 1,0 para entradas pequeñas en algunos dispositivos, reportado en M2 Pro con macOS 15.6); es imprescindible usar las variantes `v3`/`v4` o superior.
- Los cabezales de alineamiento requieren cómputo en FP32 porque los logits CTC exceden el rango de fp16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de calidad por idioma en la documentación proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la model card del modelo base de Cohere Labs para condiciones adicionales.
- El proceso de alineamiento de palabras requiere que el host ejecute `torchaudio.functional.forced_align` sobre los log-probabilidades CTC, lo que añade dependencias de PyTorch/torchaudio en el lado del host si se quieren timestamps.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/douinc/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- FluidAudio (GitHub): https://github.com/FluidInference/FluidAudio
- Repositorio Core ML relacionado: https://huggingface.co/FluidInference/cohere-transcribe-03-2026-coreml
