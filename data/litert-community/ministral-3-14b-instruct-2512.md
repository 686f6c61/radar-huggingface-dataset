# litert-community/Ministral-3-14B-Instruct-2512

## Resumen
Ministral-3-14B-Instruct-2512 en formato LiteRT-LM (int4) es la conversión oficial de la comunidad litert-community del modelo Ministral 3 14B Instruct de Mistral AI, empaquetado para el runtime LiteRT-LM de Google. El objetivo es ejecutar un modelo de lenguaje de 14.000 millones de parámetros de forma local sobre la GPU de un Mac con Apple silicon después de un único comando y una descarga de 7,9 GB.

La ficha corresponde a una variante cuantizada a int4 que conserva únicamente la modalidad de texto: la parte de visión del modelo original queda fuera del archivo. El contexto efectivo se limita a 4.032 tokens (frente a los 256k declarados en la página del modelo original), por lo que está pensada para preguntas cortas y documentos de pocas páginas. El modelo base está bajo licencia Apache 2.0 y soporta 11 idiomas.

Es relevante porque demuestra la vía de despliegue on-device mediante LiteRT-LM: en un Apple M5 Max de 64 GB, con prompt de 1.024 tokens, respuesta de 256 y contexto de 4.032, alcanzó 599 tokens/s de lectura y 61,5 tokens/s de generación en GPU, consumiendo unos 10 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (variante cuantizada del modelo base mistralai/Ministral-3-14B-Instruct-2512) |
| Parametros totales | 14B (según nombre del modelo; recuento exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.032 tokens en esta variante LiteRT-LM (el modelo original declara 256k) |
| Tipos de cuantizacion | int4 (archivo Ministral-3-14B-Instruct-2512_int4.litertlm) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm), backend GPU |
| Libreria | litert-lm (requiere runtime 0.20.0 o superior; probado con 0.21.0) |
| Tamano del repositorio | 7,9 GB |
| Cache de arranque | 7,1 GB (opcional con --cache no; total ~15 GB en disco) |
| Capacidades declaradas | vision: false, audio: false, thinking: false |
| Backend por defecto | GPU |

## Arquitectura y entrenamiento
La información disponible corresponde a la conversión y el empaquetado, no a la arquitectura interna del modelo. El archivo es una cuantización int4 del modelo base mistralai/Ministral-3-14B-Instruct-2512 realizada por litert-community con relación base_model_relation: quantized. El autor de la model card no documenta número de tokens de entrenamiento, composición del dataset, fases de RLHF/DPO ni innovaciones técnicas del transformer subyacente. Todos esos datos deben consultarse en la ficha del modelo original de Mistral AI.

En la capa de despliegue, el paquete LiteRT-LM incluye un manifiesto con esquema 0.1.6, un límite por defecto de 4.032 tokens por sesión y una entrada de variantes que declara el archivo int4.litertlm con backend GPU como valor por defecto. El sistema aplica el prompt de sistema por defecto de Mistral AI cuando no se proporciona uno propio: ocupa unos 540 de los 4.032 tokens, llama al asistente Le Chat y le instruye a usar herramientas para los hechos de los que no esté seguro. El archivo no define parámetros de muestreo; LiteRT-LM elige entonces siempre el token más probable, lo que coincide con la temperatura inferior a 0,1 recomendada por Mistral AI.

## Capacidades
- Generación de texto en 11 idiomas: en, fr, es, de, it, pt, nl, zh, ja, ko y ar.
- Respuesta a instrucciones de formato conversacional (system, user, assistant) mediante el motor litert-lm.
- Conversaciones multiturno con contexto compartido de hasta 4.032 tokens, incluyendo instrucciones, preguntas y respuestas.
- Soporte de tool calling: las funciones Python se pasan con tools=[...] a create_conversation y el modelo devuelve las llamadas como texto plano con el formato [TOOL_CALLS]nombre[ARGS]{...}, que el programa anfitrión debe detectar, ejecutar y devolver como mensaje con rol tool.
- Extracción y transformación de texto: por ejemplo, extracción de fechas de una frase de forma verificada en la model card.
- Traducción y reescritura entre idiomas (ejemplo documentado: escribir una invitación en inglés y repetirla en francés).
- Procesamiento de texto de entrada por stdin para resumir o preguntar sobre documentos breves (pocas páginas).
- Streaming de respuestas mediante conversation.send_message_stream.
- Sin visión, sin audio y sin modo de razonamiento extendido (thinking: false en el manifiesto).
- Sin soporte declarado de capacidades de agente multietapa ni de razonamiento iterativo con etiquetas think.

## Casos de uso
- Asistente local en Mac Apple silicon: ejecutar el modelo con un comando y 7,9 GB de descarga permite tener respuesta de chat privada en la GPU del equipo, con unos 10 GB de memoria en un M5 Max y sin enviar datos a la nube.
- Extracción estructurada de entidades sencillas: la propia model card demuestra la extracción de fechas de una frase; el modelo es adecuado para tareas de extracción de fechas, nombres, importes o referencias en textos cortos.
- Resumen de documentos breves: pasar un correo o una carta por stdin con --prompt "Summarize this letter." aprovecha el contexto de 4.032 tokens, suficiente para textos de pocas páginas.
- Redacción y traducción multilingüe: el soporte de 11 idiomas permite generar borradores de invitaciones, correos o avisos y traducirlos entre idiomas en la misma conversación.
- Automatización con herramientas locales: la combinación de tools=[...] con la convención [TOOL_CALLS]/[ARGS] permite que el modelo solicite datos a funciones Python locales (por ejemplo, consultar una base de datos o una API interna) y componer la respuesta final con el resultado.
- Prototipado de chatbots de dominio con system prompt propio: definir instrucciones en SYSTEM permite fijar el tono y el alcance de un asistente especializado sin coste de infraestructura.
- Procesamiento de texto en flujos bidireccionales CLI: la integración con --prompt y lectura desde stdin facilita encadenar el modelo en scripts de extracción, clasificación o generación de resúmenes de ficheros de texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son métricas de inferencia en el hardware probado:

| Metrica | Valor |
|---|---|
| Hardware probado | Apple M5 Max, 64 GB, macOS 27.3.1, LiteRT-LM 0.21.0 |
| Prompt | 1.024 tokens |
| Respuesta | 256 tokens |
| Contexto | 4.032 tokens |
| Política de muestreo | token más probable (greedy) |
| Velocidad de lectura del prompt | 599 tokens/s |
| Velocidad de generación | 61,5 tokens/s |
| Memoria usada en ejecución | ~10 GB |
| Tamaño descargado | 7,9 GB |
| Cache adicional | 7,1 GB (total ~15 GB en disco) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares para esta variante.

## Requisitos de hardware
- VRAM estimada: unos 10 GB de memoria en un Mac M5 Max con 64 GB, según la medición del autor. Para un modelo de 14B en int4, la cifra encaja con los ~7,9 GB de pesos más buffers de contexto.
- GPU recomendadas: Apple M5 Max con 64 GB es la única configuración recomendada y probada. El manifiesto declara device_class "Apple M5 Max (64 GB)" y backend GPU.
- Cabe en GPU de consumidor: en Apple silicon de gama alta con al menos 16 GB unificados sería teóricamente posible, aunque el autor no lo ha probado; no hay datos para RTX 4090, A100, H100 ni otras GPU discretas.
- Sistemas probados: solo macOS 27.3.1 en Apple M5 Max. No se han probado Macs con menos memoria, otros Mac, la CPU de un Mac, GPU Linux, Windows, móviles ni iPads.
- Despliegue: LiteRT-LM 0.20.0 o superior (probado con 0.20.0, 0.20.1 y 0.21.0), mediante uvx o pip install litert-lm. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 599 tokens/s de lectura del prompt y 61,5 tokens/s de generación con prompt de 1.024 tokens, respuesta de 256 y contexto de 4.032.
- Almacenamiento: 7,9 GB de descarga más 7,1 GB de cache de arranque si no se desactiva con --cache no.
- Versión de Python: 3.11 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este: Ministral-3-14B-Instruct-2512 LiteRT-LM (int4) | 14B | 4.032 tokens | .litertlm (int4, GPU) | Apache 2.0 | Hugging Face, litert-community |
| Ministral-3-8B-Instruct-2512 LiteRT-LM | 8B | no disponible | .litertlm | Apache 2.0 | Hugging Face, litert-community |
| Ministral-3-3B-Instruct-2512 LiteRT-LM | 3B | no disponible | .litertlm | Apache 2.0 | Hugging Face, litert-community |
| Ministral-3-14B-Instruct-2512 (original Mistral AI) | 14B | 256k tokens | no disponible | Apache 2.0 | Hugging Face, mistralai |

La variante de 14B es la opción con más calidad esperada de la familia LiteRT-LM, a cambio de ~10 GB de memoria; las variantes de 8B y 3B están indicadas por el autor para equipos que no disponen de unos 10 GB libres. Frente al modelo original de Mistral AI, esta conversión sacrifica visión y reduce el contexto de 256k a 4.032 tokens a cambio de ejecución local en GPU de Apple.

## Limitaciones y advertencias
- Contexto efectivo de 4.032 tokens: el modelo original declara 256k, de modo que esta variante no sirve para documentos largos ni conversaciones extensas. Además, el prompt de sistema por defecto de Mistral AI consume unos 540 de esos 4.032 tokens.
- Sin visión: la modalidad de imagen del modelo original no está incluida en el archivo.
- Sin audio y sin modo thinking: el manifiesto declara ambas capacidades como false.
- Tool calling manual: el modelo devuelve [TOOL_CALLS]...[ARGS]... como texto plano; el código anfitrión debe detectar, ejecutar y reenviar el resultado. No hay parsing automático documentado.
- Datos de muestreo: sin sampler_config el runtime elige siempre el token más probable; con top_p y temperature pero sin top_k el comportamiento sigue siendo greedy según la model card. El autor no ha probado configuraciones de muestreo más variadas.
- Hardware muy restringido: solo se ha validado en Apple M5 Max de 64 GB con macOS 27.3.1; no hay validación en Linux, Windows, móviles ni en Macs con menos memoria.
- Riesgo de alucinación: no se ofrece ningún dato de evaluación de precisión o factualidad; el propio prompt por defecto instruye al modelo a usar herramientas o admitir que no sabe cuando no está seguro.
- Sesgos: no se ha publicado evaluación de sesgos del modelo base ni de la cuantización.
- Licencia Apache 2.0: permite uso comercial, pero la ficha no documenta condiciones adicionales específicas de la conversión.
- Fiabilidad de descargas: LiteRT-LM 0.21.0 detiene la ejecución con `retrieval incomplete` si la descarga se interrumpe y no reanuda; hay que repetir el comando.
- Rendimiento en desarrollo: el autor indica que la velocidad todavía se está ajustando y que habrá actualizaciones.
- Repositorio con 0 descargas y 0 likes en el momento de consulta; creado y actualizado el 24 de diciembre de 2026.

## Enlaces
- Hugging Face: https://huggingface.co/litert-community/Ministral-3-14B-Instruct-2512
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- Variante 8B: https://huggingface.co/litert-community/Ministral-3-8B-Instruct-2512
- Variante 3B: https://huggingface.co/litert-community/Ministral-3-3B-Instruct-2512
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Documentación de uv: https://docs.astral.sh/uv/
