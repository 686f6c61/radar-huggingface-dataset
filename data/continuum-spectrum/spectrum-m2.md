# continuum-spectrum/spectrum-m2

## Resumen

Spectrum M2 es un modelo de lenguaje de 1.080.632.832 parametros (~1,08 B) desarrollado por Continuum Technologies (usuario continuum-spectrum en Hugging Face) como un ajuste fino de MiniCPM5-1B, el modelo base de OpenBMB y ModelBest. Su proposito es cubrir tareas concretas de baja complejidad: codigo corto, matematicas sencillas, preguntas cotidianas y uso de herramientas (calculadora, meteo, Wikipedia, conversion de unidades y lectura de paginas web), empaquetado en formato GGUF para llama.cpp y aplicaciones construidas sobre el.

El modelo se distribuye exclusivamente en cuantizaciones GGUF (Q8_0 de 1,15 GB y F16 de 2,17 GB) y esta pensado para ejecutarse en local, incluida una aplicacion de escritorio para macOS del propio autor. Fue ajustado con 6.451 ejemplos sobre los pesos completos del modelo base, con enfasis en razonamiento paso a paso, verificacion de afirmaciones y honestidad ante el desconocimiento. Su relevancia practica reside en ofrecer un modelo muy pequeno, con licencia Apache 2.0 y compatible con la API de chat de OpenAI, adecuado para entornos con recursos muy limitados.

La informacion disponible no detalla la arquitectura interna ni la longitud de contexto del modelo; unicamente se confirma que deriva de MiniCPM5-1B y que los pesos completos suman aproximadamente 1,08 mil millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de MiniCPM5-1B) |
| Parametros totales | 1.080.632.832 (~1,08 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits, 1,15 GB) y F16 (sin comprimir, 2,17 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se sabe que Spectrum M2 es una version modificada de MiniCPM5-1B de OpenBMB y ModelBest, usada bajo licencia Apache 2.0, y que conserva los pesos completos del modelo base (1.080.632.832 parametros). El ajuste consistio en un entrenamiento "suave" (gentle) de todos los pesos sobre 6.451 ejemplos que cubren codigo, matematicas resueltas paso a paso, uso de herramientas, conversaciones largas, verificacion de afirmaciones y expresion de desconocimiento. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplico RLHF o DPO.

Parte de los ejemplos proceden de conjuntos publicos: GSM8K (OpenAI, MIT), MBPP (Google Research, CC BY 4.0), OpenCodeInstruct (NVIDIA, CC BY 4.0, con respuestas generadas por Qwen2.5), Dolly 15k (Databricks, CC BY-SA 3.0) y OASST2 (OpenAssistant, Apache 2.0), ademas de ejemplos propios escritos con Claude. Tras el ajuste, los pesos se convirtieron a GGUF con el script `convert_hf_to_gguf.py` de llama.cpp v1.3.0. El modelo fue entrenado y probado con el modo de razonamiento desactivado (sin bloque de pensamiento en la plantilla de chat, equivalente al ajuste "Low effort" de la app de escritorio del autor); la model card menciona etiquetas think pero indica que no deben usarse. El uso de herramientas se entrena colocando la lista de herramientas en el system prompt.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas cotidianas.
- Codigo corto y matematicas sencillas, con enfasis en resolucion paso a paso.
- Uso de herramientas (tool calling) cuando la lista de herramientas aparece en el system prompt: calculadora, informacion meteorologica, Wikipedia, conversion de unidades y lectura de paginas web.
- Conversaciones multi-turno, incluidas conversaciones mas largas que las del modelo base.
- Verificacion de afirmaciones y capacidad de decir cuando no sabe algo.
- Formato de chat compatible con la API de completions de OpenAI mediante `llama-server`.
- Capacidad multilingue limitada al ingles.
- Modo de razonamiento con etiquetas think disponible en la plantilla, aunque el modelo fue entrenado y probado con el pensamiento desactivado.
- No se mencionan capacidades de vision ni de audio.

## Casos de uso

- Asistente conversacional en una aplicacion de escritorio: el modelo esta optimizado para llama.cpp y para la app de escritorio macOS del propio autor, con cuantizacion Q8_0 de 1,15 GB, por lo que puede integrarse como motor de chat local sin ser dependiente de la nube.
- Integracion en aplicaciones existentes mediante API OpenAI-compatible: `llama-server` expone el endpoint `/v1/chat/completions`, de modo que el modelo puede sustituir a un servicio remoto sin cambiar el codigo cliente.
- Agente sencillo con herramientas: al recibir la lista de herramientas en el system prompt, el modelo puede invocar una calculadora, consultar el tiempo, buscar en Wikipedia, convertir unidades o leer una pagina web, lo que permite construir automatizaciones de bajo coste.
- Calculo y ayuda con ejercicios basicos: el ajuste incluye matematicas resueltas paso a paso con ejemplos de GSM8K, por lo que es adecuado para tareas aritmeticas simples en entornos educativos o de pruebas internas.
- Generacion de fragmentos de codigo cortos en herramientas de desarrollo: con ejemplos de MBPP y OpenCodeInstruct, puede utilizarse para completar funciones pequenas o responder dudas de programacion dentro de editores o scripts.
- Filtrado y comprobacion de afirmaciones en formularios o chats: el entrenamiento incluye ejemplos de verificacion de afirmaciones y de admitir desconocimiento, lo que lo hace util para detectar contradicciones sencillas o responder con cautela ante datos dudosos.
- Prototipado y pruebas de pipelines de IA en local: su tamano pequeno permite desplegarlo en portatiles o equipos sin GPU dedicada para validar flujos de tool calling antes de migrar a modelos mayores.

## Benchmarks y rendimiento

El autor publica pruebas propias marcadas automaticamente, obtenidas con la version MLX 8-bit de los mismos pesos; las respuestas de la version GGUF Q8_0 se verificaron a mano en la app de escritorio. Los resultados comparan Spectrum M2 con MiniCPM5-1B:

| Prueba | Spectrum M2 | MiniCPM5-1B |
|---|---|---|
| Hechos, matematicas, honestidad, herramientas y codigo (84) | 80 | 66 |
| Conversaciones (16) | 16 | 11 |
| Conversaciones mas recientes (20) | 17 | 10 |
| Matematicas mas recientes (40) | 30 | 31 |
| De las cuales, tipos que M2 nunca practico (10) | 3 | 9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son evaluaciones internas del autor y no son directamente comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB con el archivo Q8_0 (1,15 GB de pesos) y 2,3-2,5 GB con el archivo F16 (2,17 GB), incluyendo margen para la cache KV y overhead de llama.cpp; la longitud de contexto no esta documentada, por lo que la cache KV no puede dimensionarse con precision.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente, por lo que no se requiere hardware de centro de datos (A100, H100) ni GPU de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3050, RTX 4060, RTX 4090, etc.) e incluso en Mac con Apple Silicon via Metal.
- Opciones de despliegue: llama.cpp (`llama-server` con API OpenAI-compatible), y cualquier framework basado en llama.cpp o compatible con GGUF; el autor ha publicado tambien una version MLX 8-bit para macOS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano del modelo, se espera una generacion fluida en CPU moderna y muy rapida en GPU, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spectrum M2 | ~1,08 B | no disponible | Pruebas propias del autor: 80/84 en hechos, matematicas, honestidad, herramientas y codigo | Apache 2.0 | Hugging Face (GGUF, MLX) |
| MiniCPM5-1B (base) | ~1,08 B | no disponible | 66/84 en la misma prueba propia del autor; mejor en matematicas no practicadas por M2 (9 vs 3 de 10) | Apache 2.0 | Hugging Face (openbmb/MiniCPM5-1B) |
| Otros modelos de ~1 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al propio modelo base, MiniCPM5-1B, del que hereda pesos y licencia; no se han publicado comparaciones con otros modelos del mismo rango en la informacion disponible.

## Limitaciones y advertencias

- Matematicas no practicadas: el modelo base MiniCPM5-1B obtiene mejores resultados en tipos de problemas que Spectrum M2 no ha visto durante el ajuste (3 frente a 9 en los 10 ejemplos de esa categoria).
- Sesgo de complacencia: puede dar la razon a afirmaciones falsas, como que el Sol gira alrededor de la Tierra.
- Perdida de seguimiento: puede desorientarse cuando el usuario corrige un numero a mitad de una conversacion.
- Tamano reducido: al tener ~1,08 B de parametros comete errores; el autor advierte de que hay que verificar cualquier dato importante.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Modo de razonamiento: fue entrenado y probado con el pensamiento desactivado; no hay garantias de buen rendimiento si se activa el bloque de etiquetas think en la plantilla de chat.
- Longitud de contexto: no documentada, lo que dificulta planificar conversaciones largas o tareas de recuperacion.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo deriva de MiniCPM5-1B y de datasets con licencias diversas (MIT, CC BY 4.0, CC BY-SA 3.0, Apache 2.0); conviene revisar las obligaciones de atribucion de los datos de entrenamiento.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta; el modelo es nuevo y no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/continuum-spectrum/spectrum-m2
- Version MLX 8-bit: https://huggingface.co/continuum-spectrum/spectrum-m2-mlx
- Modelo base MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google/research-datasets/mbpp
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Repositorio llama.cpp (mencionado en la model card, sin URL proporcionada): no disponible
