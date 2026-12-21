# Hooshaai/bert-factorised-matrix-state-sst2

## Resumen

`Hooshaai/bert-factorised-matrix-state-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (110 M de parámetros), en el que las 12 capas de atención softmax cuadrática originales se sustituyen por el mecanismo `factorised_matrix_state` de la librería NeuralOps. El modelo se ha destilado y evaluado sobre la tarea SST-2 del benchmark GLUE, con un protocolo de destilación por representaciones en caché que evita mantener el profesor en memoria de GPU.

El objetivo del proyecto es demostrar que un mecanismo de atención subcuadrático (complejidad efectiva O(N) u O(N log N) frente a O(N²)) puede recuperar buena parte de la precisión de BERT-Base mediante destilación: la precisión en SST-2 pasa del 52,87 % del estudiante sin calibrar al 79,82 % tras la destilación, frente al 91,63 % del profesor original. El repositorio publica únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), no el modelo completo.

Es relevante como referencia reproducible de atención subcuadrática aplicada a una arquitectura transformer estándar, con código remoto (`trust_remote_code`) y licencia MIT, aunque su rendimiento queda lejos del profesor y el ecosistema (librería `neuralops`) es poco habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atención `factorised_matrix_state` en lugar de MHA softmax |
| Parametros totales | ~110 M (modelo base BERT-Base); pesos publicados de atención y cabeza: ~55 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) |
| Libreria / pipeline | `neuralops`; `text-classification` |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset | GLUE / SST-2 |
| Metricas declaradas | Accuracy |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parámetros) y reemplaza en todas las capas los bloques de atención softmax cuadrática por el mecanismo `factorised_matrix_state`, que según la documentación del autor reduce la complejidad operativa efectiva a O(N) u O(N log N). El resto de la arquitectura BERT (embeddings, feed-forward, normalización) se mantiene congelado y se inicializa desde el checkpoint original en tiempo de carga mediante un shim de código remoto (`modeling_neuralops_bert.py`).

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una primera etapa de alineamiento de estados ocultos en subespacio y una segunda etapa con pérdida KL sobre logits más entropía cruzada de la tarea. El profesor (`bert-base-uncased`) no se carga en GPU durante la destilación, ya que sus representaciones se cachean offline. La ejecución se realizó en una NVIDIA GeForce RTX 3090 de 24 GB, con 118 pasos de optimización, 49,0 s de entrenamiento, un throughput efectivo de 19 739,7 tokens/s y un pico de VRAM de 13 512 MB. El modelo base permanece congelado; solo se entrenan los parámetros de atención y la cabeza de clasificación.

## Capacidades

- Clasificación binaria de sentimiento en inglés (SST-2: 0 = negativo, 1 = positivo).
- Inferencia de secuencia completa mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Carga modular a través de la API `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- Atención subcuadrática que, en teoría, permite escalar a secuencias más largas que la atención cuadrática estándar, aunque no se documentan mediciones de latencia o memoria a contextos extendidos.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente discriminativo.
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo devuelve una etiqueta binaria por secuencia, adecuado para pipelines de clasificación por lotes donde el coste por token importa más que la precisión máxima.
- Moderación de comentarios en foros o redes: clasificación rápida de polaridad negativa como primera señal para encaminar contenido a revisión humana.
- Enrutado de tickets de soporte: usar la polaridad del texto para priorizar quejas frente a consultas neutras o positivas en un sistema de triaje.
- Investigación en atención subcuadrática: punto de partida reproducible para comparar `factorised_matrix_state` frente a MHA softmax en una tarea GLUE estándar con métricas publicadas.
- Destilación y experimentos de eficiencia: el protocolo de representaciones cacheadas permite reproducir el entrenamiento en una única GPU de 24 GB, útil para estudiar técnicas de compresión de transformers.
- Benchmarking de librerías de atención: integrar el checkpoint en pruebas comparativas de mecanismos de atención alternativos sobre SST-2.
- Filtrado de corpus en inglés: etiquetado automático de polaridad para seleccionar o descartar documentos en conjuntos de datos de entrenamiento.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 52,87 % | 79,82 % | +26,95 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,4853 | Convergida |

Telemetría de entrenamiento: 118 pasos, 49,0 s, 19 739,7 tokens/s, pico de 13 512 MB de VRAM en RTX 3090.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ocupa ~440 MB; en FP16 ~220 MB. Los pesos descargados son ~55 MB, pero al cargar se instancia BERT-Base completo.
- Cabe en cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090), así como en CPU.
- GPU recomendadas para entrenamiento o destilación: la documentación cita una RTX 3090 de 24 GB con un pico de 13,5 GB; no se han probado configuraciones menores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y la librería `neuralops`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (los pesos son un shim de atención sobre BERT-Base, no un checkpoint estándar).
- Latencia y throughput: no se han publicado mediciones de inferencia; el throughput de 19 739,7 tokens/s corresponde al entrenamiento, no a producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-factorised-matrix-state-sst2` | ~110 M (base BERT) | No disponible (heredado 512) | 79,82 % | MIT | HF Hub, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | HF Hub, estándar |
| DistilBERT-base-uncased-finetuned-sst-2 | 66 M | 512 | ~91 % (referencia pública) | Apache 2.0 | HF Hub, estándar |

El modelo destilado queda 11,8 puntos por debajo del profesor BERT-Base en la misma tarea y no ofrece ventajas documentadas de tamaño frente a DistilBERT, que es más pequeño y mantiene precisión cercana al profesor. Su interés es experimental (mecanismo de atención subcuadrático), no de producción.

## Limitaciones y advertencias

- Precisión muy inferior al profesor (79,82 % frente a 91,63 % en SST-2); no es adecuado para aplicaciones donde se requiera alta exactitud.
- Solo inglés y solo clasificación binaria de sentimiento; no generaliza a otras tareas sin reentrenamiento.
- Requiere `trust_remote_code=True` y la librería `neuralops`, lo que implica ejecutar código de terceros y depender de un ecosistema poco extendido.
- Los pesos publicados son parciales (~55 MB de atención y cabeza); la carga reconstruye BERT-Base desde el Hub, por lo que la reproducibilidad depende de que `bert-base-uncased` siga disponible.
- No se documentan sesgos, riesgos de alucinación ni evaluaciones de robustez; al ser un clasificador, el riesgo principal es la clasificación errónea sistemática en dominios distintos de SST-2.
- Licencia MIT permisiva para uso comercial, pero sin garantías ni soporte del autor.
- No se han publicado mediciones de latencia, throughput de inferencia ni comportamiento con secuencias largas, pese a la motivación subcuadrática.
- El repositorio tiene muy pocas descargas (49) y cero likes en el momento de la consulta; no hay validación independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-factorised-matrix-state-sst2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Perfil GitHub del autor: https://github.com/Hooshaai
