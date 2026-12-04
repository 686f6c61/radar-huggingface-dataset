# cyttic/exp42-crnn-p0ft-k12p-seed43

## Resumen

exp42-crnn-p0ft-k12p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita histórica, concretamente en las anotaciones de los registros comunitarios judíos conocidos como Pinkas. Lo desarrolla el grupo cyttic y se distribuye bajo licencia MIT. No es un modelo de lenguaje generativo: es una red neuronal convolucional recurrente (CRNN) con decodificación CTC entrenada para transcribir líneas de texto manuscrito a caracteres.

El modelo parte de un ajuste fino (fine-tuning) sobre el checkpoint previo `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` y se ha entrenado con 326 líneas reales del corpus Pinkas extraídas de 12 páginas del conjunto de adaptación, con semilla 43. Es un experimento de la serie exp42 del autor, orientado a evaluar la viabilidad de transcripción automática en documentos manuscritos históricos con muy pocos datos supervisados.

Con 5.329.926 parámetros totales (aproximadamente 5,3 millones), es un modelo muy ligero y desplegable en CPU o GPU de gama baja. Su relevancia radica en el nicho: la transcripción de manuscritos históricos en hebreo y lenguas relacionadas, un dominio donde los modelos de OCR generalistas fallan con frecuencia y donde los conjuntos de datos anotados son escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (aprox. 5,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de OCR por lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (orientado a manuscrito historico Pinkas, probablemente hebreo y lenguas relacionadas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el esquema clásico para reconocimiento de texto en imágenes: una pila de capas convolucionales extrae características visuales de la línea de texto, una capa recurrente modela la secuencia temporal de esas características y la cabeza CTC produce la transcripción sin necesidad de alineación carácter a carácter. El modelo se ha inicializado desde el checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` y se ha ajustado con 326 líneas reales del corpus Pinkas correspondientes a 12 páginas del conjunto de adaptación, con semilla 43.

El entrenamiento se realizó sobre el Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). El autor reporta que las páginas de desarrollo (3 páginas, 108 líneas) se evaluaron con estiramiento de contraste y decodificación greedy, obteniendo un CER de 0,2170 y un WER de 0,6501. No se documentan en la información disponible detalles sobre número total de tokens de entrenamiento, composición completa del dataset ni uso de técnicas de aumento de datos más allá del preprocesado de contraste.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de documentos históricos (Pinkas).
- Transcripción carácter a carácter mediante decodificación CTC con estrategia greedy.
- Ajuste específico al dominio de manuscritos comunitarios judíos históricos.
- Funciona sobre imágenes de línea preprocesadas (estiramiento de contraste en la evaluación reportada).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el entrenamiento se limita al corpus Pinkas.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del OCR.

## Casos de uso

- Digitalización de archivos comunitarios históricos: el modelo transcribe líneas de manuscritos Pinkas, lo que permite a archiveros e historiadores convertir registros manuscritos en texto buscable sin transcripción manual línea a línea.
- Investigación genealógica: con un CER de 0,2170 en el conjunto de desarrollo, sirve como primera pasada automática que un revisor humano corrige después, reduciendo el esfuerzo de transcripción de registros de nacimientos, matrimonios y defunciones.
- Proyectos de humanidades digitales con presupuesto limitado: sus 5,3 M de parámetros permiten ejecutarlo en CPU o en una GPU consumer, lo que lo hace viable para equipos sin infraestructura de cómputo dedicada.
- Punto de partida para fine-tuning en otros corpus manuscritos: al ser un checkpoint de ajuste fino sobre un modelo base de la serie exp42, puede reutilizarse como inicialización para dominios manuscritos similares con pocos datos anotados.
- Evaluación comparativa de pipelines de OCR histórico: el repositorio incluye `results.json` y `dev_predictions.tsv`, lo que facilita reproducir la métrica CER/WER y comparar contra otros sistemas en las mismas 108 líneas de desarrollo.
- Prototipado de sistemas de lectura de manuscritos en entornos de investigación: al ser ligero y de licencia MIT, se integra fácilmente en cuadernos de experimentación y pipelines de preprocesado de imágenes sin restricciones de licencia.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas del conjunto de desarrollo reportadas por el autor:

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2170 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,6501 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados comparativos con otros modelos de OCR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en safetensors (5,3 M de parámetros en float32 ocupan aproximadamente 21 MB; el resto del consumo depende del tamaño de las imágenes de entrada y del batch).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; también funciona en CPU para inferencia por líneas.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en Raspberry Pi para inferencia por línea con batch pequeño.
- Opciones de despliegue: al no publicarse variantes GGUF ni integración con vLLM/TGI (no es un modelo de lenguaje), el despliegue típico es mediante PyTorch directamente o exportando a ONNX/TorchScript.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los sistemas de OCR histórico habituales (Kraken, Transkribus, Calamari) no aparecen referenciados en la información disponible, por lo que no se puede establecer una comparativa con datos verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p0ft-k12p-seed43 | 5,3 M | no aplica | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El CER de 0,2170 y el WER de 0,6501 indican un rendimiento moderado: aproximadamente uno de cada cinco caracteres y dos de cada tres palabras se transcriben incorrectamente en el conjunto de desarrollo, por lo que la salida requiere revisión humana en producción.
- El conjunto de evaluación es muy pequeño (108 líneas de 3 páginas), lo que limita la fiabilidad estadística de las métricas reportadas.
- El entrenamiento se realizó con solo 326 líneas reales, un volumen reducido que puede provocar sobreajuste al estilo de escritura y a las páginas concretas del corpus.
- El modelo está especializado en el corpus Pinkas; su generalización a otros manuscritos históricos, otras manos o incluso otras páginas del mismo corpus no está documentada.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus histórico limitado puede reflejar las particularidades de las manos y la ortografía presentes en esas páginas.
- Riesgo de alucinación en el sentido de producir caracteres plausibles pero incorrectos en zonas ambiguas o degradadas de la imagen; el CTC greedy no proporciona puntuaciones de confianza calibradas por defecto.
- Licencia MIT: permite uso comercial y modificación, pero el corpus de entrenamiento Pinkas está bajo CC-BY-4.0, por lo que la atribución al dataset original sigue siendo recomendable.
- No hay información sobre el rendimiento con imágenes sin estiramiento de contraste; la métrica reportada se obtuvo con ese preprocesado concreto.
- Al no ser un modelo de lenguaje, no puede corregir contexto lingüístico ni aplicar reglas ortográficas; la calidad depende enteramente de la señal visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k12p-seed43
- Checkpoint base del ajuste fino: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible el enlace directo en la información proporcionada
