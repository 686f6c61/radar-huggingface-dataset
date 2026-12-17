# mlboydaisuke/Sage-Evolve-35B-LiteRT-LM

## Resumen

Sage-Evolve-35B LiteRT-LM es una conversión cuantizada del modelo internlm/Sage-Evolve-35B, empaquetada en un único fichero de 27,61 GB en formato LiteRT-LM para ejecución en CPU mediante la librería `litert-lm` de Google AI Edge. El objetivo es permitir conversaciones con un modelo MoE de 35B de parámetros en el procesador de un ordenador de escritorio, sin GPU, manteniendo un modo de razonamiento previo a la respuesta.

La conversión, realizada por el usuario mlboydaisuke con LiteRT Torch, aplica una cuantización mixta: los expertos enrutados del MoE se cuantizan a int4 en bloques de 32, las proyecciones de las capas de atención completa y la cabeza de salida a int8, y el resto de pesos (incluido el experto compartido y su gate) permanecen sin cuantizar. El modelo base es de tipo MoE con arquitectura equivalente a Qwen3.5-35B-A3B, según la receta utilizada.

Es relevante como ejemplo de despliegue on-device de un modelo de razonamiento grande en CPU: el autor documenta con detalle las limitaciones prácticas (contexto reducido a 2.048 tokens, estado persistente entre conversaciones, necesidad de limitar el presupuesto de pensamiento) y la fidelidad de la cuantización frente al modelo original en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (arquitectura equivalente a Qwen3.5-35B-A3B según la receta de conversión) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (conversación + respuesta + pensamiento); el modelo original soporta hasta 262.144 |
| Tipos de cuantizacion | Mixta: int4 en bloques de 32 para expertos enrutados; int8 para proyecciones de atención completa y cabeza de salida; resto sin cuantizar |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (un único fichero de 27,61 GB) |
| Librería | litert-lm 0.20.1 |
| Backend | CPU |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint internlm/Sage-Evolve-35B, que emplea una arquitectura MoE con capas de atención completa y expertos enrutados. La conversión se realizó con LiteRT Torch a partir de la revisión `9a66548ab4c739438c73af8e159c0f06127713db` del autor, siguiendo la receta de litert-community/Qwen3.5-35B-A3B, que comparte arquitectura.

Detalles técnicos de la conversión:

- Los expertos enrutados se ejecutan con el operador `moe` de LiteRT con pesos int4 en bloques de 32.
- Las proyecciones de las capas de atención completa y la cabeza de salida son int8 y se ejecutan en CPU con cuantización de activaciones en tiempo de ejecución, lo que puede provocar diferencias de texto respecto a PyTorch.
- El resto de pesos, incluido el experto compartido y su gate, no están cuantizados.
- El codificador de visión y la capa de predicción multi-token del checkpoint original no están incluidos en este fichero.
- El tokenizer es el `tokenizer.json` original byte a byte; la plantilla de chat proviene de la receta y produjo el mismo prompt que la plantilla del autor en tres conversaciones comparadas (un mensaje, tres mensajes y un system prompt con tres mensajes). Las llamadas a herramientas no se compararon.

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto en inglés y chino.
- Modo de razonamiento previo a la respuesta (etiquetas think), con presupuesto de tokens de pensamiento configurable mediante `ThinkingConfig`.
- Resolución de problemas aritméticos y científicos (el ejemplo de la model card muestra `37 times 24 is 888`).
- Generación de código (se menciona una función de Python entre las pruebas de fidelidad).
- Traducción (se menciona una traducción al francés entre las pruebas de fidelidad).
- Conversaciones multi-turno, con la advertencia de que el estado se mantiene entre conversaciones si se reutiliza el mismo Engine.
- Soporte de tool calling: no probado con este fichero.
- Capacidades de visión: no incluidas (el codificador de visión fue eliminado en la conversión).
- Ejecución en CPU sin GPU mediante `litert-lm`.

## Casos de uso

- Asistente conversacional local en CPU: el modelo puede mantener conversaciones de hasta tres turnos con respuestas correctas en inglés y chino cuando se limita el presupuesto de pensamiento a 300 tokens, lo que permite usarlo en equipos sin GPU.
- Razonamiento aritmético y científico en local: el ejemplo documentado resuelve multiplicaciones y preguntas de ciencia en un Linux x86-64 con 26,1 GB de RSS pico, adecuado para entornos con privacidad de datos.
- Generación de código en estaciones de trabajo sin GPU: la model card verifica la fidelidad en una función de Python frente al modelo original en PyTorch, con 126/128 tokens idénticos en modo condicionado.
- Traducción automática de textos cortos entre inglés y chino (y hacia francés en las pruebas), dentro del límite de 2.048 tokens de contexto.
- Prototipado e investigación de despliegue on-device: útil para evaluar LiteRT-LM y el operador `moe` con pesos int4 en CPU antes de llevar modelos MoE a producción.
- Evaluación de fidelidad de cuantización: el autor documenta métricas comparativas (126/128 tokens idénticos condicionados, 93/128 en escritura libre) que sirven como referencia para validar otras conversiones LiteRT.
- Integración en aplicaciones de escritorio Linux x86-64 o macOS Apple Silicon (M4 Max probado con 41,5 GB de pico sin caché), siempre que se acepte el contexto reducido de 2.048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. El autor indica explícitamente que no se ejecutó ningún benchmark de calidad.

La única comparativa disponible es de fidelidad frente al modelo original en PyTorch (bf16, CPU) sobre cuatro prompts (una pregunta de ciencia, una multiplicación, una función de Python y una traducción al francés), con los primeros 32 tokens greedy:

| Comprobación | Fichero mixed-int4 |
|---|---:|
| Siguiente token idéntico, dado el texto del modelo original hasta ese punto | 126 / 128 |
| Escritura libre, tokens idénticos en la misma posición | 93 / 128 |

En escritura libre, un token distinto puede cambiar el texto posterior: la multiplicación difirió desde el primer token y las otras tres coincidieron durante al menos 29 tokens. Los 32 tokens son el inicio del pensamiento del modelo, por lo que estas cifras no indican si las respuestas finales son correctas. En un Apple M4 Max (macOS 27.0), la pregunta de ciencia produjo el mismo texto que PyTorch en esos 32 tokens.

## Requisitos de hardware

- Tamaño del fichero: 27,61 GB.
- Memoria pico en Linux x86-64: 26,1 GB de RSS en una ejecución del ejemplo sin límite de pensamiento.
- Memoria pico en Apple M4 Max: 41,5 GB en una ejecución de 32 tokens en CPU con la caché desactivada.
- Caché adicional: la primera ejecución escribe una caché de 5,42 GB junto al fichero.
- GPU: no se usa GPU; el backend es CPU (`lm.Backend.CPU(thread_count=4)` en el ejemplo).
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en la mayoría de equipos con 32 GB de RAM por el pico de 41,5 GB observado en Apple Silicon; se recomienda al menos 48 GB de RAM para margen.
- Despliegue: exclusivamente mediante `litert-lm` 0.20.1 (Python 3.10 o superior; probado con 3.12). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Teléfonos: no probado; el autor descarta su uso por el tamaño del fichero.
- Latencia y throughput: no disponibles; el autor indica que la velocidad sigue en ajuste.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-Evolve-35B LiteRT-LM (este) | 35B (MoE) | 2.048 tokens | `.litertlm` (int4/int8 mixto) | MIT | Hugging Face, CPU vía litert-lm |
| internlm/Sage-Evolve-35B (original) | 35B (MoE) | hasta 262.144 tokens | safetensors (bf16) | MIT | Hugging Face, requiere GPU o mucha RAM |
| litert-community/Qwen3.5-35B-A3B | 35B (MoE, A3B) | no disponible | LiteRT-LM | no disponible | Hugging Face, receta base de la conversión |

El modelo original ofrece un contexto 128 veces mayor y pesos sin cuantizar, pero exige hardware con GPU o RAM muy superior. La conversión LiteRT-LM sacrifica contexto y algo de fidelidad numérica a cambio de ejecución en CPU. La receta de Qwen3.5-35B-A3B es la referencia técnica directa de esta conversión, al compartir arquitectura.

## Limitaciones y advertencias

- Contexto muy reducido: 2.048 tokens para conversación, respuesta y pensamiento combinados. Un mensaje de 2.511 tokens fue rechazado con "Input token ids are too long" y el siguiente mensaje de esa conversación también falló; ante ese error hay que iniciar una conversación nueva.
- Estado persistente entre conversaciones: el modelo mantiene estado en ejecución y, en LiteRT-LM 0.15.0 con otro modelo de prueba, una nueva conversación en el mismo Engine continuó desde el estado anterior (issue LiteRT-LM#3165). No se determinó si este fichero se comporta igual en 0.20.1; el autor recomienda crear un Engine por conversación.
- Pensamiento largo problemático: sin límite de tokens de pensamiento, la primera respuesta de un chat en chino fue solo pensamiento sin respuesta, y con `send_message` (que corta a los 10 minutos) todos los mensajes de ese chat terminaron en "DEADLINE_EXCEEDED". Se recomienda mantener el límite de 300 tokens por respuesta.
- Tool calling no probado con este fichero.
- Sin capacidades de visión: el codificador de visión del checkpoint original fue eliminado.
- Sin capa de predicción multi-token: eliminada en la conversión.
- Diferencias numéricas frente a PyTorch por la cuantización de activaciones en tiempo de ejecución en las capas int8; en escritura libre se observaron 93/128 tokens idénticos.
- Solo inglés y chino; no se documenta soporte de otros idiomas.
- Riesgo de alucinación: no evaluado; no se ejecutó ningún benchmark de calidad.
- Licencia MIT, sin restricciones conocidas para uso comercial, igual que el modelo original; el fichero LICENSE del autor se incluye sin cambios.
- No apto para móviles por tamaño (27,61 GB) ni para GPU de consumo.
- Velocidad de inferencia aún en ajuste según el autor.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mlboydaisuke/Sage-Evolve-35B-LiteRT-LM
- Fichero de pesos: https://huggingface.co/mlboydaisuke/Sage-Evolve-35B-LiteRT-LM/blob/main/Sage-Evolve-35B_mixed_int4.litertlm
- Modelo base: https://huggingface.co/internlm/Sage-Evolve-35B
- Receta de conversión (Qwen3.5-35B-A3B): https://huggingface.co/litert-community/Qwen3.5-35B-A3B
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
- LiteRT Torch (repositorio): https://github.com/google-ai-edge/litert-torch
- Issue LiteRT-LM#3165: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Licencia: https://huggingface.co/mlboydaisuke/Sage-Evolve-35B-LiteRT-LM/blob/main/LICENSE
