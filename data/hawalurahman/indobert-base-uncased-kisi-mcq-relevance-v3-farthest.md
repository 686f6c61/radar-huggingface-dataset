# hawalurahman/indobert-base-uncased-kisi-mcq-relevance-v3-farthest

## Resumen

indobert-base-uncased-kisi-mcq-relevance-v3-farthest es un modelo de clasificación de texto en indonesio obtenido mediante fine-tuning de indolem/indobert-base-uncased, un BERT base adaptado al indonesio. Lo publica el usuario hawalurahman en Hugging Face y su propósito declarado, a partir del nombre, es evaluar la relevancia de preguntas de opción múltiple (MCQ) dentro de un sistema denominado KISI. El modelo es, por tanto, un clasificador binario o de relevancia, no un modelo generativo.

Arquitectura y tamaño: se trata de un transformer encoder de tipo BERT base con 110.558.977 parámetros, pesos en safetensors y un tamaño de repositorio de 2,2 GB. La model card es la generada automáticamente por el Trainer de Hugging Face y no aporta descripción funcional, composición del dataset ni usos previstos más allá de los hiperparámetros de entrenamiento.

Su relevancia es acotada: es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, publicado bajo licencia MIT. Resulta útil como referencia para quien construya sistemas de filtrado o ranking de preguntas en indonesio, pero no debe confundirse con un modelo de propósito general ni con un modelo multilingüe validado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT base (indobert-base-uncased) |
| Parámetros totales | 110.558.977 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite 512 tokens, dato no confirmado en la información proporcionada) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización posible vía herramientas externas, no documentada por el autor) |
| Idiomas soportados | no disponible en metadatos; el modelo base es de indonesio |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de indolem/indobert-base-uncased, un BERT base entrenado para indonesio, y se ajusta con la librería Transformers 5.27.1 sobre PyTorch 2.8.0+cu129. La cabecera es de clasificación de texto (text-classification). Los hiperparámetros documentados son: learning rate 3e-5, batch de entrenamiento 8, batch de evaluación 16, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal con 150 pasos de warmup, 15 épocas y precisión mixta nativa (AMP).

El conjunto de entrenamiento aparece como "None" en la model card, por lo que no se conoce su composición, tamaño ni el proceso de anotación. No se documenta RLHF, DPO ni ninguna innovación técnica adicional; es un fine-tuning supervisado convencional. La tabla de entrenamiento muestra 7 épocas registradas (hasta el paso 700), con la mejor validación en la época 7 (loss 0,8428, AUC 0,8975, accuracy 0,8, F1 0,7907, MAE frente al target 0,1965).

## Capacidades

- Clasificación de texto: asigna una etiqueta de relevancia a un par o fragmento de texto, orientado a preguntas de opción múltiple.
- Puntuación de relevancia: por el nombre y las métricas (AUC, MAE frente a target), parece producir una puntuación continua además de la clase.
- Filtrado y ranking de candidatos: adecuado para descartar preguntas irrelevantes antes de etapas posteriores.
- No genera texto: es un encoder clasificador, no un modelo de lenguaje.
- Sin soporte documentado de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el modelo base es específico de indonesio.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Filtrado de bancos de preguntas: clasificar preguntas de opción múltiple como relevantes o no respecto a un temario, usando la puntuación del modelo para ordenar y descartar candidatas antes de la revisión humana.
- Construcción de exámenes automatizados: dado un conjunto de preguntas y un descriptor de tema (KISI), puntuar la afinidad de cada pregunta y seleccionar las mejores para generar un examen.
- Moderación de contenido educativo: detectar preguntas fuera de alcance en plataformas de práctica, reduciendo el ruido en el catálogo.
- Enrutamiento en pipelines de evaluación: usar la etiqueta de relevancia para decidir si una pregunta pasa a un corrector automático o a un revisor humano.
- Análisis de calidad de datasets: medir la proporción de preguntas irrelevantes en un corpus y priorizar las que requieren limpieza.
- Prototipado rápido en indonesio: al ser un BERT base de 110 millones de parámetros, se puede ejecutar en CPU o en GPU de gama baja para experimentos de clasificación sin infraestructura pesada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no descrito):

| Métrica | Valor |
|---|---|
| Loss | 0,8428 |
| AUC | 0,8975 |
| Accuracy | 0,8 |
| F1 | 0,7907 |
| MAE frente a target | 0,1965 |

El model-index oficial no contiene resultados adicionales. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo de pesos (110,5 M de parámetros × 4 bytes), más activaciones y overhead; en la práctica, menos de 2 GB.
- En fp16: aproximadamente 0,22 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para lotes pequeños. Cualquier GPU con 4 GB o más (GTX 1650, RTX 3050, RTX 4090, A100, H100) es suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (tag text-embeddings-inference y endpoints_compatible), ONNX Runtime y conversión a otros formatos mediante herramientas estándar.
- Latencia y throughput: no disponibles; al ser un BERT base, se espera un throughput alto en GPU y moderado en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indobert-base-uncased-kisi-mcq-relevance-v3-farthest | 110,6 M | no disponible | Clasificación de relevancia MCQ en indonesio | MIT | Hugging Face |
| indolem/indobert-base-uncased (base) | ~110 M | 512 tokens (BERT estándar) | Modelo de lenguaje enmascarado en indonesio | no disponible en la información | Hugging Face |
| IndoBERT large (indolem) | ~335 M | 512 tokens (BERT estándar) | Modelo de lenguaje enmascarado en indonesio | no disponible en la información | Hugging Face |

La comparación con alternativas específicas de clasificación de relevancia en indonesio no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: la model card indica "None dataset" y "More information needed", por lo que se desconoce la distribución, el tamaño y los posibles sesgos.
- Riesgo de sobreajuste: la loss de validación aumenta a partir de la época 4 (0,4558) mientras la de entrenamiento cae hasta 0,1342 en la época 7; el modelo final se eligió con loss de validación 0,8428.
- Métricas sobre un conjunto de evaluación no descrito: accuracy 0,8 y F1 0,7907 no son extrapolables a otros dominios sin validación propia.
- Idioma: el modelo base es de indonesio; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Alucinación: al ser un clasificador, no genera texto, pero puede producir etiquetas erróneas con alta confianza en entradas fuera de distribución.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base indolem/indobert-base-uncased tiene su propia licencia que conviene verificar antes de un despliegue comercial.
- Sin validación externa: 0 descargas y 0 likes; no hay evidencia de uso en producción ni de revisión por terceros.
- Nombre del modelo con sufijo "farthest": sugiere una variante experimental de selección de ejemplos (posiblemente hard negatives); el criterio no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/hawalurahman/indobert-base-uncased-kisi-mcq-relevance-v3-farthest
- Modelo base: https://huggingface.co/indolem/indobert-base-uncased
