# jerichosiahaya/Naluri-1B-vision-int8

## Resumen

Naluri-1B-vision-int8 es la variante cuantizada a int8 de Naluri-1B-vision, un modelo multimodal de 753 millones de parametros desarrollado por el usuario jerichosiahaya dentro de la familia Naluri Vision. No es un modelo de generacion de texto: responde preguntas tipadas (`noul`, `choice`, `score`) sobre un texto acompanado de una imagen como maximo, y devuelve una probabilidad para cada opcion. El pipeline declarado en el Hub es `zero-shot-image-classification`.

La relevancia de esta version concreta es practica: reduce el peso en disco de 1,73 GB a 0,99 GB y la RAM pico de 5,1 GiB a 2,0 GiB, manteniendo las mismas respuestas que el modelo original en la comprobacion de 17 preguntas realizada por el autor. Esto la hace apta para entornos sin GPU, aunque el propio autor advierte de que no es mas rapida que la version original.

El modelo se distribuye como repo privado (requiere `hf auth login`), con pesos en safetensors y codigo de inferencia propio (`naluri.py`). La arquitectura del backbone de texto es Qwen3.5, coherente con el tipo de modelo `qwen3_5_text` etiquetado en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de texto tipo Qwen3.5 + codificador de imagen + cabeza de decision); pesos de texto en int8 por fila, encoder de imagen y cabeza sin cuantizar |
| Parametros totales | 753.040.704 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos de texto y embeddings de tokens, una escala por fila, calculo en float32) |
| Idiomas soportados | multilingue, ingles (`multilingual`, `en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un backbone de texto etiquetado como `qwen3_5_text`, un codificador de imagen y una cabeza de decision que produce probabilidades sobre opciones tipadas. La cuantizacion int8 se aplica unicamente a los pesos grandes del modelo de texto y a su embedding de tokens, con una escala por fila y operaciones en float32; el encoder de imagen y la cabeza de decision quedan en precision original. No se ha entrenado un modelo nuevo: se trata de la conversion de `jerichosiahaya/Naluri-1B-vision` mediante el script `make_int8.py`.

No hay informacion disponible sobre el numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones tecnicas del entrenamiento original. El autor etiqueta el modelo como `system-one` y `decision-model`, y la interfaz de inferencia (`naluri.py`) oculta `flash-linear-attention` durante todo el proceso de Python porque su kernel requiere GPU, lo que sugiere que el backbone puede emplear mecanismos de atencion lineal.

## Capacidades

- Clasificacion de imagen zero-shot mediante preguntas tipadas: `noul`, `choice` y `score`, devolviendo probabilidad por opcion.
- Respuesta a preguntas sobre texto e imagen (una sola imagen por pregunta, escalada a un area maxima de 448x448 pixeles).
- Funcionamiento en modo solo texto si se omite la imagen.
- Soporte multilingue declarado, aunque el propio autor indica que las imagenes funcionan mucho mejor en ingles que en otros idiomas.
- No genera texto libre: no es un modelo de chat, redaccion ni codigo.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion de imagenes sin datos de entrenamiento: definir un conjunto de categorias en el campo `criteria` de una pregunta `choice` y obtener la probabilidad de cada una, util para moderacion de contenido o etiquetado rapido en entornos sin GPU.
- Analisis de sentimiento o estado de animo visual: el ejemplo de la propia model card evalua la emocion transmitida por una fotografia entre cuatro opciones, aplicable a investigacion de experiencia de usuario.
- Filtrado previo en pipelines de vision: puntuar imagenes con preguntas `score` para descartar automaticamente candidatas antes de un modelo mayor.
- Despliegue en portatiles o servidores sin GPU: con 2,0 GiB de RAM pico y 0,99 GB en disco cabe en equipos modestos, a cambio de unos 14 segundos por imagen en un Intel Core 7 240H.
- Verificacion de calidad de datos: comprobar coherencia entre un texto y su imagen asociada en un catalogo o conjunto de datos antes de publicarlo.
- Clasificacion de documentos escaneados con texto opcional: al aceptar una pregunta de solo texto cuando no hay imagen, sirve para tareas de decision tipadas sobre cadenas cortas.

## Benchmarks y rendimiento

El autor indica explicitamente que el modelo no esta evaluado con benchmarks y que las metricas de la model card original no se midieron para esta version. La unica medicion publicada es una comprobacion de 17 preguntas sobre 8 imagenes en un Intel Core 7 240H con 10 hilos:

| Metrica (CPU) | Naluri-1B-vision | Naluri-1B-vision-int8 |
|---|---|---|
| Tamano de carpeta | 1,73 GB | 0,99 GB |
| RAM pico | 5,1 GiB | 2,0 GiB |
| Tiempo de carga | 5,9 s | 4,1 s |
| Tiempo por imagen, 2-3 preguntas (mediana) | 13,3 s | 13,9 s |
| Tiempo sin imagen (mediana) | 1,6 s | 2,1 s |
| Preguntas correctas | 16 de 17 | 16 de 17 |

Las 17 respuestas coincidieron con las del modelo original; el cambio maximo de probabilidad por pregunta fue de 0,004 de media y 0,028 en el peor caso. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia solo en CPU segun la model card; requiere `torch`, `transformers>=5.17`, `safetensors`, `pillow` y `huggingface_hub`.
- RAM pico medida: 2,0 GiB con la cuantizacion int8, frente a 5,1 GiB del modelo original.
- Espacio en disco: 0,99 GB.
- GPU recomendadas: no disponible; el autor indica explicitamente que esta version es para CPU.
- Latencia: unos 13,9 segundos por imagen con 2-3 preguntas y 2,1 segundos sin imagen, medidos en un Intel Core 7 240H con 10 hilos.
- Opciones de despliegue: unicamente la carga mediante `naluri.py` descargado del repo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el Hub marca `inference: false`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naluri-1B-vision-int8 | 753 M | no disponible | int8 | no disponible | repo privado en HF |
| Naluri-1B-vision | no disponible | no disponible | sin cuantizar | no disponible | repo en HF (base) |
| Otros modelos de clasificacion zero-shot multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente a su modelo base: la version int8 reduce el peso un 43 % y la RAM pico un 61 %, con un coste de entre 0,6 y 0,5 segundos adicionales por inferencia en CPU. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo CPU: no es mas rapida que el modelo original, unicamente ocupa menos memoria y disco.
- Latencia alta: alrededor de 14 segundos por imagen en el portatil de referencia.
- Las imagenes funcionan mucho mejor en ingles que en otros idiomas.
- Una sola imagen por pregunta, reescalada a un maximo de 448x448 pixeles de area.
- No genera texto: solo responde preguntas tipadas y devuelve probabilidades.
- El repositorio es privado; sin `hf auth login` la descarga falla.
- `naluri.py` desactiva `flash-linear-attention` en todo el proceso de Python; cargar modelos que necesiten ese kernel en el mismo proceso puede fallar.
- No hay evaluacion con benchmarks estandar: la unica comprobacion es de 17 preguntas.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Riesgo de sesgo y alucinacion: no documentado por el autor; al tratarse de un clasificador probabilistico, las salidas deben interpretarse como puntuaciones, no como hechos verificados.

## Enlaces

- Repo Hugging Face: https://huggingface.co/jerichosiahaya/Naluri-1B-vision-int8
- Modelo base: https://huggingface.co/jerichosiahaya/Naluri-1B-vision
