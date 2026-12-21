# Hooshaai/bert-halo-regla-sst2

## Resumen

`bert-halo-regla-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, publicado por Hoosha AI (autor: Mohammad Taha Majlesi / Taha Majlesi) dentro de la librería NeuralOps. El modelo sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `halo_regla`, con complejidad efectiva subcuadrática (O(N) u O(N log N)), y se ha ajustado y destilado sobre la tarea SST-2 del benchmark GLUE.

La relevancia del checkpoint es doble: por un lado, demuestra que es posible reemplazar la atención estándar por una variante subcuadrática manteniendo una precisión de 91,17 % en SST-2 (frente al 91,63 % del profesor `bert-base-uncased`, una caída de 0,57 puntos); por otro, introduce un formato de serialización modular que solo almacena los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), reconstruyendo los pesos congelados del BERT base en tiempo de carga mediante código remoto.

El modelo tiene 117.861.778 parámetros totales según los metadatos del Hub, está entrenado únicamente en inglés, se distribuye bajo licencia MIT y requiere `trust_remote_code=True` o la API de NeuralOps para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención `halo_regla` subcuadrática en las 12 capas |
| Parametros totales | 117.861.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-base admite 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, ~55 MB); requiere código remoto `modeling_neuralops_bert.py` |
| Libreria | neuralops |
| Pipeline | text-classification |
| Modelo base | google-bert/bert-base-uncased |
| Dataset de evaluacion | GLUE / SST-2 |
| Tamano del repositorio | ~0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110M parámetros de backbone) y reemplaza la atención multi-cabeza softmax cuadrática O(N²) por el mecanismo `halo_regla` de la librería NeuralOps, con escalado subcuadrático O(N) u O(N log N). Los pesos congelados del BERT base no se re-publican: el repositorio almacena únicamente los parámetros de atención entrenados y la cabeza de clasificación en FP16 (~55 MB), y un shim de código remoto inicializa el backbone desde `bert-base-uncased` y aplica los pesos destilados al vuelo.

El ajuste se realizó con el protocolo NeuralOps Cached Representation Distillation, que evita asignar VRAM al modelo profesor mediante caché offline de representaciones. El entrenamiento se ejecutó físicamente en una NVIDIA GeForce RTX 3090 de 24 GB (clúster Sharif HPC), con 178 pasos de optimización en dos etapas (alineamiento de subespacio oculto y después KL sobre logits más entropía cruzada de la tarea), una duración de 49,6 s, un throughput efectivo de 29.393,1 tokens/s y un pico de VRAM de 10.736 MB. No se documentan el número de tokens de entrenamiento, la composición del dataset de destilación ni el uso de RLHF o DPO.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Atención subcuadrática `halo_regla` en las 12 capas, orientada a reducir el coste computacional frente a la atención cuadrática estándar.
- Carga modular mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert` o `neuralops.hub.load_surgeried_model`.
- Compatibilidad con `AutoModelForSequenceClassification` de Hugging Face Transformers usando `trust_remote_code=True`.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo devuelve una etiqueta binaria por secuencia y puede procesar lotes de opiniones con la cabeza de clasificación ajustada en SST-2, lo que lo hace adecuado para pipelines de moderación o análisis de opiniones.
- Clasificación de comentarios en redes sociales: al estar ajustado sobre SST-2 (frases cortas de crítica de cine), se comporta bien en textos breves de una o dos frases, típicos de tuits y comentarios.
- Filtrado previo en sistemas de atención al cliente: puede etiquetar tickets o mensajes como positivos o negativos antes de enrutarlos a un agente humano o a un sistema de priorización.
- Investigación en atención subcuadrática: sirve como punto de partida reproducible para comparar `halo_regla` frente a atención cuadrática en tareas GLUE, gracias a que los pesos de atención son modulares y de pequeño tamaño.
- Evaluación de protocolos de destilación: el checkpoint documenta el protocolo Cached Representation Distillation con métricas de VRAM y throughput, útil como referencia para reproducir experimentos de destilación con profesor offline.
- Despliegue en entornos con VRAM limitada: al cargar solo ~55 MB de pesos de atención sobre el backbone congelado, el modelo puede ejecutarse en GPUs de consumo (por ejemplo, RTX 3090) con un pico de memoria de entrenamiento documentado de 10,7 GB y un footprint de inferencia menor.
- Clasificación por lotes en pipelines de datos: la naturaleza encoder-only y la salida de logits permiten integrarlo en procesos batch de etiquetado de corpus en inglés.

## Benchmarks y rendimiento

Evaluación en el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`halo_regla`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Exactitud GLUE SST-2 | 91,63 % | 91,74 % | 91,17 % | -0,57 % |
| Entropía cruzada de validación | 0,2428 | No calibrado | 0,3172 | Convergido |

Telemetría de entrenamiento documentada: 178 pasos, 49,6 s, 29.393,1 tokens/s, pico de VRAM de 10.736 MB en RTX 3090. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento documenta un pico de 10.736 MB en RTX 3090. Con el backbone BERT-base congelado (~110M parámetros) y pesos de atención en FP16 (~55 MB), la inferencia debería caber holgadamente en GPUs de consumo de 8 GB o menos, aunque el dato no está confirmado en la model card.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) es la GPU usada en el entrenamiento documentado; no se especifican otras.
- Cabe en GPU de consumo: sí, según la telemetría de entrenamiento en RTX 3090; no se documentan pruebas en GPUs de gama inferior.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: throughput de entrenamiento de 29.393,1 tokens/s en RTX 3090; no se documenta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-halo-regla-sst2` | 117.861.778 | No disponible (base BERT: 512) | 91,17 % | MIT | Hugging Face, requiere código remoto |
| `google-bert/bert-base-uncased` (profesor) | ~110M | 512 | 91,63 % (referencia en la model card) | Apache 2.0 | Hugging Face, Transformers estándar |
| Alternativas de clasificación SST-2 de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han documentado en la información disponible otros modelos comparables de la misma categoría (BERT-base con atención subcuadrática ajustado en SST-2).

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; no se documenta soporte multilingüe.
- Ajustado exclusivamente a clasificación binaria de sentimiento (SST-2); no es un modelo generativo ni de propósito general.
- La exactitud destilada (91,17 %) es 0,57 puntos inferior a la del profesor `bert-base-uncased` (91,63 %).
- La entropía cruzada de validación aumenta de 0,2428 (profesor) a 0,3172 tras la destilación, lo que indica peor calibración de probabilidades.
- Requiere `trust_remote_code=True` o la librería NeuralOps, lo que implica ejecutar código remoto del autor en el entorno de inferencia.
- El repositorio no contiene los pesos completos del backbone: depende de la descarga de `bert-base-uncased` en tiempo de carga, lo que introduce una dependencia externa.
- No se documentan sesgos conocidos, riesgos de alucinación (limitados por ser un clasificador) ni restricciones de uso comercial más allá de la licencia MIT.
- No se documentan resultados en benchmarks fuera de SST-2, por lo que la generalización a otras tareas de clasificación no está verificada.
- El número de descargas (47) y de likes (0) es muy bajo, lo que sugiere poca validación comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-halo-regla-sst2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
