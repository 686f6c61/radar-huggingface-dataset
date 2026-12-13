# dadodido/Qwen3.5-4B-MIF-LoRA

## Resumen

Qwen3.5-4B-MIF-LoRA es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-4B para mejorar el cumplimiento de instrucciones verificables en multiples idiomas. Lo desarrolla el usuario dadodido en el contexto del reto HackCulture x Adaption Adaptive Intelligence Challenge, utilizando las herramientas Adaption Adaptive Data y AutoScientist. El adaptador aborda un problema concreto: los modelos multilingues tienden a ignorar restricciones explicitas del tipo "responde en tres parrafos", "no uses comas" o "incluye la palabra X al menos dos veces", especialmente en idiomas de bajos recursos.

El adaptador no modifica la arquitectura del modelo base: es un conjunto de pesos LoRA (r=16, alpha=32) aplicado sobre todas las capas lineales del modelo de lenguaje, con un tamano de repositorio de 0,1 GB. El modelo base Qwen3.5-4B mantiene sus 4.000 millones de parametros y su ventana de contexto original. La evaluacion se realizo sobre Marco-Bench-MIF con 541 prompts por idioma, y el adaptador mejora la precision estricta a nivel de prompt en 29 idiomas (de 0,625 a 0,646) y en los 12 idiomas entrenados (de 0,540 a 0,578).

La relevancia actual del adaptador radica en que demuestra que el ajuste fino selectivo sobre instrucciones verificables puede transferirse a idiomas no vistos durante el entrenamiento, y que las ganancias se concentran donde el modelo base es mas debil (swahili, yoruba, griego, turco, coreano). Es un caso practico de adaptacion multilingue de bajo coste computacional sobre un modelo abierto con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen3.5-4B) |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion uso max_model_len=8192) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3.5-4B) |
| Idiomas soportados | sw, yo, kk, bn, ur, ko, ja, pl, tr, el, uk, ar, en (12 entrenados); evaluado ademas en 17 idiomas no vistos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre todas las capas lineales del modelo de lenguaje del base Qwen3.5-4B. Se entreno con AutoScientist SFT durante 3 epocas, con learning rate 1e-4, batch size 8 y formato de chat con thinking desactivado. El base es un transformer decoder de 4.000 millones de parametros; el adaptador no altera su arquitectura ni su tokenizador.

Los datos de entrenamiento son 11.144 filas en 12 idiomas mas ingles, construidas con Adaption Adaptive Data: primero se inventaron las tareas y se redactaron las respuestas en ingles, despues se localizaron y tradujeron a los 12 idiomas, y la mayoria de las respuestas finales son muestras del propio modelo que pasaron el verificador de reglas (rejection sampling). Un subconjunto de 2.694 respuestas ensena tipos de reglas que versiones anteriores no habian visto, configuradas para que la respuesta previa del modelo fallara. Cada respuesta paso todas sus reglas bajo el verificador de Marco/IFEval, termino limpiamente, no entro en bucle y estaba en el idioma correcto. Se aplico descontaminacion: ninguna tarea de entrenamiento comparte una secuencia de 8 palabras con ningun prompt de Marco-Bench-MIF.

## Capacidades

- Generacion de texto conversacional con formato de chat y soporte de plantilla de chat.
- Cumplimiento de instrucciones verificables: restricciones de longitud, formato, vocabulario prohibido u obligatorio, repeticion de la peticion, uso o no de comas, entre otras.
- Capacidad multilingue en 12 idiomas entrenados (sw, yo, kk, bn, ur, ko, ja, pl, tr, el, uk, ar, en) y transferencia positiva a idiomas no vistos.
- Modo thinking desactivable mediante `chat_template_kwargs={"enable_thinking": False}`; la evaluacion se realizo con thinking off.
- Integracion con vLLM mediante `LoRARequest` y `enable_lora=True`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio para este adaptador.

## Casos de uso

- Generacion de contenido con restricciones editoriales estrictas: el adaptador permite exigir "sin comas", "en exactamente tres parrafos" o "incluye la palabra clave dos veces" y verificar el cumplimiento de forma automatica, util en redaccion automatizada y SEO.
- Atencion al cliente multilingue en idiomas de bajos recursos: para usuarios en swahili, yoruba, kazajo o bengali, donde el base rinde peor, el adaptador mejora la adherencia a formatos de respuesta predefinidos (saludo, resolucion, cierre).
- Evaluacion y benchmarking de instruction following: sirve como referencia para medir la mejora de un base concreto en Marco-Bench-MIF y comparar pipelines de datos.
- Generacion de datos sinteticos controlados: al forzar formatos y restricciones verificables, se puede usar para producir datasets de entrenamiento con reglas comprobables por checker.
- Traduccion y localizacion con restricciones de formato: mantiene el idioma objetivo y las restricciones de estilo en los 12 idiomas entrenados, util en pipelines de localizacion.
- Despliegue de bajo coste en produccion: al ser un adaptador de 0,1 GB sobre un base de 4B, se puede servir con vLLM y multiples adaptadores sobre el mismo base, reduciendo el coste de VRAM frente a modelos especializados completos.
- Investigacion en transferencia multilingue: permite estudiar por que las ganancias se transfieren a idiomas no vistos (malayo, aleman, hungaro, nepali) y disenar experimentos de adaptacion de bajo rango.

## Benchmarks y rendimiento

Resultados sobre Marco-Bench-MIF (541 prompts por idioma, decodificacion greedy, thinking off, max 3.072 tokens nuevos, mismas condiciones para base y adaptador; intervalos de confianza al 95% por bootstrap emparejado):

| Conjunto | Base | Adaptador | Cambio |
|---|---|---|---|
| 29 idiomas (todos los no ingleses) | 0,625 | 0,646 | +0,022 (IC +0,0152 a +0,0283) |
| 12 idiomas entrenados | 0,540 | 0,578 | +0,038 |
| 17 idiomas no vistos | 0,684 | 0,695 | +0,010 |
| Ingles | 0,819 | 0,821 | +0,002 |

Mejoras por idioma destacadas: sw +0,087 (0,368 a 0,455), yo_local +0,087 (0,266 a 0,353), ms_local +0,056 (0,667 a 0,723), el +0,052 (0,625 a 0,677), tr +0,046 (0,614 a 0,660), ko +0,044 (0,590 a 0,634). Retrocesos: pt -0,031 (0,719 a 0,688), nl -0,017, fr -0,015, it -0,013, pl -0,011.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base Qwen3.5-4B en precision completa requiere aproximadamente 8 GB, y en cuantizacion de 4 bits alrededor de 3-4 GB. El adaptador anade 0,1 GB.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano del base, cabe en GPUs consumer tipo RTX 4090 (24 GB) y en A100/H100 para despliegues con mayor concurrencia.
- Cabe en GPU consumer: si, segun el tamano del base (4B); el adaptador en si es de 0,1 GB.
- Opciones de despliegue: vLLM 0.19.1 es la ruta probada en la model card (`enable_lora=True`, `max_lora_rank=16`, `language_model_only=True`, `max_model_len=8192`). No se documentan otras rutas (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Marco-Bench-MIF (29 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-MIF-LoRA (este) | 4B + LoRA r=16 | No disponible | 0,646 | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | No disponible | 0,625 | Apache-2.0 | Hugging Face |
| Otros adaptadores MIF comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de otros adaptadores o modelos comparables con resultados publicados en Marco-Bench-MIF bajo las mismas condiciones.

## Limitaciones y advertencias

- Las metricas miden el cumplimiento de reglas, no la fluidez ni la calidad factual de las respuestas.
- Los 12 idiomas entrenados siguen por debajo de los 17 no vistos en terminos absolutos (0,578 frente a 0,695), porque los idiomas de bajos recursos parten de una base mucho mas baja.
- La comprobacion `letter_frequency` de Marco sustituye letras no a-z por letras ASCII aleatorias, por lo que es ruido para escrituras no latinas.
- Alrededor del 3% de las respuestas siguen entrando en bucle hasta el limite de tokens, la misma tasa que el modelo base.
- El autor registra que AutoScientist anoto el base como `togethercomputer/Qwen3.5-4B`, que no es publico; esta release lo fija a `Qwen/Qwen3.5-4B` y todas las evaluaciones usaron ese modelo con el adaptador.
- El adaptador no incorpora tool calling, agentes, vision ni audio segun la informacion disponible.
- Licencia Apache-2.0, igual que el base; no se documentan restricciones adicionales para uso comercial.
- No se han publicado datos de latencia, throughput ni requisitos exactos de VRAM en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dadodido/Qwen3.5-4B-MIF-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/dadodido/mif-verified-multilingual
- Codigo, pipeline y evaluaciones: https://github.com/dipankarchettri/multilingual-if-qwen3.5-4b
- Benchmark Marco-Bench-MIF: https://github.com/AIDC-AI/Marco-Bench-MIF
- Benchmark original IFEval: https://github.com/google-research/google-research/tree/master/instruction_following_eval
