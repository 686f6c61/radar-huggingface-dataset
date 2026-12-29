# mlboydaisuke/Nanbeige4.3-3B-Chiseled-LiteRT-LM

## Resumen
Nanbeige4.3-3B-Chiseled-LiteRT-LM es una conversión del modelo de lengua Nanbeige4.3-3B-Chiseled, una afinación de Nanbeige/Nanbeige4.3-3B publicada por WarCollarIndustries, a archivos LiteRT-LM (`.litertlm`) para ejecución en dispositivo y en CPU. La conversión la firma el usuario mlboydaisuke y se distribuye bajo licencia Apache 2.0, con pesos cuantizados en 4 bits y 8 bits.

El problema que resuelve es el despliegue de un modelo de generación de texto en contextos sin GPU dedicada: los archivos `.litertlm` se ejecutan con el runtime LiteRT-LM a través del paquete `litert-lm-api`, lo que permite inferencia en el CPU de un Linux o en el CPU de un Android (el autor cita pruebas en un Pixel 11 Pro). El modelo base tiene aproximadamente 3.000 millones de parámetros y la conversión se construyó con una ventana de contexto de 4.096 tokens.

Su relevancia ahora es práctica: frente a los formatos GGUF, LiteRT-LM es el camino nativo de Google para modelos en dispositivo, y esta ficha documenta una conversión funcional con riesgos operativos muy explícitos (límites de contexto, límites de tiempo en llamadas bloqueantes, gestión del modo de razonamiento en la caché KV), lo que la convierte en un punto de partida evaluable para aplicaciones móviles y de escritorio sin GPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de texto; detalles de arquitectura no disponibles en la información proporcionada) |
| Parametros totales | ~3.000 millones (según el identificador del modelo base, Nanbeige4.3-3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens en los archivos `.litertlm` (cubre plantilla de chat, turnos previos, mensaje nuevo, tokens generados y traza de razonamiento); el modelo original admite entradas más largas |
| Tipos de cuantizacion | int4: pesos en bloques de 32 a 4 bits y tabla de embeddings a 8 bits (2,6 GB); int8: 8 bits (4,2 GB) |
| Idiomas soportados | inglés y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |
| Tamaño del repositorio | 13,6 GB |
| Librería / pipeline | `litert-lm` / text-generation |
| Descargas | 101 |
| Base model | WarCollarIndustries/Nanbeige4.3-3B-Chiseled (relación: quantized) |

## Arquitectura y entrenamiento
La información disponible no documenta la arquitectura interna del modelo base ni los datos de entrenamiento (finetune, tokens utilizados, composición del dataset, uso de RLHF o DPO). Lo único que se afirma es que Nanbeige4.3-3B-Chiseled es una afinación de Nanbeige/Nanbeige4.3-3B y que, según la model card del modelo base, este presenta un menor consumo promedio de tokens de completado y una mayor precisión global que Nanbeige4.3-3B en su propia evaluación de cinco suites.

En cuanto a la conversión, el autor especifica que el peso int4 usa cuantización a 4 bits en bloques de 32 con la tabla de embeddings a 8 bits, y que los archivos se construyeron con 4.096 tokens de contexto. El 29 de diciembre de 2026 se reemplazaron los archivos anteriores por otros "corregidos" con los mismos nombres: solo cambió el tokenizador, no los pesos. Los archivos previos podían cerrar una respuesta con el error `Stable text shrunk compared to released.` cuando aparecía un emoji justo después de una línea en blanco; sus SHA-256 empiezan por `84a5843b` (4 bits) o `fff835b5` (8 bits).

El modo de razonamiento está activado por defecto: el modelo escribe primero una traza de razonamiento que LiteRT-LM devuelve por separado en `reply["reasoning_content"]`. Se desactiva pasando `thinking_config=lm.ThinkingConfig(enable_thinking=False)` a `create_conversation`. Con el razonamiento activado, LiteRT-LM elimina por defecto el razonamiento de la caché KV tras cada respuesta y vuelve a prellenar el último turno sin él (`filter_channel_content_from_kv_cache`).

## Capacidades
- Generación de texto en inglés y chino mediante el pipeline `text-generation`.
- Modo de razonamiento activado por defecto: emite una traza de razonamiento separada del texto visible, que puede desactivarse por configuración.
- Resolución de problemas aritméticos verbales de forma demostrada: en la prueba incluida en la model card, con `top_k=1` y `temperature=0`, resuelve "un tren recorre 60 km en 45 minutos, ¿cuál es su velocidad media en km/h?" convirtiendo 45 minutos a horas y terminando con `**Answer: 80 km/h**`.
- Ejecución en CPU de Linux mediante Python 3.10 o superior (probado con 3.12) y ejecución en el CPU de un dispositivo Android mediante la compilación de línea de comandos de LiteRT-LM.
- Conversación multiturno a través de la API de conversaciones de LiteRT-LM, con llamadas bloqueantes (`send_message`) y en streaming (`send_message_async`).
- Muestreo configurable mediante `lm.SamplerConfig` (por ejemplo `top_k=1`, `temperature=0`).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso
- Asistente local sin GPU en Linux: se ejecuta el archivo int4 con `litert-lm-api` y un CPU estándar, con un pico de memoria residente de unos 4,2 GB. Adecuado para prototipos en entornos donde no hay GPU y se acepta una latencia de minutos por respuesta.
- Asistencia en dispositivo Android: mediante la compilación de línea de comandos de LiteRT-LM se ejecuta el archivo int4 en el CPU de un Pixel 11 Pro, escenario pensado para apps que necesitan inferencia sin conexión con requisitos de memoria moderados.
- Preguntas de cálculo y aritmética verbal en modo determinista: con `top_k=1` y `temperature=0` el modelo produce respuestas reproducibles en problemas de tipo examen, útil para demos y pruebas de regresión de la conversión.
- Regresión de tokenizador tras la corrección de archivos: la model card describe un error reproducible al terminar una respuesta con un emoji tras una línea en blanco; el caso de uso concreto es ejecutar una batería de prompts con emoji para verificar que los archivos nuevos no incurren en `Stable text shrunk compared to released.`.
- Validación de conversiones cuantizadas: comparar la salida visible del archivo int4 e int8 frente al modelo original con prompts cortos, tal como hizo el autor con 8 preguntas cortas, para decidir si la cuantización preserva el contenido semántico.
- Procesamiento de textos breves en inglés y chino: traducción, resumen o reescritura de fragmentos que quepan holgadamente, con la salvedad de que el total de 4.096 tokens incluye la plantilla, los turnos previos, la traza de razonamiento y la salida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo describe dos comprobaciones cualitativas: en 8 preguntas cortas, ambos archivos dieron la misma respuesta visible en significado que el modelo original sobre CPU de Linux (con tokens generados y razonamiento distintos), y el archivo int4 hizo lo mismo en el CPU de un Pixel 11 Pro. El autor advierte expresamente que estas comprobaciones comparan la conversión con Chiseled y no con Nanbeige4.3-3B, por lo que no miden la afirmación de mejora del modelo base.

| Medición | Valor |
|---|---|
| Número de preguntas de la comprobación | 8 preguntas cortas |
| Coincidencia semántica int4 (CPU Linux) | sí, con tokens y razonamiento distintos |
| Coincidencia semántica int8 (CPU Linux) | sí, con tokens y razonamiento distintos |
| Coincidencia semántica int4 (CPU Pixel 11 Pro) | sí |
| Pico de memoria residente (CPU Linux, int4) | ~4,2 GB |
| Pico de memoria residente (CPU Linux, int8) | ~5,6 GB |
| Latencia de carga y primera respuesta | varios minutos en la máquina de pruebas, carga incluida |

## Requisitos de hardware
- Inferencia en CPU: no requiere VRAM; el archivo int4 usa en torno a 4,2 GB de memoria residente y el int8 en torno a 5,6 GB, según las mediciones del autor en CPU de Linux.
- GPU recomendadas: no se documentan; la conversión está orientada a CPU y a dispositivos Android. No hay datos de ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible, ya que el formato `.litertlm` y las pruebas publicadas son de CPU.
- Despliegue: LiteRT-LM (paquete Python `litert-lm-api==0.20.1` más `huggingface-hub`, y compilación de línea de comandos de LiteRT-LM para Android). No se ofrecen artefactos vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Límite de tiempo: en LiteRT-LM 0.18.1, 0.19.0 y 0.20.0, medido con otros modelos, una llamada bloqueante `send_message` que siga generando a los 10 minutos falla con `DEADLINE_EXCEEDED`; el código fuente de 0.20.1 mantiene ese límite. La llamada en streaming `send_message_async` no se detuvo a los 10 minutos en 0.20.0.
- Descarga: `hf download mlboydaisuke/Nanbeige4.3-3B-Chiseled-LiteRT-LM Nanbeige4.3-3B-Chiseled_int4.litertlm --local-dir .`; si una descarga previa se interrumpió, hay que borrar el archivo parcial y repetirla.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled-LiteRT-LM (int4/int8) | ~3.000 M | 4.096 tokens | LiteRT-LM | Apache 2.0 | 101 descargas, 0 likes |
| WarCollarIndustries/Nanbeige4.3-3B-Chiseled (base de la conversión) | ~3.000 M | "mucho más largo" que 4.096 tokens según la model card | safetensors (presumible, no confirmado) | no disponible en la información proporcionada | no disponible |
| Nanbeige/Nanbeige4.3-3B (antepasado) | ~3.000 M | no disponible | no disponible | no disponible | enlazado desde la model card |
| Nanbeige4.3-3B convertido a LiteRT-LM int8 (conversión anterior) | ~3.000 M | no disponible | LiteRT-LM | no disponible | no disponible |

La model card del modelo base afirma una mayor precisión global y un menor uso de tokens de completado frente a Nanbeige4.3-3B, pero la conversión LiteRT-LM no mide esa afirmación. No se proporcionan datos de rendimiento del resto de alternativas.

## Limitaciones y advertencias
- Contexto recortado a 4.096 tokens: la ventana cubre la plantilla de chat, los turnos previos, el mensaje nuevo, la traza de razonamiento y la salida. Si no cabe, el autor recomienda enviar un mensaje más corto en una conversación nueva.
- Comportamiento del runtime ante desbordamientos de contexto: con otros modelos, LiteRT-LM 0.19.1 devolvió `RESOURCE_EXHAUSTED`; 0.19.2 devolvió `INVALID_ARGUMENT` para un mensaje de 4.096 tokens o más, y en ambos casos los mensajes posteriores de la misma conversación siguieron fallando.
- Límite de 10 minutos para llamadas bloqueantes: `send_message` falla con `DEADLINE_EXCEEDED` si sigue generando a los 10 minutos; el streaming no presentó ese corte en 0.20.0.
- Razonamiento y caché KV: con el razonamiento activado, LiteRT-LM elimina la traza de la caché KV tras cada respuesta y vuelve a prellenar el último turno; en 0.20.1 la respuesta en streaming se reporta como terminada mientras ese prellenado ocurre en segundo plano y el mensaje siguiente espera. Esto se leyó en el código fuente, no se midió con estos archivos.
- Archivos reemplazados: los archivos anteriores a la corrección del 29 de diciembre de 2026 pueden fallar al cerrar una respuesta con un emoji tras una línea en blanco. Además, `litert-lm run --from-huggingface-repo` reutiliza copias locales en `~/.litert-lm/cache/huggingface/`, incluidas copias antiguas o descargas truncadas con versiones anteriores a 0.21.0; hay que borrarlas a mano.
- Sin pruebas en GPU de Galaxy S26: los archivos no se ejecutaron ahí. Con una conversión int8 anterior del Nanbeige4.3-3B base, el servidor de sistema de Android se reinició durante la primera ejecución; la model card describe el suceso de forma parcial.
- Idiomas: solo inglés y chino; el castellano no figura como idioma soportado.
- Licencia: Apache 2.0 en esta conversión; las licencias del modelo base y del modelo original no se detallan en la información proporcionada, por lo que conviene verificarlas antes de uso comercial en producción.
- Sin datos de sesgos, tasa de alucinación, tool calling ni integración con agentes; no hay mediciones publicadas de throughput ni de latencia más allá de que la ejecución en CPU tardó varios minutos.
- Velocidad: el autor indica que el rendimiento todavía se está ajustando y que habrá actualizaciones.

## Enlaces
- Hugging Face: https://huggingface.co/mlboydaisuke/Nanbeige4.3-3B-Chiseled-LiteRT-LM
- Archivo int4: https://huggingface.co/mlboydaisuke/Nanbeige4.3-3B-Chiseled-LiteRT-LM/blob/main/Nanbeige4.3-3B-Chiseled_int4.litertlm
- Archivo int8: https://huggingface.co/mlboydaisuke/Nanbeige4.3-3B-Chiseled-LiteRT-LM/blob/main/Nanbeige4.3-3B-Chiseled_int8.litertlm
- Modelo base: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Modelo original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Paquete Python del runtime: `litert-lm-api==0.20.1` (instalable con pip; no se proporciona URL en la información disponible)
