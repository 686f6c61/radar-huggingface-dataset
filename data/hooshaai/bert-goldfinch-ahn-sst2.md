# Hooshaai/bert-goldfinch-ahn-sst2

## Resumen

`bert-goldfinch-ahn-sst2` es un checkpoint de clasificación de sentimiento binaria (tarea SST-2 del benchmark GLUE) publicado por Hoosha AI (Mohammad Taha Majlesi) sobre la arquitectura `bert-base-uncased` de Google. Su particularidad es que sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `goldfinch_ahn`, una atención subcuadrática de la librería NeuralOps con complejidad efectiva O(N) u O(N log N) frente a la O(N²) de la multi-head attention estándar.

El repositorio no redistribuye los pesos completos de BERT (unos 450 MB), sino únicamente los pesos de atención destilados y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, aproximadamente 55 MB). El código remoto (`modeling_neuralops_bert.py`) reconstruye el modelo cargando la base congelada desde `bert-base-uncased` y aplicando encima los parámetros de atención destilados.

El resultado empírico es, sin embargo, muy limitado: el modelo obtiene un 49,08 % de accuracy en la partición de validación de SST-2 (872 muestras), exactamente la misma cifra antes y después de la destilación, frente al 91,63 % del profesor `bert-base-uncased`. Es decir, el checkpoint funciona como prueba de concepto de la integración del mecanismo de atención, no como un clasificador de sentimiento utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención subcuadrática `goldfinch_ahn` en las 12 capas |
| Parametros totales | 110 M (base `bert-base-uncased`); el repo solo almacena los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 para los pesos de atención; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, serialización "attention-only") |

## Arquitectura y entrenamiento

La arquitectura parte de `bert-base-uncased` (12 capas, 768 dimensiones ocultas, 110 M de parámetros) y reemplaza la atención softmax cuadrática por `goldfinch_ahn`, un mecanismo de la Attention Zoo de NeuralOps con escalado subcuadrático declarado de O(N) u O(N log N). La model card no detalla la formulación interna del mecanismo (kernel, aproximación lineal, etc.), por lo que no es posible describir su funcionamiento matemático con precisión.

El entrenamiento se realizó mediante el protocolo "NeuralOps Cached Representation Distillation": destilación de representaciones en dos etapas (alineamiento de subespacio oculto y después KL sobre logits más entropía cruzada de la tarea) con caché offline de las representaciones del profesor para evitar asignar VRAM al modelo docente. La ejecución física se llevó a cabo en un clúster HPC (Sharif HPC Cluster) sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 268 pasos de optimización, 48,2 segundos de entrenamiento, un throughput efectivo de 45 517,8 tokens/s y un pico de VRAM de 23 021 MB. No se especifica el número de tokens de entrenamiento ni la composición del dataset más allá de la tarea SST-2 de GLUE, ni si hubo RLHF/DPO (no aplica en un clasificador).

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos cortos, según el pipeline declarado `text-classification`.
- Inferencia con atención subcuadrática, lo que en teoría reduce el coste computacional en secuencias largas respecto a la atención cuadrática.
- Carga modular: los pesos de atención se aplican sobre la base `bert-base-uncased` congelada mediante código remoto (`trust_remote_code=True`) o la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido; es un modelo exclusivamente discriminativo.

## Casos de uso

- Prueba de concepto de atención subcuadrática: sirve para validar la integración del mecanismo `goldfinch_ahn` en una arquitectura BERT estándar y medir su comportamiento frente a la atención softmax original en una tarea controlada como SST-2.
- Investigación en destilación de representaciones: el protocolo de caché offline del profesor permite reproducir experimentos de destilación en GPUs de consumo (RTX 3090) sin necesidad de cargar el modelo docente en memoria.
- Benchmarking de la Attention Zoo de NeuralOps: el checkpoint actúa como referencia reproducible para comparar otros mecanismos de atención de la misma librería sobre la misma tarea y partición de validación.
- Desarrollo de infraestructura de serialización modular: el formato "attention-only" (~55 MB frente a ~450 MB) es útil para estudiar esquemas de distribución de pesos que evitan duplicar la base congelada.
- Docencia y formación: ejemplo práctico de cómo sustituir bloques de atención en un transformer preentrenado y evaluar el impacto en accuracy sobre GLUE.
- Integración en pipelines de clasificación de texto solo tras fine-tuning adicional: el modelo actual no es apto para producción por su accuracy cercana al azar (49,08 % en una tarea binaria), pero la arquitectura y el cargador pueden reutilizarse como punto de partida.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`goldfinch_ahn`) | Modelo destilado post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 49,08 % | 49,08 % | +0,00 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | `nan` | — |

El delta de accuracy es nulo y la entropía cruzada reportada es `nan`, lo que indica que la destilación no produjo mejora medible y que la métrica de pérdida no es fiable. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio descarga ~55 MB de pesos de atención en FP16, pero al reconstruir el modelo se carga la base `bert-base-uncased` completa (110 M de parámetros, ~440 MB en FP32 o ~220 MB en FP16), por lo que el consumo real de memoria ronda 1-2 GB incluyendo activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el entrenamiento documentado se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 23 021 MB (cifra que refleja el protocolo de destilación, no la inferencia).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un clasificador BERT no es el formato habitual de esos servidores.
- Latencia y throughput: no se publican cifras de inferencia; el único dato de throughput es de entrenamiento (45 517,8 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-goldfinch-ahn-sst2` | 110 M (base) + atención destilada | No disponible | 49,08 % | MIT | Hugging Face (57 descargas) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia de la model card) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` (fine-tune estándar) | 110 M | 512 tokens | ~92-93 % (referencia habitual de la comunidad, no verificada en esta ficha) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % (referencia habitual, no verificada) | Apache 2.0 | Hugging Face |

La comparativa deja claro que el interés del checkpoint no es el rendimiento (muy por debajo de cualquier fine-tune estándar de BERT en SST-2) sino la experimentación con el mecanismo de atención subcuadrática y el formato de pesos modular.

## Limitaciones y advertencias

- Rendimiento muy bajo: 49,08 % de accuracy en una clasificación binaria equivale prácticamente a adivinar al azar; el modelo no es utilizable para clasificación de sentimiento real sin reentrenamiento.
- Destilación fallida o incompleta: el delta de accuracy es 0,00 % y la entropía cruzada de validación es `nan`, lo que sugiere un problema en el protocolo o en el registro de métricas.
- Sesgos: no se documentan análisis de sesgo; al heredar la base `bert-base-uncased` y entrenarse solo en SST-2, arrastra los sesgos del corpus de reseñas de películas en inglés.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de predicciones erróneas sistemáticas por el bajo rendimiento.
- Limitaciones de idioma y contexto: solo inglés; la longitud de contexto no se declara explícitamente (se asume la de BERT-base, 512 tokens).
- Dependencia de código remoto: la carga requiere `trust_remote_code=True` y la librería `neuralops`, lo que implica ejecutar código de terceros y una dependencia no estándar del ecosistema.
- Restricciones de licencia: MIT, por lo que el uso comercial está permitido, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0 y conviene verificar la compatibilidad en despliegues.
- Caveat de producción: el repositorio referencia el espacio `tahamajs/bert-goldfinch-ahn-sst2` en los ejemplos de código mientras el ID real es `Hooshaai/bert-goldfinch-ahn-sst2`; hay que corregir el identificador en los scripts.
- Tamaño del repo: 0,5 GB, coherente con la base incluida en la reconstrucción, aunque los pesos de atención sean solo ~55 MB.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-goldfinch-ahn-sst2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Blog de investigación: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/bert-base-uncased
