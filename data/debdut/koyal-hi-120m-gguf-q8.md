# debdut/koyal-hi-120m-gguf-q8

## Resumen

koyal-hi-120m-gguf-q8 es una conversión a formato GGUF con cuantización Q8 del modelo de reconocimiento automático del habla (ASR) `adalat-ai/koyal-hi-120m-1.0`, publicada por el usuario debdut. El modelo está diseñado específicamente para transcripción de voz en hindi (escritura devanagari) y emplea una arquitectura híbrida Conformer con decodificación TDT (Token-and-Duration Transducer) y CTC.

El original cuenta con aproximadamente 119,8 millones de parámetros y una arquitectura de 17 capas con dimensión de modelo 512, orientada a audio de 16 kHz mono en modo offline. La versión GGUF Q8 ocupa 148,5 MB en disco, lo que la hace adecuada para despliegues en entornos con recursos limitados mediante runtimes compatibles con la arquitectura `parakeet` de GGUF, como transcribe-cpp.

Su relevancia radica en ofrecer una alternativa ligera y portable para transcripción en hindi sin depender de infraestructura de GPU, aunque la información pública disponible sobre el modelo es muy escasa (sin licencia declarada, sin benchmarks publicados y sin idiomas listados en los metadatos del Hub).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 119.807.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (GGUF) |
| Idiomas soportados | Hindi (devanagari) |
| Licencia | no disponible |
| Formato de pesos | GGUF (arquitectura `parakeet`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer híbrida con decodificación TDT (Token-and-Duration Transducer) y CTC. El Conformer combina bloques de atención multi-cabeza con convoluciones, lo que resulta habitual en modelos ASR por su capacidad de capturar dependencias locales y globales en el audio. La configuración declarada incluye 17 capas, dimensión de modelo 512, 80 filtros mel, un factor de striding de 4 y un rango de duraciones de 0 a 4 para el decodificador TDT.

El modelo procesa audio offline de 16 kHz mono y preserva características como la decodificación greedy TDT y una ortografía rica (puntuación y numerales). No se dispone de información sobre el número de tokens o horas de audio utilizadas en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La versión publicada es únicamente una conversión y cuantización Q8 del modelo original `adalat-ai/koyal-hi-120m-1.0`, sin entrenamiento adicional.

## Capacidades

- Reconocimiento automático del habla (ASR) en hindi con escritura devanagari.
- Transcripción offline de audio de 16 kHz mono.
- Decodificación greedy mediante TDT (Token-and-Duration Transducer).
- Generación de texto con ortografía rica: puntuación y numerales.
- Soporte de decodificación CTC como componente híbrido de la arquitectura.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en hindi: el modelo procesa audio de 16 kHz mono en modo offline y produce texto con puntuación, lo que permite generar actas o resúmenes a partir de grabaciones sin conexión a servicios en la nube.
- Subtitulado de contenido audiovisual en hindi: al preservar puntuación y numerales, resulta adecuado para generar subtítulos con formato legible en vídeos, pódcasts o material formativo.
- Atención al cliente en hindi: puede integrarse en pipelines de transcripción de llamadas para análisis de calidad, detección de palabras clave o generación de registros textuales de conversaciones.
- Archivado y búsqueda de audio histórico: la transcripción offline permite indexar grabaciones en hindi para su posterior búsqueda textual, útil en archivos periodísticos, judiciales o institucionales.
- Aplicaciones en dispositivos con recursos limitados: con 148,5 MB en disco y cuantización Q8, el modelo puede ejecutarse en entornos de borde o sin GPU mediante runtimes ligeros compatibles con GGUF.
- Investigación en ASR de bajos recursos: al ser un modelo abierto de 120M de parámetros para hindi, sirve como línea base para experimentos de ajuste fino, comparación de arquitecturas Conformer/TDT o evaluación de técnicas de cuantización.
- Accesibilidad: transcripción de voz a texto para personas con discapacidad auditiva en contextos de habla hindi, con procesamiento local que evita el envío de audio a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 119,8 M de parámetros en Q8 (aproximadamente 1 byte por parámetro más metadatos), el peso ronda los 120-150 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería sobrada, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño de 148,5 MB en disco; también es viable en CPU.
- Opciones de despliegue: transcribe-cpp o cualquier runtime GGUF que soporte la arquitectura `parakeet`. No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koyal-hi-120m-gguf-q8 | 119,8 M | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| adalat-ai/koyal-hi-120m-1.0 | 119,8 M (aprox.) | no disponible | no disponible | no disponible | Pesos originales en Hugging Face |
| Whisper (small/medium) | 244 M / 769 M | 30 s de audio | benchmarks públicos en múltiples idiomas | MIT (versiones abiertas) | Múltiples formatos (safetensors, GGUF, etc.) |

La comparativa se limita al modelo original del que deriva esta versión y a Whisper como referencia general de ASR multilingüe. No se dispone de datos de rendimiento del modelo koyal que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo original `adalat-ai/koyal-hi-120m-1.0` antes de desplegarlo en producción.
- Idiomas: soporta únicamente hindi en escritura devanagari; no se ha documentado soporte para otros idiomas o variedades.
- Audio restringido: solo procesa audio offline de 16 kHz mono; no se ha documentado streaming ni otras frecuencias de muestreo.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto incorrecto en audio con ruido, acentos no representados en el entrenamiento o vocabulario especializado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión (WER/CER) que permita evaluar su calidad frente a alternativas.
- Dependencia de runtime específico: requiere un runtime GGUF que soporte la arquitectura `parakeet` (por ejemplo, transcribe-cpp); no hay garantía de compatibilidad con herramientas GGUF genéricas.
- Metadatos incompletos en el Hub: el repositorio no declara pipeline, idiomas ni licencia, lo que dificulta su integración automatizada en catálogos y pipelines.
- Sesgos: no se ha documentado información sobre sesgos demográficos, dialectales o de género en el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/koyal-hi-120m-gguf-q8
- Modelo original: https://huggingface.co/adalat-ai/koyal-hi-120m-1.0
