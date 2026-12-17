# abdullahnaeem1234/nemotron-streaming-urdu-asr

## Resumen

Nemotron Streaming Urdu ASR es un modelo de reconocimiento automático del habla (ASR) en streaming para urdu, desarrollado por el usuario abdullahnaeem1234 como ajuste fino (fine-tuning) del modelo base nvidia/nemotron-3.5-asr-streaming-0.6b de NVIDIA. Resuelve la transcripción de voz en tiempo real con baja latencia en un idioma de bajos recursos como el urdu, un caso de uso poco cubierto por los modelos ASR comerciales habituales.

El modelo emplea una arquitectura FastConformer con decodificación RNNT (Recurrent Neural Network Transducer) y streaming cache-aware, lo que permite procesar audio de forma incremental sin necesidad de disponer de la señal completa. Con aproximadamente 0,6 mil millones de parámetros, está diseñado para integrarse en agentes de voz y aplicaciones de transcripción en vivo donde la latencia y el consumo de recursos son críticos.

Su relevancia actual radica en la combinación de streaming de baja latencia, soporte para un idioma de bajos recursos y una licencia OpenMDW 1.1, lo que facilita su uso en productos orientados al mercado pakistaní y a comunidades de habla urdu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador RNNT y streaming cache-aware |
| Parametros totales | aproximadamente 0,6 mil millones (segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | urdu (ur) |
| Licencia | openmdw-1.1 (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (libreria NeMo; tamano del repo 2,6 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer, una variante optimizada del Conformer que reduce la complejidad computacional mediante downsampling de la secuencia de entrada, combinada con un decodificador RNNT. La característica diferencial es el streaming cache-aware: el modelo mantiene cachés de estado que le permiten procesar fragmentos de audio de forma incremental, emitiendo transcripciones parciales con baja latencia en lugar de esperar a la totalidad de la señal.

Se trata de un ajuste fino del modelo nvidia/nemotron-3.5-asr-streaming-0.6b sobre datos de urdu. No se dispone en la información proporcionada del número de tokens de audio de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de regularización o aumentación específicas. El autor declara evaluación sobre conjuntos de hablantes retenidos (197 hablantes en Common Voice Urdu y 60 en UrduSpeech), lo que sugiere una partición por hablante para evitar fuga de datos.

## Capacidades

- Reconocimiento automático del habla en urdu con salida de texto.
- Streaming en tiempo real con baja latencia gracias al mecanismo cache-aware.
- Transcripción incremental con emisión de resultados parciales.
- Diseñado para integración en agentes de voz y pipelines de speech-to-text.
- Soporte de audio en formato estándar a través de la librería NeMo.
- Capacidad multilingüe: no disponible (entrenado únicamente para urdu).
- Tool calling / function calling: no disponible (no es un modelo de lenguaje generativo).
- Modo thinking: no disponible.
- Visión y audio como entrada multimodal: no disponible (solo ASR).

## Casos de uso

- Subtitulado en vivo de emisiones y vídeos en urdu: el modelo procesa el audio de forma incremental y emite transcripciones parciales con baja latencia, lo que permite generar subtítulos casi en tiempo real para cadenas de televisión o plataformas de streaming dirigidas al público pakistaní.
- Agentes de voz para atención al cliente: al integrarse en un pipeline de voz a texto, el modelo transcribe las consultas del usuario en urdu con latencia reducida, habilitando asistentes conversacionales telefónicos o por VoIP en centros de atención en Pakistán.
- Transcripción de reuniones y llamadas: la naturaleza streaming permite transcribir conferencias o llamadas telefónicas en directo sin almacenar el audio completo, útil para actas automáticas y sistemas de accesibilidad.
- Sistemas de dictado y entrada de voz: el modelo puede alimentar aplicaciones de escritorio o móviles que convierten voz en texto para usuarios de urdu, un nicho con escasa oferta de ASR de calidad.
- Análisis de contenidos audiovisuales a gran escala: permite indexar y buscar automáticamente archivos de audio y vídeo en urdu (podcasts, noticias, archivos históricos) mediante transcripción por lotes con el mismo modelo.
- Integración en asistentes de voz para dispositivos IoT: su tamaño de 0,6 mil millones de parámetros y el diseño streaming lo hacen adecuado para dispositivos con recursos limitados que requieren reconocimiento de voz local en urdu.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en directo de conversaciones o contenidos en urdu para su visualización en pantalla.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| Common Voice Urdu (197 hablantes retenidos) | WER normalizado | 17,59 |
| Common Voice Urdu (197 hablantes retenidos) | CER normalizado | 6,63 |
| UrduSpeech (60 hablantes retenidos) | WER normalizado | 28,49 |
| UrduSpeech (60 hablantes retenidos) | CER normalizado | 16,86 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con aproximadamente 0,6 mil millones de parámetros, la inferencia en precisión completa (fp32) requeriría del orden de 2,4 GB de VRAM, y en fp16/bf16 alrededor de 1,2 GB, aunque estos valores son estimaciones basadas en el tamaño del modelo y no datos oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo puede ejecutarse en GPUs de consumo como RTX 3060, RTX 4070 o superiores, así como en GPUs de datacenter (A100, H100) para despliegues de alto rendimiento.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque no se confirma oficialmente.
- Opciones de despliegue: la librería NeMo (nvidia) es la indicada por el autor; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos de lenguaje, no a ASR).
- Latencia y throughput estimados: no disponible; el modelo está diseñado para streaming de baja latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron Streaming Urdu ASR (este modelo) | aproximadamente 0,6 B | streaming cache-aware | WER 17,59 en Common Voice Urdu | openmdw-1.1 (gated) | Hugging Face, acceso restringido |
| nvidia/nemotron-3.5-asr-streaming-0.6b (modelo base) | aproximadamente 0,6 B | streaming cache-aware | no disponible en la informacion | no disponible | Hugging Face (NVIDIA) |
| Otros modelos ASR en urdu | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos detallados de modelos comparables de la misma categoría (ASR streaming en urdu), por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre datasets de urdu (Common Voice Urdu, UrduSpeech), puede presentar sesgos hacia los dominios, acentos y condiciones de grabación representados en esos corpus, con rendimiento inferior en variedades dialectales o audio ruidoso.
- Riesgo de alucinación: como todo modelo ASR, puede generar transcripciones plausibles pero incorrectas en segmentos de audio ambiguo o con ruido; el WER de 28,49 en UrduSpeech indica un margen de error considerable en ese conjunto.
- Limitaciones de contexto e idioma: el modelo solo soporta urdu; no está entrenado para otros idiomas y no debe esperarse un rendimiento adecuado fuera de ese idioma.
- Restricciones de licencia: la licencia openmdw-1.1 y el acceso restringido (gated) en Hugging Face implican la necesidad de aceptar condiciones antes de la descarga; conviene revisar los términos exactos para uso comercial y redistribución.
- Caveat para producción: el modelo no ha sido verificado de forma independiente (los benchmarks figuran como "verified: false"); el tamaño del repo (2,6 GB) sugiere pesos en precisión alta y puede requerir conversión o cuantización para despliegues con restricciones de memoria.
- Dependencia de la librería NeMo: el despliegue está ligado al ecosistema NVIDIA NeMo, lo que puede limitar la portabilidad a otros frameworks de inferencia.
- Fecha de creación y actualización muy recientes (diciembre de 2026) con 0 descargas y 0 likes: el modelo carece de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abdullahnaeem1234/nemotron-streaming-urdu-asr
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
