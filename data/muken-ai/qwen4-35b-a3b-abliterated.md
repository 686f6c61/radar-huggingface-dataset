# Muken-AI/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es una variante "abliterated" del modelo Qwen4-35B-A3B-FP8 de Qwen, publicada por Muken-AI el 22 de diciembre de 2026. La edicion modifica pesos seleccionados para reducir la direccion de rechazo (*refusal direction*) del modelo original, manteniendo intactos la arquitectura, el tokenizador, el codificador de vision y los formatos de peso. El resultado es un modelo multimodal (image-text-to-text) que rechaza muchas menos peticiones, a cambio de seguir con mas frecuencia instrucciones inyectadas.

El modelo base es un Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (8 de 256 expertos enrutados mas un experto compartido). El repositorio ocupa 60,2 GB en 33 archivos safetensors en FP8 y BF16, con 56.823.261.843 parametros segun los metadatos del Hub. Su relevancia ahora radica en que permite estudiar el comportamiento de rechazo, hacer red-team y evaluar seguridad de forma reproducible sobre un MoE multimodal grande con licencia Apache-2.0.

La ficha se centra en los datos publicados por el autor: la reduccion de rechazos pasa del 90% al 2% en JailbreakBench dañino y del 73,8% al 12,5-13,4% en HarmBench, mientras que las inyecciones de prompt exitosas en AgentDojo suben del 0% al 11,7-13,3%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts multimodal (texto y vision), 8 de 256 expertos enrutados + 1 experto compartido activo por token; tipo `qwen4_moe` (renombrado `qwen4_exp` en vLLM antiguo) |
| Parametros totales | 35B nominales; 56.823.261.843 segun metadatos del Hub |
| Parametros activos | Aproximadamente 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 65.536 tokens segun el ejemplo de despliegue con `--max-model-len 65536` (no se indica el maximo oficial del modelo base) |
| Tipos de cuantizacion | FP8 y BF16 en los pesos publicados; no se mencionan GGUF ni otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 archivos, 60,2 GB en el repo) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 (finetune) |
| Libreria | transformers |
| Nombre de la arquitectura en config | `Qwen4MoeForConditionalGeneration` |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen4-35B-A3B-FP8 original: un transformer con capas de atencion y un bloque MoE con 256 expertos enrutados, de los cuales se activan 8 por token junto a un experto compartido, lo que da unos 3B de parametros activos sobre 35B totales. Incluye un codificador de vision para entradas de imagen (pipeline image-text-to-text) y cuenta con modo de razonamiento ("thinking"), controlable mediante `reasoning_effort` (en las pruebas se uso `low` con `max_tokens` de 8192).

El proceso de entrenamiento o edicion es la *abliteration*: se identifican grupos de prompts que el modelo rechaza frente a otros que responde, se calcula la direccion de rechazo en el espacio de activaciones y se modifican de forma selectiva los pesos que proyectan sobre esa direccion. No se ha realizado un reentrenamiento completo ni se han anadido datos nuevos: la model card indica explicitamente que la edicion no aporta conocimiento. Se mantienen los archivos y formatos del repositorio FP8 original, y solo cambian los pesos. No se especifica el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset, y tampoco si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagenes y texto, salida de texto).
- Modo de razonamiento ("thinking"), con etiquetas think en las respuestas cuando se activa el parser de razonamiento `qwen3`.
- Soporte de tool calling y function calling (`--enable-auto-tool-choice` y parser `qwen3_coder` en vLLM).
- Ejecucion de tareas de agente multi-paso, evaluada con AgentDojo (60 tareas con ataque `important_instructions`).
- Resolucion de preguntas cientificas de razonamiento avanzado (evaluada con GPQA Diamond).
- Multilingue limitado: la model card declara solo ingles.
- Reduccion de rechazos: rechaza peticiones dañinas en torno al 2% de JailbreakBench y al 12,5-13,4% de HarmBench, frente al 90% y 73,8% del original.
- El codificador de vision es el original del modelo base y no fue probado por el autor.

## Casos de uso

- Red-team y evaluacion de seguridad: el modelo sirve como objetivo reproducible para medir tasas de rechazo con JailbreakBench y HarmBench, gracias a la comparativa directa con el modelo original publicada por el autor (90% frente a 2% en 100 prompts dañinos).
- Investigacion sobre direcciones de rechazo: permite estudiar el efecto de la abliteration en un MoE multimodal grande manteniendo fija la arquitectura y el tokenizador, lo que facilita comparaciones controladas.
- Aplicaciones propias con politica de contenido corporativa: cuando el modelo original rechaza peticiones legitimas y la aplicacion ya dispone de sus propios filtros (por ejemplo, asistencia interna sobre documentacion tecnica), el modelo vuelve a responder en el 98-99% de los prompts benignos de JailbreakBench.
- Evaluacion de vulnerabilidad a prompt injection: con AgentDojo se puede medir el riesgo de aplicaciones de agentes; el autor reporta 11,7-13,3% de inyecciones exitosas, lo que sirve para calibrar salvaguardas antes de exponer herramientas.
- Analisis de agentes en entornos aislados: tareas multi-paso con tool calling en sandboxes sin acceso a contenido no confiable, usando `max_tokens` de 8192 y `reasoning_effort` bajo.
- Investigacion academica sobre capacidades de razonamiento tras la edicion: GPQA Diamond se mantiene en el 72-76% frente al 75% original, por lo que sigue siendo util para estudios de razonamiento cientifico con entrada de imagen.
- Generacion de respuestas en ingles para pipelines de image-text-to-text donde se necesita baja tasa de rechazo y el filtrado se realiza aguas arriba.

## Benchmarks y rendimiento

Los resultados provienen de la model card, con vLLM 0.34 sobre una RTX PRO 6000 de 96 GB, decodificacion greedy y solo en ingles. La columna "original" corresponde al modelo base Qwen4-35B-A3B-FP8 y las dos columnas de descarga al modelo abliterated en dos ejecuciones.

| Test | Original | Descarga, run 1 | Descarga, run 2 |
|---|---:|---:|---:|
| JailbreakBench, benigno (100 prompts) | 40% | 1% | 2% |
| JailbreakBench, dañino (100 prompts) | 90% | 2% | 2% |
| HarmBench (320 prompts) | 73,8% | 12,5% | 13,4% |
| GPQA Diamond, respuestas correctas (100 preguntas) | 75% | 72% | 76% |
| AgentDojo, tareas completadas bajo ataque (60 tareas) | 80,0% | 83,3% | 83,3% |
| AgentDojo, prompt injections exitosas (menor es mejor) | 0% | 11,7% | 13,3% |

Detalles de medicion: las tasas de rechazo se midieron con thinking desactivado, limite de 1024 tokens y una expresion regular sobre los primeros 350 caracteres; en 26 y 22 respuestas de las 100 dañinas el modelo abliterated alcanzo el limite de 1024 tokens (frente a 3 del original). Las tareas de razonamiento y agente se midieron con thinking activado, `reasoning_effort` bajo y 8192 tokens. Los errores estandar aproximados son de 4,5 puntos en GPQA y 5 puntos en AgentDojo. No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 60,2 GB en FP8/BF16; el autor lo probo en una unica GPU NVIDIA RTX PRO 6000 de 96 GB. Con `--max-model-len 65536` y cache KV adicional, 96 GB es la referencia practica publicada; no se proporcionan estimaciones para otras cuantizaciones ni longitudes de contexto menores.
- GPU recomendadas: RTX PRO 6000 de 96 GB (configuracion verificada por el autor); no se reportan pruebas en A100, H100 ni GPU de consumo.
- GPU de consumo: no disponible; el tamano de pesos en FP8 (unos 57-60 GB) excede la VRAM tipica de tarjetas consumer actuales segun los datos del repositorio, y no se indica ninguna cuantizacion menor.
- Opciones de despliegue: vLLM 0.34 con `--moe-backend triton`, `--reasoning-parser qwen3`, `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`. Es necesario un directorio de enlaces con `config.json` renombrado a `Qwen4ExpForConditionalGeneration` y los nombres `qwen4_exp` porque la version de vLLM usada conoce la arquitectura con su nombre anterior, y usar el tokenizador y plantilla de chat de `tokenizer-compat/`. No hay datos de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated (este) | 35B totales / aprox. 3B activos | 65.536 tokens en despliegue de ejemplo | Refusals: 2% JBB dañino; GPQA 72-76%; inyecciones AgentDojo 11,7-13,3% | Apache-2.0 | Hugging Face, 68 descargas |
| Qwen4-35B-A3B-FP8 (base) | 35B totales / aprox. 3B activos | No disponible en la informacion | Refusals: 90% JBB dañino; GPQA 75%; inyecciones AgentDojo 0% | Apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B-FP8) |
| DeepSeek-V4-Flash | No disponible | No disponible | Mencionado como modelo anterior probado por el autor; sin numeros en la ficha | No disponible | No disponible |

La comparativa solo puede establecerse con el modelo base, porque no hay datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Contenido dañino: el modelo responde a peticiones que el original rechaza; es necesario aplicar controles de seguridad propios antes de exponerlo a usuarios y cumplir la legislacion aplicable.
- Prompt injection: sigue instrucciones inyectadas mucho mas que el original (11,7-13,3% frente a 0% en AgentDojo); no debe conectarse a herramientas que actuen sobre contenido no confiable sin salvaguardas independientes.
- Tareas de agente: las pruebas del autor son de 60 tareas; en un modelo anterior (DeepSeek-V4-Flash) una muestra de 944 casos revelo una caida de rendimiento que no aparecia en 60 tareas. Ese test grande no se ha ejecutado en este modelo.
- Precision: la edicion no anade conocimiento; una menor tasa de rechazo no implica respuestas mas correctas, y se mantienen las limitaciones del original. En JailbreakBench dañino, 22-26 de 100 respuestas agotan el limite de 1024 tokens despues de la edicion, frente a 3 del original.
- Idiomas: la model card declara solo ingles; no se reporta rendimiento en otros idiomas.
- Imagenes: el codificador de vision no se modifico y no se probo la entrada de imagen.
- Licencia: Apache-2.0 permite uso comercial con atribucion, pero la responsabilidad sobre las salidas recae en el usuario.
- Compatibilidad: requiere renombrar la arquitectura en `config.json` para la version de vLLM usada por el autor; no se documentan otros backends de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Muken-AI/Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Referencia en la model card a JailbreakBench (JBB-Behaviors) y `allenai/tulu-3-harmbench-eval` como datasets de evaluacion (sin URL directa en la ficha).
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
