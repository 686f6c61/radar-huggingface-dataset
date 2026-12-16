# bastiengillet/my-sentiment-classifier

## Resumen

`bastiengillet/my-sentiment-classifier` es un modelo de clasificación de sentimiento binaria para texto en inglés, publicado por el usuario bastiengillet en Hugging Face. Se trata de una re-publicación del modelo `distilbert-base-uncased-finetuned-sst-2-english`, un DistilBERT afinado sobre el corpus SST-2 (Stanford Sentiment Treebank), que devuelve una de dos etiquetas: `POSITIVE` o `NEGATIVE`.

El modelo cuenta con 66.955.010 parámetros y un tamaño de repositorio de 0,3 GB en formato safetensors. Su relevancia práctica radica en que ofrece una alternativa ligera y de baja latencia para tareas de análisis de sentimiento en pipelines de producción, con licencia Apache 2.0 que permite uso comercial sin restricciones significativas.

No se ha publicado información adicional sobre datos de entrenamiento propios, benchmarks específicos de esta re-publicación ni métricas de evaluación más allá de lo que hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base DistilBERT soporta hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura DistilBERT, una versión destilada de BERT-base con 6 capas de encoder en lugar de 12, lo que reduce el número de parámetros a aproximadamente 67 millones frente a los 110 millones de BERT-base. La destilación se realizó mediante knowledge distillation supervisada por el modelo profesor BERT-base.

El modelo base `distilbert-base-uncased-finetuned-sst-2-english` fue afinado sobre el dataset SST-2 para clasificación binaria de sentimiento. Esta re-publicación no indica que se haya realizado un entrenamiento adicional, ajuste fino posterior ni modificación de los pesos originales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset más allá de SST-2, ni sobre el uso de técnicas como RLHF o DPO (no aplicables en un modelo de clasificación de este tipo).

## Capacidades

- Clasificación binaria de sentimiento en texto en inglés, con etiquetas `POSITIVE` y `NEGATIVE`.
- Inferencia rápida y ligera gracias al tamaño reducido del modelo (67M de parámetros).
- Integración directa con la librería `transformers` mediante el pipeline `text-classification`.
- No soporta generación de texto, razonamiento multi-paso, tool calling, function calling ni capacidades de agente.
- No dispone de soporte multilingüe: únicamente inglés.
- No incluye modo de razonamiento (thinking mode), visión, audio ni otras modalidades.

## Casos de uso

- Análisis de opiniones en comercio electrónico: clasificar reseñas de productos en inglés como positivas o negativas para agregar puntuaciones de satisfacción por producto o categoría, aprovechando la baja latencia del modelo para procesar grandes volúmenes.
- Monitorización de redes sociales: filtrar y clasificar menciones de marca en tiempo real para detectar crisis reputacionales, dado que el modelo puede desplegarse en CPU o GPU de gama baja con alto throughput.
- Enrutamiento de tickets de soporte: etiquetar automáticamente el tono de los mensajes entrantes de clientes para priorizar aquellos con sentimiento negativo y escalarlos antes.
- Análisis de encuestas de satisfacción (NPS): procesar respuestas abiertas en inglés y convertir texto libre en métricas cuantitativas de sentimiento para informes periódicos.
- Moderación de contenido en foros: detectar comentarios con carga negativa extrema como señal preliminar para revisión humana, integrándolo en un pipeline de moderación existente.
- Clasificación de feedback en pipelines de CI/CD de producto: procesar automáticamente comentarios de usuarios recogidos en formularios o canales de soporte para alimentar dashboards de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta re-publicación concreta. El modelo base `distilbert-base-uncased-finetuned-sst-2-english` reporta en su model card original una precisión de aproximadamente 0,91 en la tarea de validación de SST-2, pero este dato no se ha verificado en la información proporcionada para esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 270 MB para los pesos, más overhead de activaciones; en la práctica inferior a 1 GB.
- VRAM estimada en fp16: aproximadamente 135 MB para los pesos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090 y similares; también funciona en CPU con latencia aceptable para lotes pequeños.
- GPU recomendadas para alto throughput: T4, A10G, L4 o A100 si se procesan millones de documentos; para uso interactivo, cualquier GPU consumer es suficiente.
- Opciones de despliegue: `transformers` pipeline, TorchServe, ONNX Runtime, Triton Inference Server, y exportación a otros runtimes compatibles con modelos de clasificación. No se dispone de información sobre soporte específico en vLLM, llama.cpp u Ollama (no orientados a modelos encoder de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bastiengillet/my-sentiment-classifier | 66,9M | no disponible (base: 512 tokens) | Clasificación de sentimiento binaria (en) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9M | 512 tokens | Clasificación de sentimiento binaria (en) | Apache 2.0 | Hugging Face |
| bert-base-uncased-finetuned-sst-2-english | 110M | 512 tokens | Clasificación de sentimiento binaria (en) | Apache 2.0 | Hugging Face |
| roberta-base (fine-tuned SST-2) | 125M | 512 tokens | Clasificación de sentimiento binaria (en) | MIT | Hugging Face |

El modelo es funcionalmente equivalente al DistilBERT afinado en SST-2 original, con la diferencia de que esta re-publicación no añade mejoras ni datos de entrenamiento propios. Frente a BERT-base y RoBERTa-base, ofrece menor tamaño y mayor velocidad a costa de una capacidad ligeramente inferior.

## Limitaciones y advertencias

- Sesgos heredados del corpus SST-2 y del modelo base DistilBERT: el dataset de entrenamiento procede de reseñas de películas y puede no generalizar bien a otros dominios (por ejemplo, reseñas de productos, redes sociales o texto técnico).
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o con negaciones complejas.
- Limitación de idioma: solo inglés; el rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- Limitación de contexto: el modelo base DistilBERT soporta hasta 512 tokens; textos más largos deben truncarse o dividirse, lo que puede perder información relevante.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y sin garantías; no impone restricciones significativas para producción.
- Al ser una re-publicación sin entrenamiento adicional, no se han documentado evaluaciones específicas de esta versión; se recomienda validar el rendimiento en el dominio objetivo antes de desplegarlo en producción.
- El modelo no proporciona puntuaciones calibradas más allá de la probabilidad softmax de la etiqueta; para umbrales críticos conviene calibrar o validar con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/bastiengillet/my-sentiment-classifier
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english
- Documentación de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
- Dataset SST-2: https://huggingface.co/datasets/glue/viewer/sst2
