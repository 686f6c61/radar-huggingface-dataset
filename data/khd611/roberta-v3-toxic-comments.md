# KHD611/RoBERTa-v3-Toxic-Comments

## Resumen

RoBERTa-v3-Toxic-Comments es un modelo de clasificación multi-etiqueta de comentarios tóxicos en inglés, publicado por el usuario KHD611 (Khalid Bawzir) en Hugging Face. A pesar del nombre del repositorio, el checkpoint está ajustado (fine-tuning) a partir de `microsoft/deberta-v3-base`, no de RoBERTa, según se indica en la model card y en los metadatos del modelo base. El modelo resuelve la detección simultánea de seis categorías de toxicidad (`toxic`, `severe_toxic`, `obscene`, `threat`, `insult`, `identity_hate`) sobre un texto de entrada, devolviendo una probabilidad independiente por etiqueta.

Se entrenó sobre el dataset de Jigsaw de clasificación de comentarios tóxicos (`jhan21/jigsaw-toxic-comment-classification`), con 159.571 comentarios en inglés. Su relevancia práctica reside en que empaqueta todo el clasificador en un único archivo Keras (`deberta_model.keras`, 2,21 GB) que puede cargarse directamente con TensorFlow/Keras, lo que simplifica el despliegue en pipelines de moderación de contenido. La longitud de contexto, los parámetros exactos y los umbrales de decisión no están documentados en el repositorio; los umbrales y el preprocesado están en el repositorio de GitHub del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base con atención disentangled), ajustado en Keras/TensorFlow |
| Parametros totales | No disponible (heredados de microsoft/deberta-v3-base; la model card no declara cifra) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (habitualmente 512 tokens en DeBERTa-v3-base; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Keras (`deberta_model.keras`, 2,21 GB) |
| Tarea / pipeline | `text-classification` (multi-label, 6 salidas) |
| Modelo base | microsoft/deberta-v3-base |
| Dataset de entrenamiento | jhan21/jigsaw-toxic-comment-classification (159.571 comentarios) |
| Etiquetas | toxic, severe_toxic, obscene, threat, insult, identity_hate |
| Tamano del repositorio | 2,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un transformer encoder con mecanismo de atención disentangled que separa la representación del contenido y de la posición relativa. Sobre esa base se ha realizado transfer learning (fine-tuning) para una tarea de clasificación multi-etiqueta con seis cabezas de salida, de modo que cada etiqueta produce una probabilidad independiente en lugar de una única clase mutuamente excluyente. El modelo se exporta como un único archivo `deberta_model.keras` cargable con Keras, sin archivo de tokenizador separado en el repositorio.

El entrenamiento se realizó sobre el dataset Jigsaw de comentarios tóxicos en inglés, con 159.571 ejemplos. La model card no detalla el número de épocas, la tasa de aprendizaje, la composición exacta de la partición, ni si se aplicaron técnicas como RLHF, DPO o ajuste con umbrales por etiqueta; los detalles completos de entrenamiento, métricas y análisis se remiten al repositorio de GitHub del autor (`KHALID-bawzir/toxic-comment-classification`). Tampoco se documentan innovaciones técnicas adicionales más allá del propio fine-tuning y la decisión de empaquetar el modelo en Keras.

## Capacidades

- Clasificación multi-etiqueta de toxicidad en inglés con seis salidas: `toxic`, `severe_toxic`, `obscene`, `threat`, `insult` e `identity_hate`.
- Una misma entrada puede activar varias etiquetas a la vez (por ejemplo, `insult` + `obscene`).
- Devuelve probabilidades por etiqueta; la decision final se toma aplicando umbrales (definidos en el repositorio de GitHub, no en la model card).
- Procesamiento de texto corto a medio (comentarios), típico de flujos de moderación.
- Integración sencilla en Keras/TensorFlow mediante la carga directa del archivo `.keras`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador puro.
- Capacidad multilingüe no documentada; solo se declara inglés.

## Casos de uso

- Moderación de comentarios en foros y comunidades: el clasificador puntúa cada comentario nuevo y activa un aviso cuando alguna de las seis etiquetas supera el umbral configurado, permitiendo filtrar `toxic`, `insult` o `identity_hate` antes de publicar.
- Filtrado previo en plataformas de noticias o blogs: se aplica en la cola de moderación para priorizar `severe_toxic` y `threat` (las etiquetas más sensibles) frente a las demás, reduciendo la carga manual del equipo de revisión.
- Automatización de colas de revisión humana: el modelo genera la etiqueta y la probabilidad, y el sistema encamina los casos con mayor puntuación a revisores humanos, usando el archivo `.keras` cargado en un servicio Keras/Serving.
- Investigación en NLP sobre sesgo y toxicidad: se puede utilizar como clasificador comparativo en experimentos sobre detección de `identity_hate` o `insult`, dado que expone las seis etiquetas de forma independiente.
- Análisis de conjuntos de datos propios en inglés: se pueden anotar corpus de comentarios con una pasada de inferencia y obtener métricas agregadas por etiqueta (proporción de comentarios tóxicos, etc.).
- Prototipos de moderación en tiempo real dentro de aplicaciones Keras/TensorFlow: al cargar el modelo directamente como archivo Keras, encaja en entornos donde ya se utiliza TensorFlow Serving o un endpoint de inferencia Keras sin dependencias adicionales de PyTorch.
- Detección de amenazas (`threat`) en comentarios: el modelo puede utilizarse como primera barrera para marcar comentarios con probabilidad alta de amenaza, que luego se revisan con un protocolo humano; su utilidad depende del umbral configurado en el repositorio.
- Reentrenamiento y ajuste fino en dominios propios: al estar bajo licencia MIT y ser un checkpoint Keras, un equipo puede continuar el fine-tuning con datos propios de su comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card remite a métricas de evaluación y análisis al repositorio de GitHub del autor, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas específicas de moderación (AUC, F1 por etiqueta) en la información proporcionada. Tampoco se dispone de comparativas numéricas frente a otros modelos de toxicidad.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el archivo `deberta_model.keras` ocupa 2,21 GB. Como referencia, un transformer encoder tipo DeBERTa-v3-base (unos 184 millones de parámetros en la base, no confirmado en la model card) con batch pequeño requiere del orden de 2 a 5 GB de VRAM en precisión estándar. No se han publicado estimaciones oficiales.
- **GPU recomendadas**: GPU con al menos 6-8 GB de VRAM para inferencia cómoda (p. ej., RTX 3060 12 GB, RTX 4070, T4, A10, A100/H100 para mayor throughput). No hay recomendaciones oficiales del autor.
- **¿Cabe en GPU de consumo?**: sí, el tamaño del checkpoint (2,21 GB) permite cargarlo en GPUs de consumo con 8 GB o más; con GPUs inferiores podría requerirse ejecución en CPU o técnicas de reducción de memoria no documentadas.
- **Opciones de despliegue**: al ser un modelo Keras, la vía natural es TensorFlow/Keras o TensorFlow Serving. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (se trata de un clasificador, no de un LLM generativo).
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos numéricos suficientes para una comparativa rigurosa; se indica la información cualitativa conocida de la ficha. Comparativa orientativa con alternativas de la misma categoría (clasificadores de toxicidad en inglés):

| Modelo | Base | Tarea | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| KHD611/RoBERTa-v3-Toxic-Comments | microsoft/deberta-v3-base | Multi-etiqueta, 6 toxicidad | Inglés | MIT | Keras (`.keras`, 2,21 GB), 25 descargas |
| unitary/toxic-bert | BERT-base (unitary) | Multi-etiqueta Jigsaw | Inglés | Apache-2.0 | PyTorch/Transformers |
| martin-ha/toxic-comment-model | DistilBERT | Clasificación de toxicidad | Inglés | No disponible en esta ficha | PyTorch/Transformers |
| microsoft/deberta-v3-base | DeBERTa-v3-base (sin ajuste) | Modelo base, no específico de toxicidad | Multilingüe/inglés | MIT | Transformers / Keras |

La ventaja diferencial de KHD611/RoBERTa-v3-Toxic-Comments es el empaquetado en un único archivo Keras y la licencia MIT; su desventaja es la falta de métricas publicadas y la ausencia de tokenizador en el repositorio (requiere el código del GitHub del autor para el preprocesado).

## Limitaciones y advertencias

- Entrenado solo con comentarios en inglés de Jigsaw: el rendimiento en otros idiomas, dialectos o dominios no está garantizado.
- Las predicciones pueden reflejar sesgos presentes en los datos de entrenamiento; la model card advierte que no deben ser la única base para decisiones de moderación.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de falsos positivos y falsos negativos, especialmente con umbrales mal calibrados.
- El repo no incluye el tokenizador ni el código de preprocesado: dependen del repositorio de GitHub del autor, lo que introduce una dependencia externa en producción.
- No se documentan métricas de evaluación, umbrales por etiqueta ni protocolo de validación en la model card.
- El nombre del repositorio menciona RoBERTa pero el modelo base real es DeBERTa-v3-base; hay que tenerlo en cuenta al integrarlo o documentarlo.
- Licencia MIT: permite uso comercial con atribución; no obstante, conviene revisar la licencia del dataset Jigsaw original (`jhan21/jigsaw-toxic-comment-classification`) para usos derivados.
- La longitud de contexto no está declarada; textos más largos que el límite del modelo base pueden truncarse y degradar la detección.
- Modelo con muy bajo histórico de descargas (25) y ningún like: sin validación de la comunidad ni mantenimiento documentado más allá de la actualización del 29 de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/KHD611/RoBERTa-v3-Toxic-Comments
- Repositorio de GitHub del autor: https://github.com/KHALID-bawzir/toxic-comment-classification
- Perfil del autor: https://github.com/KHALID-bawzir
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Dataset de entrenamiento: https://huggingface.co/datasets/jhan21/jigsaw-toxic-comment-classification
