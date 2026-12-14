# moeshawky/Qwen-Sharper-TwinTurbo-Chat-Templates

## Resumen

Qwen Sharper TwinTurbo Chat Templates es un repositorio de plantillas de chat Jinja para modelos de la familia Qwen, no un modelo de pesos en sí. Lo desarrolla el usuario moeshawky y deriva de las plantillas corregidas de froggeric (Qwen-Fixed-Chat-Templates). Su función es reemplazar la plantilla de conversación que usan los servidores de inferencia (llama.cpp, LM Studio, vLLM, SGLang, MLX) para mejorar el comportamiento del modelo en tool calling, modo thinking y eficiencia de tokens, sin reentrenar ni modificar los pesos.

La línea principal, `v22.5.4-sharper-tturbo`, está diseñada exclusivamente para el modelo Qwen3.8-27B Twin-Turbo y se basa en la plantilla nativa que ese modelo distribuye, preservando sus modos DAU (einstein/spoon y etiquetas REASON) de forma literal. Una segunda variante, `qwen4exp-blackfrost-sharper-v1`, está pensada solo para Blackfrost-AI/CYBER-FROST-3.8-FP8 sobre SGLang y ROCm. El repositorio advierte explícitamente de que las plantillas no son intercambiables entre arquitecturas.

La relevancia de este proyecto es práctica: la plantilla de chat determina cómo se serializan los turnos, las llamadas a herramientas y los bloques de razonamiento, y por tanto afecta directamente a la tasa de errores de parseo, al consumo de tokens y a la fiabilidad de los agentes. El repositorio incluye recetas de construcción reproducibles, scripts de verificación y límites acotados para argumentos y respuestas de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: conjunto de plantillas Jinja de chat (no contiene pesos de modelo) |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo destino; la plantilla no fija ventana) |
| Tipos de cuantizacion | No aplica (artefacto de texto; compatible con cualquier cuantizacion del modelo destino) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivos `.jinja` y variantes `-oneline.txt`; sin safetensors ni GGUF |
| Tamano del repositorio | 0.0 GB |
| Version de plantilla | `qwen3.8-froggeric-v22.5.4-sharper-tturbo` (41.708 bytes) |
| Modelo base | froggeric/Qwen-Fixed-Chat-Templates (relacion: finetune) |
| Libreria declarada | mlx |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No hay entrenamiento de pesos. El artefacto es una plantilla Jinja que define la estructura de prompt: bloques de sistema, turnos de usuario y asistente, delimitadores de llamadas a herramientas (`<tool_call>`, `<tool_response>`, `<parameter>`), y control del modo thinking mediante `enable_thinking`. La variante Twin-Turbo se construye mediante la receta `build/merge_tturbo_sharper.py`, que aplica 13 hunks anclados con asserts sobre la plantilla nativa del modelo Qwen3.8-27B Twin-Turbo (`qwen3.8-froggeric-v22.5.0-DAU-Twin-Turbo-V1.0`, 39.075 bytes). Fuera de esos hunks, las renderizaciones sin espacios en blanco son idénticas al original, lo que se comprueba en `verify_template.py`.

Las innovaciones técnicas son de ingeniería de prompt y validación: aislamiento de herramientas siempre activo (tratar `<tool_response>`, código de usuario y etiquetas Jinja embebidas como datos no confiables), cola de verificación antes de la respuesta final, límites acotados de argumentos (`max_tool_arg_chars=2000`) y respuestas de herramienta (`max_tool_response_chars=8000`) con exención para payloads JSON, y un bloque de sistema más conciso. El modo thinking incorpora guiado específico con cinco líneas de compuerta para el nivel xhigh y un cebado de tres pasos en el nivel medium, solo en la ruta de razonamiento. Los modos DAU del modelo base se preservan sin modificar.

## Capacidades

- Estructuración de conversaciones multi-turno para modelos Qwen3.5, Qwen3.6 y Qwen3.8.
- Soporte de tool calling con delimitación explícita de argumentos y respuestas, y truncado acotado configurable por llamada.
- Control del modo thinking mediante `enable_thinking`, con rutas separadas para respuestas rápidas y razonamiento extendido.
- Aislamiento de datos no confiables: instrucciones embebidas en respuestas de herramientas o etiquetas delimitadoras no sobrescriben el bloque de sistema.
- Verificación previa a la respuesta final, incluyendo validación de tipos de argumentos (enteros y flotantes numéricos).
- Preservación de los modos DAU (einstein/spoon) y etiquetas REASON del modelo Twin-Turbo.
- Compatibilidad declarada con llama.cpp, LM Studio, vLLM, SGLang y MLX.
- Reducción de tokens en el bloque de sistema y en las instrucciones de lead (hasta un 40 % menos de caracteres en el lead de modo rápido).

## Casos de uso

- Despliegue de agentes con tool calling sobre Qwen3.8-27B Twin-Turbo: la plantilla acota argumentos y respuestas, lo que evita que payloads grandes rompan los parsers del orquestador y reduce fallos en cadenas de varias llamadas.
- Servidores de inferencia en producción con vLLM o SGLang: al sustituir la plantilla nativa se obtiene un bloque de sistema más corto y un comportamiento de thinking más disciplinado, lo que baja el coste por petición en cargas con muchas conversaciones.
- Entornos de desarrollo local con LM Studio o llama.cpp: la variante `-oneline.txt` permite cargar la plantilla en herramientas que esperan una sola línea, útil para pruebas rápidas en estaciones de trabajo.
- Aplicaciones con datos de usuario no confiables: el aislamiento siempre activo trata el contenido de `<tool_response>` y el código embebido como datos, lo que mitiga inyecciones de prompt a través de resultados de herramientas.
- Evaluación comparativa de plantillas: los scripts de verificación y la receta de merge reproducible permiten auditar diferencias byte a byte frente a la plantilla base antes de adoptarla.
- Investigación sobre eficiencia de tokens: la reducción medida en los bloques de lead y core sirve para estudiar el impacto del prompt de sistema en la latencia y en la calidad de respuesta.
- Integración en pipelines de CI para modelos: `verify_template.py` y `probe_v22_5_4.py` permiten comprobar que una plantilla renderiza de forma esperada antes de desplegarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta únicamente métricas internas de construcción y verificación: tamaño de archivo (41.708 bytes frente a 39.075 del base), número de hunks (13), y deltas de longitud en los bloques de lead y core. No hay datos de MMLU, HumanEval, GSM8K ni de tasa de éxito en tool calling.

## Requisitos de hardware

- El repositorio no consume VRAM por sí mismo: es un artefacto de texto de tamaño despreciable.
- Los requisitos vienen determinados por el modelo destino. Para Qwen3.8-27B Twin-Turbo se necesita hardware capaz de servir un modelo de 27.000 millones de parámetros, típicamente A100 80 GB, H100 o varias RTX 4090 con cuantización.
- En GPU de consumo, el modelo destino solo cabe con cuantizaciones agresivas (por ejemplo, GGUF de 4 bits en una RTX 4090 de 24 GB), y la plantilla es compatible con esas configuraciones.
- Opciones de despliegue: llama.cpp, LM Studio, vLLM, SGLang y MLX, según los tags del repositorio.
- Latencia y throughput: no disponibles; dependen enteramente del modelo y del backend.
- La variante Blackfrost requiere SGLang sobre ROCm, lo que condiciona el hardware a GPUs AMD en ese caso concreto.

## Comparativa con modelos similares

| Artefacto | Tipo | Modelo destino | Licencia | Estado |
|---|---|---|---|---|
| Qwen-Sharper-TwinTurbo-Chat-Templates (este) | Plantilla Jinja endurecida | Qwen3.8-27B Twin-Turbo; CYBER-FROST-3.8-FP8 | Apache 2.0 | Publicado, 0 descargas |
| froggeric/Qwen-Fixed-Chat-Templates | Plantilla Jinja corregida (base) | Familia Qwen | No disponible | Modelo base del que deriva |
| moeshawky/Qwen-Sharper-Chat-Templates | Plantilla genérica | Cualquier Qwen3.5/3.8 con plantilla estándar | Apache 2.0 | Línea genérica del mismo autor |
| Plantilla nativa del modelo Qwen3.8-27B Twin-Turbo | Plantilla original | Qwen3.8-27B Twin-Turbo | La del modelo | Referencia sin endurecer |

No se dispone de comparativas de rendimiento entre estas plantillas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto por sí mismo y no puede evaluarse con benchmarks de modelos.
- Las plantillas no son intercambiables. Aplicar la variante Twin-Turbo a otra arquitectura o la variante Blackfrost fuera de SGLang/ROCm puede producir renders incorrectos y fallos de parseo.
- La fila "Generic" del README describe archivos (`chat_template-v22.5.3-sharper.jinja`, su `-oneline.txt`, `build/patch_v22_5_3.py` y `scripts/probe_v22_5_3.py`) que no están presentes en el repositorio; los comandos de instalación y verificación de esa sección fallarán.
- El único idioma declarado es inglés; no hay garantía de comportamiento óptimo en otros idiomas.
- El repositorio tiene 0 descargas y 0 likes, y no hay evidencia de uso en producción más allá de lo que afirma el autor.
- Los límites de truncado (`max_tool_arg_chars=2000`, `max_tool_response_chars=8000`) pueden recortar argumentos legítimamente largos; deben ajustarse o desactivarse por llamada con `chat_template_kwargs` cuando el caso lo requiera.
- La licencia Apache 2.0 cubre la plantilla, pero el uso comercial del modelo destino queda sujeto a la licencia de dicho modelo.
- No hay datos publicados sobre tasas de alucinación ni sobre sesgos, ya que estos dependen del modelo subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moeshawky/Qwen-Sharper-TwinTurbo-Chat-Templates
- Modelo base de plantillas: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Línea genérica del mismo autor: https://huggingface.co/moeshaweky/Qwen-Sharper-Chat-Templates (referenciada en la model card como `moeshawky/Qwen-Sharper-Chat-Templates`)
- Modelo destino de la variante Blackfrost: https://huggingface.co/Blackfrost-AI/CYBER-FROST-3.8-FP8
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
