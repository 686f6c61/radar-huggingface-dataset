# istupakov/gigaam-v4-onnx

## Resumen

GigaAM v4 ONNX es una conversión al formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM v4, desarrollado originalmente por el equipo de Sber (Salute Developers). Esta versión, publicada por el usuario istupakov, está empaquetada específicamente para su uso con la librería `onnx-asr`, lo que facilita el despliegue en producción sin depender de frameworks de deep learning pesados como PyTorch.

El modelo está orientado a la transcripción de audio en ruso e inglés, con dos arquitecturas disponibles: CTC (Connectionist Temporal Classification) y RNN-T (Recurrent Neural Network Transducer). Cada variante incluye dos cabeceras de salida: una "raw" que produce texto sin formato y otra "E2E" que genera texto con capitalización, puntuación y normalización textual, compartiendo ambas el mismo codificador.

La relevancia de esta ficha radica en que ofrece una alternativa ligera y portable para integrar ASR de calidad en aplicaciones que requieren despliegue en CPU o entornos con recursos limitados, gracias al formato ONNX y a la licencia MIT. El repositorio ocupa 2,4 GB e incluye los pesos en FP32 exportados con opset 20.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador compartido con cabeceras CTC y RNN-T (transducer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantizacion | FP32 (exportación original); cuantizaciones adicionales no disponibles en la información |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 20) |
| Tamano del repositorio | 2,4 GB |
| Modelo base | ai-sage/GigaAM-v4 |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

GigaAM v4 emplea una arquitectura de reconocimiento del habla con un codificador compartido que alimenta dos cabeceras distintas: una CTC, que realiza la clasificación por fotogramas sin modelado explícito de dependencias temporales, y una RNN-T, que incorpora un predictor y un joint network para modelar la secuencia de salida de forma autorregresiva. Cada cabecera dispone de dos variantes: "raw", que emite la transcripción sin procesar, y "E2E", que aplica capitalización, puntuación y normalización textual directamente en la salida.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La exportación a ONNX se realizó con Dynamo, opset 20 y pesos en FP32, e incluye tanto las cabeceras como los vocabularios y el archivo `config.json`. El modelo base es `ai-sage/GigaAM-v4`, cuyos detalles completos de entrenamiento no se recogen en la documentación proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) para ruso e inglés.
- Transcripción con dos modos de salida: texto raw (sin formato) y texto E2E con capitalización, puntuación y normalización.
- Dos arquitecturas seleccionables: CTC (más rápida, sin modelado autorregresivo) y RNN-T (mayor precisión potencial en secuencias complejas).
- Inferencia en CPU y GPU mediante ONNX Runtime, sin dependencia de PyTorch.
- Integración directa con la librería `onnx-asr` mediante carga por nombre de modelo (`gigaam-v4-ctc`, `gigaam-v4-e2e-ctc`, `gigaam-v4-rnnt`, `gigaam-v4-e2e-rnnt`).
- Exportación de checkpoints propios fine-tuneados mediante el wrapper `GigaamASR`.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso: el modelo E2E genera texto con puntuación y mayúsculas directamente, lo que reduce el postprocesado necesario para actas o resúmenes automáticos.
- Subtitulado automático de vídeo: la variante CTC ofrece baja latencia y puede ejecutarse en CPU, adecuada para generar subtítulos en tiempo casi real en pipelines de procesamiento por lotes.
- Atención al cliente con análisis de llamadas: la transcripción de audio de soporte telefónico permite alimentar sistemas de análisis de sentimiento o extracción de entidades sin depender de servicios en la nube.
- Despliegue en entornos sin GPU: al estar en formato ONNX y ejecutarse con ONNX Runtime, puede integrarse en servidores modestos o dispositivos edge para transcripción local.
- Investigación en ASR multilingüe ruso-inglés: sirve como línea base reproducible y ligera para comparar arquitecturas CTC frente a RNN-T en el mismo codificador.
- Fine-tuning y reexportación: el wrapper `GigaamASR` permite adaptar el modelo a dominios específicos (por ejemplo, terminología médica o legal) y exportar los pesos ajustados a ONNX para producción.
- Preprocesado de datos de audio para entrenamiento de otros modelos: la transcripción masiva de corpus de audio en ruso puede automatizarse con la variante CTC por su throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 2,4 GB en FP32, por lo que la inferencia requerirá del orden de esa cifra de memoria si se carga el modelo completo, aunque el consumo real depende de la variante y del runtime.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA o DirectML); no se especifican modelos concretos en la documentación.
- CPU: el modelo está diseñado para ejecutarse en CPU mediante `onnx-asr[cpu]`, lo que lo hace apto para entornos sin acelerador.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime a través de `onnx-asr`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM v4 ONNX (este) | ru, en | CTC + RNN-T con codificador compartido | ONNX | MIT | Hugging Face |
| GigaAM v4 original (ai-sage) | ru, en | CTC + RNN-T | PyTorch (presumiblemente) | no disponible en la información | Hugging Face |
| Whisper (OpenAI) | multilingüe | Transformer encoder-decoder | PyTorch, ONNX, GGML | MIT | Hugging Face, GitHub |
| Vosk | multilingüe | Kaldi-based | varios | Apache 2.0 | GitHub, PyPI |

La comparación con Whisper y Vosk es orientativa; no se dispone de datos de rendimiento comparativo en la información proporcionada. GigaAM v4 ONNX se distingue por su enfoque específico en ruso e inglés y su empaquetado ligero para ONNX Runtime.

## Limitaciones y advertencias

- Solo soporta ruso e inglés; no es un modelo multilingüe general.
- No se dispone de información sobre sesgos demográficos, acentos o calidad en audio con ruido; se recomienda evaluar en el dominio objetivo antes de producción.
- Riesgo de alucinación inherente a los modelos ASR: pueden generar texto plausible en segmentos de audio ininteligible o silencio.
- La licencia MIT permite uso comercial, pero el modelo base `ai-sage/GigaAM-v4` podría tener condiciones adicionales no reflejadas en esta conversión; conviene verificar la licencia del modelo original.
- El rendimiento de la variante RNN-T puede ser inferior en throughput que CTC; la elección depende del equilibrio precisión/latencia requerido.
- No se documentan límites de duración de audio ni de contexto; la arquitectura ASR procesa segmentos, no secuencias arbitrariamente largas.
- Los pesos están en FP32; no se proporcionan cuantizaciones INT8 en la información disponible, lo que puede limitar el despliegue en dispositivos con memoria muy restringida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/gigaam-v4-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio GigaAM (Salute Developers): https://github.com/salute-developers/GigaAM
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de conversión: https://istupakov.github.io/onnx-asr/conversion/#gigachat-gigaam-v2v3v4
