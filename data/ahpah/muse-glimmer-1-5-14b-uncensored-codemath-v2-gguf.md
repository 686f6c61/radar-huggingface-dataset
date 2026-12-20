# ahpah/Muse-Glimmer-1.5-14B-Uncensored-CodeMath-v2-GGUF

## Resumen

Muse Glimmer 1.5 14B Uncensored CodeMath v2 es una derivacion experimental de 14,03 mil millones de parametros publicada por el usuario ahpah en formato GGUF para llama.cpp. Parte del modelo base AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF (a su vez basado en Meta Muse Glimmer 1.5 30B) y aplica poda estructurada, destilacion por capas y post-entrenamiento supervisado para reducir el tamano a la mitad manteniendo los 52 bloques transformer y un ancho residual de 6.656.

El modelo esta especializado en codigo y matematicas, con una plantilla de chat de respuesta directa sin canal de razonamiento separado, sin tool calling y sin soporte de imagen. Su relevancia practica es que cabe en una GPU de consumo con 12 GB de VRAM (el autor reporta 53/53 capas en una RTX 5070 y 64,4 tokens/s de generacion), aunque la propia model card advierte de una precision limitada: solo 4 de 9 funciones Python pasaron sus comprobaciones y 5 de 11 respuestas de matematicas, logica y trazado fueron correctas en las pruebas locales del autor.

No hay informacion sobre idiomas soportados ni se han publicado resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 52 bloques, ancho residual 6.656, feed-forward de 6.656 canales por bloque (arquitectura `muse-glimmer`) |
| Parametros totales | 14.032.465.408 (14,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en las pruebas del autor; no se especifica contexto maximo nativo |
| Tipos de cuantizacion | GGUF con down projections en Q8_0 y filas gate/up en su codificacion original; KV cache q8_0 en los ejemplos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (7.416.841.152 bytes, SHA-256 76855e6138fdb1294ab4e15a60b5304002bb05fd43d8185c747cf0ed9c5ae19d) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 52 bloques con ancho residual de 6.656 y 19.968 canales de feed-forward en el modelo fuente de 27,85B, reducidos a 6.656 canales por bloque en esta derivacion. El proceso de construccion tuvo cuatro etapas: poda estructurada reteniendo los canales de feed-forward con mayor contribucion combinada de activacion media y RMS, ponderada por la norma de la columna de salida (sesgada hacia muestras de codigo y matematicas); destilacion por capas mediante minimos cuadrados regularizados ajustando las down projections a las salidas originales sobre 49.152 tokens de Magicoder OSS Instruct y GSM8K, mas 5.120 tokens para la fuerza de actualizacion por capa; post-entrenamiento supervisado con adaptadores LoRA de rango 8 en las down projections y ajustes de normalizacion, 240 pasos de 512 posiciones y 51.751 tokens objetivo de asistente, incluyendo ejemplos de MBPP y ejercicios generados; y exportacion con adaptadores fusionados y down projections en Q8_0.

El autor advierte de que el conocimiento factual no se puede aislar limpiamente con este metodo de poda. La etiqueta "uncensored" identifica la variante de origen, pero el comportamiento de rechazo de esta derivacion no ha sido evaluado de forma independiente.

## Capacidades

- Generacion de texto conversacional con plantilla de respuesta directa.
- Programacion en Python: generacion de funciones y codigo, aunque con precision limitada (4 de 9 funciones superaron las pruebas del autor).
- Aritmetica, logica y trazado de codigo a nivel basico.
- Sin canal de razonamiento separado ni etiquetas think.
- Sin soporte de tool calling ni function calling.
- Sin soporte de imagen ni audio.
- Capacidades multilingues: no disponibles (no se documenta ningun idioma).
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Asistente de codigo local en portatil o sobremesa con GPU de 12 GB: el modelo cabe completo en una RTX 5070 con 6,5 GB de buffer CUDA, lo que permite prototipar generacion de funciones Python sin conexion.
- Generacion de fragmentos de codigo en entornos sin acceso a la nube: util para autocompletado o borradores de funciones que luego se revisan manualmente, dado que solo 4 de 9 funciones pasaron las pruebas del autor.
- Practica de ejercicios de matematicas y logica en local: sirve como banco de pruebas para evaluar la calidad de modelos podados en tareas aritmeticas y de razonamiento, aunque la tasa de acierto reportada es del 5/11.
- Investigacion sobre poda estructurada y destilacion: el modelo y su manifiesto de construccion permiten reproducir y comparar tecnicas de reduccion de 27,85B a 14,03B sobre un transformer de 52 bloques.
- Despliegue en llama.cpp con `llama-server`: el ejemplo de la model card (puerto 18514, `-ngl 99`, contexto 4.096, KV cache q8_0) sirve como base para un endpoint local compatible con la API de OpenAI.
- Evaluacion de plantillas de respuesta directa: el modelo usa una plantilla Jinja sin canal de razonamiento, util para comparar el efecto de eliminar cadenas de pensamiento en tareas de codigo y matematicas.
- Pruebas de seguridad y comportamiento de rechazo: al tratarse de una variante "uncensored" no evaluada, puede usarse en estudios sobre tasas de rechazo, aunque el autor advierte de que las salidas pueden ser inseguras o inexactas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye pruebas locales del autor en una RTX 5070 con 12 GB de VRAM, contexto de 4.096 tokens y un slot:

| Medicion | Resultado |
|---|---:|
| Capas en GPU | 53/53 incluyendo salida |
| Buffer CUDA del modelo | 6.509,50 MiB |
| Embeddings de entrada mapeados en CPU | 551,09 MiB |
| Velocidad de generacion (primeros 8 prompts) | 64,4 tokens/s |

| Prueba | Superadas | Falladas |
|---|---:|---:|
| Python | 4 | 5 |
| Aritmetica, logica y trazado | 5 | 6 |

## Requisitos de hardware

- VRAM estimada: 6,5 GB de buffer CUDA para el modelo en la configuracion del autor, mas 551 MiB de embeddings en CPU; el archivo GGUF ocupa 7,4 GB en disco.
- GPU recomendadas: RTX 5070 de 12 GB (probada por el autor); cualquier GPU con 8-12 GB de VRAM deberia poder alojar el modelo con `-ngl 99` segun la configuracion reportada.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB como la RTX 5070; no hay datos para tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp con soporte de la arquitectura `muse-glimmer` (build CUDA), `llama-server` con `--jinja`, LM Studio con backend CUDA 12 (llama.cpp 2.87.1). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 64,4 tokens/s de generacion en RTX 5070 excluyendo el procesamiento del prompt, con contexto de 4.096 y un slot.
- Nota: algunos runtimes muestran "30B" porque infieren la familia a partir de los 52 bloques; el recuento real de llama.cpp es 14,03B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Muse Glimmer 1.5 14B Uncensored CodeMath v2 (este) | 14,03B | 4.096 en pruebas | Apache 2.0 | GGUF en Hugging Face | Poda y destilacion de 27,85B a 14,03B; 4/9 Python y 5/11 matematicas |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF (modelo base) | ~27,85B (texto) | No disponible | Apache 2.0 | GGUF en Hugging Face | Fuente de la poda, variante IQ3_XXS |
| Meta Muse Glimmer 1.5 30B | 30B | No disponible | No disponible | Hugging Face (meta-models) | Modelo original de Meta |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas.

## Limitaciones y advertencias

- Precision limitada documentada por el autor: 4 de 9 funciones Python y 5 de 11 respuestas de matematicas, logica y trazado fueron correctas; revisar el codigo generado antes de ejecutarlo y verificar los calculos de forma independiente.
- La poda estructurada sesgada hacia codigo y matematicas degrada el conocimiento factual, que no se puede aislar limpiamente con este metodo.
- La etiqueta "uncensored" procede de la variante de origen; el comportamiento de rechazo de esta derivacion no ha sido evaluado y las salidas pueden ser inseguras o inexactas.
- Sin soporte de tool calling, function calling, agentes, imagen, audio ni canal de razonamiento separado.
- Idiomas soportados no documentados; no hay evidencia de capacidades multilingues.
- Contexto probado de 4.096 tokens; el contexto maximo nativo no se especifica.
- Requiere un build de llama.cpp con soporte de la arquitectura `muse-glimmer`; algunos runtimes informan erroneamente de 30B parametros.
- Licencia Apache 2.0 heredada de AtomicChat, con el archivo LICENSE incluido en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ahpah/Muse-Glimmer-1.5-14B-Uncensored-CodeMath-v2-GGUF
- Modelo base (AtomicChat 30B IQ3_XXS): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset Magicoder OSS Instruct: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Manifiesto de construccion: https://huggingface.co/ahpah/Muse-Glimmer-1.5-14B-Uncensored-CodeMath-v2-GGUF/blob/main/Muse-Glimmer-1.5-14B-Uncensored-CodeMath-v2.json
- Resultados de pruebas: https://huggingface.co/ahpah/Muse-Glimmer-1.5-14B-Uncensored-CodeMath-v2-GGUF/blob/main/v2-tests.json , https://huggingface.co/ahpah/Muse-Glimmer-1.5-14B-Uncensored-CodeMath-v2-GGUF/blob/main/extra-tests.json , https://huggingface.co/ahpah/Muse-Glimmer-1.5-14B-Uncensored-CodeMath-v2-GGUF/blob/main/functional-tests.txt
