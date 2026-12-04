# kapsikkum/conrod-decider-2b

## Resumen

conrod-decider-2b es un modelo visión-lenguaje de 2.031.739.904 parámetros desarrollado por el usuario kapsikkum como fine-tune de Qwen3-VL-2B-Instruct. No es un modelo conversacional: su salida no es texto generado, sino un conjunto de probabilidades leídas de una cabeza de lectura (readout head) sobre el estado oculto final, una por cada pregunta planteada. Las preguntas pueden ser de sí/no o de elección entre hasta 255 opciones, y la respuesta es una probabilidad o un ranking por pregunta.

El modelo nace como componente de decisión de la aplicación de selección fotográfica Conrod: evalúa una fotografía frente a una lista de preguntas (un primer beso, humo de neumáticos, un salto en su punto álgido), sugiere el tipo de sesión y elige la mejor toma de una ráfaga. Está empaquetado en formato GGUF para llama.cpp y se distribuye bajo licencia Apache-2.0, heredada de su modelo base.

Su relevancia es acotada pero clara: demuestra un patrón de uso poco habitual de los VLM, en el que el modelo actúa como clasificador estructurado dentro de un pipeline en proceso en lugar de como generador de texto. La versión actual está entrenada exclusivamente para fotografía de motorsport (coches de carreras, motos, camiones y su entorno de boxes y paddock).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (derivada de Qwen3-VL-2B-Instruct) con cabeza de lectura para clasificación |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje); F16 para el proyector de visión (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta a la licencia y avisos de Qwen3-VL del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un transformer visión-lenguaje de 2.000 millones de parámetros, y le añade una cabeza de lectura sobre el estado oculto final que produce directamente probabilidades por pregunta en lugar de tokens de texto. El GGUF incorpora los ajustes que necesita el runtime de Conrod: atención causal, la disposición de la lectura y una temperatura calibrada. El proyector de visión se distribuye por separado como mmproj en F16 y debe cargarse junto al modelo de lenguaje.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el entrenamiento está centrado en motorsport y que los momentos para otros tipos de fotografía llegarán en versiones posteriores. La calibración de probabilidades es global, no por género fotográfico.

## Capacidades

- Evaluación de una fotografía frente a preguntas binarias (sí/no) con salida de probabilidad.
- Ranking entre hasta 255 opciones por pregunta.
- Detección de momentos concretos en imágenes de motorsport: coches de carreras, motos, camiones, boxes y paddock.
- Sugerencia del tipo de sesión fotográfica.
- Selección de la mejor toma dentro de una ráfaga (función débil, ver limitaciones).
- Descripción del contenido visible de la imagen.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido habitual: no genera texto ni ejecuta agentes.
- No identifica personas.

## Casos de uso

- Selección automática de tomas en fotografía de motorsport: el modelo puntúa cada imagen de una ráfaga frente a preguntas como "¿hay humo de neumáticos?" y el pipeline ordena las tomas por probabilidad, usando el modelo como desempate.
- Etiquetado de archivos fotográficos por momento: un flujo de gestión de assets pregunta al modelo por eventos concretos (adelantamiento, salto, parada en boxes) y asigna etiquetas según la probabilidad supere un umbral.
- Clasificación de tipo de sesión: dado un lote de imágenes, el modelo elige entre opciones de tipo de disparo (carrera en pista, paddock, detalle mecánico) para enrutar el revelado o la curación.
- Filtrado previo a revisión humana: descarta imágenes en las que el sujeto principal no está claramente visible, reduciendo el volumen que llega al editor.
- Integración en aplicación de escritorio: al cargarse en proceso con llama.cpp y su librería multimodal, encaja en apps nativas que necesitan inferencia local sin servidor.
- Control de calidad en pipelines de publicación: verifica mediante preguntas binarias que una imagen cumple criterios mínimos (sujeto presente, encuadre reconocible) antes de publicarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de lenguaje en Q8_0 ocupa 2.165.040.512 B (unos 2,02 GiB) y el proyector de visión en F16 otros 819.394.816 B (unos 0,76 GiB); en total en torno a 2,8 GiB de pesos, más el overhead de contexto y runtime.
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o más de VRAM debería poder alojar los pesos; con 6-8 GB hay margen para contexto y lotes.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090 para mayor throughput; A100 o H100 no son necesarias por el tamaño del modelo.
- Opciones de despliegue: llama.cpp con la librería multimodal y el runtime de Conrod. Un llama-server estándar carga los ficheros pero no ejecuta la cabeza de lectura, por lo que no sirve para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| conrod-decider-2b | 2,03 B | no disponible | Clasificación VLM con readout | Apache-2.0 | GGUF |
| Qwen3-VL-2B-Instruct (base) | 2 B aprox. | no disponible | VLM conversacional | Apache-2.0 | safetensors, GGUF |
| Otros VLM de ~2 B para clasificación | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría (clasificadores VLM con cabeza de lectura) no está disponible en la información proporcionada. El referente más cercano es su propio modelo base, del que se diferencia por la sustitución de la generación de texto por una lectura de probabilidades.

## Limitaciones y advertencias

- Solo puntúa lo claramente visible: sujetos pequeños, borrosos o parcialmente ocultos suelen marcarse como ausentes.
- Las probabilidades están calibradas globalmente, no por género, por lo que la confianza es menos fiable en sesiones poco habituales.
- La selección de la mejor toma en ráfagas es débil, apenas mejor que el azar en ráfagas cortas; debe usarse solo como desempate.
- El modelo describe la imagen pero no identifica personas.
- Entrenado únicamente para motorsport; el rendimiento en otros dominios fotográficos no está garantizado.
- No es un modelo conversacional: no genera texto, no soporta tool calling ni agentes.
- Requiere el runtime de Conrod; no funciona con un llama-server estándar.
- La licencia Apache-2.0 va acompañada de la licencia y avisos de Qwen3-VL aplicables a los pesos base; conviene revisarlos antes de uso comercial.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en la detección de momentos, derivado de la calibración global.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kapsikkum/conrod-decider-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
