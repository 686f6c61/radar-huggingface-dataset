# huyleit/phobert-emotion-social

## Resumen

PhoBERT Emotion v1.1 (identificador en Hugging Face: `huyleit/phobert-emotion-social`) es un modelo de clasificación de secuencias afinado a partir de `vinai/phobert-base-v2` para la detección de emociones en textos de redes sociales en vietnamita. Lo desarrolla el usuario huyleit y resuelve una tarea concreta: asignar cada texto a una de siete clases de emoción (Enjoyment, Sadness, Disgust, Anger, Fear, Surprise y Other). Su relevancia actual radica en que el vietnamita es un idioma con recursos limitados en NLP, y este modelo ofrece una solución lista para producción con pesos en PyTorch y variantes ONNX optimizadas para CPU.

Arquitectura transformer encoder tipo RoBERTa (la base de PhoBERT), con 135 millones de parámetros totales y un tokenizador específico para vietnamita. El modelo se ha entrenado sobre un corpus social equilibrado de 11.193 muestras y se distribuye con licencia MIT, lo que facilita su uso comercial. La inclusión de formatos ONNX FP32 e INT8 dinámico permite desplegarlo en entornos sin GPU con un consumo de memoria reducido.

A pesar de sus modestas cifras de adopción (21 descargas, 1 like en el momento de la consulta), el modelo cubre un nicho poco atendido y proporciona artefactos de despliegue poco habituales en modelos de este tamaño, lo que lo hace interesante para equipos que necesiten análisis de emociones en vietnamita sin infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, base de PhoBERT) |
| Parametros totales | 135.003.655 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card usa `max_length=128` en los ejemplos) |
| Tipos de cuantizacion | ONNX Dynamic INT8 (ademas de FP32 en PyTorch y ONNX) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch FP32), ONNX FP32, ONNX INT8 |

## Arquitectura y entrenamiento

El modelo es un `AutoModelForSequenceClassification` construido sobre `vinai/phobert-base-v2`, un encoder transformer de tipo RoBERTa preentrenado específicamente para vietnamita. La cabeza de clasificación proyecta la representación del token especial a siete clases de emoción. El tokenizador de PhoBERT segmenta palabras vietnamitas, lo que es crítico para capturar unidades léxicas compuestas en este idioma.

El ajuste fino se realizó sobre un corpus social vietnamita equilibrado de 11.193 muestras, con técnicas anti-sobreajuste: scheduler de Cosine Annealing, early stopping y weight decay. La model card no especifica el número de tokens de entrenamiento ni si hubo una fase de RLHF o DPO (en un modelo de clasificación no sería lo habitual). La innovación técnica destacable no está en la arquitectura, sino en la distribución de artefactos: se ofrecen pesos ONNX FP32 (con una mejora de velocidad en CPU de aproximadamente el 15 % según el autor) y ONNX Dynamic INT8 (con un ahorro de memoria del 74,8 % y un tamaño de unos 130 MB frente a los 515 MB del FP32).

## Capacidades

- Clasificación de texto en siete emociones: Enjoyment, Sadness, Disgust, Anger, Fear, Surprise y Other.
- Detección de emociones en textos cortos de redes sociales, comentarios y foros en vietnamita.
- Inferencia en CPU de baja latencia gracias a las variantes ONNX, incluida la cuantización dinámica INT8.
- Integración con el ecosistema Hugging Face `transformers` mediante `pipeline` y `AutoModelForSequenceClassification`.
- Compatibilidad con ONNX Runtime y con la librería `optimum`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking; es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingüe limitada al vietnamita; no se declaran otros idiomas.

## Casos de uso

- Monitorización de redes sociales (social listening): el modelo puede clasificar en tiempo real comentarios y publicaciones en vietnamita para detectar picos de emociones negativas (ira, asco, miedo) y alertar a los equipos de comunicación o reputación de marca.
- Análisis de experiencia de cliente: clasificar reseñas y tickets de soporte en vietnamita para priorizar aquellos con frustración o enfado, enrutándolos a agentes especializados y midiendo la satisfacción de forma automatizada.
- Moderación de comunidades: detectar de forma preventiva mensajes con alta carga de ira o asco en foros y grupos, lo que permite a los moderadores revisar primero el contenido más conflictivo.
- Acompañamiento en salud mental y chatbots: identificar estados de tristeza o miedo en conversaciones de un asistente conversacional para activar respuestas de contención o derivación a recursos humanos, siempre con supervisión profesional.
- Investigación en ciencias sociales y NLP: analizar corpus de redes sociales en vietnamita para estudiar la distribución emocional de discursos, campañas o eventos, con un modelo ligero que se puede ejecutar en lotes sobre CPU.
- Enriquecimiento de pipelines de datos: añadir una etiqueta de emoción a cada documento de un almacén de datos o a un flujo de analítica, usando la variante ONNX INT8 para reducir costes de infraestructura en entornos sin GPU.
- Análisis de opinión pública en tiempo real: procesar streams de comentarios durante eventos (elecciones, lanzamientos de producto) y agregar las emociones detectadas para generar paneles de seguimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre un conjunto de test retenido de 1.679 muestras del Vietnamese Social Media Emotion Dataset:

| Metrica | Valor |
|---|---|
| Accuracy | 0,6432 |
| Macro F1 | 0,6382 |
| Weighted F1 | 0,6413 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo FP32 ocupa unos 515 MB, por lo que cabe holgadamente en cualquier GPU consumer con 2 GB o más de VRAM. La variante ONNX INT8 reduce el peso a unos 130 MB.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) puede ejecutarlo con latencias muy bajas, pero el modelo está optimizado para CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU sin problemas.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (FP32 o INT8), `optimum`, y potencialmente `vLLM` o `TGI` no están orientados a clasificación de texto; para servir en producción se recomienda ONNX Runtime o un servidor HTTP ligero con la variante INT8.
- Latencia y throughput estimados: no disponibles de forma numérica; el autor indica que la variante ONNX FP32 es aproximadamente un 15 % más rápida en CPU que PyTorch, y la INT8 reduce el uso de memoria un 74,8 %. No se publican cifras de latencia por petición ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| huyleit/phobert-emotion-social | 135 M | no disponible | Clasificacion de emociones en vietnamita (7 clases) | MIT | Hugging Face |
| vinai/phobert-base-v2 | 135 M | 256 tokens (habitual en PhoBERT) | Modelo base preentrenado en vietnamita | MIT | Hugging Face |
| xlm-roberta-base (fine-tune para emociones) | 278 M | 512 tokens | Clasificacion multilingue | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia o tamaño; no se dispone de datos de rendimiento de alternativas específicas para emoción en vietnamita en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento es moderado: un accuracy de 0,6432 y un Macro F1 de 0,6382 sobre el conjunto de test indican que el modelo comete errores con frecuencia y no es adecuado para decisiones críticas sin revisión humana.
- Sesgos conocidos: al entrenarse con un corpus de redes sociales, puede reflejar sesgos presentes en ese tipo de textos (por ejemplo, sobrerrepresentación de ciertas emociones o expresiones coloquiales). La model card no documenta un análisis de sesgos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza, especialmente en textos ambiguos, irónicos o con mezcla de idiomas.
- Limitación de idioma: solo vietnamita; no se ha evaluado su comportamiento en otros idiomas ni en textos formales o literarios.
- Limitación de contexto: los ejemplos de la model card usan `max_length=128`; no se especifica la longitud máxima soportada, y los textos largos se truncan.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero se recomienda citar el modelo y verificar las condiciones del modelo base `vinai/phobert-base-v2`.
- Caveat para producción: el modelo se distribuye con pocas descargas y sin validación independiente; conviene evaluarlo sobre un conjunto propio antes de desplegarlo y monitorizar su rendimiento en dominio.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/huyleit/phobert-emotion-social)
- [Modelo base vinai/phobert-base-v2](https://huggingface.co/vinai/phobert-base-v2)
- [Dataset huyleit/vietnamese-social-emotion](https://huggingface.co/datasets/huyleit/vietnamese-social-emotion)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
