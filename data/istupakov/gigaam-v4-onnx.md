# istupakov/gigaam-v4-onnx

## Resumen

GigaAM v4 ONNX es la conversión al formato ONNX de los modelos GigaAM v4 desarrollados por Sber (Salute Developers), un sistema de reconocimiento automático del habla (ASR) optimizado para ruso e inglés. La conversión la mantiene istupakov como parte del ecosistema onnx-asr, una librería que permite ejecutar modelos ASR en formato ONNX sobre CPU y GPU sin depender de frameworks de deep learning completos. El modelo base es `ai-sage/GigaAM-v4`.

El paquete incluye cuatro variantes funcionales derivadas de dos arquitecturas (CTC y RNN-T), cada una con dos cabezas de salida: una "raw" que produce transcripción literal y una "E2E" que genera texto con mayúsculas, puntuación y normalización textual. Cada modelo comparte el codificador entre ambas cabezas, lo que reduce el peso total del repositorio (2,4 GB) frente a mantener cuatro redes independientes.

Su relevancia radica en la combinación de un ASR de calidad para ruso con un formato de despliegue ligero y portable (ONNX, opset 20, pesos FP32), lo que facilita la integración en servicios de producción, aplicaciones de escritorio y pipelines sin GPU dedicada. La licencia MIT del wrapper y la disponibilidad de los pesos convierten esta conversión en una opción práctica para proyectos que necesitan transcripción de voz en ruso con puntuación automática.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador compartido con cabezas CTC y RNN-T (transducer) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, procesa audio por segmentos) |
| Tipos de cuantización | FP32 (pesos exportados); cuantización adicional no documentada |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 20), exportado con Dynamo |
| Modelo base | ai-sage/GigaAM-v4 |
| Variantes incluidas | gigaam-v4-ctc, gigaam-v4-e2e-ctc, gigaam-v4-rnnt, gigaam-v4-e2e-rnnt |
| Tamaño del repositorio | 2,4 GB |

## Arquitectura y entrenamiento

El modelo base GigaAM v4 sigue una arquitectura de reconocimiento del habla con un codificador acústico compartido y dos cabezas de decodificación alternativas: CTC (Connectionist Temporal Classification) y RNN-T (Recurrent Neural Network Transducer). La conversión a ONNX exporta ambas cabezas junto con los vocabularios y un `config.json`, reutilizando el mismo codificador para las variantes raw y E2E. La exportación se realiza con TorchDynamo y opset 20 en precisión FP32.

Las cabezas "raw" generan transcripción literal sin normalización, mientras que las cabezas "E2E" aplican capitalización, puntuación y normalización de texto de forma integrada en el propio modelo. No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del corpus, ni si se emplearon técnicas de RLHF o ajuste supervisado adicional. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal específicas de esta conversión.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés.
- Dos modos de decodificación por arquitectura: CTC y RNN-T.
- Salida raw (transcripción literal) y salida E2E con mayúsculas, puntuación y normalización textual.
- Procesamiento de audio en formato WAV mediante la librería onnx-asr.
- Ejecución en CPU y GPU a través del runtime ONNX.
- Exportación de checkpoints propios o ajustados finamente mediante el wrapper `GigaamASR`.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones y actas en ruso: el modelo E2E genera texto con puntuación y mayúsculas directamente, lo que reduce el postprocesado necesario para publicar actas legibles.
- Subtitulado automático de vídeo: la variante CTC ofrece baja latencia para generar subtítulos en streaming, mientras la E2E mejora la legibilidad del resultado final.
- Atención al cliente por voz: integración en sistemas IVR para transcribir consultas de usuarios rusoparlantes y derivarlas a un agente o a un motor de intenciones.
- Indexación y búsqueda de archivos de audio: transcripción masiva de grabaciones para construir índices de texto buscables, aprovechando la ejecución en CPU sin GPU dedicada.
- Aplicaciones de escritorio y móviles: el formato ONNX y la licencia MIT permiten empaquetar el modelo en aplicaciones locales de dictado sin depender de servicios en la nube.
- Investigación en ASR: comparación de decodificadores CTC frente a RNN-T sobre el mismo codificador, y evaluación de cabezas E2E frente a raw en tareas de normalización.
- Pipelines de accesibilidad: generación de transcripciones en vivo para personas con discapacidad auditiva en entornos de habla rusa.
- Ajuste fino y reexportación: uso del wrapper `GigaamASR` para convertir checkpoints propios ajustados a dominios específicos (legal, médico, técnico) al formato ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 2,4 GB en FP32, por lo que cada variante individual requiere una fracción de esa cifra.
- GPU recomendadas: no documentadas; al ser ONNX, puede ejecutarse en cualquier GPU compatible con el runtime (CUDA, DirectML, TensorRT).
- GPU de consumo: previsiblemente viable en tarjetas con 4 GB o más de VRAM, aunque el dato no está confirmado en la información proporcionada.
- Despliegue: onnx-asr (CPU y GPU), runtime ONNX estándar; no se mencionan integraciones con vLLM, llama.cpp ni Ollama, que no aplican a modelos ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM v4 ONNX (este) | ASR CTC + RNN-T | ru, en | MIT | ONNX | Hugging Face |
| Whisper (OpenAI) | ASR encoder-decoder | multilingüe | MIT | PyTorch, ONNX, GGML | Hugging Face, múltiples runtimes |
| Vosk | ASR Kaldi-based | multilingüe | Apache 2.0 | Kaldi | Hugging Face, sitio oficial |
| NeMo (NVIDIA) | ASR toolkit | multilingüe | Apache 2.0 | NeMo, ONNX | NGC, GitHub |

La comparación detallada de parámetros y rendimiento frente a estas alternativas no está disponible en la información proporcionada. GigaAM v4 destaca por su especialización en ruso y por ofrecer cabezas E2E con puntuación integrada, una funcionalidad que en Whisper requiere postprocesado o modelos auxiliares.

## Limitaciones y advertencias

- Sesgos: no documentados; al estar entrenado principalmente para ruso, el rendimiento en inglés puede ser inferior y no se detalla en la información disponible.
- Alucinación: los modelos ASR pueden generar texto plausible en segmentos con ruido o silencio; no se han publicado estudios específicos de este comportamiento para GigaAM v4.
- Contexto e idioma: el soporte se limita a ruso e inglés; otros idiomas no están cubiertos.
- Licencia: MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base `ai-sage/GigaAM-v4` en su repositorio original.
- Dependencia de versión: la compatibilidad con GigaAM v4 en onnx-asr no está publicada en PyPI en el momento de la información, por lo que es necesario instalar desde el repositorio de GitHub.
- Formato de entrada: la API de ejemplo procesa archivos WAV; no se documentan otros formatos de audio.
- Pesos en FP32: el tamaño del repositorio (2,4 GB) puede ser elevado para despliegues en dispositivos con almacenamiento limitado; no se ofrecen variantes cuantizadas en esta conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/gigaam-v4-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio GigaAM (Salute Developers): https://github.com/salute-developers/GigaAM
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de conversión: https://istupakov.github.io/onnx-asr/conversion/#gigachat-gigaam-v2v3v4
