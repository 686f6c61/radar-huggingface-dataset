# djeddyau/NemoChonk-Nano-95B-Vibe-Chat-Template-Fixed

## Resumen

NemoChonk Nano 95B A7B Preview Vibe Chat Template Fixed es una plantilla de chat (`chat_template.jinja`) revisada para el modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, una variante MoE de la familia NemoChonk de Mistral. No se trata de un modelo de pesos, sino de un artefacto de formateo de conversaciones: define cómo se renderizan los turnos de sistema, usuario, herramientas y razonamiento en el formato instruct v15 de Mistral antes de pasar el texto al modelo servido por Radiance.

El artefacto lo publica el usuario `djeddyau` como derivado de la plantilla original de `jackjusko`, que a su vez incorpora un "contrato operativo" extraído de Mistral Vibe dentro del prompt de sistema. Esta revisión corrige varios fallos de la plantilla original: inyección duplicada del contrato, doble codificación JSON de argumentos de herramientas, pérdida de mensajes `developer`, desorden de resultados paralelos y posible inyección de etiquetas de encuadre (`[SYSTEM_PROMPT]`, `[INST]`, `[/THINK]`, `<s>`) desde contenido externo.

Es relevante porque los harness de agentes de código (OpenCode, pi) envían formas de mensaje que las plantillas sin revisar suelen romper, y porque la plantilla revisada permite desactivar el contrato operativo (`contract_block: false`) para obtener una renderización canónica idéntica a la que trae Radiance. El repositorio declara licencia Apache-2.0, tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo base figura como `mistralai/NemoChonk-Nano-95B-A7B-Preview`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (plantilla de chat para un modelo base de arquitectura no detallada) |
| Parametros totales | 95B (por el nombre del modelo base; no confirmado en la model card) |
| Parametros activos | 7B (por el sufijo A7B del nombre; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica (plantilla Jinja; el modelo base puede servirse en formato `.rad` en Radiance) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos ni información de entrenamiento: es una plantilla Jinja (`chat_template.jinja`) que restablece el renderizado v15 de `mistral_common` (`InstructTokenizerV15` / `InstructRequestNormalizerV15`) y aplica sobre él un contrato operativo extraído de Mistral Vibe. El formato emite `<s>[SYSTEM_PROMPT]…[/SYSTEM_PROMPT]`, seguido de `[AVAILABLE_TOOLS]…[/AVAILABLE_TOOLS]` y `[MODEL_SETTINGS]{"reasoning_effort": "…"}` antes del primer `[INST]`.

La plantilla gestiona turnos `[INST]…[/INST]` con agregación de turnos consecutivos del mismo rol, bloques `[THINK]…[/THINK]` para razonamiento preservado, llamadas a herramientas `[TOOL_CALLS]name[ARGS]{json}`, resultados `[TOOL_RESULTS]…[/TOOL_RESULTS]` y esfuerzo de razonamiento `low`/`high`/`max` (por defecto `high`, con `enable_thinking: false` renderizando `low`). No existe prompt de generación: la generación comienza tras `[/INST]` o `[/TOOL_RESULTS]`.

Las mejoras técnicas de esta revisión son: inyección única del contrato operativo con posibilidad de desactivarlo; paso correcto de argumentos de herramientas enviados como cadenas JSON (cadena vacía renderiza `{}`); lectura de mensajes `developer` como sistema; uso del campo `reasoning` cuando falta `reasoning_content`; ordenación de resultados paralelos según el orden de llamada; marcador visible `[UNSUPPORTED_CONTENT:type]` para partes de contenido no soportadas; y neutralización de etiquetas literales de encuadre dentro del texto de los mensajes para evitar la falsificación de turnos o de prompts de sistema.

## Capacidades

- Renderizado del formato instruct v15 de Mistral para modelos de la familia NemoChonk.
- Inyección opcional del contrato operativo de Mistral Vibe, con soporte para desactivación mediante `chat_template_kwargs: {"contract_block": false}`.
- Soporte de llamadas a herramientas y resultados de herramientas, incluidas llamadas paralelas reordenadas en orden de invocación.
- Preservación de bloques `[THINK]` en el historial y apertura de bloque de razonamiento para la generación del modelo.
- Configuración de esfuerzo de razonamiento (`low`, `high`, `max`) y de esquema JSON mediante el argumento `json_schema`.
- Tratamiento de mensajes `developer` como mensajes de sistema.
- Neutralización de etiquetas de encuadre dentro del texto del usuario para mitigar inyección de turnos.
- Marcador visible para partes de contenido no soportadas.
- Verificación descrita con Jinja2, con el motor `minja` de Radiance (`rad-chatparse --render-raw`) y a través de la ruta de petición del servidor (`rad-chatparse --request --override-chat-template`).

## Casos de uso

- Despliegue de un agente de código en Radiance: se apunta `override-chat-template` al archivo `chat_template.jinja` y el servidor renderiza correctamente turnos de sistema, herramientas y resultados de herramientas, lo que evita los fallos de formateo de la plantilla original en harness como OpenCode o pi.
- Ejecución de harness de agentes con llamadas paralelas a herramientas: la plantilla ordena los resultados paralelos en el orden de las llamadas, algo necesario en un formato que no transporta identificadores de llamada.
- Interacción con contenido externo (páginas web, documentos) que contenga etiquetas de encuadre: la neutralización de `[SYSTEM_PROMPT]`, `[INST]`, `[/THINK]` o `<s>` dentro del texto impide que ese contenido se interprete como turnos o prompts falsos.
- Depuración y reproducibilidad del formato: con `contract_block: false` la plantilla renderiza de forma idéntica byte a byte a la plantilla canónica de Radiance, lo que facilita comparar el efecto del contrato operativo frente al prompt canónico.
- Integración de clientes que envían mensajes `developer`: la plantilla los trata como mensajes de sistema, en lugar de descartarlos como hacía la original.
- Activación y desactivación del modo de razonamiento según el caso: el parámetro `reasoning_effort` (`low`, `high`, `max`) permite ajustar el esfuerzo del modelo y `enable_thinking: false` lo reduce a `low`.
- Salida estructurada y elección forzada de herramienta: Radiance gestiona `response_format` y la elección forzada en su capa de gramática, y la plantilla solo necesita escribir el argumento `json_schema` en la configuración del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Se trata de una plantilla de chat, no de un modelo evaluable con benchmarks de tareas.

## Requisitos de hardware

- La plantilla en sí no requiere GPU: es un archivo Jinja que renderiza texto en CPU.
- Los requisitos de inferencia dependen del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (95B totales, 7B activos según el nombre), no de esta plantilla; no se detallan en la model card.
- Opción de despliegue documentada: Radiance, mediante `override-chat-template` apuntando al archivo de plantilla, con un modelo como `/path/to/nemochonk-nano-95b-a7b-preview-ktq-v1-m357.rad`.
- Herramientas de verificación descritas: `rad-chatparse` con `--render-raw` y `--request --override-chat-template`.
- Latencia y throughput: no disponibles.
- Parámetros de muestreo recomendados por Mistral: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.

## Comparativa con modelos similares

| Plantilla | Base | Contrato operativo | Inyección única | `developer` como sistema | Resultados paralelos ordenados | Neutraliza etiquetas | Licencia |
|---|---|---|---|---|---|---|---|
| djeddyau/NemoChonk-Nano-95B-Vibe-Chat-Template-Fixed | Plantilla original de jackjusko y render v15 de `mistral_common` | Sí, desactivable con `contract_block: false` | Sí | Sí | Sí | Sí | Apache-2.0 |
| jackjusko/NemoChonk-Nano-95B-Vibe-Chat-Template | Render v15 de `mistral_common` | Sí, añadido a cada mensaje de sistema inicial | No (duplicado) | No | No | No | No declarada en el repositorio original |
| jackjusko/NemoChonk-Nano-95B-Chat-Template | Render v15 generado por `mistral_common` | No | No aplica | No detallado | No detallado | No detallado | No detallada en la información disponible |
| Plantilla integrada en Radiance (`mistrallarge5.jinja`) | Render v15 de `mistral_common` | No | No aplica | No detallado | No detallado | No detallado | No disponible |

## Limitaciones y advertencias

- Es una plantilla de chat, no un modelo: no mejora las capacidades del modelo base en razonamiento, código o multilingüismo.
- El contrato operativo de Mistral Vibe está incrustado en el prompt de sistema; modificarlo puede alterar el comportamiento de la conversación y no se ha evaluado con benchmarks.
- La atribución a `jackjusko` debe mantenerse al redistribuir; el repositorio original declaraba que no llevaba licencia, y la revisión se publica bajo Apache-2.0.
- No se especifica compatibilidad con motores distintos de Radiance ni con versiones distintas de `mistral_common` a la 2.0.0rc1.
- No se documentan pruebas con contenido multilingüe ni con esquemas de herramientas fuera de los casos descritos.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia pública de uso en producción.
- En los parámetros de la configuración de Radiance que aparecen en la model card, la clave es `override-chat-template` en YAML y `chat-template-kwargs` para pasar `contract_block: false`; conviene verificar que la versión del servidor reconozca ambas claves.
- No se detallan sesgos ni tasas de alucinación: dependen del modelo base, no de la plantilla.

## Enlaces

- https://huggingface.co/djeddyau/NemoChonk-Nano-95B-Vibe-Chat-Template-Fixed
- https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- https://huggingface.co/jackjusko/NemoChonk-Nano-95B-Vibe-Chat-Template
- https://huggingface.co/jackjusko/NemoChonk-Nano-95B-Chat-Template
- https://huggingface.co/jackjusko
- https://git.stilldeadco.de/radiance/radiance-ro
