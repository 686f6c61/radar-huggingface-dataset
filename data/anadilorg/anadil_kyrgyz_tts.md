# Anadilorg/Anadil_Kyrgyz_TTS

## Resumen

AnadilKyrgyzTTS es un adaptador LoRA de síntesis de voz (text-to-speech) para el idioma kirguís (ISO 639-3: `kir`), desarrollado por Anadilorg sobre el modelo base openbmb/VoxCPM2. Se enmarca en la familia "Anadil" de adaptadores TTS para lenguas minoritarias y de bajos recursos (laz, zazaki, adigué, kurmanji, armenio, ladino), y su objetivo es dotar al kirguís de una voz sintética funcional en herramientas digitales donde apenas existe cobertura comercial. El adaptador se entrenó con 29.987 segmentos de un único hablante procedentes de la contribución `ky` de Mozilla Common Voice.

El modelo no es un transformer de texto generativo, sino un adaptador sobre un sistema TTS de dos etapas (modelo de lenguaje y módulo DiT de difusión para la generación acústica). El adaptador ocupa unos 72 MB (384 tensores, ~18,1 M parámetros en F32) y produce audio a 48 kHz. La inferencia requiere descargar los pesos del modelo base VoxCPM2 y aplicar el LoRA encima, con un consumo de memoria recomendado de ~9 GB en fp32.

Su relevancia actual reside en dos factores: la escasez de sistemas TTS abiertos para lenguas túrquicas de Asia Central y la licencia MIT, que permite uso comercial sin restricciones de atribución más allá de la propia licencia. No obstante, el alcance es deliberadamente limitado: un solo hablante, sin métricas objetivas de calidad publicadas y con ejemplos de audio que corresponden a frases vistas durante el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre VoxCPM2 (LM + capas DiT); no disponible el detalle completo de la arquitectura base |
| Parámetros totales | ~18,1 M en el adaptador (384 tensores, F32); los del modelo base no se especifican |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se distribuye en F32; el modelo base se descarga aparte) |
| Idiomas soportados | Kirguís (`kir`); la model card declara también `tr` en los metadatos |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA); el modelo base se obtiene por separado desde openbmb/VoxCPM2 |
| Frecuencia de muestreo de salida | 48 kHz |
| Método de ajuste | LoRA con r=32, α=32, aplicado a capas LM y DiT |
| Pasos de entrenamiento | 5.000 |
| Datos de entrenamiento | 29.987 segmentos, un único hablante, Common Voice `ky` (3.065 clips) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se construye sobre VoxCPM2, un sistema TTS que combina un modelo de lenguaje encargado de la predicción de tokens acústicos con un módulo DiT (Diffusion Transformer) que genera la forma de onda final. El ajuste se realizó mediante LoRA de rango 32 y α 32 aplicado simultáneamente a las capas del modelo de lenguaje y del DiT, con 5.000 pasos de entrenamiento sobre 29.987 segmentos de audio de un único contribuyente de Mozilla Common Voice en kirguís (3.065 clips originales, presumiblemente expandidos o segmentados hasta esa cifra). No se documenta el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, algo poco habitual en TTS.

La innovación técnica destacable es el propio enfoque de adaptación: en lugar de reentrenar un TTS completo para una lengua de bajos recursos, se reutiliza un modelo base multilingüe y se especializa con un adaptador de apenas 72 MB. El sistema de inferencia emplea clonación de voz zero-shot a partir de un clip de referencia (`reference_wav`), con parámetros configurables como `cfg_value` (por defecto 2.0) e `inference_timesteps` (por defecto 10), lo que sugiere un muestreo de difusión con pocos pasos para reducir latencia.

## Capacidades

- Síntesis de voz en kirguís a partir de texto escrito en alfabeto cirílico.
- Clonación de voz zero-shot: acepta un clip WAV de referencia para aproximar el timbre del hablante objetivo.
- Salida de audio a 48 kHz, adecuada para producción de contenido sin remuestreo adicional.
- Control de la calidad y el compromiso entre fidelidad y velocidad mediante `cfg_value` e `inference_timesteps`.
- Interfaz de línea de comandos (`inference.py`) y API de Python (`AnadilKyrgyzTTS.synthesize`).
- Demo local con Gradio (`demo.py`) para pruebas interactivas en el puerto 7860.
- Scripts de verificación de integridad de pesos (`test_smoke.py --weights-only`) y de prueba funcional completa.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de los LLM: es exclusivamente un sistema de síntesis de voz.

## Casos de uso

- **Locución automatizada de contenidos en kirguís:** el modelo permite generar narraciones para vídeos, audiolibros o pódcast en kirguís sin depender de un hablante nativo en plantilla, usando el clip del hablante de Common Voice como referencia de timbre.
- **Accesibilidad para usuarios kirguís:** conversión de textos digitales (noticias, documentación, avisos administrativos) a audio para personas con discapacidad visual, aprovechando la licencia MIT para integrarlo en aplicaciones de terceros.
- **Aprendizaje de idiomas:** generación de material de escucha para estudiantes de kirguís, con pronunciación controlada y repetible, útil en plataformas educativas de lenguas túrquicas.
- **Sistemas de megafonía y avisos públicos:** integración en aplicaciones de anuncios en estaciones, aeropuertos o servicios municipales de Kirguistán, donde la latencia no es crítica y el texto es corto.
- **Investigación en TTS de bajos recursos:** el adaptador sirve como punto de partida reproducible (MIT, 72 MB) para experimentar con otras lenguas de Asia Central mediante la misma receta LoRA sobre VoxCPM2.
- **Prototipado de asistentes de voz locales:** combinado con un ASR kirguís, permite construir un pipeline de voz bidireccional para demos o pruebas de concepto en entornos con poca cobertura de proveedores comerciales.
- **Doblaje de material formativo interno:** organizaciones que operan en Kirguistán pueden generar pistas de voz para cursos internos sin contratar servicios de locución, siempre que acepten la limitación de un único timbre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han calculado métricas automáticas de calidad (WER, UTMOS u otras) y que los cinco ejemplos de audio publicados corresponden a frases vistas durante el entrenamiento, por lo que no constituyen una evaluación de generalización.

## Requisitos de hardware

- **Memoria:** la model card recomienda ~9 GB de memoria para inferencia en fp32, incluyendo el modelo base VoxCPM2 y el adaptador.
- **GPU:** se prefiere CUDA; no se especifican modelos concretos de GPU. Por el consumo de 9 GB, encajan tarjetas con 12 GB o más de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A100, H100). En GPUs de 8 GB sería necesario cuantizar el modelo base, opción no documentada.
- **Consumer GPU:** sí, cabe en GPUs de consumo con al menos 12 GB de VRAM; en Apple Silicon funciona pero con mayor lentitud según el autor.
- **Despliegue:** el repositorio proporciona scripts propios (`inference.py`, `demo.py` con Gradio) y la librería `voxcpm`. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, que en cualquier caso no aplican a un sistema TTS de este tipo.
- **Latencia y throughput:** no disponibles. El parámetro `inference_timesteps=10` sugiere un muestreo de difusión de pocos pasos, pero no se publican cifras de tiempo real (RTF) ni de audio generado por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnadilKyrgyzTTS | LoRA sobre VoxCPM2 | Kirguís | 29.987 segmentos, 1 hablante | MIT | Hugging Face, 68 descargas |
| VoxCPM2 (base) | TTS completo | No disponible en la información | No disponible | No disponible en la información | Hugging Face (openbmb) |
| Otros adaptadores "Anadil" (laz, zazaki, adigué, kurmanji, armenio, ladino) | LoRA sobre VoxCPM2 | Lenguas minoritarias respectivas | No disponible | MIT (según la familia) | Hugging Face (Anadilorg) |

No se dispone de información sobre alternativas TTS específicas para kirguís con las que comparar parámetros, contexto o rendimiento; la comparación con sistemas comerciales multilingües (por ejemplo, APIs de síntesis de voz) no puede cuantificarse sin datos de benchmarks publicados.

## Limitaciones y advertencias

- **Un solo hablante:** el adaptador está entrenado sobre un único contribuyente de Common Voice; la variedad de timbres es prácticamente nula y la clonación zero-shot con otras referencias es una aproximación, no una capacidad garantizada.
- **Dataset corto y homogéneo:** 29.987 segmentos de una sola persona implican un sesgo claro hacia el estilo, acento y calidad de grabación de ese hablante.
- **Sin métricas objetivas:** no hay WER, UTMOS ni evaluaciones de inteligibilidad publicadas; los ejemplos de audio son frases de entrenamiento y no demuestran generalización a texto nuevo.
- **Riesgo de alucinación acústica:** como todo TTS, puede producir pronunciaciones incorrectas, omisiones o artefactos en palabras fuera del vocabulario observado, especialmente en neologismos, nombres propios y préstamos.
- **Cobertura limitada del kirguís:** al provenir de un corpus de lectura de Common Voice, puede degradarse en registros coloquiales, dialectos del sur o texto con mezcla de ruso, frecuente en Kirguistán.
- **Idioma `tr` en metadatos:** la model card declara turco en los metadatos de idioma, pero no se documenta entrenamiento específico en turco; no debe asumirse calidad en esa lengua.
- **Uso comercial:** la licencia MIT lo permite, pero deben respetarse las condiciones de la licencia del modelo base VoxCPM2, que no se detallan en la información disponible.
- **Clonación de voz y suplantación:** el modelo puede imitar voces a partir de un clip de referencia; es obligatorio contar con consentimiento explícito del hablante y está prohibido su uso para suplantación, engaño o fraude. Los audios generados deberían identificarse como sintéticos.
- **Dependencia del modelo base:** el adaptador no funciona de forma autónoma; requiere descargar VoxCPM2 y disponer de ~9 GB de memoria, lo que complica despliegues en entornos muy restringidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anadilorg/Anadil_Kyrgyz_TTS
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Organización Anadilorg: https://huggingface.co/Anadilorg
- Ejemplo de audio original 1: https://huggingface.co/Anadilorg/Anadil_Kyrgyz_TTS/resolve/main/samples/1.wav
- Ejemplo de audio sintetizado 1: https://huggingface.co/Anadilorg/Anadil_Kyrgyz_TTS/resolve/main/samples/1a.wav
- Mozilla Common Voice (corpus `ky`): https://commonvoice.mozilla.org/
