# litert-community/granite-4.2-8b

## Resumen

`litert-community/granite-4.2-8b` es una conversión cuantizada en INT4 del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por la comunidad `litert-community` en formato `.litertlm` para ejecutarse con el runtime LiteRT-LM de Google AI Edge. El objetivo es permitir la inferencia local en equipos de escritorio (Mac con GPU Apple Silicon y Linux x86-64 con CPU) sin depender de un framework de servidor ni de GPUs de datacenter. El repositorio ocupa 15,5 GB e incluye tres variantes del mismo modelo cuantizado de aproximadamente 5,14-5,16 GB cada una.

La relevancia del modelo reside en su enfoque *on-device*: un modelo de 8.000 millones de parámetros en INT4 que cabe en memoria de un portátil y expone un canal `thought` separado del contenido de la respuesta, lo que permite recuperar el razonamiento del modelo de forma estructurada. Para desarrolladores que despliegan asistentes locales o prototipos de agentes en portátiles, es una alternativa práctica a los formatos GGUF cuando el runtime de destino es LiteRT-LM.

La model card advierte de una limitación importante: los tres ficheros se han probado en Mac (GPU) y en Linux x86-64 (CPU), pero no en teléfonos Android, donde un INT4 de tamaño similar (Ministral 3 8B) rindió por debajo de 6 tokens por segundo. El contexto efectivo está limitado a 4.096 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `ibm-granite/granite-4.2-8b`; la model card de la conversión no la detalla) |
| Parámetros totales | 8.000 millones (según el nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (límite efectivo del runtime; las peticiones mayores se recortan con aviso) |
| Tipos de cuantización | INT4 (tres variantes: `int4`, `int4_decode-lookup`, `int4_mac_gpu_v0200`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); binarios de 5.141.250.048, 5.155.864.576 y 5.156.896.768 bytes |
| Librería | `litert-lm` |
| Runtime mínimo | LiteRT-LM 0.20.0 para `int4_decode-lookup` y `mac_gpu_v0200`; 0.21.0 en las pruebas publicadas |
| Descargas registradas | 1.735 |
| Repositorio | 15,5 GB |
| Fecha de creación / actualización | 2026-12-19 / 2026-12-25 |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna ni el proceso de entrenamiento del modelo base: no indica si es un transformer denso con atención estándar, qué número de capas o cabezas tiene, ni el volumen o composición de los datos de entrenamiento. Tampoco menciona si hubo RLHF, DPO u otra etapa de alineamiento.

Lo único que se documenta a nivel técnico es el proceso de conversión y empaquetado: los tres ficheros comparten los mismos pesos y número de bits, y se diferencian únicamente en el paso de decodificación. `granite-4.2-8b_int4.litertlm` recibe el embedding del token en el paso de decode, mientras que `granite-4.2-8b_int4_decode-lookup.litertlm` recibe el id del token (tabla de lookup implícita). La variante `granite-4.2-8b_int4_mac_gpu_v0200.litertlm` guarda los pesos de la variante *decode-lookup* en un grafo con menos pasos por token; según la medición del autor en un Apple M5 Max con LiteRT-LM 0.21.0 y contexto de 4.096 tokens, generó respuestas 1,06 veces más rápido que la variante *decode-lookup*.

Un detalle relevante del comportamiento observado: el razonamiento se emite en un canal `thought` independiente del contenido de la respuesta (`reply.contents`). En las pruebas publicadas, el modelo razonó antes de responder incluso con `enable_thinking=False` en la variante `int4`, y con la variante *decode-lookup* ambas configuraciones produjeron la misma respuesta.

## Capacidades

- Generación de texto en inglés y, presumiblemente, otros idiomas del modelo base (idiomas no especificados en la información disponible).
- Razonamiento explícito separado del texto final: el modelo emite su cadena de pensamiento por el canal `thought` del runtime, accesible como `reply.channels.get("thought")`.
- Respuestas directas cuando se pide brevedad: en la prueba documentada, a la pregunta «What is 17 plus 25? Answer briefly.» devolvió `42`.
- Generación multiturno mediante objetos `Conversation` del SDK `litert_lm`.
- Ejecución en GPU (Mac con Apple Silicon) o en CPU (x86-64 Linux) seleccionando el backend del engine.
- Tool calling: no probado con estos tres ficheros. La model card indica explícitamente que ninguno de los tres se ha testeado con llamadas a herramientas.
- Modo thinking desactivable: el parámetro `extra_context={"enable_thinking": False}` existe, pero en las pruebas de la variante `int4` no cambió el comportamiento.
- Capacidades de visión y audio: no disponible / no documentadas.

## Casos de uso

- Asistentes locales en portátiles Apple Silicon: empaquetar el fichero `int4_mac_gpu_v0200.litertlm` (5,14 GB) en una aplicación macOS que use `litert_lm` como backend, aprovechando que el modelo cabe en memoria unificada de un M4 Max o superior y no requiere servicio de red.
- Razonamiento auditable en herramientas internas: al exponer la cadena de pensamiento en el canal `thought`, el integrador puede registrar o revisar por separado el razonamiento y la respuesta final, útil para depurar respuestas en aplicaciones de soporte técnico o análisis.
- Clasificación y resumen de documentos cortos en pipelines de escritorio: con una ventana de 4.096 tokens, el modelo sirve para resumir correos, notas de prensa o fichas de producto de hasta unos pocas páginas, procesando los documentos en lotes secuenciales.
- Prototipado rápido de aplicaciones *offline-first*: desarrolladores que necesitan un asistente de texto sin conexión pueden integrar el runtime `litert_lm` en una aplicación de escritorio Linux o macOS y distribuir un único fichero de pesos verificado por SHA-256.
- Generación de texto en entornos con restricciones de privacidad: al ejecutarse íntegramente en el equipo, los prompts y documentos no salen de la máquina; la licencia Apache 2.0 permite redistribuir el modelo en productos internos sin royalties.
- Evaluación comparativa de runtimes on-device: investigadores que comparan LiteRT-LM con llama.cpp u Ollama pueden usar las tres variantes (decode por embedding, decode por lookup y grafo optimizado para Mac) para medir el efecto del paso de decodificación en tokens por segundo.
- Educación y demostraciones de razonamiento en local: el par `thought`/`contents` permite mostrar en una interfaz de escritorio cómo el modelo separa razonamiento y respuesta, sin depender de API externas.
- No se recomienda su uso en teléfonos Android: la model card indica que no se ha probado en ninguno y que un INT4 de tamaño similar rindió menos de 6 tokens por segundo en un Galaxy S26.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento documentados son las mediciones de latencia relativa del autor:

| Prueba | Hardware / runtime | Resultado |
|---|---|---|
| `int4_mac_gpu_v0200` frente a `int4_decode-lookup` | Apple M5 Max (GPU), LiteRT-LM 0.21.0, contexto 4.096 tokens | 1,06 veces más rápido |
| Corrección de aritmética simple («17 + 25») | Apple M4 Max (GPU), `litert-lm-api` 0.21.0 | `42` en el canal `contents`; razonamiento en `thought` |
| Timeout en generación | LiteRT-LM 0.18.1-0.20.0 (con otros ficheros, no estos) | `DEADLINE_EXCEEDED` tras 10 minutos de respuesta bloqueada |

## Requisitos de hardware

- VRAM / memoria: el fichero INT4 ocupa entre 5,14 y 5,16 GB, por lo que se necesita al menos esa cantidad de memoria disponible más el espacio de trabajo del runtime; en GPU Apple Silicon se comparte con la memoria unificada del sistema. La card no publica una cifra mínima oficial de RAM.
- GPU recomendadas en las pruebas: Apple M4 Max y Apple M5 Max con backend GPU. No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPU integrada o compartida de Apple Silicon con al menos ~6-8 GB disponibles para el proceso; no hay datos de GPUs NVIDIA consumer.
- Firmware y plataforma: el backend GPU falló en un Linux x86-64 sin GPU visible, donde el runtime seleccionó el adaptador Vulkan por software `llvmpipe` y la creación del engine devolvió `LiteRtLmError` («Buffer with size - 205520896 bytes can not be created»). En esa máquina hay que usar el backend CPU.
- Android: no probado. El autor advierte de que un INT4 de ~5 GB comparable rindió menos de 6 tokens por segundo en un Galaxy S26, y recomienda Mac o equipo de sobremesa.
- Opciones de despliegue: exclusivamente LiteRT-LM (`litert_lm` / `litert-lm-api`), versión 0.20.0 o superior para `int4_decode-lookup` y `mac_gpu_v0200`, y 0.21.0 para las variantes probadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Presupuesto de salida: la card recomienda al menos 2.048 tokens de salida porque el modelo razona antes de responder; con presupuestos menores se truncan las respuestas.
- Contexto máximo efectivo: 4.096 tokens; pedir `max_num_tokens=838861` se recorta a 4.096 con un aviso en el log.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / runtime | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `litert-community/granite-4.2-8b` (esta ficha) | 8.000 millones (INT4, ~5,15 GB) | `.litertlm` / LiteRT-LM ≥0.20.0 | 4.096 tokens efectivos | Apache 2.0 | Hugging Face, 1.735 descargas |
| `ibm-granite/granite-4.2-8b` (base) | no disponible | no disponible (modelo original) | no disponible en esta información | Apache 2.0 (según el campo `license`) | Hugging Face |
| `litert-community/Ministral-3-8B-Instruct-2512` | no disponible | `.litertlm` / LiteRT-LM, INT4 de ~5 GB | no disponible | no disponible | Hugging Face |

La comparación con `Ministral-3-8B-Instruct-2512` proviene de una mención en la model card: se usó como referencia de rendimiento en Android (menos de 6 tokens por segundo en un Galaxy S26). No hay datos de benchmarks que permitan comparar calidad entre ambos. No se ha publicado información sobre alternativas de la misma categoría (por ejemplo, conversiones GGUF del mismo modelo base) en la documentación disponible.

## Limitaciones y advertencias

- Contexto máximo de 4.096 tokens: insuficiente para documentos largos, conversaciones extensas o análisis de código de tamaño medio. Las peticiones por encima del límite se recortan silenciosamente con solo un aviso en el log.
- Razonamiento siempre activo: en las pruebas, el modelo razonó antes de cada respuesta; `enable_thinking=False` no cambió el comportamiento en la variante `int4`. Recomienda un presupuesto de salida de al menos 2.048 tokens.
- Tool calling no verificado: ninguno de los tres ficheros se ha probado con llamadas a herramientas. Cualquier integración de agentes requiere validarla antes de producción.
- Riesgo de alucinación: no hay evaluación publicada de fidelidad, tasas de alucinación ni benchmarks de conocimiento; la model card no aporta ninguna métrica de calidad.
- Idiomas no documentados: el campo de idiomas está vacío en el repositorio y la card no especifica cobertura multilingüe.
- Restricciones de plataforma: sin pruebas en Android ni en Windows; en Linux x86-64 sin GPU visible el backend GPU falla y hay que usar CPU. Las pruebas en GPU solo cubren Apple Silicon.
- Versión de runtime obligatoria: LiteRT-LM 0.19 o anterior no puede cargar `int4_decode-lookup` ni `mac_gpu_v0200`.
- Problemas conocidos del runtime con otros ficheros, no verificados con estos: timeout de bloqueo a los 10 minutos (`DEADLINE_EXCEEDED`), fallo de la siguiente petición tras un desbordamiento de contexto (`Task failed with state: 7`) y comportamiento de «refill» de razonamiento, truncado en la documentación extraída.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay cláusula de uso aceptable específica en la información disponible.
- Tamaño del repositorio: 15,5 GB por alojar tres ficheros de ~5,15 GB con los mismos pesos; conviene descargar solo la variante necesaria mediante ficheros individuales.
- Escasa tracción pública: 0 likes y 1.735 descargas en seis días desde la creación; la base de usuarios que hayan validado la conversión es pequeña.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/granite-4.2-8b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Fichero `granite-4.2-8b_int4_mac_gpu_v0200.litertlm`: https://huggingface.co/litert-community/granite-4.2-8b/blob/main/granite-4.2-8b_int4_mac_gpu_v0200.litertlm
- Fichero `granite-4.2-8b_int4.litertlm`: https://huggingface.co/litert-community/granite-4.2-8b/blob/main/granite-4.2-8b_int4.litertlm
- Fichero `granite-4.2-8b_int4_decode-lookup.litertlm`: https://huggingface.co/litert-community/granite-4.2-8b/blob/main/granite-4.2-8b_int4_decode-lookup.litertlm
- Runtime LiteRT-LM (repositorio de Google AI Edge): https://github.com/google-ai-edge/litert-lm
- Modelo de referencia para Android citado en la card: https://huggingface.co/litert-community/Ministral-3-8B-Instruct-2512
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
