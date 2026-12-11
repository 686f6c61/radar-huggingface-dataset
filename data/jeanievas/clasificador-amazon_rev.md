# Jeanievas/clasificador-Amazon_Rev

## Resumen

clasificador-Amazon_Rev es un modelo de clasificación de texto obtenido mediante fine-tuning supervisado del modelo base mrm8488/electricidad-base-discriminator, un transformer de tipo ELECTRA preentrenado en castellano. Lo desarrolla el usuario Jeanievas y está publicado en Hugging Face bajo el pipeline text-classification. Su propósito aparente, a juzgar por el nombre, es clasificar reseñas de Amazon, aunque la model card no documenta la tarea concreta, las etiquetas de salida ni el dataset empleado.

El modelo cuenta con 109.854.725 parámetros (aproximadamente 110 millones) y un tamaño de repositorio de 0,4 GB en formato safetensors. Se entrenó durante 3 épocas con un learning rate de 5e-05, batch size de 16 y el optimizador AdamW, alcanzando una accuracy de 0,6011 y una pérdida de validación de 0,9801 en el conjunto de evaluación. Estos resultados son modestos y sugieren una tarea de clasificación con dificultad considerable o un dataset de evaluación limitado.

Es relevante ahora únicamente como ejemplo de fine-tuning de un modelo ELECTRA en castellano para clasificación, pero su utilidad práctica es muy limitada: no hay información sobre el dataset, las etiquetas, la licencia ni los idiomas soportados, y no tiene descargas ni likes. No debe considerarse un modelo listo para producción sin una evaluación adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo base preentrenado en castellano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en mrm8488/electricidad-base-discriminator, un transformer de tipo ELECTRA en su variante discriminadora, preentrenado en castellano. ELECTRA utiliza un entrenamiento estilo replaced token detection, en el que un discriminador aprende a distinguir tokens originales de tokens generados por un generador, lo que resulta más eficiente en cómputo que el enmascaramiento clásico. El fine-tuning se realizó con la librería Transformers 5.27.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

El entrenamiento consistió en 3 épocas con learning rate 5e-05, batch size de 16 tanto en entrenamiento como en evaluación, seed 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, y scheduler lineal. Se ejecutaron 22.500 pasos en total (7.500 por época). La pérdida de entrenamiento descendió de 0,9154 a 0,7044, mientras que la pérdida de validación se mantuvo en torno a 0,91 y aumentó a 0,9801 en la última época, lo que indica un cierto sobreajuste. No se documenta el dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification, orientado a asignar una etiqueta a un texto de entrada.
- Especialización probable en reseñas de Amazon: el nombre del modelo sugiere clasificación de reseñas, aunque no se especifican las etiquetas ni el criterio.
- Herencia del modelo base: al derivar de un ELECTRA en castellano, conserva la representación lingüística del español aprendida durante el preentrenamiento.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-step.
- No tiene capacidades de visión, audio ni modo thinking.
- Capacidades multilingües: no documentadas; el modelo base es de castellano, por lo que el rendimiento en otros idiomas es previsiblemente bajo.
- No se documenta generación de texto, código ni matemáticas.

## Casos de uso

- Clasificación de reseñas de productos: el modelo puede asignar una categoría a reseñas de Amazon, siempre que el usuario conozca de antemano el conjunto de etiquetas y valide el rendimiento en su propio corpus, dado que la accuracy reportada es del 60 %.
- Filtrado de opiniones por temática: en un pipeline de análisis de opiniones, podría usarse como clasificador auxiliar para separar reseñas por tipo, aunque requiere una evaluación previa con datos propios.
- Etiquetado de datos a gran escala: dado su tamaño reducido (110 millones de parámetros), puede ejecutarse en CPU o GPU modesta para preetiquetar grandes volúmenes de reseñas y luego revisar manualmente.
- Prototipado rápido de clasificación en castellano: sirve como punto de partida para fine-tuning adicional sobre un dataset propio con etiquetas bien definidas.
- Investigación sobre fine-tuning de ELECTRA: útil como ejemplo reproducible de entrenamiento con Trainer y de comparación de hiperparámetros en modelos pequeños en castellano.
- Moderación de contenido en reseñas: podría adaptarse para detectar reseñas inapropiadas, aunque sin documentación de etiquetas ni métricas por clase no es recomendable en producción sin reentrenamiento y validación.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en la model card. El model-index no contiene resultados adicionales.

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,9801 |
| Accuracy (evaluacion) | 0,6011 |
| Training loss (epoca 1) | 0,9154 |
| Training loss (epoca 2) | 0,8455 |
| Training loss (epoca 3) | 0,7044 |
| Validation loss (epoca 1) | 0,9154 |
| Validation loss (epoca 2) | 0,9112 |
| Validation loss (epoca 3) | 0,9801 |
| Accuracy (epoca 1) | 0,6021 |
| Accuracy (epoca 2) | 0,6049 |
| Accuracy (epoca 3) | 0,6011 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 110 millones de parámetros (aproximadamente 440 MB de pesos); en fp16, alrededor de 220 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre (GTX 1050, RTX 2060, RTX 4090, etc.), e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers con pipeline de text-classification, TorchServe, FastAPI con transformers, o exportación a ONNX. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles; al ser un encoder pequeño, la latencia por muestra en GPU debería ser de pocos milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeanievas/clasificador-Amazon_Rev | 109,8 M | no disponible | Clasificacion de texto | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Modelo base ELECTRA (castellano) | no disponible | Hugging Face |
| bert-base-spanish-wwm-cased | ~110 M | 512 tokens | Modelo base BERT (castellano) | no disponible | Hugging Face |

La comparación se limita a modelos base de tamaño similar en castellano, ya que no se dispone de información sobre alternativas específicas de clasificación de reseñas de Amazon con la misma licencia y condiciones. No hay datos de rendimiento comparables publicados para este modelo.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta la tarea, las etiquetas, el dataset ni los usos previstos.
- La accuracy reportada es del 60 %, insuficiente para la mayoría de aplicaciones en producción sin mejoras.
- La pérdida de validación aumenta en la tercera época, lo que sugiere sobreajuste al conjunto de entrenamiento.
- No se especifica la licencia, por lo que no se puede garantizar el uso comercial.
- No se documentan los idiomas soportados; el modelo base es de castellano, pero el fine-tuning podría haber degradado su competencia general.
- Riesgo de sesgos y alucinaciones: al ser un clasificador, no genera texto, pero puede heredar sesgos del corpus de preentrenamiento y del dataset de fine-tuning no documentado.
- No hay información sobre el conjunto de evaluación, por lo que la métrica de accuracy no es interpretable sin contexto.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- No apto para tool calling, agentes ni tareas generativas.

## Enlaces

- Hugging Face: https://huggingface.co/Jeanievas/clasificador-Amazon_Rev
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
