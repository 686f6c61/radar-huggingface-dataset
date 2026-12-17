# mginesti/clasificador-muchocine-2

## Resumen
`mginesti/clasificador-muchocine-2` es un modelo de clasificación de texto en español obtenido mediante fine-tuning del discriminador ELECTRA `mrm8488/electricidad-base-discriminator` sobre el conjunto de datos `rubrix/frases_muchocine`. Lo publica el usuario mginesti en Hugging Face y está pensado para etiquetar fragmentos de críticas o frases de la plataforma Muchocine, una tarea típica de análisis de sentimiento o categorización de opiniones cinematográficas.

Se trata de un modelo encoder-only de arquitectura ELECTRA con 109.854.725 parámetros, distribuido en formato safetensors y compatible con la librería `transformers` y con endpoints de inferencia. Su relevancia es limitada: es un experimento de fine-tuning con métricas modestas (accuracy de 0,5258 en validación tras 3 épocas), sin model card completada ni licencia declarada, por lo que debe considerarse un artefacto de investigación o prueba de concepto más que un modelo listo para producción.

Al no incluir información sobre idiomas, licencia ni casos de uso previstos, cualquier evaluación adicional debe hacerse directamente sobre los pesos y el dataset de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (encoder-only, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización dinámica posible con herramientas estándar) |
| Idiomas soportados | No disponibles (modelo base en español) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Dataset de entrenamiento | rubrix/frases_muchocine |
| Tarea | text-classification |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento
El modelo parte de `mrm8488/electricidad-base-discriminator`, un ELECTRA base entrenado en español. ELECTRA emplea un esquema de preentrenamiento con un generador y un discriminador que debe detectar tokens reemplazados, lo que permite obtener representaciones de calidad con menor coste computacional que BERT. Al ser un encoder-only, el modelo produce una representación por secuencia que se proyecta a una cabeza de clasificación.

El fine-tuning se realizó sobre `rubrix/frases_muchocine` con los siguientes hiperparámetros: learning rate 5e-05, batch size de entrenamiento y evaluación de 8, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y 3 épocas. El entrenamiento se ejecutó con Transformers 5.27.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3. No se documenta el número de tokens de entrenamiento ni si hubo técnicas adicionales como RLHF o DPO, algo esperable en un modelo de clasificación.

## Capacidades
- Clasificación de texto en español, orientada a frases o críticas de cine del dominio Muchocine.
- Salida de etiquetas mediante la cabeza de clasificación estándar de `transformers` (`AutoModelForSequenceClassification`).
- Inferencia por lotes a través de la pipeline `text-classification`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe no documentada; el modelo base está entrenado en español.

## Casos de uso
- Análisis de sentimiento en reseñas cinematográficas: el modelo puede etiquetar frases de críticas de cine en español, aprovechando el dominio específico del dataset `rubrix/frases_muchocine` para clasificar polaridad o categorías predefinidas en un corpus similar.
- Etiquetado asistido en proyectos de anotación: integrándolo en una herramienta tipo Rubrix/Argilla, puede preetiquetar frases de usuarios para que los anotadores corrijan, reduciendo el tiempo de etiquetado manual.
- Filtrado de opiniones en foros o redes: clasificación rápida de comentarios sobre películas para enrutarlos a moderación, análisis de audiencia o paneles de sentimiento, siempre que el dominio coincida con el de entrenamiento.
- Prototipado de pipelines de NLP en español: como ejemplo reproducible de fine-tuning de ELECTRA con `Trainer`, sirve de plantilla para adaptar el mismo flujo a otros datasets de clasificación.
- Investigación sobre modelos ligeros en español: al tener ~110 M de parámetros, permite ejecutar experimentos de comparación con otros encoders (BETO, RoBERTa-BNE) en entornos con recursos limitados.
- Evaluación de calidad de datasets: puede usarse como clasificador base para medir la coherencia de etiquetas en nuevos lotes de frases de cine antes de incorporarlos a un corpus mayor.

## Benchmarks y rendimiento
Los únicos datos disponibles son los resultados de validación declarados por el autor durante el entrenamiento:

| Epoca | Step | Validation loss | Accuracy |
|---|---|---|---|
| 1.0 | 387 | 1.3191 | 0.4134 |
| 2.0 | 774 | 1.0984 | 0.4974 |
| 3.0 | 1161 | 1.1225 | 0.5258 |

El model-index del autor no incluye resultados adicionales (`results: []`). No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos, más overhead de activaciones; en la práctica cabe holgadamente en GPUs de 4 GB o menos.
- En fp16/bf16 el uso de memoria ronda los 0,25 GB de pesos, por lo que es viable en GPUs consumer muy modestas (GTX 1650, RTX 3050, RTX 4090) e incluso en CPU para lotes pequeños.
- Despliegue recomendado con la pipeline de `transformers`, o exportando a ONNX para inferencia en CPU; también es compatible con endpoints de Hugging Face.
- No se dispone de datos de latencia o throughput medidos; por el tamaño del modelo, se espera una latencia de milisegundos por secuencia en GPU y de decenas de milisegundos en CPU, pero no hay cifras oficiales.
- El tamaño del repositorio es de 0,4 GB, por lo que la descarga y el almacenamiento son triviales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mginesti/clasificador-muchocine-2 | 109,9 M | No disponible | Clasificación de frases de cine | No disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | No disponible | Modelo base ELECTRA en español | No disponible | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Modelo base BERT en español | No disponible en la información | Hugging Face |
| RoBERTa-BNE (PlanTL-GOB-ES) | ~125 M | 512 tokens | Modelo base en español | No disponible en la información | Hugging Face |

La comparativa se limita a modelos base de tamaño similar, ya que no se conocen clasificadores públicos equivalentes entrenados específicamente sobre `rubrix/frases_muchocine`. La accuracy de 0,5258 del modelo es baja frente a lo esperable en tareas de clasificación binaria bien resueltas, lo que sugiere que el fine-tuning no ha convergido a un rendimiento competitivo.

## Limitaciones y advertencias
- Accuracy de validación de 0,5258 tras 3 épocas: el rendimiento es bajo y probablemente insuficiente para uso en producción sin más entrenamiento o ajuste.
- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), por lo que no hay documentación sobre usos previstos, sesgos ni limitaciones declaradas.
- No se especifica la licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue.
- No se documentan los idiomas soportados ni la longitud máxima de contexto; se asume español por el modelo base, pero no está garantizado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera del dominio de entrenamiento (frases de cine de Muchocine).
- El dataset de entrenamiento es pequeño y de dominio muy concreto; el modelo probablemente generaliza mal a otros dominios o registros.
- No hay información sobre sesgos demográficos, culturales o lingüísticos del modelo.
- El número de descargas (39) y likes (0) indica un uso muy reducido y sin validación comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mginesti/clasificador-muchocine-2
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset: https://huggingface.co/datasets/rubrix/frases_muchocine
