# Hooshaai/bert-spectraformer-attention-sst2

## Resumen

`bert-spectraformer-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés publicado por Hoosha AI (autor: Mohammad Taha Majlesi) que parte de `bert-base-uncased` y sustituye los bloques de atención softmax cuadrática de sus 12 capas por el mecanismo `spectraformer_attention` de la librería NeuralOps. El modelo está ajustado y destilado sobre la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento) y se distribuye como pesos modulares de solo atención en FP16 (~55 MB) que se aplican sobre los pesos congelados de BERT-Base.

La relevancia de esta ficha es acotada pero técnica: sirve como referencia reproducible de una arquitectura de atención subcuadrática ($O(N)$ u $O(N \log N)$) integrada en un transformer estándar, con un protocolo de destilación por representaciones en caché que evita asignar VRAM al modelo profesor. El resultado es un clasificador de sentimiento con un 76,26 % de exactitud en la partición de validación de SST-2, muy por debajo del 91,63 % del profesor BERT-Base sin destilar, lo que lo sitúa como una pieza de investigación más que como un modelo listo para producción.

No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso. Su única tarea es la clasificación de secuencias en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención `spectraformer_attention` subcuadrática en las 12 capas |
| Parametros totales | ~110 M (base `bert-base-uncased`); los pesos distribuidos en el repo son solo de atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; heredada de BERT-Base (512 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16) con código remoto `modeling_neuralops_bert.py`; requiere `trust_remote_code=True` |
| Libreria | `neuralops` |
| Tarea (pipeline) | `text-classification` (binaria: 0 = negativo, 1 = positivo) |
| Tamano del repo | 0,1 GB |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluacion | GLUE / SST-2 |

## Arquitectura y entrenamiento

El modelo conserva la columna vertebral de `bert-base-uncased` (12 capas, 110 M de parámetros, embeddings de 768 dimensiones) pero reemplaza la atención multi-cabeza softmax cuadrática por `spectraformer_attention`, un mecanismo de la Attention Zoo de NeuralOps con complejidad operativa efectiva $O(N)$ u $O(N \log N)$ frente a $O(N^2)$. Los pesos base de BERT permanecen congelados y se cargan en tiempo de ejecución desde el Hub; el repositorio solo almacena los parámetros de atención destilados y la cabeza de clasificación, serializados en `attention_weights.safetensors` en FP16 con un tamaño aproximado de 55 MB.

El entrenamiento siguió el protocolo de destilación por representaciones en caché de NeuralOps, que evita reservar VRAM para el profesor mediante alineación offline de representaciones. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB (clúster Sharif HPC) durante 49,8 segundos, con 201 pasos de optimización divididos en dos etapas: alineación de subespacio oculto y, después, KL sobre logits más entropía cruzada de la tarea. El pico de VRAM fue de 10.074 MB y el throughput efectivo de 33.096,7 tokens por segundo. No se especifica el número de tokens de entrenamiento ni la composición completa del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre textos de hasta la longitud de contexto de BERT-Base.
- Atención subcuadrática que reduce el coste computacional frente a la atención softmax estándar en secuencias largas.
- Carga modular: los pesos de atención se aplican sobre `bert-base-uncased` congelado mediante código remoto.
- Integración con la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto o comentarios en inglés: el modelo devuelve una etiqueta binaria por secuencia y puede integrarse en un pipeline de análisis de opinión con umbral de confianza sobre los logits.
- Filtrado de contenido en foros o redes: como clasificador rápido de polaridad, permite priorizar o marcar mensajes negativos en un flujo de moderación en inglés.
- Investigación sobre atención subcuadrática: sirve como checkpoint reproducible para comparar `spectraformer_attention` frente a atención softmax en una tarea GLUE concreta, con métricas y telemetría de entrenamiento publicadas.
- Benchmark de destilación: el protocolo de representaciones en caché y los resultados pre/post destilación (52,75 % → 76,26 %) lo convierten en referencia para validar técnicas de destilación sin VRAM de profesor.
- Prototipado de arquitecturas eficientes: al distribuirse solo los pesos de atención (~55 MB), es adecuado para experimentar con sustituciones de atención sobre BERT-Base sin replicar el modelo completo.
- Evaluación educativa o de laboratorio: ejemplo práctico de integración de código remoto en el Hub y de serialización modular de pesos para estudiantes e investigadores.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`spectraformer_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 52,75 % | 76,26 % | +23,51 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,5254 | Convergida |

Telemetría de entrenamiento (RTX 3090, 24 GB): 49,8 s, 201 pasos, 33.096,7 tokens/s, pico de VRAM 10.074 MB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ronda los 440 MB de pesos; en FP16, ~220 MB, más activaciones. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una RTX 3090 de 24 GB con un pico de 10.074 MB.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4090 o inferiores; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`neuralops.hub`), y potencialmente exportación a ONNX o TorchScript (no documentada). No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (33.096,7 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-spectraformer-attention-sst2` | ~110 M (base) + atención modular | No disponible (heredada de BERT-Base) | 76,26 % | MIT | Hugging Face (Hooshaai) |
| `bert-base-uncased` ajustado en SST-2 (profesor) | ~110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a estos dos modelos porque la información proporcionada no incluye otros clasificadores de sentimiento comparables con métricas verificadas. El modelo destilado queda 15,37 puntos por debajo del profesor BERT-Base en SST-2, lo que refleja el coste de la sustitución de atención y de la destilación en solo 201 pasos.

## Limitaciones y advertencias

- Exactitud moderada (76,26 % en SST-2): insuficiente para producción en tareas sensibles al sentimiento sin validación adicional.
- Solo inglés: no hay soporte multilingüe declarado.
- Tarea única: clasificación binaria de sentimiento; no genera texto ni resuelve otras tareas.
- Requiere `trust_remote_code=True` y la librería `neuralops` para cargar el código remoto `modeling_neuralops_bert.py`, lo que implica ejecutar código de terceros.
- Los pesos distribuidos son solo de atención y cabeza de clasificación; es necesario descargar `bert-base-uncased` para reconstruir el modelo completo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de dominio.
- Sesgos: no se documentan análisis de sesgo; al heredar el preentrenamiento de `bert-base-uncased`, arrastra los sesgos del corpus original.
- Licencia MIT: permite uso comercial, pero el código remoto y la dependencia de NeuralOps deben revisarse por separado.
- El autor aparece como `Hooshaai` en el Hub y como `tahamajs` en los ejemplos de código de la model card; conviene verificar la ruta correcta antes de integrarlo.
- No se documentan límites de longitud de contexto específicos para `spectraformer_attention`; se asume la ventana de BERT-Base (512 tokens).

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-spectraformer-attention-sst2
- Organización en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- GitHub de Hoosha AI: https://github.com/Hoosh (enlace truncado en la información disponible)
