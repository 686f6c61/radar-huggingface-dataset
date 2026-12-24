# Hooshaai/bert-compressed-mha-attention-sst2

## Resumen

BERT-base con atención subcuadrática `compressed_mha_attention` es un checkpoint de clasificación de sentimiento afinado sobre SST-2 a partir de `google-bert/bert-base-uncased`, publicado por Hoosha AI (Mohammad Taha Majlesi) dentro de lo que el autor denomina "Subquadratic Attention Zoo" de la librería NeuralOps. Sustituye los bloques de atención softmax cuadrática de las 12 capas del Transformer por un mecanismo de atención comprimida de complejidad operativa $O(N)$ o $O(N \log N)$, con el objetivo de reducir el coste de atención respecto a la $O(N^2)$ estándar.

El repositorio no redistribuye los pesos completos de BERT: almacena únicamente los parámetros de atención destilados y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB) y un shim de código remoto que reconstruye el modelo sobre los pesos congelados de `bert-base-uncased`. El entrenamiento se realizó con un protocolo de destilación de representaciones en caché sobre una RTX 3090 de 24 GB, con 157 pasos de optimización y una duración de 51,8 s.

Es relevante ahora porque documenta de forma explícita, y poco habitual, el coste real de sustituir la atención cuadrática: la precisión en la validación de SST-2 cae de 91,63 % (profesor `bert-base-uncased`) a 50,92 % tras la destilación, muy cerca del azar en una tarea binaria. El modelo es útil como referencia negativa o como base de experimentación en investigación sobre atención subcuadrática, no como clasificador listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `compressed_mha_attention` (subcuadrática, $O(N)$ o $O(N \log N)$) en las 12 capas |
| Parámetros totales | 110 M (base `bert-base-uncased`); el repo solo serializa la atención y la cabeza de clasificación en ~55 MB FP16 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (limitada por la posición de `bert-base-uncased`; no se indica un valor distinto en la model card) |
| Tipos de cuantización | FP16 para los pesos almacenados (`attention_only_fp16`); no se publican versiones GGUF, INT8 ni INT4 |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16) más código remoto `modeling_neuralops_bert.py`; pesos base cargados desde `bert-base-uncased` |

## Arquitectura y entrenamiento

Se parte de `bert-base-uncased` (12 capas, 110 M de parámetros) y se reemplazan los bloques de Multi-Head Attention cuadráticos por `compressed_mha_attention`, un mecanismo de atención subcuadrática de la librería NeuralOps. La model card declara complejidad efectiva $O(N)$ o $O(N \log N)$ frente a $O(N^2)$, aunque no detalla el algoritmo concreto (kernelización, baja dimensión, ventanas o muestreo) ni la configuración de cabezas y dimensiones.

El entrenamiento usa el "NeuralOps Cached Representation Distillation Protocol", una destilación en dos etapas con alineamiento de representaciones ocultas en espacio de subespacio (etapa 1) seguida de KL de logits más entropía cruzada de la tarea (etapa 2). El profesor se ejecuta offline con caché de representaciones para no reservar VRAM adicional: el pico de GPU fue de 8487 MB en una GeForce RTX 3090 de 24 GB, con 24843,2 tokens/s efectivos y 157 pasos de optimización en 51,8 s. El dataset es GLUE SST-2 (clasificación binaria de sentimiento, split de validación con 872 muestras). No se especifica número total de tokens de entrenamiento, composición del corpus ni si hubo RLHF o DPO.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) mediante `AutoModelForSequenceClassification`.
- Herencia de las capacidades representacionales de `bert-base-uncased` en cuanto a tokenización WordPiece y embeddings en inglés, aunque el comportamiento efectivo queda degradado por la destilación.
- Carga modular: el shim de código remoto inicializa los pesos base congelados de `bert-base-uncased` y aplica encima los parámetros de atención destilados.
- Compatibilidad con la API de alto nivel de la librería NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No ofrece generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think): el pipeline es exclusivamente `text-classification`.
- Sin capacidades multilingües: solo inglés.

## Casos de uso

- Investigación sobre atención subcuadrática: usar el checkpoint como punto de partida reproducible para medir el coste de precisión al reemplazar MHA por `compressed_mha_attention` en un modelo base conocido.
- Baseline negativo en experimentos de destilación: comparar la caída de 50,92 % frente a 91,63 % del profesor para calibrar protocolos de destilación con caché de representaciones.
- Pruebas de infraestructura y tooling: el formato `attention_only_fp16` (~55 MB) permite validar pipelines de carga modular y de código remoto en entornos con poco ancho de banda o almacenamiento.
- Prototipado de shims `trust_remote_code` en Hugging Face: sirve para evaluar el patrón de reconstrucción de pesos base congelados más adaptadores de atención antes de aplicarlo a modelos de mayor tamaño.
- Experimentos académicos sobre coste de atención en secuencias largas anonimizadas: con la resolución de memoria 8487 MB en una RTX 3090 como referencia, se pueden reproducir sus cifras de throughput (24843,2 tokens/s) y latencia.
- Docencia sobre destilación de conocimiento: el material documenta de forma trazable (157 pasos, 51,8 s, escritura de métricas pre y post destilación) qué aspecto tiene una destilación que no converge en precisión.
- No es adecuado para análisis de sentimiento en producción, moderación de comentarios ni clasificación de reseñas reales, dado que la precisión 50,92 % está prácticamente al nivel del azar en una tarea binaria.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validación de GLUE SST-2 (872 muestras binarias):

| Métrica | Profesor (`bert-base-uncased`) | Alumno pre-destilación (`compressed_mha_attention`) | Modelo destilado |
|---|---|---|---|
| Precisión SST-2 | 91,63 % | 48,62 % | 50,92 % |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,6954 |
| Delta de precisión frente a pre-destilación | no aplicable | no aplicable | +2,29 % |

Datos de entrenamiento declarados: 157 pasos, 51,8 s, 24843,2 tokens/s, pico de VRAM 8487 MB en RTX 3090 (24 GB). No se publican resultados de MMLU, HumanEval, GSM8K ni de otros subsets de GLUE.

## Requisitos de hardware

- El repositorio descarga ~55 MB de pesos de atención en FP16; el modelo operativo reutiliza los ~440 MB de `bert-base-uncased` en FP32.
- Inferencia en FP32 de un BERT-base de 110 M: aproximadamente 1-2 GB de VRAM incluyendo tokenizador y activaciones; apto para GPU de gama media (RTX 3060, RTX 4060) y también para CPU.
- La carga modular con `trust_remote_code=True` requiere descargar `bert-base-uncased` de forma adicional, además de los ~55 MB del repo.
- Entrenamiento declarado por el autor: RTX 3090 de 24 GB con 8487 MB de pico, gracias a la destilación con caché offline de representaciones del profesor.
- Opciones de despliegue: la vía documentada es `transformers` con `trust_remote_code=True` o la API de la librería NeuralOps; no se han publicado conversiones a GGUF, ONNX ni integraciones con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: 24843,2 tokens/s medidos en la RTX 3090 durante el entrenamiento/destilación; no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`compressed_mha_attention` destilado) | 110 M base; ~55 MB de atención serializada | no disponible | 50,92 % | MIT | Hugging Face, código remoto `neuralops` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | no disponible | 91,63 % (declarado en la card del alumno) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | no disponible | no disponible en la información suministrada | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | no disponible | no disponible en la información suministrada | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparativa revela 40,71 puntos porcentuales de brecha frente al propio BERT-base preentrenado en la misma tarea, y muestra que las alternativas de menor tamaño y madurez del ecosistema (distilBERT SST-2) ofrecen un coste de despliegue comparable sin necesidades de código remoto.

## Limitaciones y advertencias

- Precisión en SST-2 de 50,92 %: en una clasificación binaria equilibrada esto es equivalente al azar. No debe usarse en producción para análisis de sentimiento.
- El modelo no se ha validado fuera de SST-2; no hay métricas para otras tareas de GLUE, NLI, QA ni NER.
- Riesgo elevado de respuestas arbitrarias o mal calibradas: la entropía cruzada de validación es 0,6954 frente a 0,2428 del profesor.
- Sesgos: hereda los sesgos de `bert-base-uncased` y añade los derivados de un ajuste de 157 pasos con el conjunto de entrenamiento reducido de SST-2.
- Solo inglés; sin soporte multilingüe ni de secuencias codificadas fuera de la tokenización WordPiece original.
- Requiere `trust_remote_code=True` y la librería `neuralops` para cargar el modelo, lo que implica ejecutar código del autor y una dependencia adicional que no forma parte del stack estándar de Transformers.
- La licencia MIT del repositorio no cubre necesariamente los pesos base de `google-bert/bert-base-uncased` (Apache 2.0), que se cargan externamente; revisar la compatibilidad si se redistribuye el modelo combinado.
- El repositorio ha sido publicado por un particular con muy poca tracción (43 descargas, 0 likes) y sin revisión de la comunidad; los resultados de la model card no están verificados de forma independiente.
- No hay cuantizaciones oficiales ni versiones GGUF listas para despliegue en entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-compressed-mha-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Licencia MIT en el repositorio propio: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Repositorio GitHub de Hoosha AI: https://github.com/Hooshaai
- Cita declarada (BibTeX) en la model card: `neuralops2026bertzoo` y `hooshaai_bert_compressed_mha_attention_sst2`
