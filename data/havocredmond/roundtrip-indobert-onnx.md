# havocredmond/roundtrip-indobert-onnx

## Resumen

`roundtrip-indobert-onnx` es un modelo de clasificación de texto en indonesio derivado de `indolem/indobert-base-uncased`, un BERT base preentrenado específicamente para ese idioma. Lo publica el usuario havocredmond, que lo ha ajustado y exportado en formato ONNX, un formato estándar para optimizar la inferencia en entornos de despliegue. Se trata de un modelo pequeño (repo de 0,1 GB) orientado a clasificación binaria o multietiqueta de texto.

El modelo está etiquetado como `indobert-ai-text-classification`, lo que sugiere que se ha ajustado para clasificar textos relacionados con inteligencia artificial (probablemente una tarea de detección de contenido generado por IA). Es relevante porque combina el preentrenamiento nativo en indonesio de Indobert con la eficiencia de ONNX, lo que facilita su despliegue en producción.

No hay información pública detallada sobre el dataset de entrenamiento, la metodología de anotación ni los criterios de etiquetado. Los datos disponibles provienen exclusivamente de la model card autogenerada y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) |
| Parametros totales | no disponible (modelo base: `indolem/indobert-base-uncased`, tipicamente ~110M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los BERT base suelen usar 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el repo indica ONNX y `base_model:quantized` en tags, pero no se especifica el esquema de cuantización) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | ONNX (exportado con transformers, tags de ONNX y text-embeddings-inference) |

## Arquitectura y entrenamiento

El modelo se basa en `indolem/indobert-base-uncased`, un BERT base entrenado por la comunidad InDoLEM desde cero sobre corpus en indonesio. Sobre esta base, el autor aplicó un ajuste supervisado (fine-tuning) con `generated_from_trainer` de la librería Transformers, y posteriormente exportó el resultado a ONNX y aplicó cuantización (según el tag `base_model:quantized`).

Los hiperparámetros de entrenamiento declarados en la model card son: learning rate 2e-5, `train_batch_size` 8, `eval_batch_size` 8, semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-8 (variante `ADAMW_TORCH_FUSED`), scheduler lineal y 3 épocas. El dataset de entrenamiento figura como "None" en la model card, por lo que no se dispone de información sobre la composición, tamaño ni procedencia de los datos de entrenamiento. No consta uso de RLHF ni DPO. El repositorio se creó el 26 de diciembre de 2026 con versiones de Transformers 5.5.4, PyTorch 2.11.0+cu130, Datasets 4.8.4 y Tokenizers 0.22.2.

## Capacidades

- Clasificación de texto en indonesio (pipeline `text-classification`).
- Ajustado específicamente para una tarea denominada `indobert-ai-text-classification`, que sugiere detección de texto relacionado con IA.
- Salida con probabilidad de clasificación (permite umbralización en producción).
- Ejecución vía ONNX Runtime y compatible con Text Embeddings Inference y endpoints de Hugging Face.
- No se han documentado capacidades multilingües: el alcance es únicamente indonesio.
- No se documentan capacidades de generación, razonamiento multi-paso, tool calling ni agentes, dado que es un encoder de clasificación.

## Casos de uso

- Detección de contenido generado por IA en indonesio: clasificar reseñas, comentarios o artículos sospechosos de haber sido producidos por un modelo de lenguaje, usando el pipeline de clasificación con el umbral ajustado al caso de uso.
- Moderación de comentarios en plataformas indonesias: aplicar el modelo a flujos de entrada de texto para etiquetar contenido automáticamente, aprovechando el bajo coste de un BERT base en ONNX.
- Evaluación de calidad en plataformas educativas: detectar trabajos o respuestas generadas por IA en indonesio antes de la corrección manual.
- Automatización de clasificación de tickets de soporte en indonesio: adaptando la capa de clasificación al dominio si el dataset lo permite, o usando la etiqueta binaria como filtro inicial.
- Filtrado previo en pipelines de análisis de noticias: preprocesar grandes volúmenes de texto en indonesio con inferencia CPU cuantizada en ONNX para reducir costes.
- Integración en servicios de inferencia mediante Text Embeddings Inference: servir el modelo como microservicio reproducible dado que el repo está marcado como compatible con endpoints.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre el conjunto de evaluación (no se especifica el dataset):

| Metrica | Epoch 1.0 | Epoch 2.0 | Epoch 3.0 |
|---|---|---|---|
| Training Loss | 0.1721 | 0.1483 | 0.0749 |
| Validation Loss | 0.3069 | 0.4678 | 0.4725 |
| Accuracy | 0.9326 | 0.9188 | 0.9251 |
| Precision | 0.9018 | 0.8686 | 0.8796 |
| Recall | 0.9709 | 0.9870 | 0.9851 |
| F1 | 0.9351 | 0.9240 | 0.9293 |
| ROC AUC | 0.9326 | 0.9188 | 0.9251 |

Estos números provienen del autor del modelo y no figuran resultados adicionales en el `model-index` (la entrada `indobert-ai-text-classification` aparece con `results: []`). No hay comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Un BERT base en fp32 ronda los 400–450 MB de pesos; en ONNX cuantizado a int8 puede bajar a 100–200 MB. No hay datos concretos del tamaño exacto del repositorio más allá de 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, 4060, 4090) es más que suficiente; también funciona bien en CPU.
- Cabe en GPU consumer de gama baja y en dispositivos sin GPU: sí, incluso en portátiles con CPU.
- Opciones de despliegue: ONNX Runtime, Transformers, Text Embeddings Inference (según tag `text-embeddings-inference`), y endpoints compatibles de Hugging Face. No se menciona compatibilidad con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible. En CPU con ONNX cuantizado, BERT base suele ofrecer millones de tokens por segundo en batch, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de evaluación comparativa publicada en la información proporcionada. Como referencias cualitativas del mismo tipo:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| havocredmond/roundtrip-indobert-onnx | no disponible (~110M base) | no disponible | MIT | ONNX | Clasificación indonesio, ajuste de Indobert |
| indolem/indobert-base-uncased | ~110M | 512 (típico) | MIT | safetensors/PyTorch | Base original, sin ajuste de clasificación |
| Otros ajustes de Indobert en HF | variable | variable | variable | PyTorch/ONNX | no disponible |

No se han encontrado comparativas de rendimiento con modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- La model card indica explícitamente "More information needed" en descripción, usos previstos y datos de entrenamiento: no se puede verificar el dataset ni el dominio de aplicación.
- Solo idioma indonesio; textos en otros idiomas o mezclas fallarán o darán resultados poco fiables.
- Riesgo de sesgo heredado del corpus de preentrenamiento de Indobert (sesgos sociales y de dominio no auditados).
- Riesgo de alucinación limitado por ser un modelo de clasificación, pero puede clasificar erróneamente textos atípicos o fuera de dominio.
- Licencia MIT permite uso comercial, pero la ausencia de documentación del dataset de ajuste impide verificar si hubo datos con restricciones.
- El modelo combina tags de `ontologico` (cuantizado) y ONNX: es recomendable validar la precisión tras la cuantización antes de desplegar.
- El repositorio lleva 0 descargas y 0 likes en la información disponible: es un modelo reciente y sin validación comunitaria.
- El `model-index` aparece sin resultados, lo que indica que no se ha registrado una evaluación reproducible.

## Enlaces

- Hugging Face: https://huggingface.co/havocredmond/roundtrip-indobert-onnx
- Modelo base: https://huggingface.co/indolem/indobert-base-uncased
