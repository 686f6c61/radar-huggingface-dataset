# IndraVikas/distilbert-base-cased-name_entity

## Resumen
`IndraVikas/distilbert-base-cased-name_entity` es un modelo de clasificación de tokens (token classification) obtenido mediante fine-tuning de `distilbert/distilbert-base-cased`, la variante destilada de 6 capas de BERT. Lo publica el usuario IndraVikas en Hugging Face y está orientado, por su nombre y pipeline, a reconocimiento de entidades nombradas (NER). Con 65.196.295 parámetros y un repositorio de 0,5 GB en formato safetensors, es un modelo pequeño y desplegable en CPU o en GPUs de gama baja.

El problema que resuelve es la extracción automática de entidades en texto, tarea clásica en pipelines de información no estructurada. Su relevancia es limitada por el momento: la model card está generada automáticamente por el Trainer, sin descripción, datos de entrenamiento ni resultados en el `model-index` (lista de resultados vacía), y el modelo acumula 0 descargas y 0 likes. Las métricas declaradas (F1 0,5821, precisión 0,5898, recall 0,5746, accuracy 0,9286) indican un rendimiento moderado-bajo para NER, típico de un fine-tuning corto sobre un dataset pequeño o poco documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado, 6 capas), `distilbert-base-cased` |
| Parametros totales | 65.196.295 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la del backbone DistilBERT-base-cased es de 512 tokens, no declarada en la ficha) |
| Tipos de cuantizacion | no disponible (safetensors en fp32/fp16; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,5 GB) |

## Arquitectura y entrenamiento
El backbone es DistilBERT (`distilbert-base-cased`), un transformer encoder de 6 capas obtenido por destilación de BERT-base y sensible a mayúsculas (`cased`). Sobre él se ha aplicado una cabeza de clasificación de tokens para la tarea `token-classification`, lo que permite asignar una etiqueta a cada token de la secuencia (por ejemplo, etiquetas BIO de entidades).

El entrenamiento se realizó con el `Trainer` de Transformers 5.27.1 (PyTorch 2.16.0, Datasets 5.2.0, Tokenizers 0.23.3) durante 3 épocas, con learning rate 2e-5, batch de entrenamiento y evaluación de 8, semilla 42, optimizador AdamW (`ADAMW_TORCH_FUSED`, betas 0,9/0,999, epsilon 1e-08) y scheduler lineal. El dataset de entrenamiento no está especificado ("unknown dataset"). No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa. Las métricas de validación por época son: época 1, loss 0,3615, F1 0,5827; época 2, loss 0,3243, F1 0,5659; época 3, loss 0,3353, F1 0,5821.

## Capacidades
- Clasificación de tokens sobre texto en inglés (el sufijo `cased` y el backbone indican entrenamiento en inglés, aunque no se declara idioma).
- Reconocimiento de entidades nombradas (NER): identificación de etiquetas por token según el esquema del dataset de entrenamiento, no documentado.
- Extracción de información estructurada a partir de texto plano (nombres, lugares, organizaciones u otras etiquetas definidas en el fine-tuning).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Extracción de entidades en documentos: aplicar el modelo a textos de entrada para etiquetar tokens con el esquema BIO, siempre que el dataset de fine-tuning coincida con las entidades de interés y se verifique su calidad con un conjunto propio.
- Pipeline de anonimización o resaltado en aplicaciones de texto: detectar menciones de entidades para resaltarlas o filtrarlas en visores y editores.
- Procesado por lotes en CPU: al ser un DistilBERT de 6 capas y 65 millones de parámetros, permite inferencia en inventario sin GPU para volúmenes moderados.
- Prototipado de tareas NER en investigación: punto de partida para comparar esquemas de etiquetado o como baseline frente a modelos más grandes.
- Integración en pipelines de datos con `transformers` o `pipeline("token-classification")`: extracción de etiquetas a nivel de token para alimentar índices o bases de datos.
- Aprendizaje por transferencia: reutilizar los pesos como inicialización para nuevos fine-tunings en dominios concretos, dado su coste de entrenamiento reducido.

## Benchmarks y rendimiento
El `model-index` del autor no contiene resultados. Solo la model card declara métricas de validación:

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 |
|---|---|---|---|
| Loss | 0,3615 | 0,3243 | 0,3353 |
| Precision | 0,5986 | 0,5543 | 0,5898 |
| Recall | 0,5678 | 0,5780 | 0,5746 |
| F1 | 0,5827 | 0,5659 | 0,5821 |
| Accuracy | 0,9301 | 0,9262 | 0,9286 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni benchmarks NER como CoNLL-2003) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 0,25-0,3 GB en fp32 para 65 millones de parámetros; menos de 0,15 GB en fp16 o int8 (estimación propia a partir del tamaño de pesos; no documentada).
- GPU recomendadas: ninguna específica; funciona en CPU y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.).
- Cabe en GPU consumer: sí, de forma holgada en cualquier GPU con 2 GB de VRAM o más.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), TorchScript/ONNX, y conversión a GGUF para `llama.cpp` o `Ollama` si se desea; `vLLM` y `TGI` admiten modelos encoder de este tamaño, aunque no está verificado para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndraVikas/distilbert-base-cased-name_entity | 65,2 M | no disponible | F1 0,5821 (validación propia, dataset no documentado) | Apache 2.0 | Hugging Face |
| dslim/bert-base-NER (fine-tuning de BERT-base) | 110 M | no disponible | Publica F1 en CoNLL-2003; no disponible en la informacion proporcionada | no disponible en esta fuente | Hugging Face |
| distilbert/distilbert-base-cased (backbone sin fine-tuning) | 65,2 M | 512 tokens | no aplica (no entrenado para NER) | Apache 2.0 | Hugging Face |

La comparativa cuantitativa con alternativas NER no puede completarse porque este modelo no reporta resultados en el `model-index` y el dataset de evaluación no está documentado.

## Limitaciones y advertencias
- La model card está generada automáticamente y no documenta el dataset de entrenamiento, las etiquetas, el idioma ni la intención de uso.
- El rendimiento declarado (F1 0,5821) es bajo para NER en comparación con fine-tunings estándar; conviene validar el modelo con datos propios antes de usarlo en producción.
- Riesgo de alucinación: aunque es un modelo de etiquetado y no genera texto, puede asignar etiquetas incorrectas con alta confianza; el accuracy de 0,9286 puede ser engañoso si las clases están desbalanceadas (por ejemplo, con etiqueta `O` dominante).
- Idiomas: no disponibles; el sufijo `cased` sugiere inglés, pero no hay confirmación.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales documentadas.
- Modelo con 0 descargas y 0 likes; no hay evidencia de uso en producción ni revisión comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/IndraVikas/distilbert-base-cased-name_entity
- Modelo base: https://huggingface.co/distilbert/distilbert-base-cased
