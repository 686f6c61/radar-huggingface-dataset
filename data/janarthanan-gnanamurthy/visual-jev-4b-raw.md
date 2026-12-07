# Janarthanan-Gnanamurthy/visual-jev-4b-raw

## Resumen

visual-jev-4b-raw es un adaptador LoRA sobre el modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicado por Janarthanan-Gnanamurthy como reproducción independiente (seed 0) del adaptador Visual Jev con supervisión sobre la respuesta, cuyo release original es guanxuyu/visual-jev-4b-answer-sft. El modelo resuelve una tarea concreta: responder preguntas visuales de opción múltiple leyendo la distribución de probabilidad sobre las opciones directamente desde la cabeza del modelo de lenguaje del backbone, en la posición de la etiqueta "Answer:", sin añadir una cabeza de decisión adicional.

El adaptador congela la torre de visión y entrena únicamente deltas de bajo rango sobre las proyecciones de atención y MLP del backbone lingüístico. La relevancia de esta ficha es doble: por un lado, documenta una reproducción reproducible de un resultado académico (paper Visual Jev, arXiv 2609.25845); por otro, cuantifica con precisión dónde gana y dónde no gana el adaptador respecto al backbone sin tocar, algo poco habitual en adaptadores de este tipo.

El tamaño efectivo del modelo es el del backbone Qwen3-VL-4B-Instruct (4B parámetros) más los deltas LoRA (r=16), con un repositorio de solo 0,1 GB porque únicamente almacena los pesos de bajo rango. La licencia es Apache-2.0, igual que el backbone y el código de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3-VL-4B-Instruct; torre de visión congelada |
| Parametros totales | 4B en el backbone; el adaptador almacena solo deltas de bajo rango (r=16, alpha=32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del backbone Qwen3-VL-4B-Instruct) |
| Tipos de cuantizacion | no disponible; entrenado y evaluado en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-4B-Instruct, un modelo vision-language transformer con torre visual y backbone de lenguaje. La innovación metodológica de Visual Jev no está en la arquitectura sino en el readout: la respuesta se obtiene como una distribución de probabilidad de siguiente token sobre el vocabulario completo, restringida a las opciones suministradas, en la posición de la etiqueta "Answer:". No hay cabeza de clasificación separada ni pooling adicional; se reutiliza la cabeza LM del backbone.

El entrenamiento usa entropía cruzada de siguiente token sobre vocabulario completo en la posición de readout (denominada a2), con datos de las preguntas de entrenamiento balanceadas de GQA (K en {2, 4}) más 9.000 afirmaciones de entrenamiento de SNLI-VE. Se ejecutaron 3.000 pasos con batch size 8, AdamW con lr 1e-4 (lr de cabeza 1e-3), 100 pasos de warmup, decaimiento coseno y grad clip 1.0. La configuración LoRA es r=16, alpha=32, dropout 0.05, aplicada a q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj; la torre de visión queda excluida mediante exclude_modules: .*visual.*. Precisión bfloat16 con gradient checkpointing. Todo el entrenamiento cupo en una única NVIDIA L4 con pico de 14,3 GB, en 3 horas y 14 minutos (3,88 s/paso), con seed 0.

## Capacidades

- Respuesta a preguntas visuales (VQA) de opción múltiple: selecciona entre opciones suministradas leyendo la probabilidad del token de respuesta en la posición "Answer:".
- Razonamiento sobre imágenes en tareas de composición escénica (GQA) y de inferencia visual-lingüística (SNLI-VE), las dos familias presentes en entrenamiento.
- Lectura de texto en imagen en el régimen evaluado (TextVQA con K=8), aunque sin mejora respecto al backbone.
- Conteo visual simple (TallyQA short), aunque el adaptador no aporta ganancia en este conjunto.
- Hereda del backbone Qwen3-VL-4B-Instruct las capacidades multimodales generales del modelo base (generación image-text-to-text), si bien la evaluación publicada se limita al protocolo de opción múltiple de Visual Jev.
- No incluye cabeza de decisión adicional ni modo de generación libre específico: la evaluación con prompt de generación libre mide un setup distinto según el autor.

## Casos de uso

- Clasificación visual de opción múltiple en pipelines de anotación: el adaptador permite puntuar cada opción candidata con una probabilidad calibrada en la posición de readout, lo que facilita umbrales y abstención en herramientas de etiquetado semiautomático.
- Verificación de implicación visual-lingüística (SNLI-VE): útil para filtrar pares imagen-texto en la construcción de datasets, donde el adaptador sube de 0,638 a 0,803 respecto al backbone sin tocar, una mejora de 16,5 puntos.
- Respuesta a preguntas sobre escenas compuestas (GQA): para asistentes de accesibilidad o descripción de imágenes donde la pregunta viene con un conjunto cerrado de respuestas, el adaptador mejora de 0,881 a 0,912.
- Evaluación comparativa de adaptadores: al ser una reproducción seed 0 con métricas contra el backbone y contra el paper, sirve como referencia reproducible en estudios de ablación de LoRA sobre modelos vision-language.
- Prototipado de bajo coste en hardware modesto: entrenado en una L4 con 14,3 GB de pico y desplegable como adaptador PEFT sobre el backbone, encaja en equipos de investigación con una sola GPU consumer o de gama de entrada para experimentos de VQA.
- Investigación sobre readout sin cabeza extra: útil para estudiar si reutilizar la cabeza LM del backbone basta para tareas de decisión, comparando con arquitecturas que añaden clasificadores dedicados.

## Benchmarks y rendimiento

Resultados publicados en la model card (una ejecución, seed 0, contra el backbone sin tocar y contra las cifras del paper):

| Benchmark | Preguntas | Base Qwen3-VL-4B | Este adaptador | Paper base | Paper answer-supervised |
|---|---:|---:|---:|---:|---:|
| GQA val | 6.138 | 0,881 | 0,912 | 0,879 | 0,916 |
| SNLI-VE | 2.000 | 0,638 | 0,803 | 0,629 | 0,808 |
| TextVQA, K=8 | 2.500 | 0,974 | 0,971 | 0,974 | 0,975 |
| TallyQA short | 498 | 0,353 | 0,349 | 0,340 | 0,345 |

La ganancia se concentra en GQA y SNLI-VE, las familias presentes en entrenamiento. TextVQA se mantiene en el techo y TallyQA short queda plano, sin mejora.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de 4B en bfloat16 requiere aproximadamente 8-9 GB solo para pesos, más activaciones y caché; el adaptador añade un coste marginal (repositorio de 0,1 GB). El pico de entrenamiento reportado fue de 14,3 GB en una L4.
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), A100, H100 para despliegue de mayor throughput; RTX 4090 (24 GB) suficiente para inferencia en bfloat16.
- Cabe en GPU consumer: sí, en RTX 4090 y previsiblemente en GPUs de 16 GB con cuantización del backbone, aunque no se documentan cuantizaciones del adaptador en la información disponible.
- Opciones de despliegue: transformers con PEFT (PeftModel.from_pretrained), tal como muestra la model card; vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput: no disponibles; el único dato temporal es el de entrenamiento (3,88 s/paso en una L4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GQA val | SNLI-VE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| visual-jev-4b-raw (este) | 4B + LoRA r=16 | no disponible | 0,912 | 0,803 | Apache-2.0 | Hugging Face |
| guanxuyu/visual-jev-4b-answer-sft (original) | 4B + LoRA | no disponible | 0,916 (paper) | 0,808 (paper) | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (backbone) | 4B | no disponible | 0,881 | 0,638 | Apache-2.0 | Hugging Face |

La comparativa se limita a estas tres referencias porque la información proporcionada no incluye otros adaptadores o modelos de la misma categoría con métricas en los mismos benchmarks.

## Limitaciones y advertencias

- La mejora es específica de las familias de datos de entrenamiento (GQA y SNLI-VE); en TextVQA y TallyQA short el adaptador no supera al backbone e incluso baja ligeramente (0,971 frente a 0,974 y 0,349 frente a 0,353).
- Los resultados provienen de una única ejecución con seed 0; no se reportan intervalos de confianza ni varianza entre semillas.
- El protocolo de evaluación exige el prompt layout de Visual Jev y un readout de un solo token sobre las opciones suministradas; un prompt de generación libre mide un setup distinto y no está validado.
- Riesgo de alucinación: al reutilizar la cabeza LM del backbone, el adaptador hereda los sesgos y errores del modelo base; el readout restringido a opciones mitiga pero no elimina respuestas mal calibradas.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del backbone Qwen3-VL-4B-Instruct.
- Idiomas soportados: no disponibles en la información proporcionada.
- Restricciones de licencia: el adaptador es Apache-2.0, pero los datos de entrenamiento derivan de GQA y SNLI-VE; SNLI-VE se construye sobre Flickr30k, con licencia solo para investigación no comercial, por lo que el uso comercial del adaptador requiere revisar los términos de esos datasets.
- El repositorio no incluye imágenes ni datos; solo almacena deltas de pesos de bajo rango.
- No hay datos publicados de latencia, throughput ni comportamiento con cuantización en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Janarthanan-Gnanamurthy/visual-jev-4b-raw
- Release original del adaptador: https://huggingface.co/guanxuyu/visual-jev-4b-answer-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio Visual Jev: https://github.com/guanxuyu-sv/Visual-Jev
- Paper Visual Jev: https://arxiv.org/abs/2609.25845
