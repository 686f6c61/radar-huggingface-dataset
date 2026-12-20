# mlboydaisuke/OpenFrogNano-4B-LiteRT

## Resumen

OpenFrogNano-4B-LiteRT es una conversión cuantizada a formato LiteRT-LM del modelo OpenFrogNano-4B, publicado por el usuario mlboydaisuke. Se trata de un modelo multimodal de tipo imagen-texto-a-texto orientado a tareas de agente de código, empaquetado como un único archivo `.litertlm` de 5,69 GB con cuantización mayoritariamente int8, pensado para ejecutarse con la librería LiteRT-LM de Google AI Edge.

El modelo base, Tiiny/OpenFrogNano-4B, es un agente de programación con capacidad de lectura de texto e imágenes y de invocación de herramientas definidas por el usuario. Esta variante LiteRT-LM conserva esas capacidades pero reduce la ventana de contexto efectiva a 32.768 tokens (frente a los 131.072 tokens con los que se evaluó el original), lo que condiciona su uso en sesiones largas.

Su relevancia radica en que permite desplegar un modelo de 4.000 millones de parámetros en entornos de escritorio (GPU de Apple M4 Max o CPU Linux x86-64) sin infraestructura de servidor, a cambio de un consumo de memoria elevado en CPU (unos 35-36 GB residentes) y de un rendimiento que el autor describe como todavía en optimización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Tiiny/OpenFrogNano-4B; se infiere transformer multimodal con codificador de visión, sin confirmar) |
| Parametros totales | 4B (según el nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (incluye formato de chat, respuesta y 256 tokens por imagen) |
| Tipos de cuantizacion | Mayoritariamente int8 (archivo `OpenFrogNano-4B-VL_int8.litertlm`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`, archivo único de 5,69 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Tiiny/OpenFrogNano-4B en la información proporcionada. La model card indica que el modelo procesa texto e imágenes y responde en texto, incluyendo llamadas a herramientas definidas por el usuario, lo que confirma una arquitectura multimodal con codificador de visión y decodificador de lenguaje.

El autor de la model card señala que el codificador de visión del modelo original fue tomado sin cambios de Qwen3.5-4B y no se entrenó ni evaluó adicionalmente en tareas de imagen. La variante LiteRT-LM asigna posiciones a los tokens de imagen de forma secuencial en lugar de por fila y columna como el original, lo que degrada la comprensión espacial. La plantilla de chat de este archivo tiene el modo de razonamiento (etiquetas think) desactivado por defecto, mientras que la del modelo original lo tiene activado. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en inglés.
- Generación y corrección de código (el ejemplo de la model card corrige una función Python con un error de suma/resta).
- Comprensión de imágenes: entrada imagen-texto-a-texto con codificador de visión a resolución 512 × 512 píxeles.
- Invocación de herramientas (tool calling): acepta funciones Python con argumentos tipados y docstrings a través de la API `Engine.create_conversation` de LiteRT-LM, con `automatic_tool_calling=False`. El modelo emite la llamada como texto con etiquetas `tool_call` y `function`/`parameter`, que la aplicación debe parsear y ejecutar.
- Capacidad de agente de código en tareas de corrección de errores (leer archivo, editarlo, ejecutar tests), según las pruebas del autor.
- Multilingüe: limitado a inglés según la etiqueta de idioma del repositorio.
- Modo de razonamiento: desactivado por defecto en este archivo (la plantilla del original lo activa).

## Casos de uso

- Asistente de corrección de código en local: el modelo puede recibir una función con un error y devolver la versión corregida, como demuestra el ejemplo de la model card con una función `add` que restaba en lugar de sumar. Adecuado para entornos de desarrollo sin conexión a servicios en la nube.
- Agente de edición de archivos en pipelines de desarrollo: mediante tool calling, el modelo puede solicitar la lectura de un archivo, su edición y la ejecución de tests. El autor verificó cinco pasos de este flujo en dos tareas pequeñas de corrección de errores.
- Análisis de capturas o diagramas técnicos: con `--attachment` y `--vision-backend gpu`, el modelo responde preguntas sobre imágenes de 512 × 512 píxeles, útil para revisar diagramas de arquitectura o capturas de errores, aunque sin fiabilidad en preguntas espaciales.
- Prototipado de agentes en escritorio: la API Python de LiteRT-LM permite crear conversaciones con herramientas definidas por el usuario, lo que facilita experimentar con flujos agénticos en un Apple M4 Max o en una CPU Linux sin servidor dedicado.
- Evaluación de modelos cuantizados en formato LiteRT: útil para investigadores que quieran medir el impacto de la cuantización int8 y de la ventana de 32.768 tokens frente al modelo original de 131.072 tokens.
- Despliegue en entornos con restricciones de red: al ser un archivo único descargable desde Hugging Face y ejecutable con `litert-lm run`, permite inferencia local en máquinas sin acceso a APIs externas.
- Docencia y experimentación con modelos multimodales pequeños: 4B parámetros con licencia Apache 2.0 facilitan el estudio de tool calling y visión en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor solo reporta mediciones operativas: en CPU Linux, los comandos de ejemplo alcanzaron un pico de unos 35-36 GB de memoria residente; en la GPU del Apple M4 Max, `litert-lm run` con un prompt de texto corto alcanzó unos 16,6 GB de huella de memoria. Un prompt de unos 31.500 tokens consumió 0,3 GB más de memoria residente que el corto. En CPU Linux, una pregunta sobre una imagen con respuesta larga tardó unos 5 minutos; en LiteRT-LM 0.20.0, una llamada bloqueante `send_message` que seguía en ejecución tras 10 minutos falló con `DEADLINE_EXCEEDED`, mientras que la variante en streaming `send_message_async` terminó la misma petición en unos 17 minutos.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: unos 16,6 GB de huella en GPU (Apple M4 Max, prompt corto); unos 35-36 GB de memoria residente en CPU Linux x86-64.
- GPU recomendadas: Apple M4 Max (única GPU verificada por el autor). No se han probado otras GPU.
- Cabe en GPU de consumo: no hay datos para RTX 4090 u otras GPU de consumo; el archivo pesa 5,69 GB y la huella medida en M4 Max es de 16,6 GB, por lo que una GPU con 24 GB de VRAM podría ser candidata, pero no está verificado.
- Opciones de despliegue: LiteRT-LM 0.20.1 (probado en CPU Linux y GPU M4 Max) con `litert-lm run`; API Python de LiteRT-LM (`Engine.create_conversation`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: pregunta con imagen y respuesta larga en CPU Linux, unos 5 minutos; petición larga en streaming en M4 Max, unos 17 minutos. No se reportan tokens por segundo.
- Notas de configuración: usar `--cache no` (con `--cache memory` el motor GPU falló al iniciar a 32.768 tokens en M4 Max); para imágenes, añadir `--vision-backend gpu` si se usa `--backend gpu` (con LiteRT-LM 0.20.0 y otro archivo con codificador de visión, omitirlo dejaba el codificador en CPU incluso para prompts solo de texto).
- Teléfonos: no probado; el archivo de 5,69 GB lo hace inviable en la mayoría de dispositivos móviles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenFrogNano-4B-LiteRT (este) | 4B | 32.768 tokens | Sí (imagen-texto-texto) | Apache 2.0 | LiteRT-LM (.litertlm) | Hugging Face, 2 descargas, 0 likes |
| Tiiny/OpenFrogNano-4B (modelo base) | 4B | 131.072 tokens (evaluado como agente) | Sí | No disponible en la información | No disponible | Hugging Face |
| Qwen3.5-4B | No disponible | No disponible | Sí (su codificador de visión se reutiliza en el base) | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoría no está disponible en la información proporcionada. El único dato relevante es que el modelo base tiene una ventana de contexto cuatro veces mayor (131.072 frente a 32.768 tokens) y el modo de razonamiento activado por defecto.

## Limitaciones y advertencias

- Sesiones largas: el archivo solo admite 32.768 tokens incluyendo formato de chat, respuesta y 256 tokens por imagen. En LiteRT-LM 0.19.1, tras un mensaje que no cabía, todos los mensajes posteriores de esa conversación fallaban con `Task failed with state: 7`; no verificado en 0.20.1.
- Esperas y timeouts: en LiteRT-LM 0.20.0, `send_message` bloqueante fallaba con `DEADLINE_EXCEEDED` a los 10 minutos; usar `send_message_async` en streaming.
- Varias conversaciones: el autor recomienda crear un nuevo `Engine` por conversación; reutilizarlo no está verificado. Este modelo mantiene estado entre tokens y LiteRT-LM anterior a 0.20.0 lo arrastraba a la siguiente conversación; volver atrás dentro de una conversación es un issue abierto (LiteRT-LM issue #3165).
- Razonamiento: la plantilla de chat tiene las etiquetas think desactivadas por defecto, por lo que responde sin razonamiento previo; el original las activa.
- Imágenes: el codificador de visión trabaja a 512 × 512 píxeles y los tokens de imagen reciben posiciones secuenciales en lugar de por fila y columna, por lo que no son fiables las respuestas sobre ubicación espacial (izquierda, derecha, detrás). Ante una imagen completamente negra preguntando por la escena, el modelo nombró un lugar real. El codificador proviene de Qwen3.5-4B sin entrenamiento adicional en imágenes.
- Tool calling: LiteRT-LM devuelve la llamada como texto con etiquetas `tool_call` sin convertirla en llamada estructurada; la aplicación debe parsearla y ejecutar la herramienta. No se probó el envío de resultados de herramienta de vuelta por esa API.
- Respuestas largas de código en GPU Mac: no verificadas.
- Rendimiento: la velocidad "sigue ajustándose" según el autor; no hay datos de throughput.
- Sesgos y alucinaciones: no hay información publicada sobre sesgos; el ejemplo de la imagen negra indica riesgo de alucinación en visión.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Tiiny/OpenFrogNano-4B, no disponible en la información.
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Madurez: repositorio con 2 descargas y 0 likes, creado y actualizado el mismo día (20 de diciembre de 2026), sin comunidad ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/OpenFrogNano-4B-LiteRT
- Archivo de pesos: https://huggingface.co/mlboydaisuke/OpenFrogNano-4B-LiteRT/blob/main/OpenFrogNano-4B-VL_int8.litertlm
- Modelo base: https://huggingface.co/Tiiny/OpenFrogNano-4B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Issue abierto sobre estado entre tokens: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
