# gbuzhf/Qwen-Sharp-Arrow-Chat-Templates

## Resumen

Qwen-Sharp-Arrow-Chat-Templates es un repositorio de plantillas de chat Jinja para modelos en formato Qwen3.6/Qwen4, publicado por el usuario gbuzhf bajo licencia Apache-2.0. No es un modelo con pesos: es un conjunto de cinco archivos `.jinja` que controlan cómo se construye el prompt de sistema y cómo se estructura el turno del asistente, orientado específicamente a agentes que usan tool calling y razonamiento multi-paso.

La propuesta técnica es derivada: la plantilla hereda de la cadena Qwen oficial, pasando por froggeric/Qwen-Fixed-Chat-Templates (retención del bloque de razonamiento, esfuerzo de razonamiento, formatos XML/JSON de herramientas, coaching de errores) y por peculiar-ragdoll/Qwen-Sharp v22.5.0 (bloque de respuestas concisas). Sobre esa base, Arrow añade reglas de agente, contadores de fallos, cadencia de razonamiento y una memoria de proyecto en fichero `.arrow`.

Es relevante porque el comportamiento de un agente con modelos Qwen depende en gran medida de la plantilla: esta versión diferencia explícitamente el chat normal (byte-idéntico a Sharp v22.5.0) del modo con herramientas, donde inyecta reglas de planificación, presión contra la inacción y retroceso ante fallos repetidos. La versión Arrow 5 está dirigida a Qwen4 y Arrow 4.2.2 al resto de modelos en formato Qwen3.6.

## Especificaciones tecnicas

Este repositorio no distribuye un modelo de lenguaje, sino plantillas de chat. Las filas de arquitectura, parámetros o contexto no aplican en sentido estricto y se indican como no disponibles.

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (plantillas Jinja de chat para modelos Qwen; no es un modelo) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (depende del modelo Qwen subyacente) |
| Tipos de cuantizacion | No disponible (depende del modelo Qwen subyacente) |
| Idiomas soportados | No disponibles (el comportamiento de la plantilla no lee las palabras del usuario) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica (archivos `.jinja` de plantilla de chat) |

Archivos incluidos y modelo objetivo:

| Archivo | Modelo objetivo |
|---|---|
| `chat_template_sharp-v22.5.0-arrow4.2.2.jinja` | Modelos en formato Qwen3.6 |
| `chat_template_sharp-v22.5.0-arrow4.2.2-nex.jinja` | Nex-N2.5 (opener de nivel de razonamiento Nex) |
| `chat_template_sharp-v22.5.0-arrow4.2.2-minicpm.jinja` | MiniCPM-V 4.7 (formato multimodal de openbmb) |
| `chat_template_sharp-v22.5.0-arrow5-qwen4-llama.jinja` | Qwen4 en llama.cpp (Arrow 5) |
| `chat_template_sharp-v22.5.0-arrow5-qwen4-strata.jinja` | Qwen4 en Strata (Arrow 5) |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura de red: el artefacto es una plantilla Jinja que ordena el bloque de sistema y los turnos. La construcción del prompt sigue un orden fijo: (1) línea de esfuerzo de razonamiento, solo en `low` y `xhigh`, ausente en `medium` por defecto; (2) lista `# Tools` y reglas de formato de llamada a herramientas, texto heredado literalmente de upstream; (3) el system prompt propio del harness; (4) reglas de memoria de proyecto `.arrow`, solo si existen herramientas de fichero o shell; (5) reglas de agente si hay herramientas, o reglas de respuesta concisa de Sharp si no las hay.

La lógica añadida por Arrow opera sobre el historial. El contador de fallos desde el último punto correcto escala las instrucciones: a 2 fallos pide nombrar la causa y ejecutar la prueba más barata; a 3, o si reaparece un error, lista los pasos propios desde el último estado válido y señala como raíz el primer paso incorrecto; a 5 asume que el arranque fue erróneo y replantea desde cero; a 7 obliga a parar y reportar con evidencia. La cadencia de razonamiento abre bloque only en puntos de decisión (mensaje de usuario, error, nota correctiva, cada 8 turnos) y mantiene el bloque cerrado en el resto, de modo que el modelo actúa directamente. Existe un corte de devolución de control tras 36 llamadas sin cambios (18 en preguntas), que prerrellena la respuesta como informe con hecho, bloqueo y opciones. Como todas las notas y líneas de estado se calculan a partir de mensajes previos, el prefijo de caché se mantiene estable.

Interruptores disponibles mediante `chat_template_kwargs` (valor por defecto entre corchetes): `reasoning_effort` [`medium`], `enable_thinking` [`true`], `think_cadence` [`true`], `act_streak` [`8`], `think_seed` [`true`], `status_line` [`true`], `deliver_at` / `deliver_at_question` [`36` / `18`, `0` desactiva], `step_back` [`true`], `tool_sweep` [`true`] y `arrow_memory` [`true`].

## Capacidades

- Construcción de prompt para modo agente con herramientas: lista `# Tools` y reglas de formato de llamada.
- Formato de llamada a herramientas en XML y JSON heredado de Qwen-Fixed-Chat-Templates.
- Retención del bloque de razonamiento entre turnos y control del esfuerzo de razonamiento.
- Cadencia de razonamiento configurable: apertura del bloque en puntos de decisión y cierre en turnos de acción.
- Línea de estado por lote de herramientas (por ejemplo `SYSTEM step 7 · just edited shop/rules.py · read rules.py · next test it · goal <palabras del usuario>`).
- Escalado automático ante fallos repetidos, con conteo de pasos desde el último estado correcto.
- Cierre forzado de bucle por inacción (`next`, `overdue`, `stuck`, `stop → report now`).
- Memoria de proyecto en `.arrow/memory` (decisiones, comandos, errores recurrentes) y `.arrow/plans` (objetivo, pasos en casillas, verificación).
- Preservación de caché de prefijo al no recalcular turnos pasados.
- Adaptadores específicos para Nex-N2.5, MiniCPM-V 4.7 y Qwen4 en llama.cpp y Strata.
- Independencia del idioma del usuario: la plantilla no parsea las palabras del usuario, por lo que funciona igual en cualquier idioma.

## Casos de uso

- Agentes de codificación en repositorio: usando la regla de memoria `.arrow` y el conteo de fallos, el modelo persiste decisiones y comandos en `.arrow/memory` y replantea su ruta tras tres intentos fallidos en lugar de repetir bucles de parcheo.
- Ejecución de tareas largas con shell: la línea de estado y el corte de devolución a 36 llamadas sin cambios evitan que un agente siga leyendo indefinidamente y fuerzan un informe con hecho, bloqueo y opciones.
- Integración en llama-server/llama.cpp: se carga directamente con `--jinja --chat-template-file`, sin cambios en el runtime, lo que permite probar comportamiento de agente con GGUF ya existentes de la familia Qwen3.6 o Qwen4.
- Orquestación con MCP y skills: el barrido de herramientas incluido bajo cada nueva instrucción obliga a revisar la lista de herramientas, skills y MCP antes de instalar o construir nada.
- Chat de usuario sin herramientas: con ausencia de tool calling la plantilla renderiza byte a byte igual que Sharp v22.5.0, por lo que puede sustituir a esa plantilla sin regresiones en respuestas concisas.
- Evaluación comparativa de plantillas: al ser un conjunto de archivos versionados con interruptores por `chat_template_kwargs`, se puede medir el efecto de `step_back`, `think_cadence` o `deliver_at` sobre un mismo modelo y dataset de tareas de agente.
- Despliegue multimodal con MiniCPM-V 4.7: el archivo `-minicpm.jinja` adapta el formato de contenido de openbmb con `<|image_pad|>` desnudo y partes unidas por salto de línea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica al artefacto en sí: las plantillas Jinja se renderizan en CPU y no consumen VRAM.
- Los requisitos vienen determinados por el modelo Qwen subyacente: cualquier despliegue capaz de servir Qwen3.6 o Qwen4 en GGUF o safetensors es compatible.
- No se dispone de estimaciones de VRAM, GPU recomendadas ni datos de latencia y throughput para esta plantilla.
- Despliegue verificado en la documentación: `llama-server` de llama.cpp con el parámetro `--jinja` y `--chat-template-file`. La variante `strata` está pensada para el runtime Strata.
- Para uso con vLLM, TGI u Ollama sería necesario cargar la plantilla en el campo correspondiente del modelo; no hay documentación en la información disponible sobre esas integraciones.
- El modo agente puede ampliar mucho la longitud del prompt por turno (reglas, línea de estado y memoria `.arrow`), lo que incrementa el coste de contexto respecto al chat simple, aunque el prefijo permanezca en caché.

## Comparativa con modelos similares

No aplica comparación por parámetros al no ser un modelo; se compara con otras plantillas de la misma familia.

| Plantilla | Enfoque | Modo agente | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen oficial | Plantilla base del modelo | Tool calling estándar | Según el modelo | Incluida en el modelo |
| froggeric/Qwen-Fixed-Chat-Templates | Retención de thinking, esfuerzo de razonamiento, XML/JSON, coaching de errores | Parcial | Apache-2.0 | Hugging Face |
| peculiar-ragdoll/Qwen-Sharp-Chat-Templates v22.5.0 | Bloque de respuestas concisas | No específico | Apache-2.0 | Hugging Face |
| Qwen-Sharp-Arrow (este repo) | Reglas de agente, contador de fallos, cadencia de thinking, memoria `.arrow` | Específico | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo: no aporta capacidades nuevas por sí mismo, solo modifica el prompt que ve el modelo Qwen subyacente.
- La plantilla inyecta texto en el prompt de sistema y notas en el historial; los modelos aceptan estas instrucciones con fiabilidad variable, por lo que el comportamiento descrito (retroceso a 3 fallos, corte a 36 llamadas) no está garantizado.
- Riesgo de alucinación propio del modelo subyacente, no mitigado por la plantilla; el autor solo añade reglas de evidencia y comprobación.
- La línea de estado y las notas añaden tokens a cada turno de agente, lo que puede saturar ventanas de contexto cortas en ejecuciones largas.
- La memoria `.arrow` requiere herramientas de fichero o shell: sin ellas la sección se omite.
- Las reglas de `step_back` no cuentan comandos de solo lectura fallidos, por lo que un bucle de lectura puede no activar el retroceso.
- La licencia Apache-2.0 cubre las plantillas, pero el uso de los modelos Qwen subyacentes se rige por sus propias condiciones.
- El proyecto tiene 0 descargas y 3 likes en el momento de la consulta; la validación comunitaria es mínima.
- La versión Arrow 5 solo está disponible para Qwen4 (llama.cpp y Strata); el resto de modelos usa 4.2.2.
- El autor indica que el contenido de la plantilla cambia de comportamiento de forma no trivial entre versiones (4.0 a 4.2.2 a 5); conviene fijar una versión concreta en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gbuzhf/Qwen-Sharp-Arrow-Chat-Templates
- Upstream Qwen-Fixed-Chat-Templates: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Upstream Qwen-Sharp-Chat-Templates: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
