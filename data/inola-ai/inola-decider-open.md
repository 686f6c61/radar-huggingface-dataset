# inola-ai/Inola-Decider-Open

## Resumen

Inola Decider Open es un modelo de decisión de pesos abiertos de 3,76 mil millones de parámetros, desarrollado por inola-ai y derivado de Qwen/Qwen3.5-4B. Su función no es generar texto, sino devolver probabilidades calibradas ante una pregunta tipada sobre un estado dado (un correo, un documento, un registro o una conversación) en un único pase hacia delante (*forward pass*).

Resuelve tres tipos de decisión: `noul` (sí/no), `choice` (selección entre 2 y 26 opciones con una correcta) y `score` (puntuación según una rúbrica ordenada de 1 a 10 niveles). Está pensado para enrutamiento, triaje, compuertas en pipelines, selección de opciones y puntuación basada en rúbricas, con ejecución local en una GPU de 16 GB.

La versión 1.8.4 introduce una nueva redacción del *prompt* (una línea de sistema por tipo de pregunta, niveles de rúbrica mostrados por posición y respuestas permitidas nombradas en la pregunta), requiere `typecastlm` 1.4 o superior y añade una calibración ajustada sobre filas reservadas de los datos de entrenamiento. En los 231 ítems públicos de JevBench alcanza una precisión de 0,870 ± 0,022, cifra cercana a la de Jev 1.14 y dentro del ruido de ese conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B con cabeza de clasificación (`score.weight`, una fila por etiqueta) en sustitución de la salida de generación de texto |
| Parametros totales | 3.759.694.784 (3,76 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en bf16, 7,5 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; compatible con `typecastlm`, `transformers` (`pipeline("text-classification")`) y vLLM (`--runner pooling --convert classify`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (Alibaba Cloud, Apache-2.0) y sustituye la salida de generación de texto por una cabeza de clasificación con una fila por etiqueta (`score.weight`). Las 39 primeras etiquetas son compartidas y las filas con formato `<kind>:<name>` corresponden a la cabeza específica de cada tipo de pregunta. El modelo devuelve probabilidades en un único pase hacia delante sobre el estado y la pregunta, sin decodificación autoregresiva.

El *prompt* es la plantilla de chat aplicada a los dos mensajes de `prompt.json` (línea de sistema y turno de usuario), con el *generation prompt* incluido, seguido del campo `tail` de `prompt.json` (`Answer:`), que la plantilla no escribe y debe añadirse en lectores sin el paquete. El archivo `prompt.json` contiene además la calibración: una temperatura por modo y un desplazamiento verdadero/falso para sí/no, ajustados sobre filas reservadas de los datos de entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La versión 1.6.0 de la misma familia obtuvo 0,861 ± 0,023 (NLL 0,390) sobre los mismos ítems, frente al 0,870 ± 0,022 y NLL 0,311 de la 1.8.4.

## Capacidades

- Clasificación binaria (`noul`): devuelve `p(yes)` ante una pregunta de sí o no.
- Clasificación por elección (`choice`): devuelve una probabilidad por opción con entre 2 y 26 candidatos y una única respuesta correcta.
- Puntuación con rúbrica (`score`): devuelve una probabilidad por nivel para rúbricas ordenadas de 1 a 10 niveles; una rúbrica más larga se rechaza en lugar de leerse.
- Decisión en un solo pase: no genera texto, por lo que no hay decodificación especulativa ni tokens de razonamiento; si la model card menciona etiquetas think, no se detalla su uso en la inferencia de decisión.
- Compatibilidad con vLLM (`--runner pooling --convert classify`, endpoint `/classify` con `"use_activation": false`) y con `transformers` mediante la tarea `text-classification` o la tarea `decision` registrada por `typecastlm.pipeline`.
- Lectura de la cabeza de clasificación para terceros mediante `head.json`, con dos grafías por etiqueta (se lee la más fuerte).
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.
- No se documenta soporte de tool calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Enrutamiento de correo y soporte: con `choice` sobre una lista de 2 a 26 colas o departamentos, el modelo devuelve la probabilidad de cada destino en un solo pase, lo que permite asignar tickets con umbrales de confianza y derivar a revisión humana los casos por debajo del umbral.
- Triaje de documentos: con `noul` sobre fragmentos de contratos, facturas o informes, se resuelven preguntas binarias del tipo "¿se ha pagado la factura?" sin coste de generación y con probabilidad calibrada.
- Compuertas en pipelines de datos: con `noul` o `choice`, el modelo actúa como filtro entre etapas (por ejemplo, aceptar, rechazar o marcar un registro antes de una transformación) y aprovecha que cada decisión es un único *forward pass* para mantener el rendimiento en lotes grandes.
- Selección de opciones en configuración: con `choice`, elegir entre variantes de parámetros, plantillas o rutas de procesamiento con una probabilidad por alternativa y umbral de aceptación configurable.
- Puntuación con rúbricas: con `score`, evaluar respuestas, resúmenes o borradores sobre rúbricas de 1 a 10 niveles, con la probabilidad por nivel útil para analizar la incertidumbre y calibrar revisiones.
- Análisis de registros (*logs*) en local: sobre una GPU de 16 GB, clasificar eventos y conversaciones en entornos con requisitos de confidencialidad, sin depender de APIs externas.
- Evaluación comparativa de decisiones: usar el modelo como referencia local frente a otros clasificadores o jueces en conjuntos propios, aprovechando la calibración incluida (ECE de 0,049 en el conjunto completo de JevBench).

## Benchmarks y rendimiento

Resultados de la versión 1.8.4 sobre los 231 ítems públicos de JevBench, con la calibración incluida en `prompt.json`:

| Tipo | Preguntas | Precision ± SE | NLL | ECE |
|---|---|---|---|---|
| `noul` | 74 | 0,865 ± 0,040 | 0,303 | 0,105 |
| `choice` | 139 | 0,878 ± 0,028 | 0,319 | 0,042 |
| `score` | 18 | 0,833 ± 0,088 | 0,287 | 0,129 |
| Todos | 231 | 0,870 ± 0,022 | 0,311 | 0,049 |

La precisión es la proporción de preguntas en las que la respuesta más probable es la correcta, con su error estándar binomial (una SE); NLL es la log-probabilidad negativa media de la respuesta correcta y ECE el error de calibración esperado de la confianza en la respuesta más probable (10 intervalos de igual anchura). La versión 1.6.0 obtuvo 0,861 ± 0,023 (NLL 0,390) en los mismos ítems. Los resultados de versiones anteriores sobre otros conjuntos no son aplicables a esta versión.

La model card indica que la precisión en los ítems públicos de JevBench es cercana a la de Jev 1.14, con intervalos de Wilson al 95 % solapados en todos los grupos; los 18 ítems de tipo `score` aportan poca información estadística. No hay resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo de clasificación de decisiones.

## Requisitos de hardware

- 7,5 GB en bf16 para los 3,76 B de parámetros; cabe en una GPU de 16 GB con margen para lotes, según la model card.
- GPU de 16 GB recomendada como configuración mínima documentada; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ), por lo que no se puede confirmar el despliegue en GPUs de consumo de 8 GB o menos.
- Opciones de despliegue: vLLM con `--runner pooling --convert classify` y endpoint `/classify` (`"use_activation": false`), `transformers` con `pipeline("decision")` o `pipeline("text-classification")`, `llama-server` con `--embeddings --pooling last` aplicando la cabeza a partir de `head.json`, y el paquete `typecastlm` (versión 1.4 o superior) con `Reader`.
- Latencia y throughput: no disponibles; cada respuesta es un único pase hacia delante, lo que evita el coste de decodificación, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Rendimiento en JevBench (231 items publicos) | Licencia |
|---|---|---|---|---|---|
| Inola Decider Open 1.8.4 | 3,76 B | no disponible | Decision tipada (`noul`, `choice`, `score`) | 0,870 ± 0,022 (NLL 0,311, ECE 0,049) | Apache-2.0 |
| Jev 1.14 | no disponible | no disponible | Decision tipada | Precisión cercana a la del modelo; intervalos de Wilson al 95 % solapados en todos los grupos | no disponible |
| Qwen/Qwen3.5-4B | ~4 B (base) | no disponible | Generacion de texto | No comparable (no es un modelo de decision) | Apache-2.0 |

No se dispone de parámetros, contexto, licencia ni resultados detallados de Jev 1.14 en la información proporcionada, más allá de la comparación gráfica de la model card.

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos; no se documenta rendimiento en otros idiomas.
- La calibración depende de `prompt.json`: eliminar o cambiar ese archivo, o usar una redacción distinta a la de entrenamiento (por ejemplo, la de `typecastlm` 1.6.0 con `typecastlm` anterior a 1.4), produce lecturas incorrectas del modelo.
- Una rúbrica de más de 10 niveles se rechaza en lugar de puntuarse; las preguntas `choice` admiten entre 2 y 26 opciones.
- La fila de veredicto `unsure` del formato de `typecastlm` se ignora en el modo `noul`, por lo que no hay clase de abstención explícita en binario.
- Las métricas de JevBench se han calculado sobre solo 231 ítems públicos, con 18 preguntas de tipo `score`; el autor advierte de que las diferencias con Jev 1.14 están dentro del ruido de ese conjunto.
- Los resultados de versiones anteriores sobre otros conjuntos no son aplicables a la 1.8.4.
- No se documentan sesgos, tasas de alucinación ni el contenido del dataset de entrenamiento.
- Restricciones de licencia: Apache-2.0, sin restricciones comerciales conocidas; se debe conservar el `NOTICE` y el `LICENSE`, ya que el modelo es una modificación de Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inola-ai/Inola-Decider-Open
- Repositorio de evaluación del arnés de benchmarks: https://github.com/inola-ai/model-evals
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paquete `typecastlm`: `pip install "typecastlm[local]>=1.4"`
- Conjunto de evaluación JevBench: se carga desde el repositorio de sus autores mediante el arnés de inola-ai/model-evals (enlace directo no disponible)
