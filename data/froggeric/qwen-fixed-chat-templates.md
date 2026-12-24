# froggeric/Qwen-Fixed-Chat-Templates

## Resumen

Qwen-Fixed-Chat-Templates es un repositorio de plantillas Jinja de chat corregidas para las familias de modelos Qwen 4 y Qwen 3.5 / 3.6 / 3.8, publicado por el usuario froggeric bajo licencia Apache 2.0. No se trata de un modelo con pesos: es un conjunto de ficheros `chat_template.jinja` (y sus equivalentes en una linea para `tokenizer_config.json`) que se inyectan en motores de inferencia compatibles para sustituir la plantilla oficial incluida en el tokenizador.

El problema que resuelve es la incompatibilidad entre las plantillas oficiales de Alibaba y los motores de despliegue reales (LM Studio, llama.cpp, vLLM, SGLang, MLX, Splash, Strata, KoboldCPP). Las plantillas oficiales provocan errores HTTP 500 o 400 con combinaciones validas de `enable_thinking` y `reasoning_effort`, rompen la invalidacion de la cache KV en arquitecturas hibridas, desperdician tokens con lineas en blanco superfluas y fallan al parsear en motores MiniJinja o en versiones antiguas de llama.cpp.

Su relevancia actual es alta porque Qwen 4 introdujo un formato de cable nuevo (turnos `<|im_start|>tool` dedicados, bloques `think` compactos, ausencia de saltos de linea entre bloques paralelos de `tool_call`, reordenacion de `tool_call_id`) y una arquitectura hibrida Gated DeltaNet + Sparse Attention en la que cualquier desajuste de lineas en blanco fuerza un rollback de estado en lugar de un prefill incremental. La version v23.0 para Qwen 4 produce, segun el autor, salida byte a byte identica a `encoding_qwen4.py` en entradas estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de plantillas Jinja de chat, sin pesos de modelo |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible (no es un modelo) |
| Longitud de contexto | No disponible; heredada del modelo Qwen al que se aplique la plantilla |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Plantillas Jinja (`qwen4/chat_template.jinja`, `qwen3/chat_template.jinja`) y ficheros de una linea (`chat_template_oneline.txt`) para `tokenizer_config.json` |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos. El repositorio contiene plantillas de chat escritas en Jinja que reproducen el protocolo de serializacion de conversaciones de Qwen. Para Qwen 4 (version v23.0) la plantilla se construye directamente sobre el protocolo oficial `encoding_qwen4.py` en lugar de portar la maquetacion de Qwen 3.x; para Qwen 3.5 / 3.6 / 3.8 (version v22.6) la plantilla vive en el directorio `qwen3/`, en espejo de `qwen4/`.

Las innovaciones tecnicas se centran en portabilidad y robustez del parser: se eliminan `{% generation %}`, `.get()`, `| items`, `| sort(attribute=)` y slices inversos, de modo que las plantillas parsean en Jinja2 estandar, en `transformers`, en `minijinja` y en `minja` de llama.cpp. Tambien se anaden normalizacion de niveles de esfuerzo de razonamiento (`none` a `off`, `minimal` a `low`, `medium` a `high`, `extra_high`/`max`/`ultracode`/`extreme` a `xhigh`, con normalizacion de mayusculas y espacios), extraccion limpia de razonamiento desde `reasoning_content`, `thinking`, `reasoning` y bloques `think` embebidos en `content`, y manejo de argumentos de herramienta como dict, lista de dicts, JSON serializado como cadena, escalares y cadena vacia sin lanzar excepciones.

## Capacidades

- Serializacion correcta de conversaciones multi-turno para modelos Qwen 4 y Qwen 3.5 / 3.6 / 3.8.
- Soporte de tool calling: turnos `tool` dedicados, bloques `tool_call` paralelos sin saltos de linea intermedios y reordenacion de `tool_call_id`.
- Soporte de modo thinking con niveles de esfuerzo (`off`, `low`, `high`, `xhigh`) y `preserve_thinking` activado por defecto en Qwen 4.
- Compatibilidad con bloques de la API de Anthropic: `tool_use`, `tool_result`, `thinking`, `redacted_thinking`, `document`, `input_audio` y `tool_reference`, renderizados sin excepcion.
- Mapeo de contenido de audio (`audio`, `audio_url`, `input_audio`) a los tokens `<|audio_start|>`, `<|audio_pad|>`, `<|audio_end|>`.
- Extras opcionales desactivados por defecto: etiquetas `think` de chat intercaladas, `tool_call_format="json"`, avisos de error de herramienta (`tool_error_warnings`) y limites de truncado.
- Compatibilidad declarada con LM Studio, llama.cpp, vLLM, SGLang, MLX, oMLX, Splash, Strata y KoboldCPP.
- Alias `preserve_reasoning` para `--reasoning-preserve` de llama.cpp.

## Casos de uso

- Despliegue de Qwen 4 en llama.cpp sin fallos de arranque: usar `--chat-template-file qwen4/chat_template.jinja` evita los HTTP 500 por combinacion de `enable_thinking=false` con `reasoning_effort="high"`, frecuentes con el auto-nombrado de LM Studio y con `llama-server --reasoning off`.
- Maximizacion de aciertos de cache KV: al preservar exactamente el formato oficial y eliminar lineas en blanco en los limites de `think` y `tool_call`, se evita el rollback de estado en la arquitectura hibrida Gated DeltaNet + Sparse Attention, manteniendo el prefill incremental.
- Integracion en pipelines con vLLM o SGLang: la plantilla normaliza alias de esfuerzo (`medium`, `minimal`, `max`, `ultracode`, `extreme`) en lugar de devolver HTTP 400, lo que simplifica la capa de enrutamiento de peticiones.
- Migracion desde Claude Code o clientes con bloques Anthropic: los bloques `tool_reference`, `tool_use`, `tool_result`, `thinking`, `redacted_thinking`, `document` y `input_audio` se renderizan en vez de lanzar `Unexpected content part type`.
- Soporte de audio en asistentes de voz: el mapeo de `input_audio` a los tokens de audio de Qwen permite pasar contenido de audio por la misma ruta de plantilla sin transformaciones previas.
- Portabilidad a motores ligeros: el uso de Jinja sin extensiones de Hugging Face permite aplicar la plantilla en `minijinja` y en versiones antiguas de llama.cpp como `ik_llama`, donde la plantilla oficial no llega a parsear.
- Evitar el doble etiquetado de razonamiento en historiales largos: la extraccion limpia de `reasoning_content` y de bloques `think` en `content` evita la contaminacion doble en contextos de conversacion extensos.
- Configuracion directa en `tokenizer_config.json`: los ficheros `chat_template_oneline.txt` permiten fijar la plantilla en una sola linea sin romper el formato JSON del tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente afirma equivalencia byte a byte de la salida con `encoding_qwen4.py` en entradas estandar para la version v23.0.

## Requisitos de hardware

- Varios: el repositorio no ejecuta inferencia por si mismo. El consumo de memoria y de VRAM lo determina el modelo Qwen sobre el que se aplique la plantilla, no la plantilla.
- Con Qwen 4 (`Qwen4-35B-A3B`, segun el ejemplo de llamada de `llama-server` de la model card) el requisito corresponde a un modelo MoE de 35B totales con 3B activos, descendiendo sensitivamente con cuantizacion Q8_K_XL; no se dan cifras concretas de VRAM en la informacion proporcionada.
- GPUs recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible como dato explicito; depende del modelo subyacente y de la cuantizacion elegida.
- Opciones de despliegue: llama.cpp / llama-server / KoboldCPP con `--jinja --chat-template-file`, vLLM, SGLang, LM Studio, MLX, oMLX, Splash y Strata.
- Latencia y throughput: no disponibles. La eliminacion de lineas en blanco ociosas y la preservacion exacta del formato tienen como objetivo proteger los aciertos de cache KV y reducir desperdicio de tokens, pero no se acompanan de mediciones publicadas.

## Comparativa con modelos similares

| Plantilla | Familia | Version | Panificacion de fallos de flags de thinking | Portabilidad Jinja | Bloques Anthropic | Parseo de argumentos de herramienta |
|---|---|---|---|---|---|---|
| `qwen4/chat_template.jinja` (froggeric) | Qwen 4 | v23.0 | Resuelve de forma determinista el conflicto `enable_thinking` frente a `reasoning_effort` | Jinja2 estandar, `transformers`, `minijinja`, `minja` | Renderiza sin excepcion | dict, lista de dicts, JSON cadena, escalares, cadena vacia |
| Plantilla oficial de Qwen 4 (`encoding_qwen4.py` / tokenizer-compat) | Qwen 4 | oficial | HTTP 500 en combinaciones conflictivas; HTTP 400 en alias no reconocidos | Depende de extensiones de Hugging Face y de Python | Lanza `Unexpected content part type` | Acepta dict y lista de dicts; falla con JSON en cadena |
| `qwen3/chat_template.jinja` (froggeric) | Qwen 3.5 / 3.6 / 3.8 | v22.6 | Contempla las anadiendotes propias de 3.x | Jinja2 estandar, `transformers`, `minijinja`, `minja` | Igual que la version de Qwen 4 | Igual que la version de Qwen 4 |

Otras alternativas de la misma categoria (plantillas comunitarias para Qwen): no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto por si mismo, no tiene parametros ni contextos propios. Cualquier expectativa de rendimiento depende del modelo Qwen al que se aplique.
- "Caveat" de inyeccion de la oficialidad: `encoding_qwen4.py` codifica el cuerpo de los mensajes con `allow_special=false`, de modo que texto no confiable con la etiqueta `think` literal no se convierte en un ID de token de control. Una plantilla Jinja plana no puede expresar banderas `allow_special` por segmento; si se necesita paridad exacta de IDs de token en entrenamiento o evaluacion adversaria, hay que usar `apply_chat_template(tokenize=True)` con `trust_remote_code=True`.
- Riesgo de ruptura con la funcion: cualquier cambio futuro en el formato oficial de Qwen 4 puede invalida la equivalencia byte a byte declarada para v23.0.
- Convivencia de plantillas: no se deben mezclar las plantillas de Qwen 4 y de Qwen 3.x; el autor separa los directorios `qwen3/` y `qwen4/` precisamente por esto.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribucion y avisos de cambios.
- Sesgos y alucinacion: no aplica como modelo; no se han evaluado en esta ficha.
- Idiomas y longitud de contexto: no documentados en la informacion disponible.
- Los datos de likes (1913) y descargas (0) de la ficha de Hugging Face son los que constan en el momento de consulta y no constituyen una valoracion tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Directorio de plantilla Qwen 4 (referencia interna del repo): `qwen4/chat_template.jinja` y `qwen4/chat_template_oneline.txt`
- Directorio de plantilla Qwen 3.x (referencia interna del repo): `qwen3/chat_template.jinja` y `qwen3/chat_template_oneline.txt`
- Protocolo oficial de Qwen 4 citado por el autor: `encoding_qwen4.py`
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
