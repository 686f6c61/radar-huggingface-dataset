# cyttic/exp42-crnn-p3augft-aug-unlab-f1k3p

## Resumen

`exp42-crnn-p3augft-aug-unlab-f1k3p` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` en el marco del proyecto experimental "exp42" sobre el corpus histórico Pinkas. El modelo está especializado en la lectura de líneas de texto manuscrito hebreo antiguo procedentes del dataset Pinkas (Rabaev et al., Zenodo 2019), y se presenta como un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k` con semilla 42.

El modelo cuenta con 5.329.926 parámetros y se distribuye en formato safetensors bajo licencia MIT. Su relevancia es acotada: se trata de un artefacto de investigación de nicho, con 0 descargas y 0 likes en el Hub, orientado a experimentos de transcripción automática de manuscritos históricos, no a tareas generales de lenguaje. No dispone de model card extendida con detalles de arquitectura, datos de entrenamiento o benchmarks más allá de las métricas de desarrollo reportadas.

La información disponible es muy limitada: no se especifican idiomas soportados, pipeline, ni resultados de benchmarks estándar. Las métricas reportadas (CER 0.1469, WER 0.4881 sobre 3 páginas de desarrollo) son las únicas cifras de rendimiento publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre corpus Pinkas, presumiblemente hebreo manuscrito historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN con decodificación CTC, una arquitectura clásica para reconocimiento de texto en imágenes que combina capas convolucionales para extraer características visuales con capas recurrentes para modelar secuencias, y una cabeza CTC para alinear la salida con la transcripción sin necesidad de segmentación previa. El checkpoint es un ajuste fino desde `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k`, entrenado con semilla 42 sobre 83 líneas reales de Pinkas procedentes de 3 páginas de adaptación.

El entrenamiento incluyó aumento de datos en tiempo de entrenamiento (archivo `exp42_pinkas/pinkas_augment.py`), con una rotación A1 "fold 1". Se indican páginas retenidas (held-out): `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se detallan el número de tokens de entrenamiento, la composición completa del dataset, ni si hubo RLHF/DPO (poco probable en un modelo OCR de este tipo). No se mencionan innovaciones técnicas destacables más allá del pipeline de aumento de datos.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de manuscritos históricos (corpus Pinkas).
- Decodificación CTC para transcripción secuencial sin segmentación explícita.
- Ajuste específico sobre glifos de Pinkas y datos no etiquetados (`unlab`) del mismo corpus.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües generales.
- No se ha documentado modo de razonamiento (thinking), visión general, audio ni otras capacidades especiales.
- Capacidad de inferencia sobre páginas contrastadas (`contrast-stretched`) con decodificación greedy, según la evaluación de desarrollo.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo transcribe líneas de texto hebreo manuscrito antiguo, adecuado para proyectos de preservación documental con imágenes preprocesadas (contraste estirado) y decodificación greedy.
- Investigación en OCR histórico: sirve como punto de partida para experimentos de ajuste fino sobre otros corpus manuscritos, dado su tamaño reducido (5,3 M de parámetros) y licencia MIT permisiva.
- Evaluación comparativa de pipelines CRNN-CTC: al ser un checkpoint pequeño y reproducible (semilla 42), es útil como baseline en estudios de aumento de datos (rotación, adaptación de glifos) sobre manuscritos.
- Integración en pipelines de transcripción asistida para archivos con líneas segmentadas: el modelo opera a nivel de línea, por lo que encaja en flujos que primero segmentan páginas y luego transcriben cada línea.
- Prototipado en entornos con recursos limitados: con 5,3 M de parámetros, la inferencia es viable en CPU o GPU de gama baja, adecuado para pruebas de concepto en humanidades digitales.
- Generación de transcripciones preliminares para revisión humana: el CER de 0.1469 y WER de 0.4881 en desarrollo indican que la salida requiere corrección manual, por lo que se usaría como borrador en flujos de anotación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1469 | Dev (3 paginas, 108 lineas, contrast-stretched, greedy) |
| WER | 0.4881 | Dev (3 paginas, 108 lineas, contrast-stretched, greedy) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 M de parámetros, el peso en precisión completa ocuparía aproximadamente 21 MB (FP32) o 10,6 MB (FP16), por lo que cabría en cualquier GPU consumer.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU sería suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier modelo actual, aunque no se documenta explícitamente.
- Opciones de despliegue: no documentadas; al ser un CRNN con pesos safetensors, requeriría cargar el modelo con la librería de entrenamiento original (no especificada) o exportarlo a ONNX/TorchScript.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el modelo pertenece a la familia de OCR CRNN-CTC para manuscritos históricos, pero no se han encontrado datos de alternativas concretas (parámetros, contexto, rendimiento, licencia) en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-unlab-f1k3p | 5.329.926 | no disponible | CER 0.1469 / WER 0.4881 (dev) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo está entrenado sobre un corpus muy específico (Pinkas), por lo que su rendimiento fuera de ese dominio es desconocido.
- Riesgo de alucinación: en OCR, el riesgo se manifiesta como transcripciones erróneas; el WER de 0.4881 en desarrollo indica una tasa alta de errores a nivel de palabra.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el modelo está orientado a manuscritos hebreos históricos y no se ha evaluado en otros idiomas o alfabetos.
- Restricciones de licencia: MIT permite uso comercial, pero el dataset Pinkas subyacente es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que debe respetarse la atribución correspondiente.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, sin pipeline declarado ni documentación de despliegue; las métricas provienen de solo 3 páginas de desarrollo (108 líneas), lo que limita la fiabilidad estadística de la evaluación. No se recomienda su uso en producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlab-f1k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible; referencia bibliográfica: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019.
