# Hooshaai/bert-moe-deltakv-paged-sst2

## Resumen

`bert-moe-deltakv-paged-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, publicado por Hooshaai (con código y metodología de la librería NeuralOps). El modelo sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `moe_deltakv_paged`, una atención subcuadrática de complejidad efectiva O(N) u O(N log N) que combina mezcla de expertos con una variante de DeltaKV con paginación de memoria.

El checkpoint se ha destilado sobre la tarea SST-2 del benchmark GLUE mediante el protocolo de destilación por representaciones en caché de NeuralOps (sin asignar VRAM al modelo profesor, alineando representaciones offline). Según la model card, alcanza un 90,14 % de accuracy en el split de validación de SST-2 (872 muestras), frente al 91,63 % del BERT-base original como profesor, lo que supone una pérdida de 1,49 puntos tras la destilación.

Su relevancia radica en que demuestra que es posible reemplazar la atención cuadrática por un mecanismo subcuadrático en un modelo preentrenado estándar conservando casi todo el rendimiento en una tarea GLUE, con un checkpoint de solo ~55 MB en FP16 (únicamente pesos de atención y cabeza de clasificación). Es un modelo de nicho, orientado a investigación en eficiencia de atención más que a producción directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas) con atención `moe_deltakv_paged` (subcuadrática, O(N) u O(N log N)) |
| Parametros totales | ~110 M (base BERT); el checkpoint publicado contiene solo los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (BERT-base estándar admite 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, serialización `attention_only_fp16`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención multi-cabeza softmax cuadrática de las 12 capas por el mecanismo `moe_deltakv_paged`, descrito como una atención subcuadrática con escalado efectivo O(N) u O(N log N). El nombre sugiere una combinación de mezcla de expertos (MoE) con una variante DeltaKV y paginación de memoria, aunque la model card no detalla el número de expertos, el enrutamiento ni la formulación exacta del mecanismo.

El entrenamiento se realizó con el protocolo NeuralOps Cached Representation Distillation, que cachea offline las representaciones del profesor para evitar asignar su VRAM durante la destilación. El proceso consta de dos etapas: alineación de subespacio de estados ocultos (Stage 1) y ajuste con KL de logits más entropía cruzada de la tarea (Stage 2). Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB, durante 55,5 segundos, con 107 pasos de optimización, un throughput efectivo de 15 801,5 tokens/s y un pico de VRAM de 23 021 MB.

## Capacidades

- Clasificación binaria de sentimiento en inglés (tarea SST-2 de GLUE): salida de 2 clases (0 = negativo, 1 = positivo).
- Encoder BERT-base con atención subcuadrática, orientado a reducir el coste computacional en secuencias largas.
- Carga mediante `AutoModelForSequenceClassification` con `trust_remote_code=True` o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- Reconstrucción modular: el código remoto inicializa los pesos congelados de `bert-base-uncased` y aplica encima los pesos de atención destilados.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un clasificador de secuencias.
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto o comentarios en inglés: el modelo devuelve directamente una etiqueta binaria positivo/negativo, adecuado para pipelines de análisis de opinión por lotes donde el coste de inferencia importa.
- Filtrado de feedback de usuarios a gran escala: al usar atención subcuadrática, el coste por secuencia crece de forma más suave que en BERT-base estándar, lo que lo hace interesante para volúmenes altos de textos.
- Investigación en atención eficiente: sirve como referencia reproducible para comparar `moe_deltakv_paged` frente a atención cuadrática en una tarea GLUE con métricas publicadas (90,14 % de accuracy).
- Destilación y ajuste con recursos limitados: el protocolo de destilación con representaciones en caché permite reproducir el ajuste en una única RTX 3090 en menos de un minuto, útil como plantilla para otros experimentos.
- Base para experimentos de sustitución de atención: al ser un checkpoint modular de solo ~55 MB, se puede cargar sobre BERT-base congelado y probar variantes sin redistribuir el modelo completo.
- Evaluación comparativa de mecanismos de atención en entornos académicos: integrable en suites de benchmark GLUE para medir la pérdida de accuracy al cambiar el mecanismo de atención.

## Benchmarks y rendimiento

Evaluación en el split de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`moe_deltakv_paged`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 85,67 % | 90,14 % | +4,47 pp |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,3309 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado ocupa ~55 MB en FP16, pero al reconstruirse sobre BERT-base (110 M de parámetros) el modelo completo en FP16 ronda los 220 MB de pesos; con activaciones y overhead de PyTorch, la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el entrenamiento documentado se hizo en una RTX 3090 de 24 GB (pico de 23 021 MB por el protocolo de destilación).
- Cabe en GPU consumer: sí, en GTX 1060, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere el shim `modeling_neuralops_bert.py`), la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato modular de pesos probablemente lo dificulte.
- Latencia y throughput: no se publican cifras de inferencia; el entrenamiento reporta 15 801,5 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-moe-deltakv-paged-sst2` (este) | ~110 M (base) | no disponible | 90,14 % | MIT | Hugging Face, requiere código remoto |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (en este experimento) | Apache 2.0 | Hugging Face, estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | no disponible en la información | Apache 2.0 | Hugging Face, estándar |

La comparativa con DistilBERT no incluye cifras de accuracy porque no se han proporcionado en la información disponible. Frente a BERT-base, este modelo pierde 1,49 puntos de accuracy pero reduce el coste de atención a complejidad subcuadrática; el checkpoint publicado es además mucho más pequeño (~55 MB frente a ~450 MB).

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, y la tarea es exclusivamente clasificación binaria de sentimiento.
- Pérdida de accuracy de 1,49 puntos respecto al profesor BERT-base (90,14 % frente a 91,63 %), lo que puede ser relevante en dominios sensibles.
- Riesgo de alucinación no aplicable (es un clasificador), pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de la distribución de SST-2.
- Sesgos heredados del preentrenamiento de `bert-base-uncased` y del dataset SST-2 (reseñas de películas), no evaluados en la model card.
- Requiere `trust_remote_code=True` y el paquete NeuralOps para cargar el modelo; la librería `neuralops` no es estándar y su mantenimiento no está garantizado.
- El código de ejemplo de la model card apunta al repositorio `tahamajs/bert-moe-deltakv-paged-sst2`, no al ID `Hooshaai/bert-moe-deltakv-paged-sst2` de este repositorio; conviene verificar la ruta correcta de carga.
- El modelo se publica como pesos de atención modulares sobre BERT-base congelado: no es un checkpoint autocontenido y depende de descargar `bert-base-uncased` por separado.
- Licencia MIT permite uso comercial, pero no se documentan garantías ni evaluaciones fuera de SST-2.
- El mecanismo `moe_deltakv_paged` no está descrito en detalle (número de expertos, enrutamiento, formulación exacta de DeltaKV), lo que dificulta auditar su comportamiento.
- Longitud máxima de contexto no confirmada; asumir 512 tokens por herencia de BERT-base es una suposición, no un dato de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-moe-deltakv-paged-sst2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigación: https://hooshaai.substack.com
- Modelo base: https://huggingface.co/bert-base-uncased
