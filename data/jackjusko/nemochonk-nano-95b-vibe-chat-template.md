# jackjusko/NemoChonk-Nano-95B-Vibe-Chat-Template

## Resumen

Este repositorio no contiene un modelo de pesos, sino una plantilla de chat (chat template) en Jinja2 para el modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La plantilla implementa el formato de instrucción Mistral v15 y añade de forma automática un contrato operativo derivado de Mistral Vibe al bloque `[SYSTEM_PROMPT]`, tanto si el usuario envía un mensaje de sistema como si no.

El autor (jackjusko) extrajo esta guía de comportamiento a partir de la comparación del prompt de sistema del harness de Mistral con el de OpenCode, buscando reproducir la disciplina de razonamiento y uso de herramientas que mejor funciona con el modelo. Es relevante porque un chat template correcto es imprescindible para servir el modelo en llama.cpp con tool calling nativo, imágenes y niveles de esfuerzo de razonamiento.

El repositorio tiene 0 descargas y 16 likes, y no declara licencia ni idiomas. Se complementa con una plantilla canónica generada por `mistral-common` alojada en otro repositorio del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene una plantilla de chat, no pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica: plantilla Jinja (`chat_template.jinja`), no pesos |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado sino de un artefacto de configuración: una plantilla Jinja2 que define la serialización de conversaciones para `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La plantilla sigue el formato Mistral v15 y produce las etiquetas de formato `[SYSTEM_PROMPT]`, `[AVAILABLE_TOOLS]`, `[MODEL_SETTINGS]`, `[INST]`, `[THINK]...[/THINK]`, `[TOOL_CALLS]name[ARGS]{...}` y `[TOOL_RESULTS]`.

La innovación principal es la inyección automática de un contrato operativo extraído del harness Mistral Vibe. Si la petición empieza con un mensaje de sistema, el contrato se añade después dentro del mismo bloque `[SYSTEM_PROMPT]`; si no hay mensaje de sistema, el contrato ocupa el bloque completo. El contrato cubre disciplina de razonamiento y redacción de respuestas, precedencia de instrucciones, reglas de seguridad y minimización de impacto, estilo de trabajo, higiene de herramientas y contexto, comunicación y una autocomprobación previa a finalizar.

La plantilla se validó renderizando los casos sin sistema, con sistema, con herramientas, multi-turno, ida y vuelta de herramienta, imagen y distintos niveles de esfuerzo de razonamiento, tanto con el `ChatTemplate` de Jinja2 de bnk como con el motor `common/jinja` de llama.cpp, con resultados coincidentes.

## Capacidades

- Serialización del formato Mistral v15 con bloques de sistema, herramientas, ajustes de modelo e instrucciones.
- Tool calling nativo con el formato `[TOOL_CALLS]name[ARGS]{...}` y resultados mediante `role: "tool"` en `[TOOL_RESULTS]`.
- Control del esfuerzo de razonamiento con los valores `low`, `high` y `max` (por defecto `high`).
- Soporte de entrada de imágenes mediante la etiqueta `[IMG]`.
- Preservación del razonamiento previo del asistente en el historial.
- Integración con llama.cpp mediante `--jinja`, `--chat-template-file`, `--reasoning-format deepseek` y `--reasoning-effort high`.
- Parámetros de muestreo recomendados por Mistral: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.
- Aplica un contrato operativo que regula precedencia de instrucciones, seguridad, uso de herramientas y autocomprobación antes de terminar.

## Casos de uso

- Despliegue local con llama.cpp: copiar `chat_template.jinja` al directorio del servidor y arrancar `llama-server` con las banderas indicadas para obtener tool calling y razonamiento en formato deepseek sin escribir código de serialización propio.
- Agentes con uso de herramientas: el formato `[TOOL_CALLS]` y `[TOOL_RESULTS]` permite ciclos multi-turno de llamada y devolución de resultados entre el modelo y arneses de agentes.
- Ajuste del esfuerzo de razonamiento por tarea: usar `low` para respuestas rápidas o clasificación y `high`/`max` para tareas complejas, cambiando `--reasoning-effort` en el servidor.
- Asistentes multimodales: la etiqueta `[IMG]` habilita conversaciones que incluyen imágenes cuando el modelo subyacente acepta entrada visual.
- Control de seguridad en producción: el contrato embebido añade reglas de precedencia de instrucciones y minimización de impacto, útil para limitar acciones de agentes con acceso a herramientas.
- Evaluación comparativa de harness: el repositorio documenta el origen del contrato (comparación de prompts de Mistral y OpenCode), lo que facilita reproducir el experimento y medir el efecto del prompt de sistema.
- Integración de plantilla alternativa: quien prefiera `response_format`/`json_schema` y marcadores `{% generation %}` puede usar la plantilla canónica generada por `mistral-common` del repositorio hermano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica a este repositorio: no contiene pesos ni inferencia, solo una plantilla de texto Jinja2, con coste de CPU y memoria despreciable al renderizar.
- El requisito de VRAM depende del modelo subyacente `mistralai/NemoChonk-Nano-95B-A7B-Preview`, cuyos datos de tamaño y cuantización no están disponibles en la información proporcionada.
- Opciones de despliegue compatibles: llama.cpp (`llama-server` con `--jinja` y `--chat-template-file`), además de cualquier motor que acepte plantillas Jinja2, como bnk.
- Latencia y throughput: no disponibles; dependen íntegramente del modelo servido y del hardware.
- GPU recomendadas: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Artefacto | Tipo | Formato | Contrato Vibe | Licencia |
|---|---|---|---|---|
| `jackjusko/NemoChonk-Nano-95B-Vibe-Chat-Template` | Plantilla Jinja con contrato Vibe inyectado | Mistral v15 + contrato | Sí | No disponible |
| `jackjusko/NemoChonk-Nano-95B-Chat-Template` | Plantilla canónica generada por `mistral-common` | Mistral v15 con `response_format`/`json_schema` y `{% generation %}` | No indicado | No disponible |

No se dispone de información sobre otras alternativas comparables en la documentación facilitada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no se puede ejecutar por sí solo y no tiene benchmarks propios.
- La licencia no está declarada en el repositorio, por lo que el uso comercial queda sin clarificar.
- El contrato operativo se basa en una extracción heurística del comportamiento observado con "Mistral 5 Nano" y OpenCode, no en una especificación oficial de Mistral, por lo que su efecto es empírico y no garantizado.
- El contrato se inyecta automáticamente en todas las peticiones; si el usuario envía su propio prompt de sistema, este se verá ampliado con texto adicional que puede alterar el comportamiento esperado.
- El repositorio tiene 0 descargas y no está declarado como oficial de Mistral; conviene validar la plantilla con el motor concreto antes de usarla en producción.
- No se indica compatibilidad con otros motores distintos de llama.cpp y el Jinja2 de bnk.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jackjusko/NemoChonk-Nano-95B-Vibe-Chat-Template
- Plantilla canónica generada por `mistral-common`: https://huggingface.co/jackjusko/NemoChonk-Nano-95B-Chat-Template
- Modelo subyacente referenciado: `mistralai/NemoChonk-Nano-95B-A7B-Preview` (no se proporcionó URL en la información disponible)
