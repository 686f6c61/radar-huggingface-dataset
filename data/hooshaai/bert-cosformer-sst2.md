# Hooshaai/bert-cosformer-sst2

## Resumen

`Hooshaai/bert-cosformer-sst2` es un checkpoint de clasificación de sentimiento binario (tarea SST-2 del benchmark GLUE) construido sobre `bert-base-uncased` (110 millones de parámetros) en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `cosformer`, de complejidad subcuadrática O(N) o O(N log N). Lo desarrolla Hooshaai (Mohammad Taha Majlesi) dentro de la librería NeuralOps, un "zoo" de atenciones subcuadráticas para BERT.

El modelo se ha destilado con el protocolo NeuralOps Cached Representation Distillation, que alinea representaciones offline sin asignar VRAM al modelo profesor, y se ha entrenado en una única NVIDIA GeForce RTX 3090 de 24 GB. El resultado es un clasificador que alcanza un 91,51 % de accuracy en la partición de validación de SST-2 (872 muestras), apenas 0,11 puntos por debajo del profesor `bert-base-uncased` (91,63 %).

Su relevancia práctica es doble: por un lado, demuestra que la sustitución de atención cuadrática por `cosformer` con destilación mantiene la calidad de clasificación; por otro, emplea una serialización modular "attention-only" en FP16 de unos 55 MB, que reconstruye los pesos base congelados de BERT en tiempo de carga en lugar de redistribuirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `cosformer` (subcuadrática) en las 12 capas |
| Parametros totales | ~110 M (base BERT-base) + cabeza de clasificación; el repo solo almacena los pesos de atención y la cabeza |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, típicamente 512 tokens, no especificado en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB); requiere `trust_remote_code=True` y reconstruye la base desde `bert-base-uncased` |
| Libreria | `neuralops` |
| Pipeline | `text-classification` |
| Tamano del repo | 0,5 GB |
| Dataset | GLUE / SST-2 |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención softmax estándar por `cosformer`, un mecanismo de atención lineal que aplica una transformación coseno a las consultas y claves para aproximar la softmax con complejidad O(N) o O(N log N) en lugar de O(N²). El resto de la arquitectura (embeddings, capas feed-forward, normalización y cabeza de secuencia) se mantiene según el diseño original de BERT-base.

El entrenamiento se realizó con el protocolo NeuralOps Cached Representation Distillation en dos etapas: primero una alineación de subespacios ocultos y después una combinación de KL sobre logits y entropía cruzada de la tarea. Según la model card, el proceso completo duró 47,9 segundos, con 144 pasos de optimización, un throughput efectivo de 24.617,9 tokens/s y un pico de VRAM de 13.512 MB en una RTX 3090. No se detalla el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de GLUE/SST-2.

La serialización es deliberadamente modular: el repositorio solo contiene `attention_weights.safetensors` (unos 55 MB en FP16) con los pesos de atención entrenados y la cabeza de clasificación; el shim de código remoto (`modeling_neuralops_bert.py`) inicializa los pesos congelados de `bert-base-uncased` y aplica encima los parámetros destilados.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, salida de 2 clases.
- Razonamiento de comprensión de lenguaje acotado a la tarea SST-2 (no es un modelo generativo).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- Atención subcuadrática `cosformer`, relevante para secuencias largas aunque el checkpoint está especializado en clasificación de frases.
- Carga modular vía `neuralops.hub` (`load_pretrained_bert`, `load_surgeried_model`) o vía `transformers` con `trust_remote_code=True`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria por secuencia; su accuracy del 91,51 % en SST-2 lo hace adecuado para clasificación de opiniones a gran escala con coste de inferencia bajo.
- Moderación de contenido basada en polaridad: filtrado rápido de mensajes negativos en foros o redes, aprovechando la atención lineal para procesar lotes grandes en GPU de gama media.
- Enrutamiento de tickets de soporte: clasificar el tono del cliente (positivo/negativo) antes de asignar a un agente humano o a un flujo automatizado.
- Monitorización de marca en redes sociales: puntuar menciones en inglés en tiempo casi real con un modelo de 110 M que cabe en cualquier GPU consumer.
- Investigación en atenciones subcuadráticas: punto de partida reproducible para comparar `cosformer` frente a softmax en tareas GLUE, con pesos de solo 55 MB y código de carga modular.
- Destilación y experimentos de eficiencia: servir como estudiante preentrenado para nuevas tareas de clasificación o para estudiar el protocolo NeuralOps de destilación con representaciones cacheadas.
- Pipeline de evaluación de benchmarks: integrar el checkpoint en suites que midan degradación de accuracy al cambiar el mecanismo de atención (delta documentado de -0,11 % frente al profesor).

## Benchmarks y rendimiento

Evaluación publicada en la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`cosformer`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,63 % | 91,51 % | -0,11 % |
| Entropia cruzada de validacion | 0,2428 | No calibrado | 0,3044 | Convergido |

Telemetría de entrenamiento (RTX 3090 24 GB): 47,9 s, 144 pasos, 24.617,9 tokens/s, pico de VRAM 13.512 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo descarga ~55 MB de pesos de atención, pero al reconstruir la base BERT-base (110 M parámetros) el modelo completo ocupa del orden de 0,4-0,5 GB en FP32 y ~220 MB en FP16. En la práctica, menos de 1 GB de VRAM para inferencia en FP32 con batch pequeño.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM es suficiente; se ha entrenado en RTX 3090 (24 GB), pero la inferencia cabe en GTX 1650, RTX 3050, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API `neuralops.hub` (`load_pretrained_bert`, `load_surgeried_model`). No se documentan exportaciones a GGUF, ONNX, vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles para inferencia; el único dato de throughput es de entrenamiento (24.617,9 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-cosformer-sst2` | ~110 M | No disponible (base BERT, ~512) | 91,51 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92-93 % (referencia pública) | Apache 2.0 | Hugging Face, estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia pública) | Apache 2.0 | Hugging Face, estándar |

La ventaja del modelo frente a los BERT-base SST-2 estándar es el uso de atención `cosformer` subcuadrática y la serialización compacta (55 MB); la desventaja es que exige `trust_remote_code` y la librería `neuralops`, y su accuracy es ligeramente inferior al profesor.

## Limitaciones y advertencias

- Solo clasificación binaria de sentimiento en inglés; no es un modelo generativo ni multilingüe.
- Riesgo de alucinación no aplica como tal, pero sí de clasificaciones erróneas en dominios distintos a SST-2 (reseñas de películas); no hay evaluación fuera de dominio.
- El modelo requiere `trust_remote_code=True` y ejecuta código remoto (`modeling_neuralops_bert.py`) que reconstruye pesos base desde `bert-base-uncased`; conviene auditar ese código antes de producción.
- Dependencia de la librería `neuralops` para algunas rutas de carga; no se documentan exportaciones estándar (GGUF, ONNX) ni soporte en servidores de inferencia habituales (vLLM, TGI).
- La model card mezcla identificadores (`tahamajs/bert-cosformer-sst2` en ejemplos frente a `Hooshaai/bert-cosformer-sst2` en el repo), lo que puede provocar errores de carga si se copian los snippets sin ajustar el ID.
- No se documenta la longitud máxima de contexto efectiva con `cosformer` ni el comportamiento con secuencias largas; las métricas publicadas son solo para frases cortas de SST-2.
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0; conviene verificar el cumplimiento de ambas.
- El checkpoint tiene 49 descargas y 0 likes en el momento de la consulta: es un modelo de investigación con poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-cosformer-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
