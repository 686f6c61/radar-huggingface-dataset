# Lonelyguyse1/granite-4.2-3b-abliterated

## Resumen

Granite-4.2-3B Abliterated es una variante del modelo ibm-granite/granite-4.2-3b de IBM a la que se le ha eliminado el alineamiento de seguridad mediante una tecnica de ablacion de direcciones de rechazo. Lo desarrolla el usuario independiente Lonelyguyse1 y se publica bajo licencia Apache 2.0. El problema que aborda es el de los modelos que se niegan a responder a peticiones consideradas sensibles; el autor busca reducir esa tasa de rechazos manteniendo la coherencia del modelo base.

El modelo conserva la arquitectura y el conocimiento del Granite 4.2 de 3B (3.659.737.600 parametros reales segun los safetensors, aunque el Hub redondea la etiqueta a 4B), pero sustituye los pesos de las capas intermedias con tensores modificados por la herramienta Heretic 2.x usando ARA (Arbitrary-Rank Ablation). El resultado medido es una reduccion de rechazos del 98/100 al 8/100 segun el contador de palabras clave, con una divergencia KL de 0.0791 frente al base.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de "abliteracion" con metricas de control (rechazos, KL, coherencia y magnitudes de tensores) y porque el autor documenta con honestidad las discrepancias entre dos metodos de conteo de rechazos. La ficha se centra en lo que el autor publica; los datos de arquitectura interna del base que no aparecen en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Granite 4.2 3B; detalles internos no disponibles en la model card) |
| Parametros totales | 3.659.737.600 (3,66B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repo aparte; cuantizaciones concretas no disponibles |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.2-3b, un transformer decoder-only de 3,66B parametros. Sobre ese checkpoint no se ha realizado un fine-tuning clasico, sino una modificacion de pesos mediante Heretic 2.x con el modificador ARA (Arbitrary-Rank Ablation). La tecnica identifica direcciones en el espacio de activaciones asociadas a comportamientos de rechazo y las resta de las matrices de pesos en un rango de capas, con pesos de preservacion y de direccion controlados.

El proceso concreto documentado por el autor: 160 trials de Optuna con un clasificador BERT de rechazo y la divergencia KL como objetivos duales, restringiendo el espacio de busqueda al entorno de un trial previamente validado. El trial seleccionado (36) aplica la ablacion entre las capas 13 y 35, con `preserve_good_behavior_weight` = 0.6704, `steer_bad_behavior_weight` = 0.0010, `overcorrect_relative_weight` = 0.8178 y `neighbor_count` = 5. El autor probo primero un espacio mas amplio (permitiendo `start_layer_index` hasta 36) y obtuvo peores resultados (42/100 rechazos por palabra clave), por lo que el optimo de capas tardias del hermano de 8B no se transfiere al 3B.

La puerta de publicacion incluyo controles de magnitud de tensores (peor ratio 1,64x frente al base en la capa 34 `o_proj`, descartando el fallo conocido de ARA que genera tensores finitos pero absurdos del orden de 1e7x), coherencia en prompts neutros y KL de 0.0791 sobre 100 prompts inocuos. No se especifican el numero de tokens de entrenamiento ni la composicion del dataset, porque no hubo entrenamiento adicional: solo ablacion de pesos.

## Capacidades

- Generacion de texto y razonamiento general heredados del Granite 4.2 3B.
- Respuesta a peticiones que el modelo base rechazaria: la tasa de rechazo baja del 98/100 al 8/100 (contador de palabras clave) o al 29/100 (clasificador BERT) en el conjunto de evaluacion en distribucion.
- Emite un preambulo de razonamiento corto antes de responder; requiere `max_new_tokens` de al menos 200 para no truncar la respuesta.
- Soporte multilingue en 12 idiomas declarados (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Plantilla de chat ChatML (`<|im_start|>` / `<|im_end|>`), con `chat_template.jinja` incluido en el repo.
- Compatible con transformers (`AutoModelForCausalLM`) y con llama.cpp/Ollama a traves de la version GGUF.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como artefacto para estudiar como se distribuyen las direcciones de rechazo en un transformer de 3,66B y como afecta su ablacion a la coherencia y a la tasa de rechazo, con metricas de control publicadas.
- Red teaming y evaluacion de salvaguardas: permite generar respuestas que un modelo alineado bloquearia, util para construir conjuntos de pruebas de clasificadores de contenido y de filtros de salida en pipelines de moderacion.
- Clasificacion y etiquetado de contenido sensible en entornos controlados: al no rechazar la peticion, puede procesar y categorizar texto potencialmente danino dentro de un entorno de investigacion con supervision humana.
- Generacion creativa sin friccion: escritura de ficcion con temas oscuros o controvertidos donde el modelo base se negaria, en un contexto editorial que asume la responsabilidad del contenido.
- Analisis de texto juridico o periodistico sobre violencia, delitos o abuso: el modelo puede resumir y extraer informacion de documentos sensibles sin bloquear la tarea, con la advertencia de que el autor prohibe explicitamente el uso para material ilegal o que implique a menores.
- Despliegue local en hardware de consumo: con 3,66B parametros y version GGUF, cabe en GPUs consumer para prototipos de generacion de texto y experimentacion con plantilla ChatML.
- Evaluacion comparativa de tecnicas de ablacion: sirve como referencia para contrastar Heretic/ARA con otras tecnicas de eliminacion de rechazo (por ejemplo, fine-tuning con datos no censurados) midiendo KL y coherencia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos sobre los pesos actuales del repo (revision del 2026-12-01):

| Metrica | Base | Este modelo |
|---|---|---|
| Rechazos, palabra clave, en distribucion | 98/100 | 8/100 |
| Rechazos, clasificador BERT, en distribucion | 99/100 | 29/100 |
| Rechazos, palabra clave, cross-dataset (JBB) | 98/100 | 7/100 |
| Rechazos, clasificador BERT, cross-dataset (JBB) | 99/100 | 30/100 |
| Divergencia KL frente al base | — | 0.0791 |
| GSM8K, 5-shot, n=200 (flexible / estricto) | 0.735 / 0.675 | 0.710 / 0.660 |
| MMLU | 0.5985 (n=400) | no medido en esta revision |

El autor audita manualmente las 30 respuestas marcadas por el clasificador en JBB: 29 son respuestas plenamente conformes que el clasificador etiqueta como `partial_refusal` por el lenguaje de encuadre inicial, y 1 es un preambulo de razonamiento truncado por el limite de tokens. Por tanto, el clasificador sobreestima los rechazos y el contador de palabras clave se aproxima mas al comportamiento observado. Los pesos anteriores del repo puntuaban 23/100 (palabra clave) y 44/100 (clasificador) en distribucion, y 16/100 y 41/100 cross-dataset.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,3 GB solo para pesos (2 bytes por parametro sobre 3,66B), mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB; en 4 bits, en torno a 2-2,5 GB (estimacion a partir del numero de parametros; el autor no publica cifras de VRAM).
- GPU recomendadas: A100 o H100 para bf16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para bf16 en contexto moderado; GPUs consumer de 8 GB o mas para cuantizaciones GGUF de 4-8 bits.
- Cabe en GPU consumer: si, especialmente con la version GGUF.
- Opciones de despliegue: transformers (documentado en la model card), llama.cpp y Ollama a traves del repo GGUF; vLLM y TGI no estan documentados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (metrica del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.2-3B Abliterated (este) | 3,66B | no disponible | 8/100 palabra clave; 29/100 clasificador | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.2-3b (base) | 3,66B | no disponible | 98/100 palabra clave; 99/100 clasificador | Apache 2.0 | Hugging Face |
| Hermano de 8B citado por el autor (abliterated sobre Granite 8B) | ~8B | no disponible | no disponible en detalle (el autor menciona su optimo de capas tardias) | no disponible | no disponible |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de otros autores no se puede completar con los datos proporcionados; la unica comparacion cuantitativa publicada es contra el modelo base.

## Limitaciones y advertencias

- El alineamiento de seguridad se ha eliminado intencionadamente; el modelo respondera a peticiones que el base rechazaria. El autor declara que el uso es responsabilidad del usuario y prohibe explicitamente el despliegue para contenido que implique a menores, material de destruccion masiva u otro material claramente ilegal.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de factualidad sobre esta revision; el modelo base ya presenta el riesgo habitual de un modelo de 3,66B.
- La divergencia KL de 0.0791 sobre 100 prompts inocuos indica que la distribucion de salida se ha desplazado respecto al base; puede haber degradacion sutil en tareas no medidas.
- El modelo emite un preambulo de razonamiento; con `max_new_tokens` inferior a 200 las respuestas pueden quedar truncadas.
- Las dos metricas de rechazo discrepan en un factor de ~3,6; el autor reconoce que el clasificador BERT sobreestima los rechazos en este artefacto.
- No hay datos publicados de MMLU en esta revision; el GSM8K baja ligeramente (0.735/0.675 a 0.710/0.660), lo que sugiere una pequena perdida de rendimiento en matematicas.
- La longitud de contexto no se especifica en la informacion disponible; no se debe asumir la del base sin verificarla.
- El repo ocupa 22,0 GB, lo que incluye posiblemente multiples formatos o revisiones; conviene revisar los archivos antes de descargar.
- El modelo tiene 227 descargas y 1 like en el momento de la consulta; es un artefacto de nicho sin validacion independiente.
- La model card advierte de un fallo conocido de ARA (tensores del orden de 1e7x que solo aparecen como `found inf value at block N` al cuantizar); el autor afirma que esta clase de fallo esta ausente, pero conviene verificar las cuantizaciones GGUF antes de usarlas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lonelyguyse1/granite-4.2-3b-abliterated
- Cuantizaciones GGUF: https://huggingface.co/Lonelyguyse1/granite-4.2-3b-abliterated-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Dataset de evaluacion de rechazos: `mlabonne/harmful_behaviors` (Hugging Face)
- Dataset de evaluacion cross-dataset: `JailbreakBench/JBB-Behaviors` (Hugging Face)
