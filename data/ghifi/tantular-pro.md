# ghifi/tantular-pro

## Resumen

Tantular Pro es una receta de configuracion (system prompt y ajustes de muestreo) publicada por el usuario ghifi sobre el modelo base Qwen/Qwen4-35B-A3B, orientada a tareas de oficina, analisis de documentos y programacion con prioridad del indonesio. No es un modelo entrenado desde cero: los pesos son los del Qwen4-35B-A3B de Alibaba Cloud y las capacidades subyacentes provienen de ese modelo; la aportacion del autor se limita a un system prompt y a un conjunto de hiperparametros empaquetados en un `Modelfile` para Ollama.

El modelo base es una arquitectura MoE (mezcla de expertos) de 35.000 millones de parametros totales con 3.000 millones activos por token, lo que permite inferencia local con un coste computacional reducido por paso. La receta fija una ventana de contexto de 32.768 tokens y un limite de salida de 16.384 tokens incluyendo razonamiento, con temperatura 1.0, top-p 0.95 y top-k 20.

Su relevancia es practica: ofrece un asistente en indonesio listo para desplegar en servidor propio via Ollama, con instrucciones que priorizan formato exacto de salida (por ejemplo, JSON sin envoltorio), evitacion de invenciones y coherencia linguistica. El autor lo probo en una NVIDIA A40 de 48 GB; el modelo descargado pesa aproximadamente 37 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) del modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B, segun el sufijo A3B del modelo base) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (el modelo se descarga desde la libreria de Ollama, aprox. 37 GB) |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Modelfile de Ollama (los pesos se obtienen con `ollama pull qwen4:35b-a3b`) |

## Arquitectura y entrenamiento

Tantular Pro no tiene entrenamiento propio: es Qwen/Qwen4-35B-A3B con un system prompt y unos ajustes de muestreo adicionales. El modelo base emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano total. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO en el modelo base.

La innovacion de esta publicacion es la receta del `Modelfile`: instruye al modelo para responder en el idioma del usuario con indonesio claro y profesional, entregar exactamente el formato solicitado (por ejemplo JSON puro), abstenerse de inventar numeros, nombres, fuentes, codigo o resultados de pruebas, y operar con un contexto de 32.768 tokens y un maximo de 16.384 tokens de salida incluyendo razonamiento. Los ajustes de muestreo (temperatura 1.0, top-p 0.95, top-k 20) coinciden con la recomendacion del propio Qwen para el modo de razonamiento. Las aplicaciones que envian su propio system prompt (Tantular Coder, OpenCode) sustituyen esta receta.

## Capacidades

- Generacion de texto en indonesio e ingles, con prioridad de calidad en indonesio profesional.
- Tareas de oficina y formato: cumplimiento estricto del formato pedido, incluido JSON sin envoltorio.
- Razonamiento en modo think, activable y con impacto notable en tareas de programacion.
- Generacion y completado de codigo en Python y JavaScript.
- Instrucciones de honestidad frente a la invencion de datos (numeros, fuentes, resultados).
- Integracion con Ollama mediante `Modelfile` y despliegue local en servidor propio.
- No se documenta soporte explicito de tool calling, function calling, vision ni audio.

## Casos de uso

- Asistente de oficina en indonesio: redaccion y reformateo de documentos con salida en el formato exacto solicitado (por ejemplo JSON puro), aprovechando el system prompt que penaliza envoltorios y preambulos.
- Completado de codigo en Python y JavaScript: el modelo resuelve tareas de expresion faltante; en las pruebas del autor obtiene 87-89/100 con razonamiento activado y temperatura 0.
- Extraccion estructurada de informacion de documentos: la instruccion de formato exacto reduce la necesidad de postprocesado de la respuesta del modelo.
- Despliegue local en servidor propio: mediante Ollama, sin dependencia de APIs externas, lo que resulta adecuado para entornos con requisitos de privacidad.
- Agente de programacion en entorno local: etiquetas como `coding-agent` y `local` indican ese escenario; el modelo resuelve tareas de varios pasos y su receta se envia junto al prompt de la aplicacion anfitriona.
- Analisis de documentos en indonesio: con 32.768 tokens de contexto puede procesar documentos extensos o conversaciones multi-turno manteniendo coherencia linguistica.

## Benchmarks y rendimiento

Los datos siguientes son pruebas propias del autor realizadas en diciembre de 2026; deben considerarse una indicacion aproximada.

| Prueba | Tantular Pro | Qwen4-35B-A3B (base) | Otros |
|---|---|---|---|
| Tareas cortas de oficina y formato (10 tareas, 3 ejecuciones, verificacion programatica) | 30/30 | 26/30 | No disponible |
| Completado de codigo (50 Python + 50 JS), razonamiento off, 768 tokens de salida | 68/100 | No disponible | No disponible |
| Completado de codigo, razonamiento on, 16.384 tokens de salida, temp. 0 | 87/100 y 89/100 (dos ejecuciones) | No disponible | Gemini Neon 96/100; Gemini Helium 97/100 |
| Completado de codigo, receta y muestreo de Tantular Pro enviados a Qwen4 alojado | 91/100 | 86/100 (mismo servidor) | No disponible |
| Tareas de codigo complejas en Tantular Coder (12 tareas multi-paso, una ejecucion) | 9/12 | 7/12 (ajustes y version anteriores) | No disponible |

Notas: de los 4 aciertos adicionales en tareas de oficina, 3 provinieron de una tarea que pedia JSON puro. La diferencia 91 frente a 86 no es estadisticamente clara (McNemar exacto p = 0,18) y las configuraciones diferian. Las ejecuciones con Gemini usaron otros servidores y sin system prompt. Las pruebas de codigo en Tantular Coder reflejan el comportamiento de Qwen4 y los ajustes mas que la receta, ya que esa aplicacion envia su propio system prompt.

## Requisitos de hardware

- VRAM estimada: aproximadamente 37 GB para los pesos descargados por Ollama; el autor lo ejecuto en una NVIDIA A40 de 48 GB.
- GPU recomendadas: NVIDIA A40 (48 GB) es la unica configuracion probada. Por tamano de memoria, encajes similares en H100, A100 80 GB o GPU profesionales con 48 GB o mas.
- No cabe en GPU de consumo tipica: con 35B totales y 37 GB de pesos, las tarjetas de 24 GB (RTX 4090, 3090) no tienen margen para el modelo completo; no se han probado tarjetas menores.
- Despliegue: Ollama (`ollama pull qwen4:35b-a3b`, `ollama create tantular-pro:35b -f Modelfile`). No se documentan otros backends (vLLM, llama.cpp, TGI).
- Latencia y throughput: no disponible como cifra medida. Con razonamiento activado, una pregunta dificil puede tardar minutos y a veces termina en respuesta vacia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en las pruebas del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tantular Pro | 35B totales / 3B activos | 32.768 tokens | 30/30 en tareas de formato; 87-89/100 en codigo | Apache 2.0 | Ollama via libreria; receta en Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible en la informacion | 26/30 en tareas de formato; 86/100 en codigo alojado | Apache 2.0 | Hugging Face y Ollama |
| Tantular (version para portatil) | No disponible | No disponible | No disponible | No disponible | Hugging Face (ghifi/tantular) |
| Gemini Neon / Helium | Cerrado | No disponible | 96/100 y 97/100 en codigo | Propietaria | Servicio alojado |

## Limitaciones y advertencias

- Comete errores y puede afirmar que un trabajo esta hecho cuando no lo esta; conviene revisar respuestas y codigo.
- En programacion no debe esperarse mejora sobre Qwen4 puro: la receta incide sobre todo en idioma y formato.
- Sin razonamiento activado y con limite de salida corto, la puntuacion en codigo cae de forma marcada (68/100 frente a 87-89/100).
- Con razonamiento activado y preguntas dificiles, la respuesta puede tardar minutos y ocasionalmente llega vacia.
- La calidad del indonesio solo se ha comprobado con unas pocas tareas pequenas.
- No se ha probado para asesoramiento medico, legal ni financiero.
- Las aplicaciones que envian su propio system prompt (Tantular Coder, OpenCode) anulan la receta y sus beneficios.
- Los benchmarks son pruebas pequenas del autor; las diferencias con el modelo base no son estadisticamente concluyentes en varios casos.
- Proyecto independiente no afiliado al equipo Qwen de Alibaba Cloud; el autor no realiza mantenimiento documentado ni soporte comunitario (0 descargas, 0 likes en la fecha de la ficha).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghifi/tantular-pro
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version para portatil: https://huggingface.co/ghifi/tantular
- Ollama: https://ollama.com
