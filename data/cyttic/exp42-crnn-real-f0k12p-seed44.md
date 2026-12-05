# cyttic/exp42-crnn-real-f0k12p-seed44

## Resumen

exp42-crnn-real-f0k12p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado por el usuario cyttic dentro de una serie de experimentos denominada "Pinkas pilot (exp42)". No es un modelo de lenguaje generativo: es un lector de líneas de texto manuscrito que transforma imágenes de líneas en secuencias de caracteres. El modelo se ha afinado desde cero (finetune from scratch) sobre 428 líneas reales del corpus Pinkas, un conjunto de manuscritos hebreos históricos publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0).

Con 5.329.926 parámetros, se trata de un modelo muy compacto, orientado a una tarea concreta y a un dominio muy específico (páginas del Pinkas). La relevancia actual es limitada fuera de ese nicho: sirve como referencia reproducible de un experimento de OCR histórico con semilla fija (seed 44) y partición de validación definida, no como modelo de propósito general. No dispone de pipeline declarado en Hugging Face, no tiene descargas ni likes y el repositorio ocupa 0.0 GB según los metadatos.

El resultado declarado por el autor es un CER de 0.1632 y un WER de 0.4950 sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy). Son cifras de un experimento piloto, no de un sistema listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es manuscrito hebreo del Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características de la imagen de la línea y una capa recurrente modela la secuencia antes de la decodificación CTC. El autor indica "crnn CTC reader" y "finetune from scratch", es decir, el modelo se entrenó desde cero y no como ajuste fino de un checkpoint previo.

El entrenamiento usó 428 líneas reales del corpus Pinkas, correspondientes a 12 páginas adaptadas, con la aumentación de datos desactivada en tiempo de entrenamiento ("Train-time augmentation: off"). La partición es la del fold 0 de una validación cruzada por rotación (A1 rotation fold 0), con páginas retenidas explícitas: pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El conjunto de desarrollo son 3 páginas (108 líneas) con contraste estirado y decodificación greedy. No se documentan número de tokens de entrenamiento, composición completa del dataset, ni uso de RLHF/DPO (no aplicable a esta tarea).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (transcripción a secuencia de caracteres).
- Decodificación CTC greedy sobre las probabilidades por frame.
- Entrenado específicamente sobre líneas del corpus Pinkas (manuscrito hebreo histórico).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingüe de propósito general; los idiomas soportados no están declarados.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Transcripción de líneas del corpus Pinkas: el modelo está entrenado sobre 428 líneas reales de 12 páginas del Pinkas y puede usarse para generar transcripciones de líneas de ese dominio concreto, con la advertencia de que el CER en dev es 0.1632.
- Reproducción de experimentos de OCR histórico: al fijar semilla (44) y partición (fold 0 con páginas retenidas explícitas), sirve como baseline reproducible para comparar variantes de CRNN/CTC en el mismo corpus.
- Evaluación de técnicas de preprocesado: el autor reporta resultados con contraste estirado; el modelo permite medir el efecto de distintos preprocesados sobre el CER/WER en las mismas páginas de dev.
- Prototipado de pipelines de transcripción de manuscritos: por su tamaño (5,3 M de parámetros) puede integrarse en un pipeline ligero de segmentación de líneas + reconocimiento para digitalización de documentos históricos.
- Investigación en reconocimiento de escritura manuscrita histórica: como punto de partida para estudiar el impacto de la aumentación (aquí desactivada) o del tamaño del corpus en un CRNN CTC.
- Docencia y experimentación con CTC: modelo pequeño y con licencia MIT que permite ilustrar el flujo completo imagen de línea → características convolucionales → secuencia → decodificación CTC sin grandes requisitos de cómputo.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (conjunto de dev: 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER | 0.1632 |
| WER | 0.4950 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros en fp32 el peso ocupa aproximadamente 21 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA (por ejemplo RTX 3060, RTX 4090, A100, H100); el cuello de botella será el preprocesado de imágenes, no el modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo actual e incluso en CPU para volúmenes pequeños.
- Opciones de despliegue: no se documentan en la información disponible; al ser un CRNN CTC en safetensors, requeriría un wrapper de inferencia propio (PyTorch) que cargue los pesos y aplique la decodificación CTC.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar como referencia el corpus de origen (Pinkas Dataset, Zenodo 2019), pero no se aportan métricas de otros sistemas sobre la misma partición.

| Modelo | Parámetros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-f0k12p-seed44 | 5.329.926 | no aplicable | 0.1632 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 428 líneas de 12 páginas del Pinkas; el rendimiento fuera de ese corpus y de ese estilo de escritura no está garantizado.
- Corpus de entrenamiento pequeño: 428 líneas es un volumen reducido, lo que aumenta el riesgo de sobreajuste a las páginas vistas.
- WER elevado: 0.4950 en dev implica que aproximadamente la mitad de las palabras se transcriben con algún error; no apto para transcripción automática sin revisión humana.
- Sin aumentación en entrenamiento ("Train-time augmentation: off"), lo que puede reducir la robustez ante variaciones de rotación, ruido o contraste distintas a las del conjunto de dev.
- Idiomas soportados no declarados; no debe asumirse capacidad multilingüe.
- Riesgo de alucinación en el sentido de sustituciones o inserciones de caracteres propias de la decodificación CTC; no hay mecanismo de verificación interno.
- Licencia MIT: permite uso comercial, pero el corpus de origen (Pinkas Dataset) se distribuye bajo CC-BY-4.0, por lo que conviene revisar las obligaciones de atribución de los datos subyacentes.
- Sin pipeline declarado en Hugging Face y sin descargas ni validación externa; el modelo no ha sido evaluado por terceros.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural ni generación de texto libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f0k12p-seed44
- Corpus de origen (Pinkas Dataset, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; URL exacta no disponible en la información proporcionada.
- Archivos incluidos en el repositorio según la model card: model.safetensors, results.json, dev_predictions.tsv, train log.
