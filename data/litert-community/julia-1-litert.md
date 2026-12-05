# litert-community/Julia-1-LiteRT

## Resumen

Julia-1-LiteRT es la conversión a LiteRT (el runtime de Google AI Edge para despliegue en dispositivos) del modelo de decisión Julia-1, desarrollado originalmente por SupersonicLabs. No es un modelo generativo: es un clasificador de texto que recibe un estado (texto libre o JSON), una pregunta tipada y entre 2 y 20 opciones, y devuelve una distribución de probabilidad sobre esas opciones en un único forward pass. Está pensado para tareas de enrutamiento y decisión estructurada en el borde, como clasificar tickets de soporte por equipo, urgencia o intención de reembolso.

La arquitectura subyacente es mmBERT-small, un encoder compacto multilingüe, al que SupersonicLabs añade un embedding de tipo de pregunta, dos capas de cabeza y un scorer de opciones que emite un logit por posición marcada con el token `<mask>`. Esta conversión conserva los pesos en float32 del checkpoint y externaliza la tabla de embeddings de tokens (256.000 filas × 384 dimensiones) a un fichero aparte en float16, lo que permite ejecutar el grafo en la GPU de un móvil Android con cómputo FP32 explícito.

Su relevancia actual es práctica: demuestra que un modelo de decisión de ~185 MB de grafo puede responder en 80-112 ms de tiempo de grafo en la GPU de un Samsung Galaxy S26, con una ventana de 512 tokens, y con paridad de respuestas verificada frente al runtime original del autor sobre 706 filas de validación en el dispositivo y 2.065 filas en CPU de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo mmBERT-small con embedding de tipo de pregunta, dos capas de cabeza y scorer de opciones (un logit por posición `<mask>`) |
| Parametros totales | no disponible (el grafo S512 ocupa 185.095.348 bytes en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (grafo S512) y 1.024 tokens (grafo S1024) |
| Tipos de cuantizacion | Pesos del grafo en float32; tabla de embeddings de tokens en float16 (196.608.000 bytes) o float32 (393.216.000 bytes) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`), más tabla de tokens binaria little-endian (`.bin`) y `tokenizer.json` |
| Tamano del repo | 0,6 GB |
| Pipeline | text-classification (también zero-shot-classification y routing) |
| Modelo base | SupersonicLabs/Julia-1 (relación: quantized) |
| Descargas / likes | 141 / 1 |

## Arquitectura y entrenamiento

El grafo LiteRT empaqueta el encoder mmBERT-small junto con el embedding de tipo de pregunta, las dos capas de cabeza y el scorer de opciones, manteniendo los pesos float32 del checkpoint original. El host asume el resto del trabajo: tokeniza la entrada, construye la secuencia insertando un marcador `<mask>` por cada opción, busca la fila correspondiente de cada token en la tabla de embeddings, ejecuta el grafo, lee los logits en las posiciones de los marcadores y aplica softmax para obtener las probabilidades. Esta separación entre grafo y tabla de tokens es lo que permite reducir el tamaño del modelo desplegado a costa de una indirección de memoria en el host.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión en sí no reentrena: es una exportación mediante litert-torch documentada en `REPRODUCE.md`, con scripts de conversión y verificación incluidos en el repositorio. La innovación técnica destacable es el esquema de decisión tipada (preguntas `choice`, `score` y `noul`) resuelto en un solo forward pass, junto con la verificación de equivalencia numérica frente al runtime del autor: desviación máxima de 0,0077 en probabilidades con tabla float16 y de 0,00005 con tabla float32.

## Capacidades

- Clasificación de texto con opciones definidas en tiempo de inferencia: entre 2 y 20 opciones por pregunta.
- Preguntas de tipo `choice`: devuelve la opción ganadora y la distribución completa de probabilidades.
- Preguntas de tipo `score`: devuelve el índice esperado sobre una rúbrica ordenada.
- Preguntas de tipo `noul` (sí/no): devuelve la probabilidad de verdadero.
- Clasificación zero-shot: las opciones y sus descripciones se proporcionan en la propia consulta, sin reentrenamiento.
- Enrutamiento y decisión estructurada: varias preguntas sobre el mismo estado en una sola llamada.
- Entrada en texto libre o JSON como estado de partida.
- Ejecución en GPU Android con FP32 explícito y en CPU de escritorio.
- No soporta generación de texto libre, tool calling, razonamiento multi-paso ni agentes.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como estado y un conjunto de preguntas tipadas (equipo responsable, urgencia en rúbrica de cuatro niveles, si se solicita reembolso) y devuelve las tres respuestas en una sola pasada. El ejemplo de la model card resuelve un ticket de facturación con 151 tokens de prompt en 229,7 ms de extremo a extremo en la GPU de un Galaxy S26.
- Enrutamiento en aplicaciones móviles sin conexión: al ejecutarse como grafo LiteRT en la GPU del dispositivo, permite clasificar consultas del usuario localmente, sin enviar texto a un servidor, lo que reduce latencia y exposición de datos personales.
- Moderación y etiquetado ligero en el borde: clasificación de mensajes en categorías predefinidas con probabilidades calibradas, útil cuando se necesita una decisión rápida y explicable en forma de distribución sobre opciones.
- Extracción de intención en asistentes de voz o chatbots embebidos: dado un turno de usuario, decidir entre un conjunto acotado de intenciones antes de invocar lógica de negocio local.
- Priorización de colas de trabajo: uso de preguntas `score` sobre una rúbrica ordenada para asignar un nivel de severidad numérico (índice esperado) a incidencias, con la distribución completa disponible para umbrales ajustables.
- Filtrado previo en pipelines de datos: clasificación zero-shot de documentos o registros JSON por categorías definidas en la consulta, como paso barato antes de un modelo mayor o de una revisión humana.
- Decisión binaria con umbral configurable: preguntas `noul` para comprobaciones del tipo "¿el cliente pide dinero?", con la probabilidad de verdadero disponible para fijar el punto de corte según el coste de falsos positivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta mediciones de latencia y equivalencia numérica:

| Medición | Entorno | Resultado |
|---|---|---|
| Tiempo de grafo, ventana 512, primera sesión | GPU Samsung Galaxy S26, FP32 explícito | 80,7 ms (mediana) |
| Tiempo de grafo, ventana 512, segunda sesión | GPU Samsung Galaxy S26, FP32 explícito | 112,1 ms (mediana) |
| Tres preguntas de ticket de soporte, extremo a extremo | GPU Galaxy S26, 151 tokens de prompt | 229,7 ms |
| Equivalencia de respuestas, 706 filas de validación | GPU Galaxy S26, tabla float16 | Mismas respuestas; probabilidades dentro de 0,0077 |
| Equivalencia de respuestas, 706 filas de validación | GPU Galaxy S26, tabla float32 | Mismas respuestas; probabilidades dentro de 0,00005 |
| Equivalencia de respuestas, 2.000 preguntas | CPU de escritorio, grafo S1024 | Mismas respuestas que el runtime del autor |
| Equivalencia de respuestas, 2.065 filas de hasta 512 tokens | CPU de escritorio, grafo S512 | Mismas respuestas que el runtime del autor |

## Requisitos de hardware

- Tamaño del grafo: 185.095.348 bytes (S512) y 188.503.220 bytes (S1024), con pesos float32.
- Tabla de tokens: 196.608.000 bytes en float16 o 393.216.000 bytes en float32; el conjunto S512 más tabla float16 y tokenizer suma 416.066.536 bytes.
- VRAM/RAM estimada para inferencia: en torno a 0,4-0,6 GB considerando grafo, tabla y tokenizer, más el overhead del runtime.
- GPU verificadas: GPU de Samsung Galaxy S26 con FP32 explícito (Android). CPU de escritorio verificada en macOS y en el ejemplo de Python.
- Cabe en hardware de gama alta móvil; no se han publicado pruebas en GPU de consumo de escritorio (RTX 4090, etc.).
- Opciones de despliegue: LiteRT con `ai-edge-litert` (probado con 2.1.6) en Python, y LiteRT en Android con host Kotlin y UI Jetpack Compose. Requiere `numpy` y `tokenizers` en el host Python; no necesita Torch ni transformers.
- Otras distribuciones del mismo modelo base: ONNX con adaptador WebGPU, MLX y GGUF, publicadas por otros autores.
- Latencia: 80,7-112,1 ms de tiempo de grafo en la GPU del S26 a 512 tokens; no se han publicado cifras de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Julia-1-LiteRT (esta ficha) | Clasificador de decisión tipada, encoder mmBERT-small | 512 / 1.024 tokens | LiteRT en Android GPU y CPU de escritorio | Apache 2.0 | Hugging Face, repo de 0,6 GB |
| SupersonicLabs/Julia-1 | Modelo de decisión original | no disponible | Runtime propio del autor (CPU FP32) | Apache 2.0 | Hugging Face |
| SupersonicLabs/Julia-1-ONNX | Exportación ONNX con adaptador WebGPU | no disponible | ONNX / WebGPU | Apache 2.0 | Hugging Face |
| andrelucas/Julia-1-GGUF | Conversión GGUF del mismo modelo base | no disponible | llama.cpp y derivados | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento cualitativo frente a clasificadores alternativos de tamaño similar.

## Limitaciones y advertencias

- Solo inglés: el modelo base declara únicamente el idioma `en`, por lo que el uso en castellano u otros idiomas no está soportado.
- No es un modelo generativo: no produce texto libre, y forzar ese uso daría resultados sin sentido.
- Ventana limitada: 512 tokens en el grafo S512 y 1.024 en el S1024; las peticiones más largas requieren el grafo mayor y no se ha verificado más allá de ese límite.
- Número de opciones acotado: entre 2 y 20 opciones por pregunta según la model card.
- Riesgo de alucinación estructural: al devolver siempre una distribución sobre las opciones dadas, puede asignar probabilidad alta a una opción incorrecta cuando el estado no encaja en ninguna categoría; conviene calibrar umbrales con datos propios.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de un encoder entrenado con datos no especificados, pueden persistir sesgos del corpus original.
- Dependencia del host: la corrección del resultado depende de que el host replique exactamente el tokenizador, la construcción de la secuencia con marcadores `<mask>` y la lectura de logits; errores en esa capa no los detecta el grafo.
- Deriva numérica con tabla float16: hasta 0,0077 en probabilidades, suficiente para cambiar una decisión en casos de empate ajustado; usar tabla float32 si se necesita máxima fidelidad.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar el texto de licencia y el fichero `NOTICE` de atribución.
- Madurez: 141 descargas y 1 like en el momento de la consulta, con verificación limitada a un modelo de teléfono concreto (Galaxy S26) y a CPU de escritorio; no hay evidencia publicada de despliegue en producción a mayor escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Julia-1-LiteRT
- Modelo base: https://huggingface.co/SupersonicLabs/Julia-1
- Exportación ONNX del autor: https://huggingface.co/SupersonicLabs/Julia-1-ONNX
- Conversión MLX: https://huggingface.co/zainmerchan/Julia-1-MLX
- Conversión GGUF: https://huggingface.co/andrelucas/Julia-1-GGUF
- Repositorio de LiteRT: https://github.com/google-ai-edge/litert
- Ejemplo Android incluido en el repo: `android/README.md`
- Instrucciones de reproducción de la conversión: `REPRODUCE.md` en el repositorio del modelo
