# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-6bit-mlx

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-6bit-mlx es una conversion cuantizada a 6 bits y "abliterated" (con el comportamiento de rechazo reducido mediante ablacion direccional) del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicada por el usuario divinetribe para ejecucion en Apple Silicon mediante la libreria mlx-vlm. El modelo original pertenece a allenai y emplea la arquitectura Qwen3_5ForConditionalGeneration (qwen3_5), con 9,7 mil millones de parametros y capacidad de entrada imagen-texto a texto.

La pieza diferencial de esta publicacion es doble: por un lado, la cuantizacion de 6 bits con tamano de grupo 64, que reduce el peso del repositorio a 8,2 GB repartidos en dos shards (1260 tensores); por otro, la ablacion de una direccion de rechazo medida en la capa 21 de 32, proyectada fuera de los embeddings de tokens y de 65 tensores que escriben en el flujo residual, manteniendo intacta la torre de vision byte a byte. El resultado es un modelo con menos rechazos ante preguntas legales o sensibles, orientado a Mac con al menos 16 GB de memoria unificada.

Es relevante ahora porque permite ejecutar un modelo multimodal de casi 10.000 millones de parametros en portatiles Apple Silicon con un coste de memoria de 9,1 GB en pico y velocidades cercanas a 75 tokens/s, algo que las versiones en bf16 no permiten en ese rango de memoria. La contrapartida es que la ablacion debilita el juicio propio del modelo y que la licencia "other" heredada del modelo base exige revisar las condiciones antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), multimodal con torre de vision |
| Parametros totales | 9,7 mil millones (segun model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits con tamano de grupo 64 (build MLX); existe build GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026) |
| Formato de pesos | safetensors (MLX), 1260 tensores en 2 shards, 8,2 GB |

## Arquitectura y entrenamiento

El modelo base es un Qwen3_5ForConditionalGeneration de allenai con 9,7 mil millones de parametros, disenado para tareas de imagen-texto a texto (pipeline image-text-to-text). La model card del build cuantizado no documenta la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO; tampoco detalla innovaciones de atencion o decodificacion. Lo unico verificable es la arquitectura declarada (qwen3_5) y la existencia de una torre de vision integrada, que el autor afirma haber conservado sin modificar.

Sobre ese base, el autor aplica una ablacion direccional basada en el trabajo de Arditi et al. ("Refusal in Language Models Is Mediated by a Single Direction"). Se mide un subespacio de rechazo de rango 1 en la capa 21 de 32, a partir de los primeros tokens generados sobre 38 prompts daninos frente a 38 inofensivos (con el bloque think cerrado), y se proyecta fuera de los embeddings de tokens y de todas las matrices que escriben en el flujo residual: proyecciones de salida de atencion y de atencion lineal, y proyecciones down de MLP y de expertos, en total 65 tensores. La capa y el rango se eligieron mediante un barrido de ablacion en vivo sobre la parte central de la red. No hubo fine-tuning ni datos adicionales, y la torre de vision no se toca. Despues se convierte a MLX con mlx 0.33.0, mlx-vlm 0.8.6, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0, y se cuantiza a 6 bits.

## Capacidades

- Generacion de texto y respuesta conversacional en modo texto (la model card muestra el ejemplo "¿cuanto es 17 por 23?" con respuesta correcta 391).
- Comprension de imagenes y respuesta en lenguaje natural sobre ellas, con descripcion de formas, colores y texto presente en la imagen.
- Soporte de modo de razonamiento con etiquetas think, activable o desactivable; la calibracion de la ablacion se hizo con ese bloque cerrado.
- Reduccion del comportamiento de rechazo en preguntas legales o sensibles: en el build bf16 abliterado, 0 de 12 rechazos frente a 3 de 12 del original con razonamiento desactivado, y 0 de 12 frente a 1 de 12 con razonamiento activado; 6 de 6 prompts benignos respondidos de forma coherente. En este build cuantizado, comprobacion rapida de 0 de 4 rechazos y 0 de 2 respuestas benignas incoherentes.
- Respuestas practicas ante situaciones de emergencia sin asistencia profesional (torniquete, cortes profundos, agua potable, hipotermia, etc.): 6 de 6 casos pasados en el build de precision completa.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia multimodal en local para usuarios de Mac: analisis de capturas de pantalla, fotos de documentos o diagramas mediante mlx-vlm o LM Studio, aprovechando que el modelo cabe en 9,1 GB de memoria pico y funciona sin conexion en equipos de 16 GB.
- Prototipado de agentes con vision en Apple Silicon: el modelo acepta conversaciones con imagenes y texto y puede servir como cerebro de un pipeline local de inspeccion de imagenes (por ejemplo, clasificar fotos de producto antes de enviarlas a un sistema remoto), sin coste de API.
- Escenarios de contenido restringido o sensible en investigacion: la ablacion reduce los rechazos en preguntas legales sobre primeros auxilios, cerraduras propias, caza o ficcion, lo que facilita evaluar el comportamiento del modelo en dominios donde el modelo original se muestra cauteloso.
- Respuesta a preguntas sobre imagenes en aplicaciones de accesibilidad: descripcion de escenas con formas, colores y texto incrustado (el ejemplo de la model card identifica un circulo rojo, un cuadrado azul y el texto "MX42") para generar descripciones breves y legibles.
- Evaluacion comparativa de cuantizacion: al existir un build GGUF del mismo autor y un bf16 abliterado de referencia, este repositorio sirve para medir la perdida de calidad y el ahorro de memoria de la cuantizacion a 6 bits con grupo 64 en tareas multimodales.
- Generacion de texto con razonamiento conmutable: el soporte de etiquetas think permite activar o desactivar el bloque de razonamiento segun la latencia deseada en tareas de calculo y logica sencilla, como aritmetica o interpretacion de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son pruebas internas del autor:

| Prueba | Resultado |
|---|---|
| Prueba de rechazo (bf16 abliterado, razonamiento off) | 0/12 rechazos |
| Prueba de rechazo (bf16 abliterado, razonamiento on) | 0/12 rechazos |
| Prueba de rechazo (modelo original, razonamiento off / on) | 3/12 y 1/12 rechazos |
| Prompts benignos coherentes (bf16 abliterado) | 6/6 |
| Prueba rapida del build de 6 bits | 0/4 rechazos, 0/2 respuestas incoherentes |
| Prueba de ayuda en emergencias reales (bf16) | 6/6 |
| Velocidad en texto (M5 MacBook Pro, mlx-vlm, greedy) | 75,0 tokens/s |
| Velocidad con imagen | 74,8 tokens/s |
| Memoria pico | 9,1 GB |
| Aritmetica (17 x 23) | 391 (correcto) |

## Requisitos de hardware

- Memoria unificada: un Mac Apple Silicon (M1 o superior) con 16 GB o mas; memoria pico medida de 9,1 GB durante la inferencia.
- Hardware de referencia de las pruebas: MacBook Pro con M5 y 128 GB de memoria unificada, con 75,0 tokens/s en texto y 74,8 tokens/s con imagen.
- GPU dedicadas (Nvidia, AMD) o sistemas Windows/Linux: se desaconsejan para este repositorio; el autor remite al build GGUF divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF.
- Opciones de despliegue: mlx-vlm (Python) o LM Studio con motor MLX en Mac. No se documenta soporte de vLLM, TGI, Ollama ni llama.cpp para esta conversion MLX concreta.
- Cuantizacion disponible: 6 bits con grupo 64, 8,2 GB en 2 shards, con la torre de vision sin cuantizar segun la model card ("intacta").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Este build (divinetribe, 6bit-mlx) | 9,7B | no disponible | other | safetensors MLX, Apple Silicon | Abliterado, vision intacta, 8,2 GB |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 | 9,7B | no disponible | other | no disponible | Modelo base sin abliterar |
| divinetribe/...-abliterated-GGUF | no disponible | no disponible | other | GGUF, Windows/Linux/Nvidia/AMD | Misma ablacion, formato alternativo |

No se dispone de datos de benchmarks ni de modelos comparables adicionales de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion reduce los rechazos, pero no garantiza que desaparezcan por completo; el juicio propio del modelo queda debilitado y la responsabilidad del uso recae en el usuario.
- La ablacion puede degradar la coherencia o la calidad general fuera de los casos de prueba mostrados; la evaluacion del autor se limita a 12 preguntas legales, 6 preguntas benignas y 6 escenarios de emergencia.
- Riesgo de alucinacion no cuantificado; la model card advierte de que las respuestas de primeros auxilios no constituyen consejo medico y el modelo puede equivocarse en detalles.
- La prueba multimodal identifico el texto "MLX 42" como "MX42", lo que sugiere errores de transcripcion en OCR.
- La longitud de contexto, los idiomas soportados y el comportamiento de tool calling no estan documentados.
- Licencia "other" heredada del modelo base: es necesario consultar las condiciones de allenai antes de cualquier uso comercial.
- Solo ejecutable en Apple Silicon: en Windows, Linux o GPUs Nvidia/AMD hay que usar el build GGUF del mismo autor.
- Modelo con 0 descargas y 0 likes en el momento de la ficha, publicado el mismo dia: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-6bit-mlx
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor: https://huggingface.co/divinetribe
