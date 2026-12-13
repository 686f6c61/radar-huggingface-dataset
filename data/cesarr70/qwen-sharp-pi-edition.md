# CesarR70/Qwen-Sharp-Pi-Edition

## Resumen

Qwen-Sharp-Pi-Edition es un repositorio de plantilla de chat (chat template) para modelos de la familia Qwen, no un modelo de lenguaje con pesos propios. Lo publica el usuario CesarR70 como un fork de la plantilla Qwen-Sharp-Chat-Templates de peculiar-ragdoll, que a su vez deriva del trabajo de Froggeric. La versión empaquetada es `qwen3.8-froggeric-v22.5.0-PiEnhanced`, una revisión de la `v22.5.0` que añade conciencia del harness Pi, un entorno de ejecución de agentes con servidores MCP y scripting en Codemode.

El problema que resuelve es concreto: los modelos pequeños que operan dentro de Pi tienden a invocar herramientas MCP como si fueran funciones normales, lo que provoca fallos de enrutamiento repetidos. Esta plantilla inyecta instrucciones explícitas de enrutamiento, detecta patrones de error específicos del harness y añade pistas contextuales de recuperación, creando un bucle de autocorrección.

Es relevante para desarrolladores que despliegan Qwen 3.5 a 3.8 con tool calling y MCP en entornos tipo agente, porque mejora la fiabilidad sin requerir cambios en el motor de inferencia ni configuración adicional. El repositorio no incluye pesos del modelo base; solo el archivo `chat_template.jinja` y metadatos asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene una plantilla de chat, no un modelo con pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo Qwen subyacente) |
| Tipos de cuantizacion | no disponible (aplicable cualquier cuantizacion del modelo base: GGUF, MLX, etc.) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (artefacto principal: `chat_template.jinja`; etiquetas de libreria: mlx, llama.cpp, lm-studio, vllm) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una plantilla Jinja que se renderiza en tiempo de inferencia para construir el prompt de sistema y los turnos de conversación. La plantilla detecta en tiempo de ejecución si hay herramientas disponibles (`_has_tools`) y si existen servidores MCP marcados como codemode (`_pi_mcp_codemode`), e inyecta una sección `# Calling MCP servers` solo cuando ambas señales están presentes. Respeta los kwargs existentes de la plantilla original: `terse`, `tool_call_format` (xml/json), `enable_thinking`, `auto_disable_thinking_with_tools`, `max_tool_arg_chars` y `max_tool_response_chars`.

La innovación principal es la detección de errores específicos de Pi que la plantilla original clasificaría mal: `tool ... not found` con prefijo `mcp__`, `does not exist` combinado con `all_tools lists every tool`, `command exited with code N` con N distinto de cero, `could not edit file` y `operation aborted`. Estos marcadores evitan la heurística de código/grep de la plantilla base y activan pistas contextuales que indican al modelo ejecutar `describeNamespace("mcp__<server>")`, recordar que `searchTools`, `describeTool`, `describeNamespace` y `ALL_TOOLS` son globales y no miembros de `tools.`, y respetar la convención de doble guion bajo en los nombres de herramientas MCP. No hay datos sobre entrenamiento, tokens o RLHF porque no aplica.

## Capacidades

- Construcción de prompts de sistema para tool calling con formato XML o JSON configurable.
- Enrutamiento guiado de herramientas MCP mediante la sección `# Calling MCP servers`, con instrucciones paso a paso.
- Detección de errores de enrutamiento MCP y de acceso incorrecto a miembros de Codemode.
- Inyección de pistas contextuales (HINT) en las respuestas de herramienta fallidas para favorecer la autocorrección.
- Soporte de modo thinking mediante etiquetas think, con opción de desactivarlo automáticamente cuando hay herramientas (`auto_disable_thinking_with_tools`).
- Limitación configurable de tamaño de argumentos y respuestas de herramienta (`max_tool_arg_chars`, `max_tool_response_chars`).
- Compatibilidad con endpoints que no usan Pi: la plantilla es un superconjunto y solo altera el comportamiento cuando detecta señales del harness.
- Soporte de llamadas por lotes con `Promise.all` en el scripting de Codemode.
- Idioma de la plantilla: inglés.

## Casos de uso

- Despliegue de agentes Qwen con servidores MCP en Pi: la plantilla guía al modelo a usar `describeNamespace` antes de invocar herramientas, reduciendo llamadas fallidas en producción.
- Integración de Qwen 3.5–3.8 en LM Studio, vLLM o llama.cpp sin romper flujos existentes: se sustituye el `chat_template.jinja` y se reinicia el motor, sin más cambios.
- Depuración de pipelines de tool calling: los marcadores de error de Pi permiten identificar si el fallo es de enrutamiento MCP, de acceso a miembros de Codemode o de ejecución bash.
- Automatización de tareas con scripting Codemode: las instrucciones sobre globales y la convención de doble guion bajo evitan errores típicos de modelos pequeños al escribir código de orquestación.
- Evaluación comparativa de plantillas: al ser un superconjunto de la Ragdoll/Froggeric, permite medir la mejora en tasa de éxito de herramientas sin cambiar el modelo subyacente.
- Prototipado rápido de asistentes con MCP en entornos de investigación: la detección en tiempo de ejecución elimina la necesidad de configurar kwargs específicos del harness.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica a la plantilla en sí; depende del modelo Qwen subyacente sobre el que se aplique.
- GPU recomendadas: no disponible; condicionado por el modelo base y su cuantización.
- Cabe en consumer GPU: no disponible por la misma razón; la plantilla no añade coste computacional medible más allá del prompt ligeramente más largo.
- Opciones de despliegue: MLX, llama.cpp, LM Studio y vLLM, según las etiquetas del repositorio; también cualquier motor que acepte un `chat_template.jinja` personalizado.
- Latencia y throughput estimados: no disponible; el impacto se limita al incremento de tokens del prompt de sistema cuando se activan las secciones MCP.

## Comparativa con modelos similares

| Plantilla | Enfoque | Conciencia de Pi/MCP | Configuracion | Licencia |
|---|---|---|---|---|
| CesarR70/Qwen-Sharp-Pi-Edition | Fork con enrutamiento MCP y recuperación de errores | Sí, detección en tiempo de ejecución | Ninguna requerida | apache-2.0 |
| peculiar-ragdoll/Qwen-Sharp-Chat-Templates | Plantilla base con tool calling y thinking | No | Kwargs estándar | no disponible en la informacion |
| froggeric/Qwen-Fixed-Chat-Templates | Plantilla original de corrección de chat Qwen | No | Kwargs estándar | no disponible en la informacion |

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; no puede usarse de forma autónoma, requiere un modelo Qwen 3.5–3.8 compatible con `chat_template.jinja`.
- La plantilla está redactada en inglés y las instrucciones inyectadas también; el soporte multilingüe depende del modelo subyacente.
- Las pistas de recuperación añaden tokens al prompt de sistema, lo que puede reducir el contexto efectivo disponible para la conversación.
- La detección de errores se basa en coincidencias de cadenas específicas de Pi; cambios en los mensajes del harness podrían degradar la clasificación.
- No hay benchmarks publicados que cuantifiquen la mejora en tasa de éxito de herramientas; la evidencia es cualitativa.
- Riesgo de alucinación y sesgos: heredados del modelo Qwen subyacente, no mitigados por la plantilla.
- La licencia apache-2.0 cubre la plantilla, pero el uso comercial del modelo base queda sujeto a la licencia de dicho modelo.
- El repositorio registra cero descargas en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CesarR70/Qwen-Sharp-Pi-Edition
- Plantilla base: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Plantilla original de Froggeric: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
