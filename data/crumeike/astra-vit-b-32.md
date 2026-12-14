# crumeike/astra-vit-b-32

## Resumen

ASTRA ViT-B/32 es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/32) afinado para evaluar el grado de daño estructural en edificios tras el paso de un tornado, a partir de imágenes de vista a pie de calle. Lo desarrolla el equipo de Robinson Umeike y colaboradores, y se publica junto al artículo "ASTRA: Architectural Insights for Post-Tornado Damage Recognition" en Expert Systems with Applications (2026). El modelo resuelve un problema operativo concreto en la respuesta a desastres: clasificar automáticamente el estado de un edificio en una de seis categorías de la taxonomía IN-CORE (DS0 a DS5), desde intacto hasta escombros.

Con 87,46 millones de parámetros, es un ViT-B/32 estándar (parche de 32x32, entrada de 224x224) reentrenado sobre el conjunto QSTD (Quad-State Tornado Damage) con un pipeline de entrenamiento sencillo: SGD, cross-entropy, 100 épocas y aumento de datos básico. Su relevancia práctica radica en que ofrece un punto de partida reproducible y con licencia MIT para tareas de evaluación de daños, además de reportar resultados tanto en dominio (QSTD) como en transferencia zero-shot a otro conjunto (TMTD).

Es un modelo pequeño, de propósito específico y sin capacidades generativas ni multimodales más allá de la clasificación de imágenes. No soporta tool calling, agentes ni texto; su única salida es una etiqueta de clase entre seis posibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/32 (parche 32x32, entrada 224x224) |
| Parametros totales | 87.459.846 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de clase están en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer base con parches de 32x32 (ViT-B/32), la variante estándar de 12 capas y dimensión oculta 768, con 87,46 millones de parámetros. Las imágenes se redimensionan a 224x224 y se normalizan con la media y desviación típica de ImageNet. La cabeza de clasificación produce seis logits correspondientes a los estados de daño DS0 (intacto), DS1 (leve), DS2 (moderado), DS3 (extenso), DS4 (completo) y DS5 (escombros), siguiendo la taxonomía IN-CORE.

El entrenamiento se realizó sobre el conjunto QSTD con configuración fija: batch de 64, optimizador SGD con learning rate 0,001, sin weight decay, sin scheduler, pérdida cross-entropy, dropout 0 y aumento de datos básico durante 100 épocas con paciencia de 10 y semilla 42. La ejecución se identifica como `vit_b_32_20251016_030902`. No se documenta el número de tokens de entrenamiento (no aplica en el sentido lingüístico), la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales; los conjuntos QSTD y TMTD están pendientes de publicación según la model card. No se mencionan innovaciones técnicas como decodificación especulativa ni atención lineal: es un fine-tuning convencional de un ViT preentrenado.

## Capacidades

- Clasificación de imágenes de vista a pie de calle en seis estados de daño estructural (DS0 a DS5) según la taxonomía IN-CORE.
- Evaluación de daños post-tornado en edificios, orientada a respuesta a desastres.
- Transferencia zero-shot a otros conjuntos de daño (evaluado en TMTD sin entrenamiento previo sobre él).
- Inferencia sobre imágenes RGB normalizadas a 224x224 con estadísticas de ImageNet.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni otras modalidades.

## Casos de uso

- Triaje automatizado de daños tras un tornado: a partir de fotografías de calle recogidas por equipos de campo o drones, el modelo asigna un estado DS0-DS5 a cada edificio, permitiendo priorizar inspecciones en las categorías DS3-DS5 con mayor urgencia.
- Estimación rápida de pérdidas a escala de barrio: procesando lotes de imágenes de vista a pie de calle se puede agregar la distribución de estados de daño por zona, alimentando informes preliminares de evaluación de impacto.
- Apoyo a la peritación de seguros: clasificación preliminar de inmuebles dañados para ordenar la cola de revisión manual, reservando el esfuerzo de peritos para los casos ambiguos (DS1-DS2).
- Planificación de la reconstrucción: la proporción de edificios en DS4/DS5 por manzana informa la asignación de recursos de demolición y reconstrucción.
- Investigación en resiliencia comunitaria: el modelo sirve como línea base reproducible (licencia MIT, pesos abiertos) para comparar arquitecturas de visión en tareas de evaluación de daños.
- Integración en pipelines GIS: la salida de clase puede asociarse a coordenadas de captura para generar mapas de calor de daño, siempre que se disponga de las imágenes georreferenciadas.
- Validación cruzada entre regiones: su evaluación zero-shot en TMTD permite estudiar cómo generaliza un modelo entrenado en un evento (QSTD) a otro distinto, útil para decidir si conviene reentrenar por región.

## Benchmarks y rendimiento

| Evaluación | Accuracy | Macro-F1 | Weighted-F1 | Ordinal Top-1 Acc. |
|---|---|---|---|---|
| QSTD test | 75,57 | 63,43 | 73,96 | 90,97 |
| TMTD (zero-shot) | 47,76 | 34,31 | 45,47 | 74,59 |

Los resultados de TMTD son zero-shot: el modelo no se entrenó con imágenes de ese conjunto. No se han publicado en la información disponible comparaciones con otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 0,35 GB solo para pesos (87,46 M de parámetros), más activaciones; cómodo en cualquier GPU con 2 GB o más.
- En FP16/BF16 los pesos ocupan aproximadamente 0,17 GB; la inferencia cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para lotes pequeños.
- GPU recomendadas para producción por lotes: A100, H100, L4 o T4 si se procesan grandes volúmenes de imágenes; para uso individual basta una GPU de consumo.
- Despliegue: al ser un modelo PyTorch con safetensors, puede servirse con TorchServe, Triton Inference Server, FastAPI + PyTorch o exportarse a ONNX Runtime. No se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplican a un clasificador de imágenes).
- Latencia y throughput: no disponibles en la información proporcionada. Al tratarse de un ViT-B/32 con entrada 224x224, el coste por imagen es bajo y el throughput escala bien con batching.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASTRA ViT-B/32 | 87,46 M | 224x224 | Clasificación de daño post-tornado (6 clases) | MIT | Pesos en Hugging Face |
| ViT-B/32 (ImageNet) | ~87,5 M | 224x224 | Clasificación genérica ImageNet (1000 clases) | Según checkpoint original (habitualmente Apache-2.0) | Amplia |
| ResNet-50 | ~25,6 M | 224x224 | Clasificación genérica ImageNet | Según checkpoint (habitualmente BSD/Apache-2.0) | Amplia |

No se dispone de resultados de benchmarks de ASTRA frente a estos modelos en QSTD o TMTD en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible. La comparación se limita a parámetros, tipo de entrada y licencia.

## Limitaciones y advertencias

- El modelo solo clasifica en seis estados de daño; no detecta edificios, no segmenta y no genera descripciones.
- El rendimiento cae notablemente en transferencia zero-shot a otro conjunto (TMTD: 47,76 de accuracy frente a 75,57 en QSTD), lo que indica sensibilidad al dominio y a las condiciones de captura.
- El Macro-F1 en QSTD (63,43) es sensiblemente inferior al accuracy, lo que sugiere desequilibrio entre clases y peor rendimiento en las clases minoritarias.
- No se documentan sesgos conocidos ni análisis de subgrupos (tipo de edificio, región geográfica, condiciones de iluminación).
- Riesgo de alucinación en sentido de clasificación errónea: puede asignar un estado de daño incorrecto con alta confianza; no debe usarse como única fuente para decisiones críticas de seguridad estructural.
- Los conjuntos QSTD y TMTD están pendientes de publicación, lo que limita la reproducibilidad exacta de los resultados.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento una vez publicados.
- No hay información sobre comportamiento con imágenes nocturnas, baja resolución, oclusiones o ángulos no frontales; el modelo se entrenó con aumento de datos básico.
- No procesa texto ni idiomas; las etiquetas de salida están en inglés (DS0-DS5).

## Enlaces

- Hugging Face: https://huggingface.co/crumeike/astra-vit-b-32
- Repositorio de código ASTRA: https://github.com/crumeike/ASTRA
- Artículo (DOI): https://doi.org/10.1016/j.eswa.2026.133915
