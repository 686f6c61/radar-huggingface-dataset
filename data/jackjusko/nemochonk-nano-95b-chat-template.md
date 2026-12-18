# jackjusko/NemoChonk-Nano-95B-Chat-Template

## Resumen

NemoChonk-Nano-95B-Chat-Template es un repositorio de plantilla de chat (chat template) en formato Jinja para el modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario jackjusko. No se trata de un modelo de pesos, sino del fichero `chat_template.jinja` que define el formato de prompt canónico para ese modelo, generado con el generador de plantillas v15 de `mistral-common` a partir de la configuración `tekken.json` del modelo base.

La plantilla implementa el formato Mistral v15 con soporte para niveles de esfuerzo de razonamiento (`low`, `high`, `max`), bloques de razonamiento delimitados por etiquetas think, llamadas nativas a herramientas con marcadores `[AVAILABLE_TOOLS]`, `[TOOL_CALLS]` y `[TOOL_RESULTS]`, salida estructurada mediante `response_format` con esquema JSON, entrada de imágenes con `[IMG]` y bloques de generación de Hugging Face. Es relevante porque los modelos Mistral recientes dependen de plantillas concretas para que el razonamiento, el tool calling y la salida estructurada funcionen correctamente en servidores de inferencia como llama.cpp.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas. Su utilidad es exclusivamente operativa: copiar la plantilla al directorio del servidor y lanzar llama.cpp con los parámetros adecuados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de plantilla de chat, no de pesos) |
| Parametros totales | No disponible (el modelo base se denomina 95B-A7B, sin confirmar en la informacion) |
| Parametros activos | No disponible (el sufijo A7B sugiere 7B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica; el artefacto es `chat_template.jinja` (Jinja) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado ni pesos. Contiene una plantilla de chat Jinja generada con `mistral-common` v15 a partir de `tekken.json` del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La plantilla codifica el formato de conversación que el modelo base espera: etiquetas think para el razonamiento, marcadores específicos para herramientas y resultados de herramientas, y un bloque `[MODEL_SETTINGS]` para forzar salida JSON mediante `response_format`.

Los parámetros de muestreo recomendados por Mistral que aparecen en la model card son `temperature=1.0`, `top_p=1.0` y `min_p=0.005`. La plantilla se ha probado con llama.cpp sobre CUDA SM70, verificando la extracción de razonamiento a `message.reasoning_content`, las llamadas a herramientas con resultados multi-turno en rol `tool`, la integración con OpenCode (incluido el round-trip de la herramienta bash) y la selección de esfuerzo de razonamiento entre `low`, `high` y `max`.

## Capacidades

- Formato de conversación Mistral v15 para el modelo base NemoChonk-Nano-95B-A7B-Preview.
- Niveles de esfuerzo de razonamiento configurables: `low`, `high` y `max`, con `high` como valor por defecto; un valor no definido se resuelve a `high`.
- Bloques de razonamiento delimitados por etiquetas think, incluyendo la preservación del razonamiento previo del asistente.
- Llamadas nativas a herramientas con los marcadores `[AVAILABLE_TOOLS]`, `[TOOL_CALLS]name[ARGS]{...}` y `[TOOL_RESULTS]`.
- Salida estructurada mediante `response_format` traducida a `[MODEL_SETTINGS]{"json_schema": ...}[/MODEL_SETTINGS]`.
- Entrada de imágenes mediante el marcador `[IMG]`.
- Bloques de generación de Hugging Face (`{% generation %}`) para asistentes.
- Compatibilidad con llama.cpp mediante `--jinja`, `--chat-template-file`, `--reasoning-format deepseek` y `--reasoning-effort`.

## Casos de uso

- Despliegue de NemoChonk-Nano-95B-A7B-Preview en llama.cpp: copiar `chat_template.jinja` al directorio del servidor y arrancar `llama-server` con `--jinja --chat-template-file chat_template.jinja --reasoning-format deepseek --reasoning-effort high` para obtener el formato de prompt correcto.
- Extracción de razonamiento en pipelines de agentes: la plantilla permite que llama.cpp separe el contenido de las etiquetas think en `message.reasoning_content`, lo que facilita registrar y auditar el razonamiento sin mezclarlo con la respuesta final.
- Agentes con tool calling multi-turno: los marcadores `[AVAILABLE_TOOLS]`, `[TOOL_CALLS]` y `[TOOL_RESULTS]` permiten encadenar llamadas a herramientas y devolver resultados en rol `tool` dentro de una misma conversación.
- Integración con clientes de código como OpenCode: la plantilla se ha probado con el round-trip de la herramienta bash, por lo que sirve para asistentes de programación que ejecutan comandos y devuelven su salida al modelo.
- Salida JSON garantizada: usando `response_format` con un `json_schema`, la plantilla inyecta `[MODEL_SETTINGS]` para que el modelo genere respuestas estructuradas válidas en pipelines de extracción de datos.
- Ajuste del coste de razonamiento: seleccionar `low`, `high` o `max` según la tarea permite reducir latencia en consultas simples y aumentar la profundidad en tareas complejas sin cambiar el resto del stack.
- Entrada multimodal: el marcador `[IMG]` habilita el envío de imágenes al modelo base en aquellas tareas que lo requieran.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base NemoChonk-Nano-95B-A7B-Preview y de la cuantizacion elegida, datos no incluidos en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp con `llama-server` y las opciones `--jinja`, `--chat-template-file chat_template.jinja`, `--reasoning-format deepseek` y `--reasoning-effort high`. La plantilla se ha probado en llama.cpp con CUDA SM70.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye plantillas de chat alternativas ni datos de rendimiento de modelos comparables.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni modelo entrenado; solo una plantilla Jinja. No es utilizable por si solo para inferencia.
- No se declara licencia en el repositorio, por lo que el uso comercial de la plantilla queda sin marco legal explícito hasta consultar la licencia del modelo base.
- No se indican idiomas soportados ni longitud de contexto; estos datos deben obtenerse de la model card del modelo base.
- La plantilla está acoplada a la configuración `tekken.json` y al generador `mistral-common` v15 del modelo NemoChonk-Nano-95B-A7B-Preview; usarla con otros modelos o versiones puede producir prompts incorrectos.
- El repositorio tiene 0 descargas y 0 likes, sin historial de mantenimiento ni verificación por parte de terceros.
- El soporte de razonamiento y tool calling depende de que el servidor de inferencia interprete correctamente los marcadores; en llama.cpp se requiere `--jinja` y `--reasoning-format deepseek`.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en producción del modelo base en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jackjusko/NemoChonk-Nano-95B-Chat-Template
- Modelo base referenciado en la model card: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
