# eakeakxandro/lucky-ecommerce-problem-hunter

## Resumen

Lucky-1 es un modelo de clasificación de tokens (token classification) desarrollado por Xandro (adisadpartner) bajo el identificador `eakeakxandro/lucky-ecommerce-problem-hunter`. Su propósito es la extracción de frases y aspectos en reseñas de comercio electrónico en indonesio, mapeando cada token a un esquema BIO con 43 etiquetas totales (la etiqueta `O` más 21 categorías de aspectos y quejas). El modelo se distribuye en formato ONNX junto con su tokenizador WordPiece, lo que permite inferencia offline con ONNX Runtime sin necesidad de cargar pesos de PyTorch.

Arquitectónicamente se basa en DistilBERT for token classification, con 6 capas y dimensión oculta de 768, y un vocabulario WordPiece uncased de 32.000 tokens. Está pensado para entornos donde se necesita procesar reseñas de producto a escala y extraer automáticamente qué aspectos se están evaluando (calidad, envío, atención del vendedor, etc.) y con qué sentimiento o queja asociada, sin depender de APIs externas ni de modelos generativos de mayor coste. Su relevancia radica en ser una solución ligera y desplegable en CPU para análisis de opiniones en indonesio, un idioma con menos cobertura en modelos especializados de extracción de aspectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT for token classification (transformer encoder, 6 capas, 768 hidden) |
| Parametros totales | no disponible (repo de 0,3 GB, incluye ONNX y tokenizador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado recomendado por el autor) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float32) |
| Idiomas soportados | indonesio (reseñas de comercio electrónico) |
| Licencia | MIT (atribución obligatoria: "Lucky-1 by Xandro (adisadpartner)") |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx_data` como external data) y tokenizador WordPiece (`tokenizer.json` / `vocab.txt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura DistilBERT, un transformer encoder destilado de BERT con 6 capas y dimensión oculta de 768, adaptado a la tarea de token classification mediante una cabeza de clasificación que produce logits de dimensión `[batch, sequence, 43]`. El tokenizador es WordPiece uncased con un vocabulario de 32.000 tokens. La salida del modelo ONNX son logits en float32; el usuario debe aplicar argmax o softmax para obtener la etiqueta por token. El esquema de etiquetado es BIO con 43 etiquetas: la etiqueta `O` (fuera de entidad) más 21 categorías de aspecto/queja, cada una con sus variantes `B-` y `I-`. La lista completa de etiquetas está en `config.json` bajo `id2label`.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del formato ONNX con external data (`model.onnx_data`), que debe mantenerse en la misma carpeta que `model.onnx` para que la inferencia funcione. El autor proporciona un SHA-256 del archivo de pesos (`model.onnx_data`): `4b0aec1efb375c73be882ea1cf649a3881f4dabde2585fb215de8ab4a6d0a12a`, lo que permite verificar la integridad del artefacto.

## Capacidades

- Extracción de frases y aspectos en reseñas de comercio electrónico en indonesio mediante etiquetado BIO por token.
- Identificación de 21 categorías de aspectos y quejas (calidad, empaquetado, atención del vendedor, envío, etc.), aunque la lista concreta de etiquetas no se detalla en la información disponible y debe consultarse en `config.json`.
- Inferencia offline con ONNX Runtime en CPU (`CPUExecutionProvider`), sin dependencia de servicios externos.
- Procesamiento por lotes (`batch`) con padding y truncado a 256 tokens.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se documenta modo de razonamiento (thinking mode) ni capacidades multimodales o de audio.
- El soporte multilingüe se limita al indonesio según la model card; no se declaran otros idiomas.

## Casos de uso

- Análisis de opiniones a escala en marketplaces indonesios: el modelo etiqueta cada token de una reseña para extraer qué aspectos se mencionan (calidad, envío, empaquetado, vendedor) y si aparecen como queja, permitiendo agregar métricas por producto y vendedor sin coste de API.
- Monitorización de vendedores y detección de problemas recurrentes: al procesar lotes de reseñas con ONNX Runtime en CPU, se pueden agrupar las etiquetas de queja por categoría y priorizar incidencias (por ejemplo, envíos dañados o atención deficiente) antes de que escalen.
- Enrutamiento automático de tickets de atención al cliente: las frases extraídas con etiquetas BIO pueden alimentar un clasificador posterior o un sistema de reglas que dirija la reclamación al equipo adecuado (logística, calidad, soporte al vendedor).
- Enriquecimiento de catálogos y fichas de producto: los aspectos extraídos de las reseñas se pueden usar para generar resúmenes estructurados de puntos fuertes y débiles por artículo, sin necesidad de un modelo generativo.
- Investigación académica sobre extracción de aspectos en indonesio: al ser un modelo ligero con licencia MIT y formato ONNX, sirve como línea base reproducible para comparar técnicas de ABSA (aspect-based sentiment analysis) en este idioma.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con ONNX Runtime y truncar a 256 tokens, es adecuado para servidores sin GPU o para procesamiento por lotes nocturno de grandes volúmenes de reseñas.
- Integración en pipelines de datos: la salida de logits `[batch, sequence, 43]` permite aplicar argmax y volcar las entidades extraídas a un almacén analítico (por ejemplo, Elasticsearch o una tabla de base de datos) para dashboards de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un DistilBERT de 6 capas y 768 hidden en ONNX float32, el modelo es muy ligero y cabe holgadamente en memoria de CPU o en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el autor propone `CPUExecutionProvider`, por lo que no requiere GPU.
- Cabe en consumer GPU: sí, cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) puede ejecutarlo con margen amplio, aunque no es necesario.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) con `model.onnx` y `model.onnx_data` en la misma carpeta; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de token classification en ONNX).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware, del tamaño del lote y de la longitud de las secuencias (máximo 256 tokens).

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucky-1 (eakeakxandro/lucky-ecommerce-problem-hunter) | DistilBERT token classification (6 capas, 768 hidden) | 256 tokens | Extracción de aspectos en reseñas de e-commerce en indonesio | MIT | Hugging Face, formato ONNX |
| DistilBERT base multilingüe (fine-tune genérico) | DistilBERT (6 capas, 768 hidden) | 512 tokens (típico) | Token classification genérica | Apache 2.0 | Hugging Face |
| IndoBERT (fine-tune para ABSA) | BERT base (12 capas, 768 hidden) | 512 tokens (típico) | Análisis de aspectos en indonesio | MIT / Apache 2.0 según variante | Hugging Face |
| XLM-RoBERTa base (fine-tune para token classification) | RoBERTa (12 capas, 768 hidden) | 512 tokens (típico) | Token classification multilingüe | MIT | Hugging Face |

La comparativa se basa en características arquitectónicas y de licencia conocidas de modelos de la misma categoría; no se dispone de datos de rendimiento comparativo publicados para Lucky-1. Lucky-1 se diferencia por estar especializado en reseñas de e-commerce en indonesio, distribuirse en ONNX para inferencia offline y tener un contexto máximo recomendado de 256 tokens, inferior al de los modelos base de BERT/RoBERTa (512 tokens).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse presumiblemente con reseñas de e-commerce en indonesio, puede heredar sesgos de dominio y de estilo de escritura de ese corpus.
- Riesgo de alucinación: bajo en sentido estricto (es un modelo discriminativo de etiquetado, no generativo), pero puede asignar etiquetas incorrectas en tokens ambiguos o fuera de dominio.
- Limitaciones de contexto o idioma: truncado recomendado a 256 tokens, por lo que reseñas más largas pierden información; el modelo está orientado al indonesio y no se declaran otros idiomas.
- Restricciones de licencia: MIT, con atribución obligatoria ("Lucky-1 by Xandro (adisadpartner)") según la model card; el uso comercial está permitido siempre que se incluya la atribución.
- Caveat de producción: `model.onnx_data` es external data de `model.onnx` y ambos archivos deben permanecer en la misma carpeta; si se mueven o renombran por separado, la inferencia falla.
- El modelo devuelve logits `[batch, sequence, 43]` en float32; el usuario debe aplicar argmax o softmax y mapear los IDs a etiquetas usando `id2label` de `config.json`.
- No se documentan métricas de evaluación (F1, precisión, recall) ni benchmarks, por lo que no es posible validar su rendimiento antes de desplegarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/eakeakxandro/lucky-ecommerce-problem-hunter
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
