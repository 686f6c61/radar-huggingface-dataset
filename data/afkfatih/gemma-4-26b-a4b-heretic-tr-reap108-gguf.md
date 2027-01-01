# afkfatih/gemma-4-26B-A4B-heretic-TR-REAP108-GGUF

## Resumen

Gemma 4 26B-A4B Heretic TR · REAP108 es una variante podada por expertos del modelo Gemma 4 26B-A4B de Google, publicada por el usuario afkfatih en formato GGUF. Se trata de un modelo MoE (mixture of experts) en el que cada capa mantiene 108 de sus 128 expertos originales y activa 8 por token, lo que reduce el fichero de pesos de 14,25 GB a 12,24 GB (un 14 % menos) sin reentrenamiento posterior. El modelo base empleado es la versión "heretic" (abliterated, con menor tendencia a rechazar peticiones) de SC117, derivada a su vez del Gemma 4 26B-A4B-it QAT de Google.

La poda se ha orientado al turco: se eliminaron los 20 expertos por capa menos útiles para ese idioma, seleccionando 108 como el punto de corte antes de que aparezcan pérdidas estadísticamente significativas (el autor mide p=0,035 al bajar a 104 expertos). Según la model card, el rendimiento en TurkishMMLU (73,8 % frente a 73,6 %) y Belebele turco (89,0 % frente a 88,8 %) se mantiene respecto al modelo sin podar.

Su relevancia práctica es acotada pero concreta: ofrece un Gemma 4 MoE en GGUF de 12,24 GB, apto para llama.cpp y con soporte de modo de razonamiento, orientado a despliegues en turco e inglés donde el ahorro de memoria y de tamaño de fichero importa más que la velocidad de inferencia (que no mejora con la poda). El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) podado; 108 de 128 expertos por capa, 8 activos por token |
| Parámetros totales | 21.663.016.646 (según metadatos del Hub para los pesos completos) |
| Parámetros activos | No disponible de forma explícita; 8 expertos activos por token según la model card |
| Longitud de contexto | No disponible (el ejemplo de servidor de llama.cpp usa `-c 8192`) |
| Tipos de cuantización | GGUF Q4_0 (único fichero publicado) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del repositorio: tamaño total 12,2 GB, un único fichero `gemma-4-26B-A4B-it-qat-heretic-TR-REAP108-Q4_0.gguf` de 12,24 GB con SHA-256 `bbbbcafcca4ab5a58962082fb29635dd7aea42361435fd1485bbe2764b7f1e2d`. Pipeline: text-generation; librería: gguf.

## Arquitectura y entrenamiento

El modelo es un transformer con capas MoE: cada capa contiene 128 expertos en el modelo original y activa 8 por token. Esta variante aplica una poda estructurada por expertos (REAP) que elimina 20 expertos por capa, dejando 108, seleccionados como los menos relevantes para turco. No hay fine-tuning tras la poda: el autor indica explícitamente que no se realizó ajuste adicional. El modelo parte de la versión QAT (quantization-aware training) de Gemma 4 26B-A4B-it de Google, pasada por una ablación ("heretic") que reduce la tendencia a rechazar peticiones, y después cuantizada a Q4_0 en GGUF.

La elección de 108 expertos se justifica con un barrido medido sobre TurkishMMLU (450 preguntas): 128 expertos dan 73,6 %, 112 expertos 73,6 %, 108 expertos 73,8 %, 104 expertos 71,1 % (p=0,035) y 96 expertos 70,4 % (p=0,029). El autor advierte que, al haberse comparado todos los niveles con el mismo conjunto de 450 preguntas, la puntuación del nivel elegido puede estar algo optimista. En cuanto a entrenamiento, no se dispone de datos sobre tokens, composición del dataset ni si el modelo original usó RLHF/DPO: no disponible en la información proporcionada. Sí se documenta el modo de razonamiento (etiquetas think y parámetro `reasoning_budget`) heredado de la arquitectura Gemma 4.

## Capacidades

- Generación de texto conversacional en turco e inglés, con plantilla de chat Jinja (`--jinja` en llama.cpp).
- Modo de razonamiento (etiquetas think) activable mediante `enable_thinking` y acotable con `reasoning_budget`; el autor recomienda temperatura 1.0 en este modo para evitar bucles.
- Razonamiento en turco: 66,7 % en un conjunto de 150 preguntas de razonamiento (frente a 68,7 % del base sin podar y 73,3 % del Gemma 4 original, sin diferencia estadísticamente demostrada).
- Matemáticas y lógica: 59/100 en matemáticas y 41/50 en lógica según las pruebas del autor.
- Soporte de tool calling / function calling: 12 de 12 escenarios superados en las pruebas del autor.
- Conversación multiturno: 9 de 9 comprobaciones superadas.
- Conocimiento general: MMLU en inglés 77,8 % (500 preguntas), TurkishMMLU 73,8 % (450 preguntas), Belebele turco 89,0 % (400 preguntas).
- Capacidades de visión, audio o generación de código: no evaluadas en esta variante según la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en llama.cpp.

## Casos de uso

- Atención al cliente en turco: el modelo mantiene conversaciones multiturno (9/9 en la comprobación del autor) y alcanza un 89,0 % en Belebele turco, lo que lo hace adecuado para asistentes de soporte en ese idioma con un despliegue autocontenido de 12,24 GB.
- Asistentes con tool calling en flujos de negocio: al superar 12 de 12 escenarios de llamada a herramientas, puede integrarse en agentes que consulten APIs o bases de datos internas mediante el servidor compatible con OpenAI de llama.cpp (`/v1/chat/completions`).
- Generación de planes y borradores en turco: el ejemplo de la model card (plan de dos días para Capadocia) ilustra el uso en contenido turístico, educativo o editorial en turco, donde el modelo mantiene el rendimiento del base sin podar.
- Razonamiento acotado con presupuesto de cómputo: activando `enable_thinking` con `reasoning_budget` de 2048 y `max_tokens` limitado, sirve para tareas de análisis paso a paso en entornos con memoria justa.
- Despliegue en hardware con VRAM limitada: el ahorro de aproximadamente 2 GB frente a la versión de 128 expertos (12,24 GB frente a 14,25 GB en Q4_0) permite cargar el modelo en GPUs de 24 GB con margen para el contexto y el KV cache, o bien repartir los expertos en CPU con `--cpu-moe`.
- Evaluación e investigación sobre poda de MoE: el repositorio documenta el barrido por número de expertos (128, 112, 108, 104, 96) con valores p, lo que resulta útil como referencia metodológica al estudiar técnicas REAP aplicadas a modelos Gemma 4.
- Clasificación y respuesta en turco a escala: con un throughput medido de 152-154 token/s en A100 40 GB en Q4_0, es viable para cargas de generación por lotes en turco (resúmenes, reescritura, extracción de datos).

## Benchmarks y rendimiento

Resultados publicados por el autor de la model card, medidos con razonamiento desactivado, temperatura 0 y ficheros Q4_0. Comparación con la versión heretic sin podar (128 expertos) y con el Gemma 4 de Google:

| Prueba | Gemma 4 | Heretic (128 exp.) | REAP108 |
|---|---:|---:|---:|
| TurkishMMLU (450 preguntas) | – | 73,6 % | 73,8 % |
| Belebele turco (400 preguntas) | – | 88,8 % | 89,0 % |
| Razonamiento turco (150 preguntas) | 73,3 % | 68,7 % | 66,7 % |
| Matemáticas (100 preguntas) | 70 | 62 | 59 |
| Lógica (50 preguntas) | 40 | 41 | 41 |
| MMLU inglés (500 preguntas) | – | 79,6 % | 77,8 % |
| Tool calling (12 escenarios) | – | 12/12 | 12/12 |
| Chats multiturno (9 comprobaciones) | – | 9/9 | 9/9 |
| Velocidad en A100 40 GB (token/s) | 164-167 | 166-167 | 152-154 |

El guion "–" indica "no medido". Análisis de diferencias entre pares de modelos sobre las mismas preguntas:

| Comparación | Perdidas | Ganadas | p | Conclusión |
|---|---:|---:|---:|---|
| Heretic → REAP108, TurkishMMLU | 8 | 9 | 1,00 | Sin diferencia |
| Heretic → REAP108, Belebele | 2 | 3 | 1,00 | Sin diferencia |
| Heretic → REAP108, razonamiento | 11 | 8 | 0,65 | Sin diferencia demostrada |
| Heretic → REAP108, MMLU inglés | 25 | 16 | 0,21 | Sin diferencia demostrada |
| Gemma 4 → REAP108, razonamiento | 20 | 10 | 0,099 | Posible pérdida, no concluyente |

Barrido de poda sobre TurkishMMLU:

| Expertos por capa | Tamaño | TurkishMMLU | p frente a Heretic |
|---:|---:|---:|---:|
| 128 | 14,25 GB | 73,6 % | – |
| 112 | 12,64 GB | 73,6 % | 1,00 |
| 108 | 12,24 GB | 73,8 % | 1,00 |
| 104 | 11,83 GB | 71,1 % | 0,035 |
| 96 | 11,03 GB | 70,4 % | 0,029 |

No se han publicado otros resultados de benchmarks (MMLU-Pro, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_0 pesa 12,24 GB; cabe en una GPU de 16 GB solo con contexto reducido y sin margen amplio para KV cache en capas de atención, y holgadamente en GPUs de 24 GB.
- GPU recomendadas: el autor aporta la medición de 152-154 token/s por petición en A100 40 GB. Con 24 GB (RTX 4090, A10G, L4 de 24 GB) se puede cargar el modelo completo en GPU; en tarjetas de 8-16 GB es necesario `--cpu-moe` para mover los expertos a CPU.
- Instrucciones de despliegue en llama.cpp: `-ngl 99 -c 8192 --jinja --temp 1.0 --top-k 64 --top-p 0.95 --min-p 0 --reasoning-budget 2048`.
- Opciones de despliegue: llama.cpp (servidor `llama-server` con endpoint compatible con OpenAI); otros motores como vLLM, Ollama o TGI no se documentan en la información disponible.
- Ajustes de rendimiento: `--cpu-moe` mantiene los expertos en CPU; con `--override-kv gemma4.expert_used_count=int:6` el autor reporta un 26 % de incremento de velocidad de generación a costa de unos 3 puntos en TurkishMMLU.
- Latencia y throughput: 152-154 token/s en A100 40 GB (Q4_0, una petición); no hay datos de latencia por token ni de throughput por lotes.
- Nota importante: la poda reduce el tamaño y el uso de memoria, pero no aporta ganancia de velocidad en GPU (en A100 se observa una ligera caída, de 166-167 a 152-154 token/s).

## Comparativa con modelos similares

| Modelo | Expertos/layer | Tam. GGUF Q4_0 | TurkishMMLU | Belebele tr | MMLU en | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Gemma 4 26B-A4B (Unsloth QAT GGUF) | 128 | 14,25 GB | – | – | – | Gemma 4 / Apache 2.0 (según repo) |
| SC117 Gemma 4 26B-A4B-it-qat-heretic GGUF | 128 | 14,25 GB | 73,6 % | 88,8 % | 79,6 % | Apache 2.0 |
| afkfatih Gemma 4 26B-A4B heretic TR · REAP108 | 108 | 12,24 GB | 73,8 % | 89,0 % | 77,8 % | Apache 2.0 |

Frente al Gemma 4 original de Google, el REAP108 obtiene un 66,7 % de acierto frente al 73,3 % en el conjunto de razonamiento turco (150 preguntas), diferencia con p=0,099 y no concluyente; la comparación directa con el modelo de Google en TurkishMMLU y Belebele no se midió.

## Limitaciones y advertencias

- La escritura en inglés se degrada: el autor observa palabras duplicadas ("to to", "could could") en texto de prueba. Para trabajo intensivo en inglés recomienda el modelo sin podar.
- En razonamiento turco la puntuación cae de 73,3 % (Gemma 4) a 66,7 %, una pérdida que el autor describe como posible pero no demostrada estadísticamente (p=0,099).
- El modelo base está abliterado ("heretic"): presenta una tendencia reducida a rechazar peticiones dañinas. Es necesario añadir salvaguardas propias antes de exponerlo a terceros.
- Con el modo de razonamiento activado, la temperatura 0 puede provocar bucles de repetición; el autor recomienda temperatura 1,0. El presupuesto de razonamiento (`reasoning_budget`) no limita la longitud de la respuesta, por lo que debe fijarse también `max_tokens`.
- Código, entrada de imagen y idiomas distintos de turco e inglés no se han evaluado en esta variante.
- La poda no mejora la velocidad en GPU: el beneficio es exclusivamente de tamaño de fichero y ocupación de memoria.
- Sobre los benchmarks reportados: las comparaciones entre niveles de poda usaron el mismo conjunto de 450 preguntas, por lo que la puntuación del nivel seleccionado puede estar algo optimista. Los resultados son autorreportados y sin revisión externa.
- Licencia declarada Apache 2.0, pero el README enlaza a la licencia de Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar las condiciones de uso comercial de la licencia de Gemma antes de desplegar en producción.
- Estado del repositorio: 0 descargas y 0 likes; sin validación de la comunidad ni mantenimiento garantizado (creado y actualizado el 2026-12-31).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afkfatih/gemma-4-26B-A4B-heretic-TR-REAP108-GGUF
- Modelo base (SC117): https://huggingface.co/SC117/gemma-4-26B-A4B-it-qat-heretic-GGUF
- Gemma 4 26B-A4B-it QAT GGUF de Unsloth: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Perfil del autor coder3101 (agradecimiento en el README): https://hugg (enlace truncado en la información proporcionada)
- Artículo, paper o demo adicionales: no disponibles en la información proporcionada.
