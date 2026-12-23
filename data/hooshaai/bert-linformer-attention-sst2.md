# Hooshaai/bert-linformer-attention-sst2

## Resumen

`Hooshaai/bert-linformer-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased` (110 M de parámetros) en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `linformer_attention` de la librería NeuralOps, de complejidad subcuadrática (O(N) o O(N log N) efectiva frente a O(N²)). Lo publica Hooshaai (Mohammad Taha Majlesi) dentro de su "Attention Zoo" de BERT preentrenados con atenciones subcuadráticas evaluados sobre GLUE.

El modelo se ha destilado desde el profesor `bert-base-uncased` mediante el protocolo NeuralOps Cached Representation Distillation (alineamiento de representaciones offline, sin asignar VRAM al profesor) y se ha afinado para la tarea SST-2 de GLUE, alcanzando un 84,29 % de accuracy en el split de validación (872 muestras binarias) frente al 91,63 % del profesor. Es relevante porque demuestra que es posible sustituir la atención cuadrática de un BERT estándar por una lineal con una pérdida de precisión moderada, y porque distribuye únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB) en lugar de re-subir los ~450 MB del BERT base congelado.

El repositorio usa la librería `neuralops` y requiere `trust_remote_code=True`; el shim remoto (`modeling_neuralops_bert.py`) inicializa los pesos base congelados desde `bert-base-uncased` y aplica encima los parámetros de atención destilados.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención sustituida por `linformer_attention` en las 12 capas |
| Parámetros totales | 110 M (base BERT-Base); el repo almacena solo ~55 MB de pesos de atención y cabeza en FP16 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; heredada de `bert-base-uncased` (512 tokens) |
| Tipos de cuantización | FP16 (formato de serialización `attention_only_fp16`); no se documentan otras |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) más pesos base descargados de `bert-base-uncased` |
| Librería | `neuralops` (con código remoto) |
| Pipeline | `text-classification` |
| Tarea / dataset | Clasificación binaria de sentimiento, GLUE SST-2 |

## Arquitectura y entrenamiento

La arquitectura es un BERT-Base estándar (12 capas, 110 M de parámetros, encoder bidireccional) en el que cada bloque de Multi-Head Attention cuadrática se reemplaza por `linformer_attention`, que proyecta las secuencias de claves y valores a una dimensión reducida para lograr una complejidad efectiva subcuadrática (O(N) u O(N log N)). El resto de componentes (embeddings, feed-forward, normalización) se mantienen congelados desde `bert-base-uncased`.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation en dos etapas: primero un alineamiento de representaciones ocultas en subespacio, y después una pérdida combinada de KL sobre logits del profesor más entropía cruzada de la tarea. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB (clúster Sharif HPC) durante 52,9 s, con 232 pasos de optimización, un throughput efectivo de 35 901,1 tokens/s y un pico de VRAM de 7 652 MB. El mecanismo de caché offline de representaciones elimina la necesidad de mantener el profesor en memoria durante la destilación. No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre textos cortos, salida de 2 clases.
- Comprensión de lenguaje natural en inglés a nivel de representación BERT-Base, aprovechable para otras tareas de clasificación de secuencia tras fine-tuning.
- Atención subcuadrática que reduce el coste computacional y de memoria frente a la atención cuadrática en secuencias largas.
- Pesos modulares de solo atención (~55 MB) que se reconstruyen sobre el BERT base congelado, facilitando el intercambio de mecanismos de atención.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Análisis de sentimiento de reseñas de producto o comentarios de usuarios en inglés: el modelo emite directamente una etiqueta binaria con la cabeza de clasificación, adecuado para pipelines de moderación o monitorización de opiniones a escala.
- Clasificación de tickets de soporte por tono (queja frente a satisfacción): con 512 tokens de contexto heredados del BERT base, cubre la mayoría de mensajes de soporte de longitud media.
- Filtrado previo de menciones en redes sociales para priorizar revisiones humanas: el bajo coste de inferencia (110 M de parámetros, FP16) permite procesar lotes grandes en una sola GPU consumer.
- Benchmark de investigación sobre atenciones subcuadráticas: sirve como punto de comparación reproducible (accuracy 84,29 % en SST-2) frente a BERT-Base completo y otras variantes del Attention Zoo.
- Destilación y experimentación con pesos modulares: el formato `attention_only_fp16` permite sustituir mecanismos de atención sobre un BERT congelado sin redistribuir el modelo completo, útil en entornos con ancho de banda limitado.
- Prototipado de clasificadores de sentimiento en entornos educativos o de bajo presupuesto: los ~55 MB de pesos descargados y la ejecución en RTX 3090 o GPUs consumer de gama media facilitan la reproducción.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`linformer_attention`) | Modelo destilado post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 50,92 % | 84,29 % | +33,37 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,4582 | Convergida |

Telemetría de entrenamiento (RTX 3090 24 GB): 52,9 s, 232 pasos, 35 901,1 tokens/s, pico de VRAM 7 652 MB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5-1 GB en FP16 para el BERT-Base completo (110 M de parámetros) más los ~55 MB de pesos de atención; el pico documentado de 7 652 MB corresponde al entrenamiento, no a inferencia.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM; el autor entrenó en una NVIDIA GeForce RTX 3090 (24 GB), pero la inferencia cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer modernas con más de 2 GB de VRAM; también en CPU para lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, o la API de alto nivel de NeuralOps (`load_pretrained_bert` / `load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se documentan cifras de inferencia; el throughput de 35 901,1 tokens/s corresponde al entrenamiento/destilación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `Hooshaai/bert-linformer-attention-sst2` | 110 M (base) | 512 (heredado) | 84,29 % | MIT | Hugging Face (requiere `trust_remote_code`) |
| `bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia del repo) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` (referencia típica de la tarea) | 110 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

Nota: los valores de los modelos comparativos distintos del profesor no figuran en la información proporcionada; la tabla refleja únicamente los datos disponibles.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- Es un clasificador binario de sentimiento específico de SST-2; no es un modelo generativo ni sirve para tareas fuera de la clasificación de secuencia sin reentrenamiento.
- Pérdida de precisión de 7,34 puntos porcentuales frente al profesor BERT-Base (84,29 % frente a 91,63 % en SST-2), atribuible a la sustitución de la atención cuadrática por Linformer y a la destilación.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de dominio.
- Requiere `trust_remote_code=True` y la librería `neuralops`, lo que implica ejecutar código remoto y añade una dependencia no estándar frente a Transformers puro.
- Los pesos del repositorio son solo de atención y cabeza (~55 MB); es imprescindible descargar `bert-base-uncased` para reconstruir el modelo, y el shim remoto debe funcionar correctamente para que la carga tenga éxito.
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia Apache 2.0 que también debe respetarse.
- El modelo es muy reciente (creado en noviembre de 2026) y tiene un uso muy limitado (39 descargas, 0 likes), por lo que no hay validación comunitaria ni informes independientes de robustez.
- No se documentan evaluaciones de sesgo, robustez adversarial ni comportamiento fuera de la distribución de SST-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-linformer-attention-sst2
- Organización Hooshaai en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com
- Modelo base: https://huggingface.co/bert-base-uncased
