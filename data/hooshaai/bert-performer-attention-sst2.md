# Hooshaai/bert-performer-attention-sst2

## Resumen

`Hooshaai/bert-performer-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `performer_attention` de la librería NeuralOps. El objetivo es reducir la complejidad computacional de la atención de O(N²) a una escala subcuadrática (O(N) o O(N log N) según el autor) manteniendo un rendimiento razonable en la tarea SST-2 del benchmark GLUE.

El modelo se ha destilado con el protocolo de destilación por representaciones en caché de NeuralOps, que evita mantener el modelo profesor en memoria durante el entrenamiento. El resultado es un clasificador binario de sentimiento (negativo/positivo) con una precisión del 79,01 % en la partición de validación de SST-2 (872 muestras), frente al 91,63 % del `bert-base-uncased` original. Es relevante como ejemplo reproducible de sustitución modular de atención en BERT y de serialización eficiente de pesos (solo los pesos de atención y la cabeza de clasificación, ~55 MB en FP16).

El repositorio pertenece a la organización Hooshaai, tiene licencia MIT, está etiquetado con `custom_code` y requiere `trust_remote_code=True` o la API de NeuralOps para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `performer_attention` (subcuadrática) en las 12 capas |
| Parametros totales | ~110 M (arquitectura base BERT-base); pesos serializados ~55 MB en FP16 (solo atención + cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base-uncased, sin dato explícito en la model card) |
| Tipos de cuantizacion | FP16 (formato de pesos publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) + código remoto (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parámetros) y reemplaza la atención softmax estándar por `performer_attention`, un mecanismo de atención lineal aproximada basado en kernels aleatorios que reduce el coste de O(N²) a O(N) o O(N log N) en función de la implementación. Los pesos base de BERT permanecen congelados y se inicializan automáticamente desde el checkpoint original; el repositorio solo almacena los parámetros de atención destilados y la cabeza de clasificación.

El entrenamiento se realizó con el protocolo de destilación por representaciones en caché de NeuralOps en dos etapas: alineación de subespacios ocultos (etapa 1) y KL de logits más entropía cruzada de la tarea (etapa 2). Se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB) durante 50,3 segundos, con 221 pasos de optimización, un throughput efectivo de 35 998,9 tokens/s y un pico de VRAM de 8 409 MB. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos cortos, en el dominio de reseñas de SST-2.
- Inferencia con atención subcuadrática, lo que en teoría permite procesar secuencias más largas con menor coste que la atención cuadrática estándar.
- Carga modular mediante la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) o mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es exclusivamente un clasificador de secuencias.
- Capacidad multilingüe limitada al inglés; no se documenta soporte para otros idiomas.

## Casos de uso

- Análisis de sentimiento de reseñas de productos en inglés: el modelo clasifica cada reseña como positiva o negativa; su tamaño reducido (~55 MB de pesos de atención) facilita el despliegue en entornos con recursos limitados.
- Filtrado de comentarios en pipelines de moderación: puede usarse como primera etapa para separar comentarios positivos de negativos antes de un análisis más profundo, aprovechando su bajo coste de inferencia.
- Clasificación de feedback de clientes en encuestas: integrado en un servicio de inferencia batch sobre textos cortos en inglés, con la ventaja de que la atención subcuadrática reduce el coste en secuencias largas.
- Benchmark de investigación sobre atención subcuadrática: sirve como referencia reproducible para comparar `performer_attention` frente a atención softmax en tareas GLUE.
- Destilación y sustitución modular de atención: el repositorio documenta el protocolo de destilación por representaciones en caché, útil como plantilla para sustituir mecanismos de atención en otros modelos BERT.
- Prototipado en entornos con poca VRAM: al cargar solo los pesos de atención (~55 MB) sobre el BERT base congelado, el modelo puede ejecutarse en GPUs de gama media o incluso en CPU para pruebas.

## Benchmarks y rendimiento

Evaluación en la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`performer_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Precisión GLUE SST-2 | 91,63 % | 75,11 % | 79,01 % | +3,90 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,5698 | Convergida |

Telemetría de entrenamiento (clúster Sharif HPC, RTX 3090 24 GB): duración 50,3 s, 221 pasos de optimización, throughput 35 998,9 tokens/s, pico de VRAM 8 409 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo (BERT-base con atención performer) requiere aproximadamente 0,5-1 GB en FP16 para secuencias cortas; los pesos serializados del repositorio ocupan ~55 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en FP16; el entrenamiento se realizó en una RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`neuralops.hub`), y potencialmente exportación a ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican datos de latencia de inferencia; el throughput de entrenamiento fue de 35 998,9 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-performer-attention-sst2` | ~110 M (55 MB serializados) | No disponible (heredado de BERT-base) | 79,01 % | MIT | Hugging Face (53 descargas) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| BERT-base fine-tuned en SST-2 (referencia estándar) | 110 M | 512 tokens | ~93-94 % (valores típicos publicados) | Apache 2.0 | Hugging Face |

El modelo destilado con `performer_attention` sacrifica aproximadamente 12,6 puntos de precisión frente al profesor BERT-base en SST-2 a cambio de una complejidad de atención subcuadrática y un tamaño de pesos mucho menor. No se dispone de comparativas con otros modelos de atención lineal (por ejemplo, Linformer o BigBird) en la información proporcionada.

## Limitaciones y advertencias

- Precisión notablemente inferior al profesor: 79,01 % frente a 91,63 % en SST-2, lo que limita su uso en producción donde se requiera alta exactitud.
- Entropía cruzada de validación elevada (0,5698 frente a 0,2428 del profesor), indicando menor calibración de las probabilidades.
- Entrenado exclusivamente en inglés y en el dominio de reseñas de SST-2; el rendimiento fuera de ese dominio no está documentado.
- Requiere `trust_remote_code=True` o la librería NeuralOps para cargarse, lo que implica ejecutar código remoto del autor.
- Solo apto para clasificación de secuencias; no soporta generación, agentes ni otras tareas.
- La atención `performer_attention` es una aproximación; su comportamiento en secuencias muy largas no está validado en la información disponible.
- Licencia MIT: permite uso comercial, pero el código remoto y la dependencia de NeuralOps deben revisarse antes de desplegar en producción.
- El repositorio tiene muy pocas descargas (53) y ningún "like", lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-performer-attention-sst2
- Organización Hooshaai en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hooshaai: https://github.com/Hooshaai
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigación: https://hooshaai.substack.com
- Modelo base: https://huggingface.co/bert-base-uncased
