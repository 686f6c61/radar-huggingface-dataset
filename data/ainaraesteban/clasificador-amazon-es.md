# ainaraesteban/clasificador-amazon-es

## Resumen

clasificador-amazon-es es un modelo de clasificación de texto en español, ajustado (fine-tuning) a partir de mrm8488/electricidad-base-discriminator, la versión en castellano de ELECTRA-base publicada por el usuario mrm8488 en Hugging Face. Su autor, ainaraesteban, lo entrenó sobre el dataset SetFit/amazon_reviews_multi_es, compuesto por reseñas de Amazon en español con puntuaciones asociadas, de modo que el modelo predice la puntuación (estrellas) de una reseña a partir de su texto.

Es un modelo pequeño, de unos 110 millones de parámetros (109.854.725 exactamente según los safetensors del repositorio, con un tamaño de repo de 0,4 GB), por lo que es ligero y ejecutable en hardware modesto. Su relevancia es principalmente didáctica y práctica: sirve como punto de partida para tareas de análisis de sentimiento o puntuación de reseñas en español sin necesidad de un modelo generativo de gran tamaño. Debe advertirse, sin embargo, que la precisión reportada en el conjunto de evaluación es de 0,488, un valor bajo para una clasificación de cinco clases, y que la model card está generada automáticamente y contiene poca documentación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (discriminador), transformer encoder |
| Parametros totales | 109.854.725 (~110 M) |
| Parametros activos | no disponible (no es MoE; todos los parámetros están activos) |
| Longitud de contexto | no disponible (típicamente 512 tokens en ELECTRA-base, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32/fp16 en safetensors) |
| Idiomas soportados | Español (dataset de entrenamiento en castellano; no declarado oficialmente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del discriminador ELECTRA-base en español (electricidad-base-discriminator). ELECTRA emplea un esquema de preentrenamiento sustitutivo de detección de tokens reemplazados (replaced token detection), en el que el discriminador aprende a distinguir tokens reales de tokens generados por otro modelo, lo que suele ofrecer buen rendimiento con presupuestos de cómputo reducidos frente a BERT en tareas de clasificación. Sobre este encoder se añade una cabecera de clasificación entrenada durante el ajuste fino.

El entrenamiento se realizó sobre el dataset SetFit/amazon_reviews_multi_es (reseñas de Amazon en español con puntuaciones), durante 3 épocas con un tamaño de lote de 8, optimizador AdamW (variante fused de PyTorch, betas 0,9/0,999, epsilon 1e-08), tasa de aprendizaje 5e-05 con planificador lineal y semilla 42. El stack utilizado fue Transformers 5.26.0, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3. No se declara uso de RLHF ni DPO (no aplicable a un modelo de clasificación). Cabe destacar del entrenamiento que la pérdida de validación empeora a partir de la época 2 (1,1459 a 1,1795 y finalmente 1,2966), señal de sobreajuste en las últimas épocas.

## Capacidades

- Clasificación de reseñas en español por puntuación (5 clases, correspondientes a las estrellas del dataset amazon_reviews_multi_es).
- Análisis de sentimiento implícito: la puntuación predicha puede interpretarse como polaridad (1 = muy negativa, 5 = muy positiva).
- Procesamiento de texto corto a medio (reseñas de producto), con inferencia ligera gracias a su tamaño de ~110 M de parámetros.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (no es un modelo generativo ni multilingüe por diseño).

## Casos de uso

- Puntuación automática de reseñas de comercio electrónico: dado el texto de una reseña en español, el modelo predice la puntuación en estrellas, útil para normalizar reseñas sin nota o detectar inconsistencias entre texto y valoración.
- Monitorización de satisfacción de clientes: clasificar en tiempo real el flujo de opiniones sobre un producto para detectar picos de reseñas negativas (clases 1-2) y alertar al equipo de soporte.
- Análisis de sentimiento de menciones de marca: procesar comentarios recopilados de redes o encuestas escritas en español para estimar su polaridad agregada.
- Filtrado y priorización de reseñas: ordenar reseñas por sentimiento predicho para priorizar las más críticas en flujos de moderación o curación de catálogo.
- Etiquetado semiautomático de datasets: usar el modelo como anotador inicial (weak labeling) para preetiquetar corpus de reseñas y reducir coste de anotación manual.
- Prototipado y educación: base ligera para aprender pipelines de fine-tuning y evaluación de clasificadores en español con transformers y Trainer.

## Benchmarks y rendimiento

Los resultados declarados por el autor corresponden al conjunto de evaluación del propio entrenamiento (no son benchmarks estándar externos):

| Métrica | Valor |
|---|---|
| Validation Loss (final) | 1,2966 |
| Accuracy (final) | 0,488 |
| Validation Loss (época 1) | 1,1459 |
| Accuracy (época 1) | 0,464 |
| Validation Loss (época 2) | 1,1795 |
| Accuracy (época 2) | 0,508 |

No se han publicado resultados de benchmarks en comparación con otros modelos (MMLU, HumanEval, etc. no aplicables; tampoco hay comparativas con otros clasificadores de reseñas en español).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB con pesos en fp32 (~0,4 GB de repo); incluso en CPU es viable sin GPU.
- GPU recomendadas: no se requiere GPU para inferencia; cualquier GPU moderna (incluso integrada o una GTX 1650) es más que suficiente. Para reentrenar, una GPU de consumo tipo RTX 3060/4060 con 8-12 GB de VRAM sobra.
- Cabe con holgura en GPUs de consumo; no requiere A100, H100 ni RTX 4090.
- Opciones de despliegue: la librería base es transformers (pipeline de text-classification). Al ser un encoder compatible con endpoints, puede servirse con Inference Endpoints de Hugging Face; también es compatible en la práctica con ONNX u Optimum para CPU, aunque no hay exportaciones publicadas en el repo.
- Latencia y throughput: no disponible; por tamaño (~110 M parámetros, encoder base) se esperan latencias de milisegundos por reseña en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| clasificador-amazon-es | ~110 M | Clasificación de reseñas (5 clases) | Español | no disponible | Fine-tuning de Electricidad-base; accuracy 0,488 |
| mrm8488/electricidad-base-discriminator (base) | ~110 M | Preentrenado, requiere fine-tuning | Español | Apache-2.0 | Modelo base del que deriva |
| dccuchile/bert-base-spanish-wws-uncased (BETO) | ~110 M | Preentrenado, requiere fine-tuning | Español | Apache-2.0 | Alternativa BERT-base habitual para clasificación en español |
| mrm8488/bert2bert_shared-spanish-finetuned-amazon-review-classification | ~2x encoder | Clasificación de reseñas Amazon | Español | Apache-2.0 | Alternativa directa para la misma tarea con arquitectura seq2seq compartida |

## Limitaciones y advertencias

- Rendimiento modesto: la accuracy de 0,488 en 5 clases apenas supera el azar (0,2) y está lejos de resultados típicos en esta tarea; la pérdida de validación crece tras la época 2, indicio de sobreajuste. No se recomienda para producción sin reentrenamiento y evaluación adicionales.
- La model card está generada automáticamente: faltan secciones de usos previstos y limitaciones, y el dataset se describe parcialmente ("unknown dataset" en los metadatos automáticos, aunque el texto indica SetFit/amazon_reviews_multi_es).
- Sesgos: el modelo hereda los sesgos de las reseñas de Amazon en español (distribución de categorías de producto, estilo de escritura, posible desbalance de clases); su comportamiento fuera de este dominio (redes sociales, otros formatos de texto) no está evaluado.
- Riesgo de alucinación: no aplicable por ser un clasificador discriminativo, pero puede confundir sistemáticamente clases intermedias (2-4 estrellas), como sugiere la pérdida elevada.
- Idiomas: entrenado solo con datos en español; no hay soporte declarado para otros idiomas ni capacidad multilingüe.
- Licencia no especificada: sin una licencia declarada, no hay permisos explícitos para uso comercial; conviene contactar al autor o verificar el modelo base (Apache-2.0) antes de desplegar.
- No hay cuantizaciones, exportaciones (ONNX/GGUF) ni demos publicadas; 0 descargas y 0 likes en el momento de la ficha, sin historial de adopción comunitaria.

## Enlaces

- Model card: https://huggingface.co/ainaraesteban/clasificador-amazon-es
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset de entrenamiento: https://huggingface.co/datasets/SetFit/amazon_reviews_multi_es

No se han encontrado otros enlaces relevantes (papers, demos o repositorios adicionales) en la información disponible.
