# gdpz11/hw1-hc3-detector

## Resumen

hw1-hc3-detector es un modelo de clasificación de texto obtenido por ajuste fino (fine-tuning) de sentence-transformers/all-MiniLM-L6-v2, un transformer encoder de tipo BERT con 22,7 millones de parámetros. Lo publica el usuario gdpz11 en Hugging Face y su propósito declarado es la detección de texto generado por modelos de lenguaje (etiqueta "hc3" en el nombre sugiere que se entrenó sobre el conjunto de datos HC3, Human ChatGPT Comparison Corpus). El problema que aborda es el de distinguir entre respuestas escritas por humanos y respuestas generadas por un asistente conversacional.

El modelo destaca por su tamaño reducido (repo de 0,1 GB), lo que lo hace desplegable en CPU y en GPUs de consumo con latencia muy baja, y por la mejora reportada en la model card: una exactitud de 0,8449 en el modelo base frente a 0,9899 tras el ajuste fino, con un macro F1 de 0,9899 y una pérdida media de entrenamiento de 0,0223. Es relevante ahora como ejemplo de clasificador ligero de contenido sintético, aunque su card es extremadamente escueta y no documenta la composición del dataset, el procedimiento de entrenamiento ni las condiciones de evaluación.

La información disponible es limitada: la model card no incluye detalles sobre hiperparámetros, número de épocas, división de datos ni análisis de errores. Esta ficha se limita a los datos verificables del repositorio y de la card, e indica explícitamente "no disponible" en todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), derivado de all-MiniLM-L6-v2 |
| Parametros totales | 22.713.986 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base all-MiniLM-L6-v2 soporta 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion dinamica estandar de PyTorch/ONNX) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT con 22,7 millones de parámetros, inicializado desde sentence-transformers/all-MiniLM-L6-v2. Ese modelo base es una destilación de MiniLM orientada a embeddings de frases, con 6 capas, dimensión oculta de 384 y atención multi-cabeza de 12 cabezas; sobre esa base se ha añadido una cabeza de clasificación para la tarea de detección binaria o multiclase de texto humano frente a texto generado. El pipeline declarado en Hugging Face es text-classification.

El ajuste fino se realizó presumiblemente sobre un subconjunto del corpus HC3, aunque la model card no lo confirma ni detalla el número de ejemplos, la proporción de clases, el número de épocas, la tasa de aprendizaje ni si se aplicó congelación de capas. Los únicos datos de entrenamiento publicados son la pérdida media (0,0223) y las métricas de test (exactitud 0,9899 y macro F1 0,9899). No se documenta ningún proceso de RLHF, DPO ni aumentación de datos, lo cual es esperable en un clasificador de este tamaño. Tampoco se describe ninguna innovación técnica adicional.

## Capacidades

- Clasificación de texto en inglés: asigna una etiqueta a un texto de entrada, presumiblemente humano frente a generado por IA.
- Detección de contenido sintético: es su función principal según el nombre y las métricas reportadas.
- Inferencia muy rápida: al tener 22,7 millones de parámetros, puede ejecutarse en CPU con latencia de milisegundos.
- Procesamiento por lotes: al ser un encoder, admite batching eficiente para clasificar grandes volúmenes de documentos.
- No soporta tool calling ni function calling: es un modelo de clasificación, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Moderación de foros y comunidades: clasificar respuestas de usuarios para marcar posibles textos generados por IA antes de su publicación, con un coste computacional mínimo por inferencia.
- Filtrado de datos de entrenamiento: descartar ejemplos sintéticos de un corpus antes de entrenar un modelo mayor, usando el clasificador como etapa de limpieza en un pipeline de preprocesado.
- Detección de spam y contenido automatizado en comentarios: integrar el modelo en un servicio de clasificación por lotes que procese miles de textos por minuto en CPU.
- Auditoría de reseñas de productos: estimar la proporción de reseñas generadas automáticamente en un catálogo, como señal agregada para el equipo de confianza y seguridad.
- Investigación sobre detección de texto generado: servir como baseline ligero y reproducible para comparar con clasificadores más grandes o con detectores basados en perplexidad.
- Etiquetado asistido en anotación: pre-etiquetar un corpus humano/IA para que los anotadores solo revisen los casos de baja confianza, reduciendo el coste de anotación.
- Protección de propiedad intelectual en publicaciones: marcar artículos o ensayos sospechosos de generación automática como primer filtro antes de una revisión humana.

## Benchmarks y rendimiento

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Exactitud en test | 0,844901 | 0,989931 |
| Macro F1 en test | no disponible | 0,989931 |
| Pérdida media de entrenamiento | no disponible | 0,022321 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es coherente con la naturaleza de clasificador del modelo. Tampoco se detalla el conjunto de test empleado ni su tamaño.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (22,7 millones de parámetros, unos 91 MB de pesos), y en torno a 25-50 MB en cuantización int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona igualmente bien en CPU.
- Cabe en cualquier GPU de consumo: GTX 1050, RTX 2060, RTX 3060, RTX 4090, así como en Apple Silicon y en CPUs modernas.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers pipeline, ONNX Runtime, Optimum, Text Embeddings Inference no aplica (es clasificación), y exportación a TorchScript o GGUF mediante herramientas de conversión.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo, se espera latencia de pocos milisegundos por muestra en CPU y throughput de miles de muestras por segundo en GPU con batching, aunque son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gdpz11/hw1-hc3-detector | 22,7 M | no disponible | Clasificación humano/IA | no disponible | Hugging Face |
| openai-community/roberta-base-openai-detector | ~125 M | 512 tokens | Detección de texto GPT-2 | MIT | Hugging Face |
| Hello-SimpleAI/chatgpt-detector-roberta | ~125 M | 512 tokens | Detección de texto ChatGPT | no disponible | Hugging Face |
| Desconocido (no disponible) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación es orientativa: los dos detectores basados en RoBERTa tienen aproximadamente cinco veces más parámetros y contextos documentados de 512 tokens, mientras que el modelo de gdpz11 es más pequeño y ligero pero carece de documentación sobre su ventana de entrada y su licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse presumiblemente sobre HC3, puede heredar sesgos de dominio y estilo de ese corpus (respuestas de tipo QA en inglés).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, especialmente ante textos generados por modelos posteriores al corpus de entrenamiento.
- Limitaciones de contexto e idioma: solo inglés y sin longitud de contexto documentada; textos largos pueden truncarse de forma no especificada.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede garantizar el uso comercial sin consultar al autor.
- Caveat para producción: las métricas de la card (exactitud 0,9899) proceden de un conjunto de test no descrito; no hay validación independiente ni análisis por dominio, por lo que el rendimiento real en producción puede degradarse notablemente.
- Generalización limitada: los detectores entrenados sobre un corpus concreto envejecen rápido cuando cambian los modelos generadores; conviene recalibrar y reevaluar periódicamente.
- Escasa documentación: la model card no especifica hiperparámetros, composición del dataset ni procedimiento de evaluación, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gdpz11/hw1-hc3-detector
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Referencia del corpus HC3 (no confirmada por el autor): no disponible
- Paper o blog del autor: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
