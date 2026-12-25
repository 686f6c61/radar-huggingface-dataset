# Hooshaai/bert-hymba-transx-sst2

## Resumen

`Hooshaai/bert-hymba-transx-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased` (110 M de parámetros), en el que los bloques de atención cuadrática softmax de las 12 capas del transformer se han sustituido por el mecanismo `hymba_transx` de la librería NeuralOps, de complejidad subcuadrática (O(N) u O(N log N) efectiva frente a O(N²)). Lo publica Hooshaai (Mohammad Taha Majlesi) y está orientado a la tarea SST-2 del benchmark GLUE, con etiquetas binarias de sentimiento (0 = negativo, 1 = positivo).

El modelo se ha destilado con el protocolo "Cached Representation Distillation" de NeuralOps (alineamiento de representaciones en dos etapas: subspace hidden alignment y después KL de logits + cross-entropy de tarea), ejecutado en una RTX 3090 de 24 GB en 124 pasos y 50,4 s. El resultado declarado es una accuracy del 92,09 % en la partición de validación de SST-2 (872 muestras), frente al 91,63 % del profesor `bert-base-uncased`, es decir, +0,69 puntos porcentuales.

Su interés práctico es doble: por un lado, demuestra que es posible sustituir la atención cuadrática de BERT por una variante subcuadrática manteniendo (y mejorando ligeramente) la precisión en una tarea GLUE; por otro, introduce un formato de serialización modular que solo almacena los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), reconstruyendo los pesos base congelados de `bert-base-uncased` en tiempo de carga mediante código remoto (`trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atención `hymba_transx` subcuadrática en lugar de MHA softmax |
| Parametros totales | 110 M (base `bert-base-uncased`); el repo solo serializa los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16), carga con código remoto `modeling_neuralops_bert.py`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención softmax cuadrática de las 12 capas por el mecanismo `hymba_transx`, que según la model card ofrece una complejidad operativa efectiva O(N) u O(N log N) frente a O(N²). No se detalla en la información disponible la formulación interna exacta del mecanismo (por ejemplo, si combina atención lineal con convoluciones o compuertas tipo Hymba), ni el número de cabezas o dimensiones modificadas.

El entrenamiento se realizó con destilación de conocimiento en dos etapas sobre SST-2: primero alineamiento de subespacios ocultos y después una combinación de KL sobre logits y cross-entropy de la tarea. Se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB, Ampere) durante 50,4 s, con 124 pasos de optimización, un throughput efectivo de 20 144,7 tokens/s y un pico de VRAM de 11 964 MB. El protocolo de "cached representation distillation" evita reservar VRAM para el profesor almacenando sus representaciones offline. No se indica el número total de tokens de entrenamiento ni la composición del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (SST-2): salida de logits para las clases 0 (negativo) y 1 (positivo).
- Codificación de secuencias con atención subcuadrática `hymba_transx`, pensada para reducir el coste computacional en secuencias largas.
- Integración con la API de Hugging Face Transformers mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Carga modular a través de la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`), que reconstruye los pesos base congelados y aplica solo los pesos destilados de atención.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo está ajustado específicamente sobre SST-2, por lo que puede clasificar directamente frases cortas en positivo o negativo con una precisión de validación del 92,09 %.
- Moderación de contenido basada en tono: como clasificador binario rápido (110 M de parámetros, ~55 MB de pesos descargables), es adecuado para filtrar grandes volúmenes de texto en inglés en pipelines de ingesta.
- Monitorización de opinión pública en redes sociales: se puede desplegar en servicios de streaming para puntuar menciones en inglés y agregar tendencias de sentimiento por ventanas temporales.
- Componente de un pipeline de análisis de encuestas abiertas: clasificar respuestas textuales en inglés como positivas o negativas antes de un análisis más profundo o de un resumen agregado.
- Evaluación comparativa de mecanismos de atención: sirve como referencia reproducible para estudiar el impacto de sustituir atención cuadrática por `hymba_transx` en tareas GLUE, con métricas y telemetría de entrenamiento publicadas.
- Prototipado de clasificadores con pesos modulares: el formato de solo atención (~55 MB) facilita iterar sobre variantes de atención sin duplicar los 450 MB del BERT base en cada experimento.
- Enrutamiento de tickets de soporte en inglés: usar la puntuación de sentimiento como señal auxiliar para priorizar colas de atención al cliente.

## Benchmarks y rendimiento

Evaluación declarada en la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`hymba_transx`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,40 % | 92,09 % | +0,69 pp |
| Cross-entropy de validación | 0,2428 | No calibrado | 0,2843 | Convergido |

Telemetría de entrenamiento: RTX 3090 24 GB, 50,4 s, 124 pasos, 20 144,7 tokens/s, pico de VRAM 11 964 MB. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ocupa aproximadamente 220 MB de pesos (110 M de parámetros), más activaciones; el repositorio descarga solo ~55 MB de pesos de atención y reconstruye el BERT base congelado.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el entrenamiento se realizó en una RTX 3090 de 24 GB con un pico de 11 964 MB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` y la librería `neuralops` (API `load_pretrained_bert` / `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo la telemetría de entrenamiento (20 144,7 tokens/s en RTX 3090 durante la destilación).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-hymba-transx-sst2` | 110 M (base BERT) | No disponible | 92,09 % | MIT | Hugging Face (código remoto) |
| `bert-base-uncased` (profesor, ajustado a SST-2) | 110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `roberta-base` ajustado a SST-2 | 125 M | 512 tokens | No disponible en la información proporcionada | MIT | Hugging Face |

La comparación con `distilbert` y `roberta-base` se incluye por categoría (clasificadores de sentimiento en inglés de tamaño similar), pero no se dispone de sus cifras exactas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de rendimiento multilingüe.
- Entrenado y evaluado únicamente en SST-2 (frases cortas de reseñas de cine); puede degradarse en dominios distintos (redes sociales, textos técnicos, documentos largos).
- Riesgo de alucinación no aplica como tal al ser un clasificador, pero sí hay riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o con negaciones complejas.
- Requiere `trust_remote_code=True` y la librería `neuralops` para cargar el modelo, lo que implica ejecutar código remoto del autor; conviene revisar `modeling_neuralops_bert.py` antes de usarlo en producción.
- El checkpoint no incluye los pesos completos de BERT: depende de la descarga de `bert-base-uncased` en tiempo de carga, lo que añade una dependencia externa y ~450 MB adicionales en disco.
- La métrica de 92,09 % procede de la partición de validación de SST-2 (872 muestras); no se reporta evaluación en test ni intervalos de confianza, por lo que la diferencia de +0,69 pp frente al profesor puede no ser estadísticamente significativa.
- No se documentan sesgos específicos ni análisis de robustez; al heredar el vocabulario y los pesos base de `bert-base-uncased`, es razonable esperar los sesgos habituales de ese modelo.
- Licencia MIT: permite uso comercial, pero al depender de `bert-base-uncased` (Apache 2.0) y de código remoto de NeuralOps, conviene verificar las condiciones de ambas partes.
- El modelo tiene 39 descargas y 0 likes en Hugging Face; es un artefacto de investigación con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-hymba-transx-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
