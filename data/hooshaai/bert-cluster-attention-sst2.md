# Hooshaai/bert-cluster-attention-sst2

## Resumen

`Hooshaai/bert-cluster-attention-sst2` es un checkpoint de clasificación de sentimiento binaria (tarea SST-2 del benchmark GLUE) construido sobre `bert-base-uncased`, en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `cluster_attention` de la librería NeuralOps. El autor es Hooshaai (Mohammad Taha Majlesi) y el modelo se distribuye bajo licencia MIT con la etiqueta de pipeline `text-classification`.

El interés técnico del checkpoint no está en su tamaño (110 millones de parámetros heredados de BERT-Base) sino en la sustitución del mecanismo de atención por uno de complejidad subcuadrática, con escalado efectivo O(N) u O(N log N) frente al O(N²) de la multi-head attention estándar, y en su protocolo de serialización: el repositorio solo almacena los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB), reconstruyendo los pesos congelados de BERT-Base en tiempo de carga mediante código remoto.

El modelo se entrenó con un protocolo de destilación de representaciones en caché (sin asignar VRAM al profesor en línea) sobre una NVIDIA RTX 3090 de 24 GB, en 194 pasos de optimización y 47,7 segundos, alcanzando un 91,74 % de accuracy en la partición de validación de SST-2 (872 muestras), ligeramente por encima del 91,63 % del profesor `bert-base-uncased`. Es relevante ahora como ejemplo reproducible y de bajo coste de sustitución modular de atención en modelos preentrenados, más que como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atención `cluster_attention` (subcuadrática) en las 12 capas |
| Parametros totales | 110 M (heredados de `bert-base-uncased`; el repo solo serializa atención + cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la arquitectura base BERT-Base admite 512 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) + código remoto `modeling_neuralops_bert.py` |
| Libreria | `neuralops` (con soporte vía `transformers` con `trust_remote_code=True`) |
| Tamano del repositorio | 0,5 GB |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset | GLUE / SST-2 |
| Metrica | Accuracy |
| Descargas / likes | 34 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT-Base de 12 capas y 110 M de parámetros en el que se reemplaza la atención softmax cuadrática por `cluster_attention`, un mecanismo de clustering con complejidad operativa efectiva O(N) u O(N log N). El resto del modelo (embeddings, feed-forward, normalizaciones) permanece congelado y se inicializa desde `bert-base-uncased` en el momento de la carga, de modo que el repositorio solo contiene los parámetros especializados de atención y la cabeza de clasificación binaria.

El entrenamiento sigue el protocolo "NeuralOps Cached Representation Distillation": las representaciones del profesor se almacenan en disco para evitar mantener el profesor en VRAM durante la destilación. El proceso consta de dos etapas —alineación de subespacio oculto y, después, KL sobre logits más entropía cruzada de la tarea— ejecutadas en 194 pasos sobre una RTX 3090 de 24 GB, con 47,7 s de duración, 33 306,8 tokens/s de throughput efectivo y un pico de VRAM de 8 487 MB. No se documenta el volumen de tokens de entrenamiento, la composición del dataset más allá de SST-2, ni el uso de RLHF o DPO (no aplicables a una tarea de clasificación).

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre frases y reseñas.
- Sustitución modular de atención: el checkpoint demuestra que un mecanismo de atención subcuadrático puede insertarse en un BERT preentrenado sin reentrenar el resto del modelo.
- Inferencia estándar vía `AutoModelForSequenceClassification` con `trust_remote_code=True`, o mediante la API de alto nivel `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- Serialización eficiente en parámetros: solo se descargan ~55 MB de pesos de atención y cabeza, no el modelo completo de 450 MB.
- No soporta generación de texto, tool calling, razonamiento multi-paso, agentes, visión ni audio.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo clasifica directamente secuencias cortas con una accuracy de validación del 91,74 % en SST-2, suficiente para filtrado y agregación de opiniones a gran escala.
- Moderación de tono en foros y soporte: como clasificador binario rápido y ligero (55 MB de pesos descargables), puede desplegarse en servicios de baja latencia para marcar mensajes negativos antes de un análisis más costoso.
- Investigación sobre atención subcuadrática: sirve como referencia reproducible para comparar `cluster_attention` frente a atención softmax estándar en una tarea GLUE concreta, con telemetría de entrenamiento publicada (pasos, VRAM, throughput).
- Destilación de bajo coste en hardware de consumo: el protocolo de representaciones en caché permite reproducir el entrenamiento en una única RTX 3090 con 8,5 GB de pico de VRAM, útil como plantilla para equipos con presupuesto limitado.
- Evaluación de pipelines de carga modular: el modelo es un caso de prueba para flujos que reconstruyen un modelo base congelado y aplican adaptadores de atención desde un repositorio pequeño, relevante para quien diseñe sistemas de distribución de checkpoints.
- Clasificación por lotes en CPU o GPU pequeña: al no requerir el modelo completo en disco ni en memoria durante la descarga, encaja en entornos con almacenamiento o ancho de banda restringidos.

## Benchmarks y rendimiento

Evaluación publicada por el autor en la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`cluster_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,74 % | 91,74 % | +0,00 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,2575 | Convergido |

Telemetría de entrenamiento (clúster HPC Sharif, RTX 3090 24 GB): 47,7 s, 194 pasos, 33 306,8 tokens/s, pico de VRAM 8 487 MB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ocupa aproximadamente 440 MB (110 M de parámetros); en FP16, unos 220 MB. Los pesos descargados son solo ~55 MB, pero la reconstrucción carga el BERT-Base congelado en memoria.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el autor entrenó en una RTX 3090 de 24 GB con 8,5 GB de pico, pero la inferencia es mucho más ligera.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1060, RTX 2060, RTX 3060, RTX 4090 o incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `attention_weights.safetensors` con código remoto no es directamente compatible con esos servidores.
- Latencia y throughput estimados: no disponibles para inferencia; solo se publica el throughput de entrenamiento (33 306,8 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-cluster-attention-sst2` | 110 M (solo atención + cabeza serializadas) | No disponible (base BERT: 512) | 91,74 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (reportado por el autor) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparativa se limita a modelos BERT de la misma familia y tarea; no se dispone de datos de benchmarks de las alternativas en la información proporcionada, por lo que solo se contrasta el resultado del profesor reportado por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; al derivar de `bert-base-uncased` y entrenarse solo en SST-2, hereda los sesgos del corpus de reseñas de películas en inglés.
- Riesgo de alucinación: no aplica como generador de texto, pero sí existe riesgo de clasificaciones erróneas en dominios distintos al de reseñas (sarcasmo, dominios técnicos, textos largos).
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto efectiva de `cluster_attention` no está documentada y podría diferir de los 512 tokens de BERT-Base.
- Restricciones de licencia: MIT permite uso comercial, pero el código remoto (`modeling_neuralops_bert.py`) y la librería NeuralOps deben auditarse antes de producción, ya que se ejecuta código del repositorio al cargar el modelo.
- Caveat de producción: el checkpoint depende de `trust_remote_code=True` y de descargar `bert-base-uncased` en tiempo de carga; no es un artefacto autocontenido y no funciona con servidores de inferencia estándar sin adaptación.
- El modelo tiene 34 descargas y 0 likes, sin validación externa de la comunidad; los resultados de accuracy provienen únicamente del autor.
- La entropía cruzada de validación del estudiante (0,2575) es ligeramente peor que la del profesor (0,2428) pese a la accuracy igualada, lo que sugiere una calibración de probabilidades menos fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-cluster-attention-sst2
- Organización Hooshaai en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hooshaai: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com
- Librería NeuralOps (referenciada en la model card): https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
