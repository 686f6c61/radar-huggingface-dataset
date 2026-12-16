# fintanlabs/Fintan-9B

## Resumen

Fintan-9B es un adaptador LoRA de actualización continua publicado por fintanlabs sobre el modelo base Qwen/Qwen3.5-9B. Su propuesta es separar los pesos del modelo base (que no se modifican) de pequeños ficheros de actualización de unos 130 MB (30 MB empaquetados) que contienen conocimiento aprendido después del lanzamiento. Cada actualización se puede activar o desactivar, de modo que retirarla devuelve exactamente el modelo base.

El caso de uso principal es la actualización de conocimiento: noticias, documentación interna o material propio del usuario, aprendido mediante un proceso de ajuste LoRA ejecutado por el propio usuario en su GPU. La versión publicada incluye dos actualizaciones de noticias (18-23 de noviembre de 2026, con 172 hechos extraídos de 400 artículos, y 25 de noviembre-2 de diciembre de 2026, con 152 hechos extraídos de 400 artículos).

Es relevante porque plantea un patrón alternativo al reentrenamiento completo: un modelo base congelado más capas de conocimiento versionadas, auditables y reversibles, con trazabilidad de fuentes en las respuestas y soporte para aprendizaje incremental en tarjetas de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptadores LoRA PEFT |
| Parametros totales | 9B en el modelo base; adaptadores LoRA de aproximadamente 130 MB por actualizacion (30 MB empaquetados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (solicitado por defecto en el script de servicio vLLM; se reduce automaticamente si la GPU no lo soporta) |
| Tipos de cuantizacion | 4-bit (mencionado como modo anterior en GPUs de 24 GB); el aprendizaje a precision completa es posible en 24 GB con la version actual |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); compatible con GGUF mediante llama.cpp y con modelos Ollama |

## Arquitectura y entrenamiento

Fintan-9B no es un modelo entrenado desde cero, sino un conjunto de adaptadores LoRA sobre Qwen3.5-9B gestionados por un sistema de aprendizaje continuo. El modelo base permanece congelado y cada actualización es un añadido independiente que puede activarse, desactivarse o eliminarse sin reentrenar nada. El repositorio ocupa 1,6 GB e incluye el código de aprendizaje (`learn/fintan_learn.py`), scripts de servicio (`scripts/serve_vllm.sh`, `scripts/update.py`) y una interfaz web local en el puerto 8900.

El proceso de entrenamiento descrito consiste en extraer hechos de articulos (por ejemplo, 152 hechos de 400 articulos para la actualizacion de la semana del 25 de noviembre al 2 de diciembre) y ajustar un LoRA sobre ellos. La model card reporta que la actualizacion de 152 hechos se aprendio en una sola ejecucion de 38 minutos en una GPU de 48 GB. En una RTX A5000 de 24 GB, con el servidor de respuestas durmiendo en la misma tarjeta, el modelo de 9B aprendio a precision completa con 4 ejemplos simultaneos, un pico de 21,8 GB de VRAM y 8,7 minutos para 13 hechos. El sistema incluye enrutado selectivo: las peticiones ordinarias no se envian a los adaptadores (0 de 20 peticiones cotidianas enrutadas a una actualizacion en las pruebas reportadas).

## Capacidades

- Generacion de texto y respuesta a preguntas sobre hechos aprendidos en las actualizaciones.
- Trazabilidad de fuentes: las respuestas que afirman algo aprendido incluyen el origen (nombre asignado al enseñarlo, nombre del fichero o URL de la noticia) y la fecha de aprendizaje.
- Gestion del conocimiento aprendido: listado de actualizaciones y hechos (`GET /fintan/learnt`), desactivacion y reactivacion de actualizaciones completas o de hechos individuales, y correccion de un hecho concreto.
- Tool calling y function calling: la model card reporta 12 de 12 llamadas a herramienta correctas con el hecho aprendido incluido en el contexto de 10.
- Aprendizaje incremental por parte del usuario: ingestion de texto, Markdown, CSV, JSON, HTML, Word, PDF, PowerPoint, Excel y correo electronico, por pegado, seleccion de ficheros o carpeta.
- Sincronizacion con carpetas de aplicaciones (Google Drive, Dropbox, OneDrive, iCloud via apps de escritorio, vaults de Obsidian, exportaciones de Notion o Slack): los ficheros nuevos o modificados se aprenden y los eliminados se retiran.
- Integracion mediante webhooks HTTP en `/fintan/hook/<name>` para herramientas como n8n, Zapier, Make, Power Automate, Jira, Slack, Teams, Zendesk o GitHub.
- Captura pasiva de conocimiento en conversaciones: hechos mencionados de pasada o correcciones a respuestas se registran como notas y se aprenden en la siguiente ejecucion.
- Interfaz web local para preguntar, enseñar, lanzar ejecuciones de aprendizaje y revisar o corregir lo aprendido.
- Despliegue en Ollama (cada actualizacion como modelo propio compartiendo una copia del base, con 0,43 GB adicionales) y en macOS con Apple Silicon mediante llama.cpp para inferencia y MLX para aprendizaje.

## Casos de uso

- Actualizacion de conocimiento de actualidad sin reentrenar: el modelo responde sobre noticias de una semana concreta (86,8% de acierto en 152 preguntas frente al 20,4% del base) y cada respuesta enlaza el articulo de origen, lo que permite auditar la fuente.
- Base de conocimiento interna de una empresa: apuntar Fintan a la carpeta sincronizada de Google Drive, Dropbox o un vault de Obsidian hace que los documentos nuevos o modificados se aprendan automaticamente y que los eliminados dejen de usarse, sin intervencion manual.
- Atencion al cliente con documentacion versionada: los hechos aprendidos de manuales y exportaciones de Zendesk o Slack se pueden retirar o corregir cuando cambia una politica, y la respuesta indica la fuente y la fecha de aprendizaje.
- Asistentes con tool calling que necesitan datos recientes: la model card reporta 12 de 12 llamadas a herramienta correctas con el hecho aprendido dentro del contexto, lo que permite integrar el modelo en agentes que consultan sistemas externos con datos actualizados.
- Automatizacion de flujos con webhooks: herramientas de orquestacion como n8n, Zapier o Make pueden enviar contenido a `/fintan/hook/<name>` y Fintan extrae el texto para aprenderlo, util para pipelines que reciben tickets, incidencias o mensajes de Slack.
- Aprendizaje en hardware de gama profesional: en una RTX A5000 de 24 GB el modelo aprende a precision completa (21,8 GB de pico, 8,7 minutos para 13 hechos), lo que permite ciclos de actualizacion frecuentes sin GPU de 48 GB o superiores.
- Despliegue en estaciones de trabajo macOS: con Apple Silicon, llama.cpp sirve el modelo con todas las actualizaciones cargadas y MLX ejecuta el aprendizaje en el propio Mac, adecuado para equipos de desarrollo sin GPU NVIDIA.
- Generacion de respuestas con citas verificables: al activar la escritura de fuentes bajo la respuesta, el modelo añade el origen y la fecha, util en entornos donde se exige trazabilidad documental.

## Benchmarks y rendimiento

| Prueba | Qwen3.5-9B (base) | Fintan-9B (con actualizacion) |
|---|---|---|
| 152 preguntas sobre noticias del 25 nov - 2 dic 2026 | 20,4% (31 de 152) | 86,8% (132 de 152) |
| 172 preguntas sobre noticias del 18-23 nov 2026, con ambas actualizaciones activas | no disponible | 144 de 172 (145 con esa actualizacion sola) |
| Peticiones cotidianas enrutadas a una actualizacion | no aplica | 0 de 20 |
| Llamadas a herramienta con hecho aprendido en contexto de 10 | no disponible | 12 de 12 |
| Preguntas con formulaciones no practicadas (RTX A5000, 13 hechos) | 1 de 22 | 22 de 22 |
| Fuentes citadas correctamente en las 145 respuestas correctas (prueba del 1 de diciembre) | no disponible | 141 de 145 (3 citaron otro hecho de la misma historia, 1 ninguna) |

Criterio de correccion reportado: una respuesta cuenta como correcta solo si contiene las palabras esperadas. Los hechos se extraen de los articulos de forma automatica y algunos son debiles (por ejemplo, uno cuyo valor es una sola palabra).

## Requisitos de hardware

- Inferencia en precision completa del modelo base de 9B: aproximadamente 18-20 GB de VRAM en FP16/BF16, mas el espacio de la cache KV para el contexto configurado.
- Contexto de 65.536 tokens: el script `scripts/serve_vllm.sh` lo solicita por defecto y, si la GPU no lo soporta, rearranca con la longitud maxima que el motor indique. En una tarjeta de 24 GB arranca con los 65.536 tokens completos.
- Aprendizaje a precision completa en 24 GB: reportado en una RTX A5000 con 4 ejemplos simultaneos, pico de 21,8 GB y 8,7 minutos para 13 hechos.
- Aprendizaje en 48 GB: una ejecucion de 38 minutos para la actualizacion de 152 hechos.
- GPUs recomendadas: RTX A5000 de 24 GB (verificado para aprendizaje a precision completa), GPU de 48 GB (verificada para actualizaciones de noticias), y por encima de 48 GB para margen adicional. No se reportan pruebas en RTX 4090, A100 ni H100.
- Opciones de despliegue: vLLM 0.34.0 (motor verificado en las pruebas de la model card), llama.cpp (servidor con todas las actualizaciones cargadas, usado en macOS), Ollama (cada actualizacion como modelo propio, 0,43 GB adicionales por actualizacion) y MLX para aprendizaje en Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de actualizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fintan-9B | 9B base + LoRA de ~130 MB por actualizacion | 65.536 tokens | Aprendizaje continuo con adaptadores reversibles y trazabilidad de fuentes | Apache-2.0 | Hugging Face (fintanlabs/Fintan-9B), 0 descargas, 12 likes |
| Qwen/Qwen3.5-9B | 9B | no disponible | Modelo base congelado; sin actualizacion incremental | no disponible | Hugging Face (modelo base referenciado) |
| Modelos de 9B con fine-tuning completo | 9B | no disponible | Reentrenamiento completo del modelo | variable | variable |

La comparativa con alternativas de la misma categoria (modelos de 9B con actualizacion de conocimiento) no esta disponible en la informacion proporcionada. El unico punto de comparacion con datos es el propio Qwen3.5-9B base, frente al que Fintan-9B mejora del 20,4% al 86,8% en las 152 preguntas de noticias de la semana del 25 de noviembre al 2 de diciembre.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se declara soporte multilingue.
- Los hechos se extraen automaticamente de los articulos y algunos son debiles (la model card cita como ejemplo uno cuyo valor es una sola palabra), lo que puede producir respuestas imprecisas aunque contengan las palabras esperadas.
- El criterio de evaluacion es la presencia de palabras esperadas en la respuesta, no una verificacion semantica completa; los porcentajes de acierto deben interpretarse con esa cautela.
- La model card menciona que en la prueba del 1 de diciembre, de 145 respuestas correctas, 3 citaron otro hecho de la misma historia y 1 no cito fuente, por lo que la trazabilidad no es perfecta.
- El modelo esta pensado para conocimiento actualizable; no se reportan datos de sesgos, tasas de alucinacion en dominios generales ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 12 likes en el momento de la consulta, lo que indica un proyecto muy reciente y con poca validacion externa.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que no se detalla en la informacion proporcionada y debe verificarse antes de produccion.
- El sistema depende de scripts y de una interfaz web local (puerto 8900); no se describe un contrato de API estable ni garantias de compatibilidad entre versiones.
- El aprendizaje en Ollama y en macOS se etiqueta como "early" en la model card, por lo que no debe considerarse maduro para produccion.
- La fecha de creacion del repositorio (25 de noviembre de 2026) y las fechas de las actualizaciones de noticias son las indicadas por el autor; no se ha verificado su correspondencia con hechos reales.

## Enlaces

- Hugging Face: https://huggingface.co/fintanlabs/Fintan-9B
- Solicitud de modelos personalizados: https://fintanlabs.com/models
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Interfaz web local: http://localhost:8900 (servida por el propio despliegue)
- Endpoints locales mencionados: `GET /fintan/learnt`, `POST /fintan/hook/<name>`
- Scripts incluidos en el repositorio: `scripts/update.py`, `scripts/serve_vllm.sh`, `learn/fintan_learn.py`
