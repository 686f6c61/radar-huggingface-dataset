# gia-uh/gliner2.5-multi-decide-ONNX

## Resumen

GLiNER2.5 multi-Decide ONNX es la exportación fusionada a ONNX del modelo `fastino/GLiNER2.5-multi-Decide`, un clasificador multilingüe de 287 millones de parámetros perteneciente a la familia GLiNER2.5. El modelo recibe un texto y un conjunto de etiquetas y devuelve una probabilidad por etiqueta en una sola pasada del encoder, sin plantilla de prompt y sin generar tokens. Está pensado para tomar decisiones tipadas de enrutamiento y clasificación, un enfoque que el autor denomina "system-one" y "typed-decisions".

El modelo base lo desarrolla Fastino AI y emplea un encoder mDeBERTa-v3-base con un vocabulario de 250 000 tokens. Esta versión ONNX no es un modelo nuevo: mantiene los pesos del encoder y del MLP de clasificación compartido, y solo fusiona en un único grafo la ruta de extracción que usa `classify_text`. El resultado es un artefacto de 532 MB en fp16 que se ejecuta sobre ONNX Runtime y que puede integrarse en pipelines de clasificación sin dependencia de PyTorch.

Su relevancia actual radica en que ofrece clasificación multietiqueta de baja latencia (unos 103 ms p50 en CPU con 4 hilos para una petición de nueve etiquetas) con licencia Apache-2.0 y compatibilidad con Text Embeddings Inference y endpoints. Es adecuado para enrutamiento de intenciones, triaje de tickets y decisiones estructuradas dentro de sistemas de agentes, donde no se necesita generación de texto sino una etiqueta con probabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mDeBERTa-v3-base) + MLP de clasificación compartido; grafo ONNX fusionado |
| Parametros totales | 287 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite del encoder) |
| Tipos de cuantizacion | fp16 (variante publicada); fp32 no se publica por separado |
| Idiomas soportados | multilingüe, inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_fp16.onnx + .onnx_data externo), tokenizer.json, config.json |

## Arquitectura y entrenamiento

El modelo base es un encoder mDeBERTa-v3-base de 287 millones de parámetros con vocabulario de 250 000 tokens, al que se añade un MLP de clasificación compartido. La entrada sigue un esquema estructurado de GLiNER2: instrucciones entre marcadores `[P]`, etiquetas marcadas con `[L]` y el texto separado por tokens especiales `[SEP_STRUCT]` y `[SEP_TEXT]`. El encoder procesa todo en una pasada y el clasificador produce un logit por cada marcador de etiqueta, sobre el que se aplica softmax para obtener la distribución de decisión. No hay generación autorregresiva ni plantilla de prompt conversacional.

La exportación a ONNX se realizó con `gliner2` 2.2.0, PyTorch 2.9.0, ONNX 1.23.2 y opset 17, usando el exportador TorchScript (el exportador `dynamo` no completó el grafo). La conversión a fp16 se hizo con ONNX Runtime float16, con `force_fp16_initializers=True` y `keep_io_types=True`, incluyendo la tabla de embeddings en fp16, lo que explica el tamaño de 532 MB frente a los 1,1 GB de fp32. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación de texto en una sola pasada del encoder, con una probabilidad por etiqueta proporcionada por el llamador.
- Decisiones tipadas: preguntas de elección (choice), sí/no y de puntuación, mediante el adaptador `gliner2-decide` de `decision-toolkit`.
- Clasificación multietiqueta en el modelo base; esta exportación expone los logits del clasificador compartido y `decision-toolkit` los lee como una elección por pregunta.
- Enrutamiento de intenciones y triaje de peticiones (por ejemplo, soporte al cliente, banca, viajes, análisis de sentimiento).
- Soporte multilingüe, con calidad variable según el idioma; el benchmark de referencia es en inglés.
- No soporta tool calling, agentes multi-paso, generación de texto, razonamiento explícito ni respuesta a preguntas abiertas: clasifica dentro del conjunto de etiquetas que recibe.
- No dispone de modo de pensamiento, visión ni audio.

## Casos de uso

- Enrutamiento de intenciones en atención al cliente: el modelo recibe el mensaje del usuario y un conjunto de etiquetas (estado de pedido, reembolso, cancelación, cambio de pago, problema de acceso, retraso de envío, incidencia, hablar con una persona, otro) y devuelve la etiqueta más probable en una sola pasada, lo que permite derivar el ticket al equipo adecuado con latencia de decenas de milisegundos.
- Triaje de tickets en soporte técnico: con un conjunto de categorías predefinidas, se clasifica cada entrada entrante antes de encolar y se prioriza según la probabilidad asignada, sin necesidad de un LLM generativo.
- Análisis de sentimiento y clasificación de opiniones: usando etiquetas como positivo, negativo o neutro, el modelo produce una probabilidad calibrada por clase sobre reseñas y comentarios, útil para paneles de monitorización.
- Moderación y etiquetado de contenido: se define un conjunto de categorías de riesgo y se clasifica cada texto en una pasada, integrándolo en un pipeline de preprocesado previo a la revisión humana.
- Enrutamiento dentro de sistemas de agentes: como primer paso "system-one" que decide qué herramienta o flujo activar, reduciendo el coste frente a invocar un LLM generativo para decisiones simples de clasificación.
- Clasificación de documentos cortos y formularios: para textos que caben en 512 tokens, se etiquetan campos o tipos de documento (por ejemplo, tipo de solicitud bancaria o de viaje) en lotes sobre ONNX Runtime.
- Procesamiento por lotes en CPU: al ejecutarse en ONNX Runtime con fp16 y sin GPU, es adecuado para servicios de clasificación de alto volumen en infraestructura de CPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exact match en `fastino/fast-decisions` (17 dominios, 300 ejemplos retenidos por dominio) | 56,7 % (reportado por la model card del modelo base) |
| Paridad ONNX vs PyTorch `AutoExtractor.classify_text` (5 peticiones reales) | 5/5 en etiqueta top-1 |
| Diferencia máxima de probabilidad fp16 vs fp32 (petición de suscripción) | 2,4e-4 |
| Latencia p50 en CPU (Intel Core i7-13620H, 4 hilos, 9 etiquetas, tras warm-up) | 103,3 ms |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de generación, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: el grafo fp16 ocupa 532 MB en disco; en memoria, la inferencia en GPU requiere aproximadamente 1-2 GB incluyendo activaciones y buffers de runtime para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; para alto throughput, A100, H100 o L4. En consumer, RTX 4090, RTX 3090, RTX 4070 o superiores funcionan sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más; también se ejecuta íntegramente en CPU, que es el escenario medido en la model card (103 ms p50 con 4 hilos).
- Opciones de despliegue: ONNX Runtime (sesión directa con los tres inputs), `decision-toolkit` con el adaptador `gliner2-decide`, Text Embeddings Inference y endpoints compatibles según los tags del repositorio.
- Latencia y throughput: 103,3 ms p50 en CPU con 4 hilos para una petición de nueve etiquetas; no se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| GLiNER2.5 multi-Decide ONNX (este) | 287 M | 512 tokens | Clasificación tipada, una pasada | Apache-2.0 | ONNX fp16 |
| fastino/GLiNER2.5-multi-Decide (base) | 287 M | 512 tokens | Clasificación tipada y multietiqueta | Apache-2.0 | PyTorch |
| Modelos de clasificación basados en mDeBERTa-v3-base | ~278-287 M | 512 tokens | Clasificación de texto | variable (MIT/Apache-2.0) | safetensors, ONNX |
| LLM generativos pequeños para enrutamiento | 1-8 B | variable | Clasificación vía generación | variable | safetensors, GGUF |

Frente al modelo base en PyTorch, esta exportación ofrece paridad de etiqueta top-1 (5/5) y una diferencia máxima de probabilidad de 2,4e-4, con la ventaja de ejecutarse en ONNX Runtime sin dependencia de PyTorch. Frente a LLM generativos usados para enrutamiento, la latencia y el coste son órdenes de magnitud menores, a cambio de limitarse a clasificar dentro de un conjunto cerrado de etiquetas.

## Limitaciones y advertencias

- Softmax de etiqueta única: el modelo base puede hacer etiquetado multietiqueta, pero esta exportación expone los logits del clasificador compartido y `decision-toolkit` los interpreta como una elección por pregunta.
- Límite de 512 tokens del encoder: los documentos más largos deben trocearse antes de la llamada.
- El modelo clasifica dentro de las etiquetas que recibe; no razona, no explica ni responde preguntas abiertas.
- Las probabilidades son las del modelo base; no se ha aplicado recalibración en esta exportación.
- El benchmark de referencia es en inglés; la calidad multilingüe varía según el idioma.
- Riesgo de sesgo y de alucinación de etiqueta: al forzar una elección entre las etiquetas dadas, siempre devolverá una, incluso cuando ninguna sea adecuada; conviene incluir una etiqueta de escape del tipo "otro" y umbrales de confianza.
- Licencia Apache-2.0 para uso comercial; el encoder mDeBERTa-v3-base es MIT y se atribuye en `NOTICE` y `provenance.json`.
- Verificar la revisión del modelo base (`36e46e4c...`) y los hashes de procedencia antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gia-uh/gliner2.5-multi-decide-ONNX
- Modelo base: https://huggingface.co/fastino/GLiNER2.5-multi-Decide
- Dataset de evaluación: https://huggingface.co/datasets/fastino/fast-decisions
- Scripts de conversión: carpeta `conversion/` del repositorio
- Adaptador `decision-toolkit` (`gliner2-decide`): no disponible como enlace en la información proporcionada
