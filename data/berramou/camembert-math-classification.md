# BERRAMOU/camembert-math-classification

## Resumen

camembert-math-classification es un modelo de clasificación de texto en francés obtenido mediante fine-tuning de camembert-base, el modelo de lenguaje enmascarado de arquitectura RoBERTa entrenado por el equipo de ALMANACH (Inria) sobre el corpus OSCAR. Lo publica el usuario BERRAMOU en Hugging Face bajo licencia MIT y su propósito declarado, a partir del nombre y de las etiquetas de salida, es clasificar respuestas o enunciados matemáticos en tres categorías: correcto, parcial e incorrecto.

El modelo no es un generador de texto ni un solucionador de problemas matemáticos: es un clasificador discriminativo de 110,6 millones de parámetros que recibe una secuencia de texto y devuelve una de tres etiquetas. Su relevancia práctica está en la evaluación automática de respuestas abiertas en contextos educativos o de corrección de exámenes, donde una etiqueta de correcto/parcial/incorrecto permite puntuar producciones textuales que no encajan en una comparación exacta de cadenas.

La información publicada por el autor es escasa: la model card es la plantilla autogenerada por el Trainer de Hugging Face, no documenta el conjunto de datos de entrenamiento ni los usos previstos, y el model-index no contiene resultados de benchmarks más allá de las métricas de validación del propio entrenamiento. Cualquier evaluación en producción debe hacerse, por tanto, con validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, variante CamemBERT) con cabeza de clasificación de secuencias |
| Parametros totales | 110.624.259 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (límite estándar de camembert-base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización dinámica estándar de PyTorch y conversión a ONNX, no documentada por el autor) |
| Idiomas soportados | no disponible en la model card; por el modelo base, francés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de camembert-base, un transformer encoder de tipo RoBERTa adaptado al francés con vocabulario SentencePiece de 32 000 tokens y 12 capas, 768 dimensiones ocultas y 12 cabezas de atención. Sobre esa base se añade una cabeza de clasificación lineal con tres clases de salida (correcto, parcial, incorrecto, según las métricas F1 desglosadas por clase). El entrenamiento se realizó con el Trainer de Hugging Face: 5 épocas, learning rate 2e-5, batch de entrenamiento de 32, batch de evaluación de 64, optimizador AdamW fused con betas (0,9; 0,999), scheduler lineal con 0,1 de warmup y precisión mixta nativa (AMP). Se ejecutó con Transformers 5.0.0, PyTorch 2.10.0+cu128, Datasets 5.0.0 y Tokenizers 0.22.2.

No hay información sobre el volumen de datos, la composición del corpus, el proceso de anotación de las etiquetas ni si se aplicaron técnicas de aumento de datos o balanceo de clases. Tampoco se documenta ninguna innovación técnica más allá del fine-tuning estándar. El número de pasos registrado (110 pasos totales, 22 por época) implica un conjunto de entrenamiento de aproximadamente 700 ejemplos con batch 32, lo que sitúa el modelo en la categoría de prototipo o prueba de concepto más que en la de modelo listo para producción.

## Capacidades

- Clasificación de texto en tres clases: correcto, parcial e incorrecto, orientada a respuestas o producciones matemáticas.
- Comprensión de texto en francés heredada de camembert-base, con buena cobertura morfosintáctica del francés.
- Salida de logits y probabilidades por clase mediante `AutoModelForSequenceClassification`, apta para umbrales personalizados.
- No genera texto: no puede explicar la clasificación ni producir feedback en lenguaje natural.
- No soporta tool calling ni function calling.
- No tiene modo de razonamiento multi-paso ni capacidades de agente.
- No procesa imágenes, audio ni vídeo.
- No se documenta capacidad multilingüe; el modelo base está especializado en francés.

## Casos de uso

- Corrección automática de respuestas abiertas en plataformas educativas: el clasificador recibe el par enunciado-respuesta del alumno y devuelve correcto, parcial o incorrecto, lo que permite puntuar producciones textuales sin comparación exacta de cadenas. Adecuado por su bajo coste computacional frente a un LLM generativo.
- Triaje de exámenes en cursos masivos: procesar lotes de miles de respuestas con batch de 64 en GPU consumer para separar las claramente correctas de las que requieren revisión humana, reduciendo el volumen de corrección manual.
- Evaluación de asistentes matemáticos: usar el modelo como juez auxiliar de las respuestas de otro sistema, clasificando la calidad de la salida en tres niveles para construir métricas agregadas de precisión.
- Filtrado de datos en pipelines de entrenamiento: etiquetar pares pregunta-respuesta de un corpus matemático para descartar ejemplos incorrectos antes de usarlos en el fine-tuning de un modelo generativo.
- Detección de respuestas parciales en sistemas de tutoría: al distinguir la clase parcial de la incorrecta, el sistema puede activar pistas o material de refuerzo en lugar de marcar el ejercicio como fallido.
- Investigación en evaluación educativa: como línea base ligera y reproducible (licencia MIT, 110 M de parámetros) para comparar contra modelos generativos en tareas de clasificación de respuestas, con la ventaja de que corre en CPU.
- Moderación de contenido en foros de matemáticas: clasificar respuestas de usuarios para priorizar la revisión de las marcadas como incorrectas por posible desinformación.

## Benchmarks y rendimiento

El model-index del autor no contiene resultados de benchmarks externos. Las únicas métricas publicadas son las de validación durante el entrenamiento, sobre un conjunto de evaluación no descrito:

| Epoca | Validation loss | F1 macro | F1 weighted | F1 correcto | F1 parcial | F1 incorrecto | Accuracy |
|---|---|---|---|---|---|---|---|
| 1 | 1,0623 | 0,3485 | 0,3485 | 0,5000 | 0,5455 | 0,0000 | 0,4444 |
| 2 | 0,9759 | 0,5712 | 0,5712 | 0,6364 | 0,4255 | 0,6517 | 0,5889 |
| 3 | 0,8946 | 0,7460 | 0,7460 | 0,7692 | 0,7342 | 0,7347 | 0,7444 |
| 4 | 0,8278 | 0,7460 | 0,7460 | 0,7692 | 0,7342 | 0,7347 | 0,7444 |
| 5 | 0,7972 | 0,7595 | 0,7595 | 0,7843 | 0,7342 | 0,7600 | 0,7556 |

El resultado final es accuracy 0,7556 y F1 macro 0,7595. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y ninguno de ellos sería aplicable a un clasificador de tres clases.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,45 GB de pesos (110,6 M de parámetros × 4 bytes), más activaciones; en la práctica cabe holgadamente en 2 GB.
- VRAM en fp16/bf16: aproximadamente 0,22 GB de pesos; en int8, unos 0,11 GB.
- Cabe en cualquier GPU consumer, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; también funciona en CPU con latencias aceptables para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100, L4 o RTX 4090 para procesar lotes grandes con batch de evaluación de 64 o superior.
- Despliegue: transformers con `pipeline("text-classification")`, Text Generation Inference no aplica (no es generativo), ONNX Runtime, o exportación a TorchScript. Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia arquitectónica, un encoder de 110 M de parámetros con secuencias de 512 tokens procesa cientos de secuencias por segundo en una RTX 4090, pero no hay medición publicada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| camembert-math-classification | 110,6 M | 512 (por modelo base) | Clasificación 3 clases en francés | MIT | Hugging Face, 70 descargas |
| camembert-base | 110 M | 512 | Masked LM / base para fine-tuning | MIT | Hugging Face, ampliamente usado |
| XLM-RoBERTa base | 278 M | 512 | Masked LM multilingüe | MIT | Hugging Face |
| mDeBERTa-v3-base | 86 M (aprox., backbone) | 512 | Masked LM multilingüe | MIT | Hugging Face |

La comparación relevante es con el propio camembert-base sin fine-tuning, que no realiza la tarea, y con encoders multilingües como XLM-RoBERTa o mDeBERTa-v3, que ofrecen mayor cobertura de idiomas a cambio de más parámetros. No se dispone de resultados de benchmarks comparativos publicados para esta tarea concreta, por lo que no es posible establecer una comparación de rendimiento numérica.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada por el Trainer y no documenta el conjunto de datos, el proceso de anotación ni los usos previstos; el autor indica explícitamente "More information needed" en todas las secciones descriptivas.
- El conjunto de entrenamiento parece reducido (unos 700 ejemplos según los 110 pasos con batch 32), lo que implica alto riesgo de sobreajuste y baja generalización a dominios distintos del corpus original.
- La clase parcial es la más débil: su F1 se estanca en 0,7342 desde la época 3 y no mejora en las dos épocas siguientes, lo que sugiere dificultad intrínseca para separar respuestas parcialmente correctas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea sistemática ante distribuciones de texto distintas de las de entrenamiento (por ejemplo, otro nivel educativo, otro idioma o respuestas muy cortas).
- Solo se ha validado, en la medida en que el autor lo indique, sobre texto en francés; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Licencia MIT: permite uso comercial y modificación sin restricciones, pero el modelo base camembert-base conserva su propia licencia MIT, que debe respetarse en la redistribución.
- No se debe usar como sustituto de un corrector humano en evaluaciones con consecuencias académicas sin una validación previa sobre el dominio concreto y un análisis de errores por clase.
- Al ser un clasificador de tres clases, no proporciona justificación de la etiqueta; en entornos donde se exige trazabilidad de la corrección, es necesario un sistema adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BERRAMOU/camembert-math-classification
- Modelo base camembert-base: https://huggingface.co/almanach/camembert-base
- Modelo base (referencia alternativa): https://huggingface.co/camembert-base
- Paper de CamemBERT (Martin et al., 2019): https://arxiv.org/abs/1911.03894
- Repositorio de CamemBERT en GitHub: https://github.com/facebookresearch/fairseq/tree/main/examples/camembert
- Documentación de Transformers para clasificación de secuencias: https://huggingface.co/docs/transformers/tasks/sequence_classification
