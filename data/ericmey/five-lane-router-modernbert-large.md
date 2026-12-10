# ericmey/five-lane-router-modernbert-large

## Resumen

Five-Lane Router (ModernBERT-large) es un clasificador de texto afinado por el desarrollador independiente ericmey a partir de `answerdotai/ModernBERT-large`. Su funcion no es generar respuestas, sino decidir, antes de invocar ningun modelo mayor, que tipo de respuesta requiere una peticion de usuario dentro de un asistente personal: `chat`, `image`, `search`, `audio` o `video`. Sustituye a un modelo generativo de 9B parametros (una variante interna de Qwen3.5-9B cuantizada en GPTQ y servida con vLLM) que realizaba esa misma tarea de enrutado.

El modelo tiene 395.836.421 parametros y una ventana de 512 tokens, truncada por la izquierda para conservar el final de las conversaciones largas. Se distribuye con licencia Apache 2.0 y pesos en safetensors, y esta pensado para despliegue en el borde: el autor lo ejecuta como motor TensorRT FP16 en una NVIDIA Jetson Orin Nano. Es relevante porque demuestra que una tarea de clasificacion estrecha puede resolverse con un encoder de 400M en lugar de un generativo de 9B, con una reduccion de latencia de un orden de magnitud en la configuracion medida.

En el momento de la publicacion el modelo esta integrado en el asistente del autor pero aun no sirve trafico en produccion; el enrutado real sigue haciendolo el modelo de 9B. El repositorio es pequeno (1,6 GB) y acumula 18 descargas y 0 likes, lo que lo situa como un artefacto de nicho orientado a quienes construyen asistentes con enrutado por intencion en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer con atencion linear y RoPE), cabeza de clasificacion de 5 clases |
| Parametros totales | 395.836.421 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado por la izquierda) |
| Tipos de cuantizacion | no disponible en la model card; el autor despliega en TensorRT FP16 y exporta a ONNX |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,6 GB); exportacion a ONNX incluida en el codigo |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-large`, un encoder transformer que incorpora atencion linear, embeddings rotatorios (RoPE) y una longitud de contexto nativa muy superior a la que aqui se usa. Sobre esa base se anade una cabeza de clasificacion con cinco etiquetas en el orden `chat, image, search, audio, video`. La entrada se formatea como las ultimas ocho intervenciones de la conversacion, una por linea, con el patron `role: text` y solo turnos `user` y `assistant`, de modo que la peticion a enrutar ocupa la ultima linea.

El ajuste fino se realizo sobre el dataset `ericmey/five-lane-router`: 2.334 filas de entrenamiento y 19 de validacion, con los mismos identificadores, textos y etiquetas que los ficheros usados en el entrenamiento (el autor publica los SHA-256 de ambos conjuntos). Se entrenaron 3 epocas con batch 8 y acumulacion de gradiente 4 (batch efectivo 32), tasa de aprendizaje 3e-5 con AdamW (weight decay 0,01), 10 por ciento de warmup lineal seguido de decaimiento lineal, entropia cruzada con pesos de clase por raiz cuadrada inversa normalizados a media 1, autocast bf16 y semilla 42, todo en una unica NVIDIA RTX 5090. El autor documenta un ajuste iterativo relevante: un candidato anterior entrenado con menos datos fallo en un conjunto sellado enviando a `image` una peticion de chat que mencionaba dibujar; tras anadir 253 filas de contraste para ese patron de fallo se entreno el modelo actual, evaluado una sola vez sobre un conjunto sellado nuevo.

## Capacidades

- Clasificacion de intencion en cinco vias (`chat`, `image`, `search`, `audio`, `video`) con salida de probabilidades para todas las clases.
- Enrutado previo a un modelo generativo: decide que subsistema debe atender la peticion antes de ejecutar ningun LLM grande.
- Manejo de conversaciones multi-turno: procesa hasta las ultimas ocho intervenciones, con truncado por la izquierda para no perder la peticion final.
- Deteccion de peticiones vacias o incompletas (por ejemplo, "make me one") y su envio a `chat`, comportamiento verificado en el conjunto sellado del autor.
- Capacidad de servir como motor TensorRT con API HTTP minima (`POST /v1/route`, `GET /health`) y exportacion verificada a ONNX con paridad de logits frente a PyTorch.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni vision; es exclusivamente un clasificador.

## Casos de uso

- Enrutado de intencion en asistentes personales: el modelo recibe las ultimas ocho intervenciones y devuelve la via adecuada, de modo que el orquestador solo invoca el modelo de imagen, audio, busqueda o chat cuando corresponde, ahorrando llamadas a modelos grandes.
- Despliegue en el borde: con 395M parametros y exportacion a TensorRT FP16 cabe en dispositivos como la Jetson Orin Nano, lo que permite clasificar localmente sin enviar la conversacion a un servidor.
- Reduccion de coste en pipelines con LLM: sustituir una llamada a un generativo de 9B por una clasificacion de encoder rebaja el coste por peticion y libera la GPU para las tareas que realmente requieren generacion.
- Filtrado previo en sistemas de atencion al cliente: clasificar si el usuario pide una imagen, un audio o una busqueda permite derivar a modulos especializados y mantener el modelo conversacional centrado en el dialogo.
- Puerta de calidad en pipelines de CI: el script `evaluate_router.py` y el banco publico congelado de 60 casos permiten usar el modelo como prueba de regresion ante cambios en el formato de entrada o en la logica de etiquetas.
- Prototipado rapido de clasificadores de intencion: al estar afinado sobre un dataset publico y pequeno (2.334 filas), sirve de plantilla para adaptar el esquema de cinco vias a otros dominios con pocos datos.
- Enrutado en asistentes de voz o domotica: distinguir entre una orden conversacional, una peticion de busqueda y una solicitud de audio antes de activar el subsistema correspondiente.

## Benchmarks y rendimiento

El autor publica una unica prueba ciega sellada con 60 casos retenidos, ejecutada tres veces por cada enrutador (180 llamadas), con los casos redactados al margen de los datos de entrenamiento y verificados contra fugas.

| Metrica | Router generativo 9B | Este modelo |
|---|---|---|
| Rutas correctas | 175 / 180 | 180 / 180 |
| Mensajes de chat enviados a image/audio/video | 0 | 0 |
| Peticiones image/audio/video/search enviadas a chat | 2 / 120 | 0 / 120 |
| Peticiones vacias enviadas a chat | 9 / 9 | 9 / 9 |
| Latencia p50 / p95 (cliente) | 771 / 1.269 ms | 42 / 45,6 ms |

El propio autor advierte de que se trata de un unico conjunto de 60 casos, no de una prueba sostenida en produccion, y de que el modelo es determinista, por lo que las tres repeticiones coinciden: la lectura justa es 60 de 60 casos distintos. Ademas, los casos se redactaron para explorar los limites entre vias y no se muestrearon del trafico real, de modo que el cero errores es compatible con una tasa de error de hasta aproximadamente el 5 por ciento si se interpretara como muestra aleatoria. Las latencias se midieron de extremo a extremo desde un cliente en la misma red e incluyen la tokenizacion, pero con hardware distinto (Jetson Orin Nano para este modelo, servidor con GPU Intel Arc para el 9B), por lo que comparan llamadas de enrutado en una configuracion concreta y no la velocidad de los modelos.

Como evaluacion publica y reproducible, el autor ofrece un banco congelado de 60 casos equilibrados y redactados por el, sobre el que el modelo puntua 58/60 frente a 46/60 de una linea base TF-IDF predeclarada. Ese banco se escribio despues del entrenamiento y con conocimiento de las reglas de etiquetado, por lo que es un conjunto de regresion y docencia, no un holdout ciego independiente; los dos fallos del modelo son casos limite de `search` y quedan visibles en los resultados en bruto del repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card. Con 395,8M parametros, en FP16 los pesos ocupan aproximadamente 0,8 GB y en bf16 lo mismo; en FP32, unos 1,6 GB, mas activaciones y overhead del runtime.
- GPU recomendadas: el autor entreno en una NVIDIA RTX 5090 y despliega en una NVIDIA Jetson Orin Nano como motor TensorRT FP16. Cualquier GPU con soporte CUDA y al menos unos pocos GB de VRAM deberia poder ejecutarlo.
- GPU de consumo: si, cabe holgadamente en tarjetas de consumo actuales; el propio autor lo ejecuta en un SoC integrado de borde.
- Opciones de despliegue: TensorRT mediante `code/serve_trt.py` (API HTTP con `POST /v1/route` y `GET /health`), ONNX mediante `code/export_onnx.py`, y PyTorch con la pipeline de Transformers. El autor indica que el banco publico se cargo con Transformers 5.17.0 y que una version anterior, 4.57.6, no pudo cargar el tokenizador `TokenizersBackend` publicado.
- Latencia y throughput: en la configuracion medida por el autor, p50 de 42 ms y p95 de 45,6 ms de extremo a extremo incluyendo tokenizacion, como motor TensorRT en Jetson Orin Nano. El autor advierte de que los pesos PyTorch correran a velocidades distintas segun el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Five-Lane Router (ModernBERT-large) | 395,8M | 512 tokens | Clasificacion de intencion en 5 vias | Apache 2.0 | Hugging Face, 18 descargas |
| Router generativo 9B del autor (Qwen3.5-9B GPTQ, thinking desactivado) | 9B (no confirmado en detalle) | no disponible | Enrutado por generacion | no disponible | Interno, no publicado |
| Linea base TF-IDF del autor | no aplica | no aplica | Clasificacion de intencion en 5 vias | no disponible | Incluida en el repositorio de evaluacion |
| `answerdotai/ModernBERT-large` (modelo base) | no disponible en la informacion | contexto nativo largo (no detallado) | Encoder de proposito general | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada; la unica comparacion cuantitativa publicada es la del conjunto sellado del propio autor frente a su router generativo de 9B y la del banco publico frente a la linea base TF-IDF.

## Limitaciones y advertencias

- Solo ingles: el modelo se entreno y etiqueta exclusivamente en ingles, por lo que su uso con conversaciones en castellano no esta validado.
- Ambito muy estrecho: no genera texto ni razona; cualquier uso fuera de la clasificacion en cinco vias carece de sentido.
- Evidencia limitada: el resultado de 180/180 proviene de un unico conjunto de 60 casos redactados para explorar fronteras entre clases, no de trafico real; el propio autor senala que el cero errores es compatible con una tasa de error de hasta el 5 por ciento en la interpretacion mas favorable.
- El banco publico de 58/60 no es un holdout ciego: se redacto despues del entrenamiento con conocimiento de las reglas de etiquetado, y sus dos fallos son casos limite de `search`.
- Sensibilidad al formato de entrada: el modelo espera turnos `user` y `assistant` con el patron `role: text`, la peticion en la ultima linea y truncado por la izquierda a 512 tokens; desviarse de ese formato degrada la clasificacion.
- Riesgo de alucinacion de clase: al ser un clasificador determinista, ante entradas ambiguas o fuera de distribucion asignara una de las cinco vias con alta confianza sin senal de incertidumbre calibrada.
- Sesgos: no se documentan analisis de sesgo en la model card; el dataset de 2.334 filas procede de un asistente personal y puede no representar la distribucion de otros usuarios.
- Estado de produccion: en el momento de la publicacion el modelo esta integrado pero no sirve trafico real; el enrutado en produccion lo sigue haciendo el modelo de 9B.
- Compatibilidad de runtime: requiere Transformers 5.17.0 o superior para cargar el tokenizador publicado; versiones anteriores fallan.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ericmey/five-lane-router-modernbert-large
- Dataset de entrenamiento: https://huggingface.co/datasets/ericmey/five-lane-router
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Resultados y recibos de la evaluacion publica: `evals/results/v2/README.md` (dentro del repositorio del modelo)
- Tutorial de evaluacion: `evals/TUTORIAL.md` (dentro del repositorio del modelo)
- Script de entrenamiento portable: `code/train_router.py`
- Script exacto de entrenamiento: `code/train_modernbert.py`
- Script de evaluacion: `code/evaluate_router.py`
- Exportacion a ONNX: `code/export_onnx.py`
- Servidor TensorRT: `code/serve_trt.py`
- Verificacion de exportacion: `code/verify_export.py`
- Puerta de evaluacion: `code/run_gate.py`
