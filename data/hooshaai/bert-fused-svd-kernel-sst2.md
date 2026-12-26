# Hooshaai/bert-fused-svd-kernel-sst2

## Resumen

`Hooshaai/bert-fused-svd-kernel-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased` (110 M de parámetros), en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `fused_svd_kernel` de la librería NeuralOps. El objetivo declarado es reducir la complejidad operativa de la atención de O(N²) a O(N) o O(N log N) manteniendo la precisión de la tarea GLUE SST-2.

El modelo se ha entrenado y evaluado con el protocolo de destilación por representaciones en caché de NeuralOps sobre una única NVIDIA RTX 3090 de 24 GB: 276 pasos de optimización en 50,3 segundos a 44 992,8 tokens/s, con un pico de VRAM de 13 512 MB. La precisión reportada en la partición de validación de SST-2 (872 muestras binarias) es del 90,71 %, frente al 91,63 % del profesor `bert-base-uncased` y el 69,84 % del estudiante antes de destilación.

Su relevancia práctica es acotada pero interesante: no publica pesos completos, sino un fichero `attention_weights.safetensors` en FP16 de unos 55 MB con los pesos de atención y la cabeza de clasificación, que el código remoto combina con los pesos congelados de `bert-base-uncased`. El repositorio tiene 40 descargas, 0 likes y 0,5 GB de tamaño total, y se publicó en noviembre de 2026 con actualización en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (12 capas) con atención `fused_svd_kernel` en lugar de softmax cuadrática |
| Parametros totales | No disponible de forma explícita; el modelo base es `bert-base-uncased` (110 M) y el repo pesa 0,5 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-base usa 512 tokens) |
| Tipos de cuantizacion | Pesos de atención serializados en FP16; no se documentan otras cuantizaciones (GGUF, INT8, etc.) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB, solo atención y cabeza de clasificación) más pesos congelados de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y sustituye en sus 12 capas la atención multi-cabeza estándar por `fused_svd_kernel`, un mecanismo de atención subcuadrática que la model card describe con complejidad efectiva O(N) u O(N log N). La serialización es modular: solo se almacenan los parámetros de atención entrenados y la cabeza de clasificación en `attention_weights.safetensors` (FP16, aproximadamente 55 MB), mientras que el código remoto (`modeling_neuralops_bert.py`) inicializa los pesos congelados del BERT base y aplica los parámetros destilados en tiempo de carga. La librería declarada es `neuralops`, con `trust_remote_code=True` requerido en Transformers.

El entrenamiento emplea el protocolo de destilación en dos etapas de NeuralOps ("Cached Representation Distillation"): primero alineación de subespacios ocultos y después KL sobre logits más entropía cruzada de la tarea, sin asignar VRAM al modelo profesor gracias a la caché offline de representaciones. El proceso se ejecutó en un clúster HPC (Sharif HPC Cluster) sobre una RTX 3090 de 24 GB, con 276 pasos totales, 50,3 segundos de duración, 44 992,8 tokens/s y un pico de 13 512 MB de VRAM. No se documentan el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre el conjunto GLUE SST-2.
- Sustitución de atención cuadrática por un mecanismo subcuadrático (`fused_svd_kernel`) en las 12 capas.
- Carga modular de pesos de atención sobre el BERT base congelado, sin duplicar el modelo completo.
- Uso mediante `AutoModelForSequenceClassification` con `trust_remote_code=True` y mediante la API de alto nivel `load_pretrained_bert` de NeuralOps.
- No se documenta soporte de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio, modo pensamiento ni generación de texto libre.

## Casos de uso

- Clasificación de reseñas de producto o comentarios de usuario en inglés: el modelo recibe una frase o párrafo y devuelve una etiqueta positiva o negativa; es adecuado porque la cabeza de clasificación está entrenada específicamente sobre SST-2 y reporta el 90,71 % de precisión en validación.
- Moderación ligera de tono en foros o comentarios: se puede desplegar como clasificador binario de polaridad en un pipeline de filtrado previo, aprovechando su tamaño de descarga reducido (~55 MB de pesos de atención más el BERT base).
- Integración en pipelines de análisis de opiniones a escala: el mecanismo `fused_svd_kernel` está pensado para reducir el coste O(N²) de la atención, lo que permite procesar lotes más largos en GPU con menos memoria de atención que un BERT estándar.
- Investigación en atención subcuadrática y destilación: el repo sirve como punto de partida reproducible para comparar `fused_svd_kernel` con la atención softmax de `bert-base-uncased` sobre GLUE SST-2, con las métricas de destilación publicadas (90,71 % frente a 91,63 % del profesor).
- Banco de pruebas de carga modular de pesos: útil para validar flujos que reconstruyen un modelo base y superponen únicamente adaptadores de atención, un patrón habitual en entornos con presupuesto de almacenamiento o de ancho de banda limitado.
- Clasificación de sentimiento en entornos con una sola GPU de gama alta para consumidor: el entrenamiento completo se ejecutó en una RTX 3090 de 24 GB con 13 512 MB de pico, lo que indica que inferencia y ajustes ligeros caben en hardware de consumo.

## Benchmarks y rendimiento

Evaluación declarada en la model card sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metric | Profesor (`bert-base-uncased`) | Estudiante antes de destilación | Modelo destilado | Delta |
|---|---|---|---|---|
| GLUE SST-2 Accuracy | 91,63 % | 69,84 % | 90,71 % | +20,87 % |
| Validation Cross-Entropy | 0,2428 | No calibrada | 0,3001 | Convergida |

Telemetría de entrenamiento (clúster HPC, RTX 3090 de 24 GB): 50,3 s de duración, 276 pasos de optimización, 44 992,8 tokens/s efectivos y 13 512 MB de pico de VRAM, con cero asignación de VRAM para el profesor mediante caché offline de representaciones.

No se han publicado otros resultados de benchmarks (MMLU, GLUE completo, tareas generativas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con los pesos de atención en FP16 (~55 MB) más los pesos congelados de `bert-base-uncased` en FP16, la huella de pesos es del orden de 0,3-0,4 GB; la VRAM total dependerá de la longitud de secuencia y del batch.
- GPU recomendadas: la model card acredita ejecución de entrenamiento y destilación en una NVIDIA GeForce RTX 3090 de 24 GB (13 512 MB de pico).
- Encaje en GPU de consumo: sí, previsiblemente en GPUs de consumo con al menos 8-12 GB para inferencia con lotes moderados; no se publican mediciones específicas en RTX 4090, RTX 3080 u otras.
- Opciones de despliegue: no se documentan en detalle. El modelo declara `library_name: neuralops` y requiere `trust_remote_code=True` en Transformers; el código remoto (`modeling_neuralops_bert.py`) es necesario para reconstruir el modelo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF la vía sería Transformers o la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- Latencia y throughput: no disponibles para inferencia. Durante el entrenamiento se reportaron 44 992,8 tokens/s efectivos en una RTX 3090 dentro del protocolo de destilación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 Accuracy (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-fused-svd-kernel-sst2` | Base 110 M; pesos de atención ~55 MB | No disponible (base: 512 tokens) | 90,71 % | MIT | Hugging Face, repo 0,5 GB, requiere `trust_remote_code` |
| `bert-base-uncased` (profesor, fine-tuning SST-2) | 110 M | 512 tokens | 91,63 % (dato de la model card) | Apache 2.0 (licencia del modelo base original) | Hugging Face |
| `bert-base-uncased` sin fine-tuning | 110 M | 512 tokens | No disponible | Apache 2.0 | Hugging Face |
| Atención softmax estándar frente a `fused_svd_kernel` | Mismos parámetros del base | Mismo límite de 512 | Diferencia de 0,92 puntos porcentuales | MIT | Mismo repo |

La comparación disponible se limita al propio profesor y a las variantes de atención dentro del mismo BERT-base; no se documentan otros modelos destilados de la categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo. Al derivar de `bert-base-uncased` y de reseñas de SST-2, el modelo hereda los dominios y las sesgos del corpus original, pero no hay mediciones publicadas.
- Riesgo de alucinación: el modelo es un clasificador binario de dos etiquetas; no genera texto libre, por lo que la alucinación generativa no aplica, aunque sí puede producir etiquetas erróneas en entradas fuera de distribución.
- Limitaciones de contexto e idioma: solo inglés. La longitud de contexto no se especifica; el modelo base BERT-base soporta 512 tokens y no hay evidencia de que el mecanismo `fused_svd_kernel` amplíe ese límite.
- Restricciones de licencia: el repo se declara MIT, pero los pesos base provienen de `bert-base-uncased` (licencia Apache 2.0) y se reconstruyen en tiempo de carga; conviene revisar ambos términos en uso comercial.
- Caveats de producción: los pesos almacenados no son un modelo completo, solo atención más cabeza de clasificación en FP16; requieren el código remoto (`trust_remote_code=True`) y la descarga del BERT base, lo que añade dependencias no triviales. No hay pesos GGUF ni compatibilidad declarada con motores de inferencia estándar como vLLM, TGI, llama.cpp u Ollama.
- Repositorio con escasa validación externa: 40 descargas, 0 likes, una sola referencia de evaluación sobre 872 muestras de validación de SST-2 y sin barrido de hiperparámetros, ablaciones ni datos de latencia en inferencia.
- La model card cita identificadores de org (`tahamajs`) distintos del ID del repo (`Hooshaai`); los ejemplos de código pueden no resolver directamente con el identificador actual si no se ajusta a la organización correspondiente.
- La evaluación de cross-entropy post-destilación (0,3001) es peor que la del profesor (0,2428), por lo que la calibración de probabilidades del modelo destilado no es equivalente a la del profesor aunque la precisión se acerque.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-fused-svd-kernel-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia en GitHub: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com
