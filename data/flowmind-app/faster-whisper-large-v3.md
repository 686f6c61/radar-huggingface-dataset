# flowmind-app/faster-whisper-large-v3

## Resumen

faster-whisper-large-v3 es una conversión del modelo de reconocimiento automático del habla (ASR) openai/whisper-large-v3 al formato de CTranslate2, empaquetada para su uso con la librería faster-whisper. El repositorio aquí indexado (flowmind-app/faster-whisper-large-v3) es una copia sin modificaciones de Systran/faster-whisper-large-v3, publicada por FlowMind para que su aplicación no dependa de repositorios de terceros. Los pesos son idénticos al original; solo cambia el alojamiento.

El modelo original, Whisper large-v3, es un transformer encoder-decoder entrenado por OpenAI para transcripción y traducción de voz a texto. Large-v3 es la variante de mayor tamaño de la familia Whisper (aproximadamente 1.550 millones de parámetros) y está entrenada sobre una mezcla multilingüe de audio y texto, con capacidad para transcribir en decenas de idiomas y traducir al inglés.

La relevancia de esta versión concreta es de infraestructura: al estar convertida a CTranslate2 y guardada en FP16, permite inferencia mucho más rápida y con menor huella de memoria que la implementación original de PyTorch, lo que la hace adecuada para despliegues de transcripción en producción, incluidos entornos con GPU modesta o CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), convertido a CTranslate2 |
| Parámetros totales | aproximadamente 1.550 millones (modelo original Whisper large-v3; no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (característica de Whisper; no detallada en la información proporcionada) |
| Tipos de cuantización | pesos guardados en FP16; el tipo de cómputo se puede cambiar al cargar mediante la opción `compute_type` de CTranslate2 (INT8, INT8_FLOAT16, FLOAT32, etc.) |
| Idiomas soportados | multilingüe (modelo large-v3); lista concreta no disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo convertido); no safetensors ni GGUF |

## Arquitectura y entrenamiento

Se trata de un transformer encoder-decoder de tipo Whisper, la arquitectura de ASR de OpenAI que procesa audio en ventanas de 30 segundos y genera tokens de texto de forma autorregresiva. La conversión a CTranslate2 mediante `ct2-transformers-converter` con `--quantization float16` preserva los pesos del modelo original pero los reorganiza para el motor de inferencia de CTranslate2, que aplica optimizaciones de bajo nivel (fusión de operaciones, gestión eficiente de memoria y soporte de cuantización en tiempo de carga).

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF) corresponden al modelo original openai/whisper-large-v3 y no se detallan en la información proporcionada. Whisper se entrenó con aprendizaje supervisado sobre pares audio-texto multilingües; large-v3 incorpora mejoras respecto a versiones anteriores en varios idiomas, aunque la model card aquí disponible no aporta cifras concretas.

## Capacidades

- Transcripción de voz a texto en múltiples idiomas (modelo multilingüe large-v3).
- Traducción de voz a texto al inglés (capacidad nativa de Whisper).
- Detección automática de idioma.
- Segmentación con marcas de tiempo por segmento (inicio y fin en segundos).
- Procesamiento por lotes y streaming mediante faster-whisper.
- Inferencia acelerada en CPU y GPU gracias al backend CTranslate2.
- No soporta tool calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- No dispone de modo thinking, visión ni audio generativo más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el modelo convierte el audio en texto con marcas de tiempo, lo que permite generar actas y buscar dentro de la grabación; su formato CTranslate2 reduce el coste de inferencia frente a la implementación original.
- Subtitulado automático de vídeo: genera segmentos con inicio y fin, directamente utilizables para crear ficheros de subtítulos en pipelines de publicación de contenido.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones de call centers para análisis de calidad, búsqueda de palabras clave y cumplimiento normativo, aprovechando la velocidad de CTranslate2 en lotes.
- Indexación y búsqueda de audio: transcripción masiva de archivos de audio o pódcasts para construir índices de texto consultables, con despliegue en CPU si no hay GPU disponible.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en aplicaciones propias, al poder ejecutarse localmente sin depender de servicios externos.
- Investigación en lingüística y análisis de corpus orales: transcripción multilingüe de grabaciones para estudios, con la ventaja de que los pesos son idénticos al original de OpenAI y la licencia MIT facilita su uso académico y comercial.
- Integración en aplicaciones de escritorio o móviles: al ser una copia autocontenida en un repositorio propio, FlowMind la usa para evitar dependencias de terceros en su app, patrón replicable por otros equipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER (word error rate) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: con pesos en FP16, el modelo ocupa aproximadamente 3,1 GB en disco; en memoria de GPU se sitúa en torno a 3-4 GB para FP16 y menos con cuantización INT8 al cargar con `compute_type`.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; tarjetas como RTX 3060, RTX 4070, RTX 4090, A100 o H100 ofrecen mayor throughput. Con INT8 puede ejecutarse en GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más de VRAM; también es viable en CPU con cuantización INT8.
- Opciones de despliegue: faster-whisper (librería principal), CTranslate2 directamente, y proyectos que lo envuelven como servidores de inferencia ASR. No es compatible con vLLM, llama.cpp u Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del `compute_type` elegido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| faster-whisper-large-v3 (este) | ~1.550 M | ventanas de 30 s | MIT | CTranslate2 | Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | ventanas de 30 s | MIT | PyTorch (safetensors) | Hugging Face |
| Systran/faster-whisper-large-v3 | ~1.550 M | ventanas de 30 s | MIT | CTranslate2 | Hugging Face |
| Whisper large-v2 | ~1.550 M | ventanas de 30 s | MIT | PyTorch / CTranslate2 | Hugging Face |

La diferencia principal frente a openai/whisper-large-v3 es el motor de inferencia: CTranslate2 ofrece mayor velocidad y menor consumo de memoria que la implementación de PyTorch. Frente a large-v2, large-v3 incorpora mejoras de precisión en varios idiomas según OpenAI, aunque no se dispone de cifras en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo exclusivamente ASR: no genera texto libre, no razona ni soporta tool calling.
- Riesgo de errores de transcripción (alucinaciones de texto) en audio con ruido, acentos marcados o solapamiento de hablantes; Whisper puede inventar frases en silencios o música.
- La lista completa de idiomas soportados y su calidad relativa no se detalla en la información proporcionada.
- Procesa audio en ventanas de 30 segundos, lo que puede afectar a la coherencia en grabaciones muy largas si no se gestiona la segmentación.
- Licencia MIT: permite uso comercial, pero conviene conservar los avisos de copyright del proyecto original.
- Este repositorio es una copia de terceros (FlowMind) sin modificaciones; para producción conviene verificar la integridad de los ficheros frente al repositorio original de Systran.
- No hay métricas de rendimiento publicadas en esta ficha; la evaluación debe hacerse sobre el propio dominio de audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/faster-whisper-large-v3
- Repositorio original copiado: https://huggingface.co/Systran/faster-whisper-large-v3
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3
- Librería faster-whisper: https://github.com/systran/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Documentación de cuantización de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
