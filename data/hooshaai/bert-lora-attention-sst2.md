# Hooshaai/bert-lora-attention-sst2

## Resumen

`bert-lora-attention-sst2` es un checkpoint de clasificación de sentimiento binaria derivado de `bert-base-uncased` en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por un mecanismo denominado `lora_attention`, perteneciente a la librería NeuralOps. Lo publica la organización Hooshaai (autor Mohammad Taha Majlesi) bajo licencia MIT y está entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE.

El modelo no se distribuye como una copia completa de BERT, sino como un conjunto modular de pesos de atención y cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB); el código remoto reconstruye los pesos congelados del BERT base al cargar. El objetivo declarado es ofrecer una alternativa de atención subcuadrática (complejidad efectiva O(N) u O(N log N) frente a O(N²)) con un coste de descarga y de cómputo reducido.

Su relevancia es acotada pero concreta: es un ejemplo reproducible de sustitución de atención en un modelo estándar con destilación offline, ejecutado en una única RTX 3090, y reporta una precisión de 92,78 % en la partición de validación de SST-2 (872 muestras) frente al 91,63 % del profesor `bert-base-uncased`. El modelo es solo para inglés y para clasificación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `lora_attention` subcuadrática en las 12 capas |
| Parametros totales | 110 M (base `bert-base-uncased`); pesos distribuidos: ~55 MB en FP16 (solo atención y cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (pesos en FP16; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) con código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parámetros) y reemplaza la atención multi-cabeza softmax cuadrática por `lora_attention`, un mecanismo de atención de baja complejidad efectiva (O(N) u O(N log N) según la model card). La serialización es modular: solo se almacenan los pesos de atención ajustados y la cabeza de clasificación, y el código remoto inicializa los pesos congelados del BERT base y aplica los parámetros destilados en tiempo de carga.

El entrenamiento sigue el protocolo "NeuralOps Cached Representation Distillation": destilación con representaciones cacheadas offline (sin asignar VRAM al profesor) en dos etapas, primero alineación de subespacio oculto y después KL sobre logits más entropía cruzada de la tarea. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB durante 49,4 s, con 237 pasos de optimización, un throughput efectivo de 39 339,6 tokens/s y un pico de VRAM de 7873 MB. El conjunto de evaluación es la partición de validación de SST-2 (GLUE).

## Capacidades

- Clasificación de texto binaria (sentimiento positivo/negativo) sobre secuencias en inglés.
- Inferencia con la API estándar de Hugging Face (`AutoModelForSequenceClassification` con `trust_remote_code=True`) y con la API modular de NeuralOps (`load_pretrained_bert` / `load_surgeried_model`).
- Atención subcuadrática: el mecanismo `lora_attention` reduce la complejidad asintótica frente a la atención cuadrática estándar, lo que puede ser relevante en secuencias largas.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve directamente una etiqueta binaria (0 negativo, 1 positivo) con una precisión reportada del 92,78 % en SST-2, suficiente para pipelines de moderación o monitorización de opinión.
- Clasificación de tickets de soporte por tono: al ser un modelo de 110 M de parámetros con pesos de solo ~55 MB, se puede desplegar en CPU o en GPU de gama baja para preclasificar quejas y priorizar colas.
- Filtrado de retroalimentación en encuestas: integrado como paso previo a un modelo generativo, permite descartar o etiquetar respuestas negativas antes de un análisis más costoso.
- Evaluación comparativa de mecanismos de atención: sirve como referencia reproducible para medir el impacto de sustituir atención cuadrática por `lora_attention` en una tarea GLUE concreta.
- Prototipado de destilación modular: el formato de pesos solo-atención y el código remoto permiten experimentar con carga modular sobre BERT base sin duplicar el checkpoint completo.
- Servicio de inferencia ligero en entornos con memoria limitada: los ~55 MB de pesos descargados y el pico de entrenamiento de 7873 MB indican que la inferencia cabe en GPUs consumer y en CPU para lotes pequeños.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`lora_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Precision SST-2 | 91,63 % | 91,63 % | 92,78 % | +1,15 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,2796 | Convergida |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió un pico de 7873 MB en una RTX 3090 de 24 GB. Con pesos de atención de ~55 MB más el BERT base congelado (110 M de parámetros), la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para lotes pequeños; el autor usó una NVIDIA GeForce RTX 3090 (Ampere, Tensor Cores) para el entrenamiento.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 3090, RTX 4090 y similares; no se documentan requisitos mínimos exactos.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` y la API de NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se reportan 39 339,6 tokens/s y 237 pasos en 49,4 s; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-lora-attention-sst2` | 110 M (base) + ~55 MB de atención | No disponible | 92,78 % | MIT | Hugging Face, código remoto NeuralOps |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens (estándar BERT) | 91,63 % | Apache 2.0 | Hugging Face, Transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face, Transformers |

La comparativa con DistilBERT se incluye por categoría (clasificación SST-2 en inglés) pero no se dispone de cifras verificadas en la información proporcionada; el único dato comparable directo es el delta de +1,15 % frente a `bert-base-uncased` reportado por el autor.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- Tarea única: clasificación binaria de sentimiento; no genera texto ni resuelve otras tareas GLUE.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios distintos de SST-2 (reseñas de películas); no se documenta evaluación fuera de dominio.
- Sesgos: no se documentan análisis de sesgo; al heredar el BERT base y entrenarse solo en SST-2, puede reflejar los sesgos del corpus de reseñas.
- Licencia MIT: permisiva para uso comercial, pero el código remoto (`trust_remote_code=True`) debe auditarse antes de producción.
- Dependencia de código remoto y de la librería NeuralOps: la carga requiere ejecutar `modeling_neuralops_bert.py` y reconstruir los pesos del BERT base, lo que añade una dependencia externa y un paso de inicialización.
- Los pesos distribuidos son solo de atención y cabeza; no es un checkpoint autónomo y necesita descargar `bert-base-uncased` aparte.
- El resultado de 92,78 % procede de una única partición de validación de 872 muestras; no se reportan intervalos de confianza ni evaluaciones en test.
- La model card menciona el identificador `tahamajs/bert-lora-attention-sst2` en los ejemplos, distinto del ID del repositorio (`Hooshaai/bert-lora-attention-sst2`), lo que puede causar errores de carga si se copia tal cual.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-lora-attention-sst2
- Organización Hooshaai en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigación: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/bert-base-uncased
