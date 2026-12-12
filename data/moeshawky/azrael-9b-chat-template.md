# moeshawky/Azrael-9b-chat-template

## Resumen

Azrael-9b-chat-template es un repositorio de distribución de una plantilla de chat (chat template) en Jinja, no un modelo de pesos. Lo publica el desarrollador moeshawky como componente auxiliar de su modelo Azrael-ternary-9B, un fine-tune ternario derivado de ornith-ai/Ornith-1.5-9B (una familia de 9B paramétricamente alineada con la convención Qwen3). El repositorio empaqueta la plantilla canónica de Ornith-1.5-9B, byte a byte idéntica a la publicada por el autor original, junto con scripts de verificación e instalación.

El problema que resuelve es la coherencia de serialización: garantizar que el prompt que recibe el modelo en vLLM, SGLang, llama.cpp o transformers sea exactamente el formato para el que fue entrenado, incluyendo los delimitadores `<|im_start|>`/`<|im_end|>`, el bloque de razonamiento en etiquetas think, el bloque XML `<tools>` de Qwen3 y el envoltorio `<tool_response>` para resultados de herramientas.

Es relevante porque el propio autor documenta una discrepancia en el upstream: la copia embebida en `tokenizer_config.json` de Ornith-1.5-9B no es byte-idéntica a la plantilla independiente y elimina el razonamiento histórico de turnos anteriores al último mensaje de usuario. Este repositorio fija la forma independiente como canónica y ofrece herramientas para detectar divergencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Plantilla Jinja de formateo de mensajes (no contiene pesos ni arquitectura de red) |
| Parametros totales | No aplica al repositorio; el modelo asociado (Azrael-ternary-9B) es de 9B |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No aplica a la plantilla; el modelo base se distribuye en formato ternario segun el nombre del repositorio asociado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; se distribuyen `chat_template.jinja` (7.593 bytes, 150 lineas logicas) y `chat_template_oneline.txt` (5.988 bytes, 1 linea) |

## Arquitectura y entrenamiento

El repositorio no entrena ni contiene un modelo. Distribuye un formateador determinista escrito en Jinja que transforma una lista de mensajes con roles en una cadena de prompt. La convención de serialización es la nativa de Ornith-1.5-9B, heredera de Qwen3: cada turno se delimita con `<|im_start|>role\n...<|im_end|>\n`; los turnos del asistente llevan el razonamiento dentro de etiquetas think; las declaraciones de herramientas usan el bloque XML `<tools>` de Qwen3 y la estructura de llamada `<tool_call><function=...><parameter=...>`; los resultados de herramientas se envuelven en un turno de usuario con `<tool_response>...</tool_response>` y los resultados consecutivos se agrupan en un único turno de usuario. El contenido visual emplea `<|vision_start|><|image_pad|><|vision_end|>` y los tokens de vídeo correspondientes. El parámetro `enable_thinking` controla únicamente el prefijo de generación del asistente.

No se modifica el tokenizador ni se añade vocabulario o tokens especiales. La plantilla es puramente un formateador: no incorpora identidad de modelo, instrucciones de comportamiento ni política de razonamiento; todo ello lo aporta el runtime como mensajes de sistema ordinarios. El repositorio incluye `scripts/verify.py` (puerta de aceptación que renderiza mensajes y comprueba el contrato de serialización), `scripts/check_applied.py` (inspecciona un directorio de modelo o un GGUF e informa de si todas las fuentes de plantilla coinciden) y `scripts/minify_jinja.py` (regenera la forma de una línea desde la canónica).

## Capacidades

- Formateo determinista de conversaciones multi-turno con roles system, user y assistant.
- Serialización del razonamiento del asistente en etiquetas think, con control mediante `enable_thinking` sobre el prefijo de generación.
- Soporte de tool calling mediante el bloque `<tools>` y la estructura `<tool_call><function=...><parameter=...>`.
- Empaquetado de resultados de herramientas en `<tool_response>` y agrupación de resultados consecutivos en un solo turno de usuario.
- Soporte de contenido multimodal con marcadores de imagen y vídeo (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`).
- Preservación literal del mensaje de sistema del llamante; si no se aporta, no se inyecta identidad alguna.
- Inserción del mensaje de sistema del llamante tras el bloque `# Tools` cuando hay herramientas declaradas.
- Verificación de consistencia entre la plantilla independiente, la embebida en `tokenizer_config.json` y la integrada en un GGUF.

## Casos de uso

- Despliegue consistente en vLLM y SGLang: copiar `chat_template.jinja` al directorio del modelo garantiza que el servidor de inferencia genere exactamente el prompt de entrenamiento, evitando degradación por delimitadores incorrectos.
- Integración en llama.cpp y GGUF: usar `scripts/check_applied.py model.gguf` para confirmar que la plantilla embebida en el binario coincide con la canónica antes de publicar un build cuantizado.
- Pipelines de agentes con tool calling: el formato `<tool_call>`/`<tool_response>` permite a un orquestador externo inyectar declaraciones de herramientas y devolver resultados en el turno de usuario, manteniendo el historial coherente.
- Auditoría de reproducibilidad: los hashes SHA256 publicados (`9dd2fbd2...` para la plantilla canónica y `4cb03a24...` para la de una línea) permiten verificar en CI que una build no ha alterado el formateador.
- Migración desde el snapshot upstream: si un equipo detecta pérdida de razonamiento histórico en conversaciones largas, sustituir la copia embebida por `chat_template_oneline.txt` y validar con `check_applied.py` corrige la divergencia.
- Aplicaciones con requisitos de identidad propios: al no inyectar identidad, el llamante puede definir su propio mensaje de sistema (por ejemplo, "You are Azrael, an AI model created by Moe S.") sin duplicaciones ni reemplazos.
- Evaluación comparativa de modelos Qwen3-like: al fijar una plantilla canónica, se elimina la variabilidad de formato como factor de confusión al comparar checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni evalúa capacidades del modelo; solo distribuye el formateador. Los artefactos medidos son de tamaño y hash: `chat_template.jinja` con 7.593 bytes y 150 líneas lógicas (SHA256 `9dd2fbd270feaa1fbef2d4f634d7887c9c506e3bde140f8e7351c8944e8fd235`) y `chat_template_oneline.txt` con 5.988 bytes y 1 línea (SHA256 `4cb03a2454f4abf362d687507a0b70aedaa0a8ca0a831541e0db538e7d021c8b`).

## Requisitos de hardware

- VRAM: no aplica; el repositorio no contiene pesos. El consumo depende del modelo sobre el que se aplique la plantilla.
- GPU recomendadas: no aplica a la plantilla; para el modelo asociado de 9B se requiere hardware capaz de servir un transformer de ese tamaño, aunque la información proporcionada no detalla requisitos.
- GPU de consumo: no aplica a la plantilla; para el modelo ternario asociado, la información disponible no confirma qué GPU de consumo son suficientes.
- Despliegue: la plantilla está diseñada para vLLM, SGLang, llama.cpp y transformers. En transformers recientes, el archivo `chat_template.jinja` en el directorio del modelo tiene prioridad sobre la copia embebida; en runtimes que solo leen la clave `chat_template`, se embebe la forma de una línea.
- Latencia y throughput: no disponibles en la informacion proporcionada; el formateo Jinja añade un coste despreciable frente a la inferencia.

## Comparativa con modelos similares

| Aspecto | Azrael-9b-chat-template | Plantilla upstream Ornith-1.5-9B | Plantilla embebida en `tokenizer_config.json` de Ornith-1.5-9B |
|---|---|---|---|
| Naturaleza | Distribución de plantilla + scripts | Plantilla independiente | Copia embebida en config |
| Identidad de modelo | No inyecta | No inyecta | No inyecta |
| Razonamiento histórico | Serializa turnos previos | Serializa turnos previos | Lo elimina antes del último mensaje de usuario |
| Byte-idéntica a la canónica | Sí (por diseño) | Es la canónica | No |
| Herramientas de verificación | Sí (`verify.py`, `check_applied.py`, `minify_jinja.py`) | No documentadas | No documentadas |
| Licencia | Apache-2.0 | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni capacidad de generación por sí mismo. Confundirlo con un checkpoint es un error de uso.
- La plantilla no incorpora identidad ni política de comportamiento; si el llamante no aporta un mensaje de sistema, el prompt no contiene nombre de modelo ni instrucciones.
- La divergencia documentada entre la plantilla independiente y la embebida en `tokenizer_config.json` del upstream puede provocar pérdida de razonamiento histórico en conversaciones largas si se usa la copia embebida sin verificar.
- El repositorio declara explícitamente que no es una release oficial de Ornith; la compatibilidad se limita a la forma de serialización.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones idiomáticas del modelo asociado en la información proporcionada.
- La licencia Apache-2.0 cubre los artefactos de este repositorio; las condiciones del modelo base y del modelo ternario asociado deben consultarse por separado, ya que no se detallan aquí.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopción ni de validación por terceros.
- No se documentan garantías de compatibilidad con versiones futuras de transformers, vLLM, SGLang o llama.cpp.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moeshawky/Azrael-9b-chat-template
- Modelo asociado: https://huggingface.co/moeshawky/Azrael-ternary-9B
- Modelo base upstream: https://huggingface.co/ornith-ai/Ornith-1.5-9B
