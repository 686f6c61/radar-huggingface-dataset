# Hooshaai/bert-flash-attention3-sst2

## Resumen

`bert-flash-attention3-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, publicado por Hooshaai (autor: Mohammad Taha Majlesi) dentro del proyecto NeuralOps. Sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `flash_attention3` de la librería NeuralOps, con complejidad operativa subcuadrática ($O(N)$ o $O(N \log N)$) frente a la $O(N^2)$ de la atención multi-cabeza estándar.

El modelo se ha ajustado y destilado sobre la tarea SST-2 del benchmark GLUE mediante el protocolo de destilación con caché offline de representaciones de NeuralOps, ejecutado en una NVIDIA GeForce RTX 3090 de 24 GB. El repositorio no almacena los pesos completos de BERT (unos 450 MB), sino únicamente los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, aproximadamente 55 MB), que se aplican sobre la base congelada en tiempo de carga.

Su relevancia es doble: por un lado, sirve como referencia empírica de que una atención subcuadrática puede igualar o superar ligeramente a la atención cuadrática en una tarea GLUE (91,86 % frente a 91,63 % del profesor); por otro, propone un formato de serialización modular que reduce el tamaño de descarga en casi un orden de magnitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas), atención sustituida por `flash_attention3` (subcuadrática) |
| Parametros totales | 110 M (base BERT-Base); el repo solo almacena pesos de atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no especifica longitud máxima; BERT-Base estándar admite 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) + código remoto (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento

Se parte de `bert-base-uncased` (encoder transformer de 12 capas, 110 M de parámetros) y se reemplazan los bloques de atención softmax cuadrática por el mecanismo `flash_attention3` de NeuralOps, con escalado subcuadrático efectivo. El resto de la arquitectura (embeddings, capas feed-forward, normalización) se mantiene congelado y se inicializa desde el modelo base en el momento de la carga, de modo que el repositorio solo contiene los parámetros de atención entrenados y la cabeza de clasificación binaria.

El ajuste se realizó con el protocolo de destilación con caché de representaciones de NeuralOps, que evita reservar VRAM para el modelo profesor almacenando offline las representaciones intermedias. El entrenamiento consta de dos etapas: alineamiento de subespacios ocultos (Stage 1) y destilación por divergencia KL sobre logits más entropía cruzada de la tarea (Stage 2). Datos de entrenamiento: 225 pasos de optimización, 48,4 segundos de duración total, throughput efectivo de 38 049,7 tokens/s y pico de VRAM de 13 512 MB sobre una RTX 3090. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de GLUE/SST-2. No se menciona RLHF ni DPO.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre la tarea SST-2 de GLUE.
- Clasificación de secuencias en general mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Atención subcuadrática que reduce el coste computacional frente a la atención cuadrática en secuencias largas.
- Carga modular: reconstruye el modelo completo a partir de la base congelada de `bert-base-uncased` más los pesos de atención destilados.
- Integración con la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio: es un modelo exclusivamente de clasificación.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo está específicamente ajustado en SST-2 y alcanza 91,86 % de accuracy en validación, por lo que es directamente desplegable como clasificador binario de polaridad.
- Moderación de contenido en pipelines de texto en inglés: al ser un clasificador ligero (~55 MB de pesos descargables) puede ejecutarse en CPU o en GPUs de gama baja para filtrar grandes volúmenes de mensajes.
- Enrutado de tickets de soporte: clasificar la polaridad de la primera interacción del cliente para priorizar casos negativos antes de pasar a un modelo generativo.
- Investigación sobre atención subcuadrática: sirve como checkpoint de referencia para comparar `flash_attention3` frente a atención cuadrática en tareas GLUE con el mismo presupuesto de entrenamiento.
- Evaluación de protocolos de destilación: el par profesor/alumno con métricas de accuracy y entropía cruzada permite reproducir el protocolo de destilación con caché de NeuralOps.
- Prototipado de clasificadores con pesos reducidos: útil en entornos con ancho de banda o almacenamiento limitados, ya que solo se descargan los pesos de atención en lugar de los 450 MB de BERT completo.
- Benchmarking de infraestructura: el modelo se entrenó en una RTX 3090 en 48,4 segundos, por lo que sirve como prueba rápida de rendimiento de un entorno de entrenamiento o inferencia.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Alumno pre-KD (`flash_attention3`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,63 % | 91,86 % | +0,23 % |
| Entropia cruzada de validacion | 0,2428 | No calibrado | 0,2736 | Convergido |

Telemetría de entrenamiento: 225 pasos, 48,4 s, 38 049,7 tokens/s, pico de 13 512 MB de VRAM en una NVIDIA GeForce RTX 3090 (24 GB).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió 13 512 MB de pico, pero la inferencia con BERT-Base (110 M) en FP16 requiere del orden de 1-2 GB, incluyendo activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; el entrenamiento se realizó en una RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; API de NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con código remoto no es directamente compatible con llama.cpp.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (38 049,7 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-flash-attention3-sst2` (Hooshaai) | 110 M (base) + ~55 MB de pesos de atención | No disponible | 91,86 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (en este experimento) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa con `textattack/bert-base-uncased-SST-2` se incluye como referencia de la misma categoría (BERT-Base ajustado en SST-2), pero no se dispone de sus métricas en la información proporcionada. No se han identificado otros modelos con atención `flash_attention3` en BERT dentro de la información disponible.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación binaria de sentimiento en inglés; no genera texto ni admite otras tareas sin reentrenamiento de la cabeza.
- El modelo requiere `trust_remote_code=True` y la librería NeuralOps para cargar los pesos de atención; no es un checkpoint estándar de Transformers y depende de que el código remoto y la base `bert-base-uncased` estén disponibles.
- La longitud máxima de contexto no está documentada en la model card; se asume la de BERT-Base (512 tokens), pero no está confirmado para el mecanismo `flash_attention3`.
- La entropía cruzada de validación del alumno destilado (0,2736) es ligeramente superior a la del profesor (0,2428), lo que sugiere una calibración de probabilidades algo peor pese a la mejora en accuracy.
- El autor de la model card cita el repositorio como `tahamajs/bert-flash-attention3-sst2`, mientras que el ID real es `Hooshaai/bert-flash-attention3-sst2`; los ejemplos de código pueden requerir ajustar el identificador.
- Solo 32 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente de los resultados.
- El sesgo del modelo hereda el de `bert-base-uncased` y del dataset SST-2 (reseñas de películas), por lo que puede no generalizar bien a otros dominios o registros.
- Licencia MIT: permite uso comercial, pero la licencia de la base `bert-base-uncased` (Apache 2.0) y la del código remoto de NeuralOps deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-flash-attention3-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
