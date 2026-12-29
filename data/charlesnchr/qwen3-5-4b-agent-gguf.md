# charlesnchr/Qwen3.5-4B-Agent-GGUF

## Resumen

Qwen3.5-4B-Agent-GGUF es una cuantización Q4_0 en formato GGUF del modelo Qwen3.5-4B de Qwen, publicada por charlesnchr con una modificación de una línea en la plantilla de chat. El cambio consiste en conservar los bloques de razonamiento (etiquetas think) de turnos anteriores en lugar de eliminarlos al llegar un nuevo mensaje de usuario, de modo que la caché KV de llama.cpp siga siendo válida entre turnos y no se reprocesen grandes porciones de la conversación en agentes de múltiples pasos.

El modelo está pensado para agentes de programación en dispositivos móviles, concretamente como uno de los modelos que descarga la aplicación Palmwright para Android. Con 4,2 mil millones de parámetros en el modelo base y un repositorio de 2,6 GB, se ejecuta en cuantización Q4_0 sobre llama.cpp, con aceleración NPU disponible en algunos SoCs (15,7 tokens/s en la NPU de un Snapdragon 8s Gen 3 con el llama.cpp parcheado de Palmwright) y sobre CPU en otros (5 tokens/s en la CPU de un Dimensity 9500).

Es relevante porque los agentes que leen ficheros y mantienen conversaciones largas sufrían un coste de reprocesamiento muy alto: según las mediciones del autor, la primera pregunta tras leer un fichero consume 1.030 tokens con la plantilla original frente a 25 con esta versión, y la segunda 70 frente a 25. La licencia es Apache 2.0, heredada del modelo original de Qwen, y la cuantización base es de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura de Qwen3.5-4B; detalle de capas y atención no disponible en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la ventana efectiva se ve afectada por el tamaño de la caché y por la retención de bloques de razonamiento) |
| Tipos de cuantizacion | Q4_0 (GGUF); los 426 tensores son idénticos bit a bit al fichero Q4_0 de Unsloth |
| Idiomas soportados | no disponibles (el repositorio no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp; instructivo sobre el modelo base safetensors de Qwen) |

## Arquitectura y entrenamiento

La la arquitectura subyacente es la de Qwen3.5-4B, un modelo transformer de la familia Qwen de Alibaba, del que no se ofrece en la información disponible detalle sobre número de capas, mecanismo de atención, datos de entrenamiento, número de tokens vistos ni si hubo RLHF o DPO. La cuantización Q4_0 proviene de Unsloth y conserva intactos todos los tensores del fichero original.

La innovación aportada por esta publicación no está en los pesos, sino en la plantilla de chat. La plantilla original de Qwen elimina los pensamientos de respuestas anteriores, incluso los vacíos, en cuanto el usuario vuelve a escribir, lo que hace que el prefijo anterior al nuevo mensaje difiera del contenido de la caché de llama.cpp y obligue a releer todo lo transcurrido desde el mensaje de usuario anterior. Al mantener las etiquetas think en el histórico, la caché sigue siendo reutilizable. Según las mediciones del autor con llama.cpp b13751 y sin modo pensamiento, tras leer un fichero (957 tokens) la primera pregunta cuesta 1.030 tokens en la plantilla original y 25 en esta, y la segunda 70 frente a 25. Con el modo pensamiento activado, los bloques de razonamiento previos también permanecen en la conversación y ocupan espacio en ella.

## Capacidades

- Generación de texto en inglés y con capacidades multilingües propias del modelo base Qwen3.5-4B (lista de idiomas no disponible).
- Modo pensamiento (thinking), con etiquetas think que en esta plantilla se conservan entre turnos.
- Soporte de tool calling y function calling, necesario para el uso en agentes de programación.
- Uso en agentes de múltiples pasos: lectura de ficheros mediante herramientas y preguntas posteriores sobre su contenido con reutilización de caché.
- Ejecución local en dispositivos, vía llama.cpp (incluido llama-server con la plantilla Jinja).
- Generación de código y edición asistida, orientada al agente Palmwright para Android.
- Generación de mensajes conversacionales (tag conversational en el repositorio).

## Casos de uso

- Agente de programación en Android: integrado en Palmwright, el modelo lee ficheros de código a través de herramientas y responde a preguntas sucesivas del usuario; la plantilla modificada evita reprocesar el fichero completo en cada turno (25 tokens frente a 1.030 en la medición del autor).
- Exploración de un repositorio en dispositivo: un agente que abre varios ficheros con tool calling mantiene la caché aplicable entre mensajes, lo que reduce la latencia por paso cuando el historial ya supera decenas de miles de tokens procesados.
- Asistentes locales de edición de código: en un entorno sin conexión en un teléfono o portátil con llama.cpp, el modelo genera parches o explicaciones sobre el fichero leído sin salir del dispositivo.
- Servidor local de bajo coste con llama-server: `llama-server -hf charlesnchr/Qwen3.5-4B-Agent-GGUF --jinja` expone una API compatible con clientes que hablan el formato OpenAI; el repositorio está marcado como compatible con endpoints.
- Prototipado de pipelines de function calling: el modelo sirve como base para validar esquemas de herramientas y flujos multi-paso en local antes de escalar a modelos mayores.
- Despliegue en hardware heterogéneo: en un Snapdragon 8s Gen 3 con NPU y el llama.cpp parcheado de Palmwright logra 15,7 tokens/s; en la CPU de un Dimensity 9500, 5 tokens/s, suficiente para tareas de agente no interactivas.
- Evaluación de cuantizaciones Q4_0 en entornos de investigación: al ser bit a bit idéntico al Q4_0 de Unsloth salvo la plantilla, permite medir el efecto de conservar los bloques de razonamiento sin introducir otra variable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son los del autor sobre reutilización de caché y velocidad de generación:

| Medicion | Plantilla original | Esta publicacion |
|---|---:|---:|
| Tokens procesados para la pregunta inicial | 277 | 277 |
| Tokens procesados al leer el fichero con herramienta | 957 | 957 |
| Tokens procesados en la primera pregunta sobre el fichero | 1.030 | 25 |
| Tokens procesados en la segunda pregunta | 70 | 25 |

Medido con llama.cpp b13751 y sin modo pensamiento. Velocidad de generación declarada: 15,7 tokens/s en la NPU de un Snapdragon 8s Gen 3 (con el llama.cpp parcheado de Palmwright) y 5 tokens/s en la CPU de un Dimensity 9500.

## Requisitos de hardware

- VRAM/RAM para inferencia: el repositorio ocupa 2,6 GB en Q4_0; se necesita un的空间 de memoria algo superior al tamaño del fichero para el modelo cargado, la caché KV y los buffers de llama.cpp. El tamaño exacto de memoria no está cuantificado en la información.
- GPU recomendadas: no disponibles; el caso de uso declarado es móvil (NPU de Snapdragon 8s Gen 3, CPU de Dimensity 9500). No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos específicos; por tamaño de fichero (2,6 GB) es comparable a cualquier modelo de 4B en Q4, pero el autor no publica mediciones en GPU de escritorio.
- Opciones de despliegue: llama.cpp (incluido llama-server con `--jinja`) y la variante parcheada que distribuye Palmwright; compatible con el ecosistema GGUF en general.
- Latencia y throughput: 15,7 tokens/s en NPU de Snapdragon 8s Gen 3; 5 tokens/s en CPU de Dimensity 9500. El ahorro en tiempo de preprocesado es el principal beneficio (reducción de 1.030 a 25 tokens en el caso medido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| charlesnchr/Qwen3.5-4B-Agent-GGUF | 4,2B | no disponible | 15,7 tok/s NPU, 5 tok/s CPU; reutilización de caché mejorada | Apache 2.0 | GGUF en el Hub |
| unsloth/Qwen3.5-4B-GGUF (Q4_0) | 4,2B | no disponible | Cuantización base sin modificar | Apache 2.0 | GGUF en el Hub |
| Qwen/Qwen3.5-4B (original) | 4,2B | no disponible | Pesos completos, no cuantizados | Apache 2.0 | Safetensors en el Hub |

La diferencia entre esta publicación y el Q4_0 de Unsloth es exclusivamente la plantilla de chat: los 426 tensores son idénticos bit a bit y la licencia es la misma. No se dispone de datos comparativos de rendimiento en benchmarks frente a estos modelos.

## Limitaciones y advertencias

- El beneficio de la plantilla solo aplica a flujos de agente o conversaciones largas con llama.cpp; en conversaciones de un único turno el comportamiento es equivalente al original.
- Con el modo pensamiento activado, los bloques de razonamiento previos permanecen en la conversación y consumen espacio de contexto: la ganancia en reutilización de caché se compensa parcialmente con un historial más largo.
- El modelo tiene 4,2B parámetros; en cuantización Q4_0 es previsible una pérdida de precisión frente al modelo original, aunque la información disponible no la cuantifica.
- Sesgos, riesgo de alucinación y rendimiento por idioma no están documentados en la información proporcionada.
- El autor indica que, en teléfonos sin NPU soportada, un modelo más pequeño es mejor opción (5 tokens/s de CPU).
- No hay afiliación entre esta publicación, Unsloth y el equipo de Qwen; la modificación de la plantilla es un cambio no oficial sobre el modelo original.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso, pero no hay información sobre términos adicionales del proyecto Palmwright.
- Descargas y likes son 0 en el momento de la consulta; se trata de una publicación reciente (29 de diciembre de 2026) sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/charlesnchr/Qwen3.5-4B-Agent-GGUF
- Cuantización original de Unsloth: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de Palmwright: https://github.com/charlesnchr/palmwright
