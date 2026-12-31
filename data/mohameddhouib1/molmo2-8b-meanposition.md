# MohamedDhouib1/Molmo2-8B-MeanPosition

## Resumen

Molmo2-8B-MeanPosition es un checkpoint multimodal de tipo imagen-texto a texto derivado de allenai/Molmo2-8B, publicado por Mohamed Dhouib como parte del trabajo LoPP (Learning Rotary Positions for Visual Token Merging). El modelo resuelve el problema de asignar una posicion rotatoria coherente a los tokens visuales cuando varios parches de imagen se fusionan en un unico token, algo necesario para reducir el coste computacional de la atencion en modelos de vision-lenguaje. En concreto, este checkpoint es la linea base sin LoPP: tras una fusion de tokens, cada plano rotatorio utiliza la media aritmetica de las posiciones originales de los miembros del cluster.

El modelo mantiene los 8.734.841.296 parametros del Molmo2-8B original, se distribuye en safetensors bf16 (17,5 GB en el repositorio) y aplica adaptadores LoRA de rango 32 de forma separada, por lo que fusionar los adaptadores en los pesos bf16 altera los logits. Su relevancia actual es metodologica: sirve como referencia reproducible para evaluar tecnicas de compresion de tokens visuales con ratios de eliminacion del 66 %, 75 % y 90 %, y esta pensado para investigacion y evaluacion mas que para despliegue en produccion.

La licencia es Apache 2.0, heredada del modelo base, con las advertencias de uso responsable de Ai2 y las restricciones academicas o no comerciales de algunos de los 118 datasets empleados en el ajuste supervisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) basado en Molmo2-8B, con fusion de tokens visuales y embeddings posicionales rotatorios |
| Parametros totales | 8.734.841.296 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), con codigo personalizado (`trust_remote_code`) y adaptadores LoRA de rango 32 |

## Arquitectura y entrenamiento

El checkpoint parte de allenai/Molmo2-8B y anade una etapa de post-entrenamiento en dos fases de 2.000 pasos cada una, ejecutada sobre 64 GPU H100. En la segunda fase se introduce la fusion de tokens visuales. Los datos provienen de 118 datasets de la mezcla de ajuste supervisado de Molmo2, algunos de ellos solo parcialmente disponibles. El modelo aplica adaptadores LoRA de rango 32 de forma independiente, y la model card advierte de que fusionarlos en los pesos bf16 modifica los logits.

La innovacion tecnica que motiva este checkpoint es el mecanismo de posiciones para tokens fusionados. En el articulo de LoPP, el modelo agrupa los tokens de parche visual en la entrada de la capa 1 del modelo de lenguaje (indice cero) mediante k-center, DPC, k-means o aglomeracion, con ratios objetivo de eliminacion del 66 %, 75 % y 90 %. LoPP predice las posiciones a partir del estado oculto del token, por separado para cada cabeza clave/valor y cada plano rotatorio lento (aquel que gira como maximo dos veces a lo largo de la ventana visual). En este checkpoint sin LoPP, cada plano rotatorio emplea la media aritmetica de las posiciones originales de los miembros del cluster, que es la regla `--merge-rule mean` documentada para la evaluacion. Se preservan los delimitadores visuales y los separadores de fila.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`) y descripcion de imagenes.
- Razonamiento multimodal sobre contenido visual, heredado de la familia Molmo2.
- Procesamiento de peticiones conversacionales multiturno mediante plantilla de chat (`apply_chat_template`).
- Evaluacion de compresion de tokens visuales con ratios de eliminacion del 66 %, 75 % y 90 % y distintas reglas de agrupacion (k-center, DPC, k-means, aglomerativa).
- Inferencia con tokens completos en Transformers y evaluacion comprimida con el codigo nativo de LoPP.
- Procesamiento de video en la evaluacion (requiere `torchcodec` y bibliotecas compartidas de FFmpeg), segun la documentacion del codigo.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Linea base de referencia para investigacion en compresion de tokens visuales: se usa con el script `eval/image/run_image.py` y `--merge-rule mean` para comparar los resultados de LoPP frente a la asignacion por media aritmetica en CountBench y otros conjuntos, con ratios de eliminacion de hasta el 90 %.
- Reproduccion de resultados academicos: permite replicar las puntuaciones publicadas ejecutando la evaluacion nativa con `OMP_NUM_THREADS=1`, condicion con la que las ocho repeticiones de LoPP coincidieron exactamente con las puntuaciones publicadas.
- Ablacion de reglas de fusion: al fijar la regla de posicion a la media aritmetica, aísla el efecto de la tecnica de agrupacion (k-center, DPC, k-means, aglomerativa) y de la capa de fusion sobre el rendimiento del modelo.
- Investigacion sobre eficiencia de atencion en vision-lenguaje: eliminar hasta el 90 % de los tokens de parche reduce el coste de atencion; este checkpoint permite medir la perdida de precision asociada frente a un modelo que predice posiciones aprendidas.
- Descripcion de imagenes en entornos de prototipado: el ejemplo de la model card carga una imagen RGB y genera una descripcion con `max_new_tokens=64` y decodificacion greedy, util para validar la instalacion con CUDA 12.8, PyTorch 2.9.1 y transformers 4.57.6.
- Evaluacion de robustez del procesamiento de imagen: al ser sensible al numero de hilos de preprocesado (solo con `OMP_NUM_THREADS=1` se reproducen los tensores de forma determinista), sirve para auditar la variabilidad numerica de pipelines de vision.
- Estudio de adaptadores LoRA en modelos multimodales: la separacion de adaptadores de rango 32 permite analizar el efecto de fusionarlos en bf16 sobre los logits y la calidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la evaluacion en CountBench con ratios de eliminacion del 66 %, 75 % y 90 %, y el grupo `countbench` de la familia 8b, pero no incluye cifras de puntuacion en la informacion proporcionada.

## Requisitos de hardware

- Peso del checkpoint en bf16: 17,5 GB en el repositorio, con 8.734.841.296 parametros; en inferencia bf16 se requiere capacidad de VRAM suficiente para los pesos mas las activaciones y la cache KV, que no se detallan en la informacion disponible.
- Entrenamiento documentado: 64 GPU H100, dos fases de 2.000 pasos cada una.
- Ejemplo de inferencia verificado con CUDA 12.8, PyTorch 2.9.1, torchvision 0.24.1, transformers 4.57.6, einops 0.8.2 y Pillow 11.3.0.
- Compatibilidad con GPU de consumo: no disponible; el tamano de 8,7 mil millones de parametros en bf16 sugiere que no cabe en tarjetas de 16 GB sin cuantizar, pero no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` y `AutoProcessor` bajo `trust_remote_code`; evaluacion nativa con `torchrun` y los scripts `scripts/hf_to_native.py`, `eval/image/run_image.py` y `eval/image/score_requests.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Dependencias de evaluacion: `omegaconf==2.3.1` (la version 2.4 rechaza la configuracion de muestreo) y `torchcodec==0.9.0` con FFmpeg para decodificar video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| MohamedDhouib1/Molmo2-8B-MeanPosition | 8.734.841.296 | no disponible | Linea base sin LoPP, posicion por media aritmetica | Apache 2.0 |
| allenai/Molmo2-8B | No disponible en la informacion proporcionada | no disponible | Modelo base de vision-lenguaje | Apache 2.0 |
| Otros modelos de 8B multimodales | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base declarado.

## Limitaciones y advertencias

- El checkpoint proviene de una unica ejecucion de entrenamiento y hereda las limitaciones y sesgos de Molmo2-8B.
- No implementa LoPP: utiliza la media aritmetica de posiciones, por lo que no debe interpretarse como el metodo propuesto en el articulo.
- Fusionar los adaptadores LoRA de rango 32 en los pesos bf16 cambia los logits; hay que mantener los adaptadores separados para reproducir el comportamiento publicado.
- Requiere `trust_remote_code`; el autor recomienda revisar los archivos Python incluidos antes de habilitarlo.
- La fusion de tokens puede eliminar informacion visual relevante con ratios de hasta el 90 %; los delimitadores visuales y separadores de fila se preservan, pero no hay datos sobre la perdida de precision.
- El preprocesado de imagen debe ejecutarse con `OMP_NUM_THREADS=1`; otros valores de hilos alteran ligeramente los tensores de imagen y rompen la reproducibilidad.
- La conversion con `scripts/hf_to_native.py` enlaza los pesos en lugar de copiarlos, por lo que los archivos descargados deben permanecer disponibles.
- La version 2.4 de OmegaConf rechaza la configuracion de muestreo de la evaluacion; hay que fijar `omegaconf==2.3.1`.
- Aunque la licencia de los pesos es Apache 2.0, algunos de los 118 datasets de entrenamiento tienen restricciones academicas o no comerciales que deben revisarse para el caso de uso concreto.
- Ai2 recomienda uso en investigacion y educacion segun sus Responsible Use Guidelines.
- Idiomas soportados y longitud de contexto no documentados; no se deben asumir prestaciones multilingues.
- Riesgo de alucinacion y sesgos especificos: no cuantificados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MohamedDhouib1/Molmo2-8B-MeanPosition
- Modelo base: https://huggingface.co/allenai/Molmo2-8B
- Licencia y uso del modelo base: https://huggingface.co/allenai/Molmo2-8B#license-and-use
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
- Citacion del trabajo: `@misc{lopp_dhouib, title = {LoPP: Learning Rotary Positions for Visual Token Merging}, author = {Mohamed Dhouib}, note = {Under review}}`
