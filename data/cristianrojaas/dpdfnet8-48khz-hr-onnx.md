# CristianRojaas/dpdfnet8-48khz-hr-onnx

## Resumen
dpdfnet8-48khz-hr-onnx es una réplica sin cambios del modelo `dpdfnet8_48khz_hr` de Ceva-IP, exportado en formato ONNX para tareas de mejora de voz (speech enhancement) y supresión de ruido a 48 kHz. El modelo original, desarrollado por Ceva-IP, está diseñado para eliminar el ruido de fondo de grabaciones de voz en banda completa (fullband), es decir, audio de 48 kHz con un ancho de banda de hasta 24 kHz, lo que lo sitúa por encima de los modelos tradicionales de 16 kHz o 24 kHz.

Este repositorio concreto no introduce modificaciones respecto al original: el archivo ONNX es idéntico byte a byte a la revisión `dd6818d00f50c836fed43a6243ebe49116de5964` de Ceva-IP/DPDFNet, con SHA-256 `7b3afbb260a08fe9af3d16e3bda992971be1e7e951d1dee7c2d235f5c43f5631`. Su propósito es servir como punto de descarga estable para el proyecto AI-Voice-InterConnector. Para cualquier otro uso, el autor recomienda acudir al repositorio original, donde se encuentran las demás variantes, la documentación y los ejemplos.

La relevancia actual del modelo radica en su enfoque de banda completa a 48 kHz, un caso de uso creciente en telefonía VoIP de alta definición, grabación profesional y pipelines de voz para asistentes y agentes conversacionales que requieren audio limpio sin perder contenido espectral por encima de 8-12 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPDFNet (modelo de mejora de voz; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de audio independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna de DPDFNet más allá de su denominación y su propósito: supresión de ruido y mejora de voz en audio de 48 kHz (fullband). El modelo se distribuye como un archivo ONNX listo para inferencia, sin que la model card proporcione datos sobre número de parámetros, capas, mecanismo de atención o estructura de red.

Tampoco se especifican en la información proporcionada los datos de entrenamiento (número de tokens o horas de audio, composición del dataset, técnicas de aumento de datos) ni si se emplearon métodos de optimización como entrenamiento adversario, pérdidas perceptuales o destilación. El artículo asociado, arXiv 2512.16420, es la referencia indicada para obtener estos detalles, pero su contenido no está incluido en la información disponible.

## Capacidades
- Supresión de ruido de fondo en grabaciones de voz a 48 kHz (fullband).
- Mejora de voz (speech enhancement) en tareas audio-to-audio.
- Procesamiento de audio en banda completa, preservando contenido espectral hasta 24 kHz.
- Inferencia mediante ONNX Runtime, lo que facilita el despliegue en múltiples plataformas (CPU, GPU, edge).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo, al tratarse de un modelo de audio.

## Casos de uso
- Limpieza de audio para VoIP de alta definición: el modelo procesa audio a 48 kHz, adecuado para códecs de banda completa como Opus en modo fullband, eliminando ruido de fondo en llamadas antes de la codificación o después de la decodificación.
- Preprocesado en pipelines de reconocimiento automático del habla (ASR): aplicar el modelo antes de un ASR de banda completa reduce el ruido de fondo y puede mejorar la precisión de transcripción en entornos ruidosos.
- Grabación y postproducción de voz: limpieza de tomas de voz grabadas en 48 kHz para podcasting, locución o doblaje, preservando el contenido por encima de 12 kHz que se perdería con modelos de 16 kHz.
- Asistentes de voz y agentes conversacionales: integración en el pipeline de captura de micrófono para entregar audio limpio al componente de ASR o al modelo de lenguaje, reduciendo falsos positivos por ruido ambiental.
- Sistemas de videoconferencia: supresión de ruido en tiempo real en clientes de videollamada que operan a 48 kHz, mejorando la inteligibilidad percibida por los participantes.
- Telefonía y centralitas IP: procesado de audio en pasarelas VoIP o PBX para eliminar ruido de fondo antes de reenviar la señal a destinos con capacidades de banda completa.
- Integración en aplicaciones de escritorio o móviles mediante ONNX Runtime: al ser un archivo ONNX, puede embeberse en aplicaciones nativas sin depender de frameworks de Python, lo que facilita su uso en herramientas de captura de voz locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Al ser un modelo de audio en formato ONNX, el consumo depende del tamaño del archivo y de la variante; el repositorio indica un tamaño de 0.0 GB, lo que sugiere un archivo pequeño, pero no se confirma.
- GPU recomendadas: no disponible. Al ser un modelo ONNX, puede ejecutarse en CPU y en GPU compatibles con ONNX Runtime (CUDA, DirectML, TensorRT).
- Cabe en GPU de consumo: no disponible de forma explícita; por el tamaño del repositorio (0.0 GB) es probable que sí, pero no se confirma en la información.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), integración en aplicaciones nativas mediante el runtime de ONNX; no se documentan soportes específicos para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de audio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, existen otros modelos de supresión de ruido (por ejemplo, familia DeepFilterNet, RNNoise o Demucs en modo de separación), pero no se incluyen sus parámetros, contexto ni rendimiento en la información disponible, por lo que no se ofrece una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dpdfnet8-48khz-hr-onnx | no disponible | no aplica | no disponible | Apache-2.0 | ONNX en Hugging Face |
| Alternativas (DeepFilterNet, RNNoise, etc.) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Este repositorio es una copia sin cambios del modelo original de Ceva-IP; no debe considerarse una versión mejorada ni mantenida de forma independiente.
- El autor recomienda explícitamente acudir al repositorio original para cualquier uso distinto del proyecto AI-Voice-InterConnector, donde se encuentran las demás variantes y la documentación.
- No se documentan sesgos conocidos, pero al ser un modelo de audio entrenado con datos no especificados, su comportamiento en acentos, idiomas o tipos de ruido no representados en el entrenamiento es incierto.
- Riesgo de artefactos o sobre-suprisión en señales con ruido no estacionario o con voz muy degradada; no se aportan métricas (PESQ, STOI, DNSMOS) en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar la atribución a Ceva-IP y el aviso de licencia.
- No se especifican requisitos de versión de ONNX Runtime ni compatibilidad con opsets concretos, lo que puede afectar la integración en producción.
- El modelo está orientado a audio de 48 kHz; su uso con otras frecuencias de muestreo no está documentado y podría requerir remuestreo previo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/CristianRojaas/dpdfnet8-48khz-hr-onnx
- Modelo original en Hugging Face: https://huggingface.co/Ceva-IP/DPDFNet
- Repositorio de código original: https://github.com/ceva-ip/DPDFNet
- Artículo asociado: https://arxiv.org/abs/2512.16420
- Proyecto AI-Voice-InterConnector: https://github.com/CristianRojas-SoftwareEngineer/AI-Voice-InterConnector
