# nativ-community/GLM-5.4-4bit

## Resumen

GLM-5.4-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo multimodal GLM-5.4 desarrollado por Z.ai (zai-org), publicada por la comunidad nativ-community para su ejecucion en Apple silicon. El modelo original es un transformer de tipo mixture-of-experts (MoE) con capacidad de procesamiento de texto, imagenes y video, orientado a tareas de generacion de codigo, preguntas sobre imagenes y prompts de video cortos.

La conversion emplea cuantizacion afin de 4 bits con grupos de 64 sobre las matrices de los expertos, manteniendo en precision original el vision tower, los embeddings, la cabeza de salida, los routers, las puertas de bucle y las proyecciones de normalizacion. El repositorio ocupa 422,37 GB repartidos en 79 ficheros de pesos safetensors, lo que exige hardware con memoria unificada muy elevada (el autor lo probo en un Mac Studio con 512 GB).

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de gran escala en hardware de Apple mediante MLX, sin necesidad de GPU dedicadas, a cambio de renunciar a la cabeza opcional de prediccion multi-token y de asumir las limitaciones documentadas en la model card sobre sensibilidad visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con 78 capas de decodificador y bucle de 106 pasos (28 capas centrales reutilizadas dos veces) |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no se infiere tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no evaluada; el autor menciona un umbral de atencion dispersa con un prompt de 2.201 tokens) |
| Tipos de cuantizacion | 4-bit MLX affine con grupos de 64 (pesos de expertos); vision tower, embeddings, cabeza de salida, routers, puertas de bucle, normalizacion e indexer en precision original; bias de correccion de routing en FP32 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | glm-5.4 (licencia propia, etiquetada como "other" en HF) |
| Formato de pesos | safetensors (79 ficheros, 422,37 GB), libreria mlx / mlx-vlm |

## Arquitectura y entrenamiento

GLM-5.4 es un modelo transformer de tipo mixture-of-experts con capacidades multimodales (image-text-to-text y video-text-to-text). El decodificador recorre 78 capas en 106 pasos, reutilizando dos veces las 28 capas centrales mediante un mecanismo de bucle (implementado en el fichero `glm_loop.py` del repositorio). La model card menciona ademas un "sparse attention threshold" y un conjunto de proyecciones de scoring de un indexer, lo que sugiere un mecanismo de atencion dispersa en el modelo original.

El proceso de conversion partio de las matrices MXFP8 del checkpoint original, que se desempaquetaron a BF16 y se cuantizaron con MLX affine 4-bit en grupos de 64. Se omitio la cabeza opcional de prediccion multi-token (multi-token prediction head), de modo que la exportacion usa decodificacion autorregresiva estandar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas, con un modo de razonamiento configurable (`reasoning_effort`, por ejemplo "low"), que abre un bloque de razonamiento delimitado por etiquetas think.
- Generacion de codigo, segun la model card ("use it for coding").
- Comprension de imagenes (image-text-to-text): el autor verifico la identificacion de formas geometricas de colores sobre fondo blanco.
- Comprension de video corto (video-text-to-text): el autor verifico la identificacion de un cuadrado rojo en un video corto.
- Multilingue limitado a ingles y chino.
- Decodificacion autorregresiva estandar; sin cabeza de prediccion multi-token.
- No se documenta soporte de tool calling, agentes ni function calling en la informacion disponible.

## Casos de uso

- Asistente de programacion en local sobre Apple silicon: el modelo puede generar y revisar codigo en un Mac Studio con 512 GB de memoria unificada, evitando el envio de codigo propietario a servicios en la nube.
- Analisis de capturas de pantalla: el ejemplo de la model card (`ask("What does the error message say?", image="screenshot.png")`) muestra el uso para leer mensajes de error en imagenes, util en soporte tecnico o depuracion.
- Revision de imagenes con contenido uniforme o sencillo: identificacion de formas y colores en imagenes generadas o diagramas simples, con la advertencia de que la sensibilidad al color debe validarse de forma independiente.
- Analisis de clips de video cortos: descripcion o deteccion de objetos concretos en videos breves, por ejemplo en catalogacion de material audiovisual.
- Procesamiento de documentos en ingles y chino: resumenes, extraccion de informacion y preguntas sobre texto en ambos idiomas.
- Prototipado e investigacion en MLX: como referencia de conversion 4-bit de un MoE multimodal grande para estudiar cuantizacion, atencion dispersa y mecanismos de bucle de capas.
- Entornos con requisitos estrictos de confidencialidad: la ejecucion local en Apple silicon permite trabajar sin conexion una vez descargados los 422,37 GB de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta comprobaciones cualitativas: recarga estricta del checkpoint, dos prompts de texto cortos, identificacion de un circulo azul, un cuadrado verde y un circulo rojo sobre fondo blanco, identificacion de un cuadrado rojo en un video corto y recuperacion de una palabra clave en un prompt de 2.201 tokens. No se reportan MMLU, HumanEval, GSM8K ni metricas de throughput.

## Requisitos de hardware

- Memoria: los pesos ocupan 422,37 GB; el autor recomienda memoria adicional para el sistema operativo, activaciones y cache de atencion. El entorno de prueba fue un Mac Studio con 512 GB de memoria unificada.
- GPU compatibles: exclusivamente Apple silicon con MLX (el entorno probado usa `mlx==0.33.0` y `mlx-vlm==0.8.6`). No se documenta soporte para GPU NVIDIA ni AMD.
- GPU de consumo: no cabe en ninguna GPU de consumo actual (el minimo practico es un Mac con 512 GB de memoria unificada).
- Despliegue: carga mediante `mlx-vlm` con `trust_remote_code=True`, lo que ejecuta localmente `glm_loop.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa `max_tokens=128`, `temperature=0.0` y `prefill_step_size=128`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-community/GLM-5.4-4bit | no disponible | no disponible | texto, imagen, video | glm-5.4 (other) | Hugging Face, MLX |
| zai-org/GLM-5.4 (original) | no disponible | no disponible | texto, imagen, video | glm-5.4 | Hugging Face, MXFP8 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con el checkpoint original `zai-org/GLM-5.4`, del que esta version deriva por cuantizacion a 4-bit (la original conserva las matrices MXFP8 y la cabeza opcional de prediccion multi-token). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sensibilidad al color: en pruebas separadas el modelo identifico mal el color de dos imagenes con relleno uniforme y de un video con relleno uniforme; restaurar las proyecciones de atencion y compartidas en MXFP8 no corrigio esos errores. Cualquier resultado visualmente sensible debe comprobarse de forma independiente.
- Longitud de contexto: no evaluada; el autor solo comprobo la recuperacion de una palabra clave en un prompt de 2.201 tokens.
- Idiomas: solo ingles y chino; no se garantiza rendimiento en castellano.
- Capacidades no verificadas: no hay evidencia documentada de tool calling, uso como agente ni funcionamiento fiable de la cabeza de prediccion multi-token (omitida en la conversion).
- Riesgo de alucinacion: no cuantificado; al ser un modelo generativo autorregresivo sin datos de benchmarks, debe validarse antes de uso en produccion.
- Licencia: la licencia GLM-5.4 se aplica a los pesos y esta etiquetada como "other"; deben revisarse sus terminos antes de cualquier uso comercial. El codigo MLX-VLM incluido esta bajo licencia MIT.
- `trust_remote_code`: la carga requiere habilitar esta opcion, lo que ejecuta `glm_loop.py` en local; el autor recomienda revisar ese fichero antes de activarla.
- Requisitos de memoria muy altos: 422,37 GB de pesos mas overhead dejan fuera cualquier estacion de trabajo convencional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: la conversion no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/GLM-5.4-4bit
- Modelo base original: https://huggingface.co/zai-org/GLM-5.4
- Implementacion MLX del modelo (en el repositorio): glm_loop.py
- Carta del modelo de Nativ: https://runnativ.ai/
- Repositorio MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Licencia GLM-5.4 (en el repositorio): LICENSE
