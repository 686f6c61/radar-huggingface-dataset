# GreenIO-On-Device/paxa-poopeyasr-50m-qnn

## Resumen

Paxa PoopeyASR 50M QNN es una versión cuantizada y empaquetada para ejecución en la NPU Hexagon (HTP) de Qualcomm del modelo de reconocimiento automático del habla `paxalabs/paxa-poopeyasr-50m`. Lo publica el colectivo GreenIO-On-Device, centrado en despliegue de modelos en dispositivos de borde, y su objetivo es permitir transcripción de voz en streaming sobre hardware móvil y embebido con aceleración NPU, sin depender de la nube.

El modelo base es un ASR de aproximadamente 50 millones de parámetros, entrenado para tailandés e inglés, lo que lo sitúa en la gama ultraligera de reconocedores de voz. Esta variante no modifica los pesos en su esencia, sino que los convierte al formato ONNX y los cuantiza para el backend QNN de Qualcomm, de modo que puedan ejecutarse sobre el Hexagon Tensor Processor de los SoCs Snapdragon. El repositorio ocupa 1,2 GB, coherente con un paquete que incluye los artefactos ONNX/QNN junto con metadatos y posibles ficheros auxiliares.

Su relevancia es práctica: cubre el hueco de ASR bilingüe tailandés-inglés ejecutable en NPU de consumo, un escenario poco atendido por los modelos ASR mainstream (Whisper, Wav2Vec2) que rara vez ofrecen artefactos QNN listos para usar. La licencia CC-BY-SA-4.0 permite uso comercial con atribución y compartir-al-igual, aunque impone condiciones que conviene revisar en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ASR de tipo transformer/CTC; la model card no detalla la arquitectura interna) |
| Parametros totales | ~50 M (según el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming; no se especifica ventana) |
| Tipos de cuantizacion | cuantización para QNN/HTP (detalle de bits no disponible); pesos en ONNX |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX con backend QNN (HTP); repo de 1,2 GB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base `paxalabs/paxa-poopeyasr-50m`. Por el tamaño (50 M de parámetros) y la tarea (ASR en streaming), se trata presumiblemente de un reconocedor compacto orientado a baja latencia, pero no hay información publicada sobre el tipo exacto de encoder, la función de pérdida (CTC, transducer o atención encoder-decoder) ni la composición del dataset de entrenamiento.

Lo que sí está documentado es el proceso de esta variante: conversión a ONNX y cuantización para el backend QNN de Qualcomm, con destino en el Hexagon Tensor Processor (HTP) de las NPU Snapdragon. No se indican en la información disponible detalles sobre calibración de la cuantización, número de tokens de entrenamiento, ni si el modelo base usó RLHF o ajuste supervisado adicional.

## Capacidades

- Reconocimiento automático del habla (ASR) en tailandés e inglés.
- Modo streaming: el modelo está etiquetado como `streaming`, lo que sugiere procesamiento incremental de audio en lugar de transcripción por lotes.
- Ejecución acelerada en NPU Hexagon (HTP) mediante QNN, con fallback potencial a ONNX Runtime.
- Salida de transcripción de voz a texto; no se documentan capacidades de diarización, puntuación, timestamps ni traducción.
- No se documenta soporte de tool calling, agentes, visión ni audio-to-audio.
- Capacidades multilingües limitadas a los dos idiomas indicados (th, en).

## Casos de uso

- Transcripción en tiempo real en aplicaciones móviles Snapdragon: el modelo puede integrarse en apps Android que capturan micrófono y ejecutan inferencia sobre la NPU HTP, reduciendo consumo y latencia frente a CPU/GPU.
- Subtitulado en vivo de reuniones bilingües tailandés-inglés: el modo streaming permite generar texto parcial mientras se habla, útil en herramientas de videoconferencia.
- Asistentes de voz embebidos en wearables y auriculares: con 50 M de parámetros y ejecución en NPU, encaja en dispositivos con presupuesto térmico y energético muy ajustado.
- Dictado offline en aplicaciones de productividad: al no requerir nube, preserva privacidad y funciona sin conectividad.
- Transcripción de atención al cliente en centros de llamadas locales: procesamiento on-device de conversaciones en tailandés para analítica posterior o asistencia en vivo.
- Automatización de notas en entornos industriales o de campo: reconocimiento de comandos y dictado en dispositivos rugged con Snapdragon, donde la nube no es fiable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria: al ser un modelo de ~50 M de parámetros cuantizado, la huella es muy reducida; el repo de 1,2 GB incluye artefactos auxiliares, pero los pesos efectivos deberían ocupar decenas de MB. No se especifica el consumo exacto de memoria en la model card.
- NPU objetivo: Hexagon Tensor Processor (HTP) de SoCs Qualcomm Snapdragon con soporte QNN.
- GPU: no es el destino principal; podría ejecutarse en CPU vía ONNX Runtime, aunque sin la aceleración HTP.
- Consumer GPU: irrelevante para el diseño; el modelo está pensado para NPU móvil, no para RTX/A100/H100.
- Despliegue: Qualcomm AI Engine Direct (QNN), ONNX Runtime con execution provider QNN; no se documenta soporte en vLLM, llama.cpp ni Ollama (no aplica a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato/NPU | Licencia |
|---|---|---|---|---|
| Paxa PoopeyASR 50M QNN | ~50 M | th, en | ONNX + QNN (HTP) | CC-BY-SA-4.0 |
| Whisper tiny | ~39 M | multilingüe (99 idiomas) | PyTorch/ONNX, sin QNN oficial | MIT |
| Wav2Vec2 base | ~95 M | depende del checkpoint | PyTorch, sin QNN oficial | Apache-2.0 / MIT según checkpoint |

La ventaja diferencial de esta variante es el empaquetado QNN listo para NPU Qualcomm y su cobertura específica de tailandés; Whisper tiny ofrece más idiomas pero no artefactos HTP oficiales, y Wav2Vec2 base es mayor y sin soporte NPU documentado.

## Limitaciones y advertencias

- Solo cubre tailandés e inglés; no es un modelo multilingüe general.
- No hay información publicada sobre sesgos, calidad en acentos o ruido de fondo.
- Riesgo de alucinación y errores de transcripción inherente a modelos ASR pequeños; la precisión en audio ruidoso probablemente sea inferior a modelos mayores.
- La licencia CC-BY-SA-4.0 exige atribución y compartir-al-igual: los derivados deben publicarse bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Dependencia del ecosistema Qualcomm QNN: la portabilidad a otros hardwares requiere reconversión.
- Sin benchmarks publicados, no es posible evaluar su calidad frente a alternativas sin probarlo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/GreenIO-On-Device/paxa-poopeyasr-50m-qnn
- Modelo base: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Qualcomm AI Engine Direct (QNN): https://www.qualcomm.com/developer/software/qualcomm-ai-engine-direct
- ONNX Runtime QNN execution provider: https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html
