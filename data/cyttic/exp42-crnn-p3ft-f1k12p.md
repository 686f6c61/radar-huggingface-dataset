# cyttic/exp42-crnn-p3ft-f1k12p

## Resumen

exp42-crnn-p3ft-f1k12p es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, por sus siglas en inglés) desarrollado por el autor cyttic dentro de su proyecto experimental "Pinkas pilot" (exp42). Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, especializada en la transcripción de líneas de texto manuscrito hebreo del corpus histórico Pinkas. El modelo parte de un ajuste fino (fine-tuning) sobre el checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k` y se ha entrenado con 374 líneas reales del dataset Pinkas correspondientes a 12 páginas de adaptación.

Con 5.329.926 parámetros totales, es un modelo compacto orientado a una tarea muy específica: la lectura de líneas manuscritas en documentos históricos. No es un modelo de lenguaje generativo ni un modelo multimodal de propósito general; su relevancia radica en el ámbito de la preservación documental y la investigación histórica, donde la transcripción automática de manuscritos hebreos sigue siendo un problema abierto.

El modelo alcanza un CER (Character Error Rate) de 0,1449 y un WER (Word Error Rate) de 0,4730 sobre un conjunto de desarrollo de 3 páginas y 108 líneas, con decodificación greedy y contraste estirado. La licencia es MIT, lo que facilita su reutilización en investigación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas, no de secuencias largas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo manuscrito histórico (implícito por el corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el esquema clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características de la imagen de la línea manuscrita, una capa recurrente modela la secuencia temporal de esas características y la pérdida CTC alinea la salida con la transcripción sin necesidad de segmentación a nivel de carácter. El modelo se inicializa desde el checkpoint `exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k` y se ajusta con 374 líneas reales del corpus Pinkas sobre 12 páginas de adaptación.

El entrenamiento usó la semilla 42, sin aumento de datos en tiempo de entrenamiento (train-time augmentation: off), y con una validación cruzada de rotación (A1 rotation fold 1). Las páginas retenidas para evaluación fueron pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1. El conjunto de desarrollo (3 páginas, 108 líneas) se evaluó con contraste estirado y decodificación greedy. El corpus de datos procede del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0).

## Capacidades

- Reconocimiento de líneas de texto manuscrito hebreo histórico (transcripción de imagen de línea a texto).
- Decodificación CTC con salida de secuencia de caracteres alineada a la imagen.
- Especialización en escritura manuscrita del corpus Pinkas (documentos históricos comunitarios).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo de pensamiento (thinking), visión general ni audio.
- Capacidad multilingüe limitada al dominio hebreo manuscrito del corpus de entrenamiento.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas manuscritas del corpus Pinkas, adecuado para proyectos de preservación documental que necesiten convertir imágenes de líneas en texto indexable.
- Investigación en humanidades digitales: permite a historiadores obtener transcripciones preliminares de manuscritos comunitarios para búsqueda y análisis textual, con revisión humana posterior dado el CER de 0,1449.
- Construcción de pipelines de HTR (handwritten text recognition) para colecciones judías históricas: el modelo puede integrarse como componente de reconocimiento de línea dentro de un sistema mayor de segmentación y transcripción.
- Entrenamiento de modelos derivados: al ser un checkpoint de ajuste fino con licencia MIT y solo 5,3 M de parámetros, sirve como base para fine-tuning sobre nuevas páginas o estilos caligráficos.
- Evaluación comparativa de sistemas HTR: el modelo publica métricas CER/WER y predicciones de desarrollo (`dev_predictions.tsv`), útil como referencia en estudios comparativos de reconocimiento manuscrito.
- Prototipado en entornos con recursos limitados: su tamaño reducido permite desplegarlo en CPU o GPU de gama baja para pruebas de concepto de transcripción.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1449 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0,4730 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB dado el tamaño de 5,3 M de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es más que suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en dispositivos de borde.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un runtime compatible con la arquitectura (PyTorch o similar); no es compatible con vLLM, llama.cpp ni Ollama, que están orientados a modelos transformer generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-f1k12p | 5,3 M | no disponible | HTR hebreo (Pinkas) | MIT | Hugging Face |
| Modelos HTR genéricos (p. ej. Kraken, Calamari) | variable | no aplica | HTR multi-idioma | variable (AGPL/MIT) | Repositorios propios |
| Modelos transformer OCR (p. ej. TrOCR) | 60-560 M | 512 tokens | OCR/HTR | MIT | Hugging Face |

No se dispone de datos de rendimiento comparables directamente en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo está especializado en un corpus muy concreto (Pinkas, hebreo manuscrito histórico); su rendimiento fuera de ese dominio no está garantizado.
- CER de 0,1449 y WER de 0,4730 implican que aproximadamente 1 de cada 7 caracteres y casi la mitad de las palabras pueden ser incorrectos; requiere revisión humana en producción.
- Entrenado con solo 374 líneas reales, lo que limita su generalización a otras caligrafías o estilos.
- No se han evaluado sesgos; al tratarse de un modelo de transcripción, el riesgo de sesgo lingüístico depende del corpus de entrenamiento.
- Riesgo de alucinación limitado al ámbito de la transcripción: puede generar caracteres o palabras plausibles pero incorrectos en pasajes degradados.
- La licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que puede imponer condiciones de atribución en productos derivados.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural ni generación libre de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f1k12p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k
- Pinkas Dataset (Zenodo, 2019): referencia citada en la model card (Rabaev, Kurar Barakat, El-Sana), sin URL directa en la información disponible.
