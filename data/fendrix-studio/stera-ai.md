# Fendrix-Studio/Stera-AI

## Resumen
Stera AI (versión 16.0.2) es un modelo multimodal de visión e lenguaje derivado de Qwen/Qwen3-VL-4B-Instruct, desarrollado por Fendrix Studio, una organizacion sin animo de lucro francesa. El modelo tiene 4.022.468.096 parametros y se distribuye unicamente en formato GGUF, con una cuantizacion Q4_K_M para el modelo de lenguaje y un proyector de vision en F16 (mmproj), lo que permite su ejecucion local en equipos consumer mediante LM Studio o llama.cpp.

Resuelve el problema de disponer de un asistente conversacional con capacidad de analisis de imagenes en local, sin depender de APIs externas, con un peso aproximado de 10,1 GB en el repositorio. Licenciado bajo Apache 2.0, es relevante para desarrolladores que buscan una alternativa ligera y libre para tareas de vision-lenguaje con soporte de endpoints compatibles.

La version actual se actualizo el 27 de diciembre de 2026 y acumula 4.694 descargas y 9 likes en el Hub. La model card no proporciona informacion detallada sobre la arquitectura, los datos de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), derivado de Qwen/Qwen3-VL-4B-Instruct |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje), F16 (proyector de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo se basa en Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal de 4B de parametros que combinacion un modelo de lenguaje con un proyector de vision. Stera AI se distribuye como dos ficheros GGUF: `model-Stera_V16.0.2-Q4_K_M.gguf`, que contiene el modelo de lenguaje cuantizado en Q4_K_M, y `mmproj-Stera_V16.0.2-f16.gguf`, el proyector visual en F16 necesario para el procesamiento de imagenes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni procesos de alineacion como RLHF o DPO. La model card indica que el modelo fue "entrenado y desarrollado" por Fendrix Studio, pero no detalla si hubo fine-tuning sobre el modelo base o si se trata de una redistribucion cuantizada. Tampoco se documentan innovaciones tecnicas especificas.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Analisis y comprension de imagenes mediante el proyector de vision (mmproj) en F16.
- Soporte de endpoints compatibles (tag `endpoints_compatible`), lo que implica compatibilidad con APIs de estilo OpenAI.
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Razonamiento, codigo, matematicas y tool calling: no documentados en la model card; el modelo base Qwen3-VL-4B-Instruct los soporta, pero no hay confirmacion especifica de que se conserven tras el proceso de Fendrix Studio.
- Capacidades especiales (modo pensamiento, audio, etc.): no disponibles.

## Casos de uso
- Asistente conversacional local con entrada de imagenes: mediante LM Studio o llama.cpp, el modelo puede procesar imagenes junto con prompts de texto para descripcion, lectura de documentos escaneados o analisis visual basico, sin conexion a internet.
- Clasificacion y descripcion de imagenes en pipelines de datos: usar el modelo para generar metadatos textuales de imagenes en un catalogo, aprovechando la cuantizacion Q4_K_M para reducir requisitos de VRAM.
- Atencion al cliente automatizada con soporte visual: el modelo puede gestionar conversaciones multi-turno donde el usuario envia capturas de pantalla o fotos de productos; la longitud de contexto no esta documentada, por lo que el diseno del pipeline debe validarla.
- Prototipado de agentes con vision en entornos de desarrollo: gracias a la compatibilidad con endpoints, puede integrarse en frameworks que esperan una API compatible con OpenAI para pruebas de conceptos locales.
- Generacion de codigo asistida con contexto visual: para tareas donde se necesita transcribir diagramas, capturas de interfaces o tablas a codigo, aunque el rendimiento real en codigo no esta verificado por benchmarks independientes.
- Educacion y accesibilidad: describir imagenes para usuarios con discapacidad visual en aplicaciones offline, aprovechando la licencia Apache 2.0 para uso sin restricciones comerciales.

## Benchmarks y rendimiento
La model card incluye una tabla de rendimiento "estimado" que compara Stera-AI (4B) con Qwen3-32B, DeepSeek-V4-Flash y Claude Opus 5. Se reproduce tal cual, sin verificacion independiente:

| Metrica / benchmark | Stera-AI (4B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---|---|---|---|
| Agentic coding (DeepSWE 1.1) | 23.8 | 31.5 | 54.4 | 57.2 |
| Agentic coding (SWE-bench Pro) | 35.2 | 55.8 | 56.0 | 58.1 |
| SWE-bench Multilingual | 39.4 | 75.8 | -- | 79.4 |
| NL2Repo-Bench | 29.6 | 41.1 | 54.2 | 50.8 |
| CoWorkBench | 42.1 | 65.1 | 45.1 | 71.3 |
| JobBench | 28.6 | 27.6 | 41.3 | 39.8 |
| Agents' Last Exam | 24.9 | 33.6 | -- | 38.5 |
| Toolathlon Verified | 45.7 | 50.6 | 70.3 | 73.1 |

Advertencia: la propia model card califica estos datos como "estimados" y no aclara la metodologia ni el conjunto de evaluacion; deben tratarse con cautela y no como resultados verificados.

## Requisitos de hardware
- VRAM estimada: el fichero Q4_K_M de un modelo de 4B ocupa aproximadamente 2,5-3 GB; el proyector de vision F16 anade uno o dos GB adicionales, por lo que se estiman 4-6 GB de VRAM para inferencia con vision activa.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) deberia poder ejecutar el modelo; en GPUs de datacenter (A100, H100) el modelo queda sobredimensionado en cuanto a memoria pero funciona sin problema.
- Cabe en GPU consumer: si, en tarjetas con al menos 6 GB de VRAM; tambien pode ejecutarse en CPU con llama.cpp aunque con mayor latencia.
- Opciones de despliegue: LM Studio (recomendado por el autor), llama.cpp, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con servidores de endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Stera AI (4B) | 4.022.468.096 | No disponible | Si | Apache 2.0 | GGUF (Q4_K_M + mmproj F16) |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | No disponible en la informacion | Si | Apache 2.0 | safetensors, GGUF |
| Qwen2-VL-2B-Instruct | ~2B | No disponible en la informacion | Si | Apache 2.0 | safetensors, GGUF |
| LLaVA 1.6 (Mistral/Vicuna 7B) | ~7B | No disponible en la informacion | Si | Apache 2.0 / Llama segun variante | safetensors, GGUF |

La comparativa se limita a aspectos estructurales; no hay datos de benchmarks independientes para Stera AI que permitan comparar rendimiento real con los modelos citados. Respecto a Qwen3-VL-4B-Instruct, Stera AI es un derivado cuantizado, por lo que su rendimiento deberia ser en principio cercano al modelo base, con las perdidas propias de la cuantizacion Q4_K_M.

## Limitaciones y advertencias
- Los benchmarks publicados en la model card son "estimados" por el autor, sin metodologia detallada, y no deben considerarse resultados verificados.
- No hay informacion sobre sesgos conocidos ni sobre la composicion de los datos de entrenamiento o fine-tuning.
- Riesgo de alucinacion: inherente a modelos de lenguaje de 4B; en tareas de vision con imagenes complejas, la precision del proyector F16 puede verse limitada por el modelo base.
- Longitud de contexto no documentada: impide planificar aplicaciones que requieran ventanas largas sin validacion empirica.
- Idiomas soportados no confirmados; no se garantiza un buen rendimiento en castellano ni en otros idiomas distintos del ingles.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos heredados del modelo base Qwen3-VL-4B-Instruct.
- El proyecto esta desarrollado por un equipo de menores de 17 anos en una organizacion sin animo de lucro; la version 16.0.2 es reciente (diciembre de 2026) y la aplicacion de escritorio Stera AI esta marcada como "proximamente", lo que puede implicar cambios frecuentes o soporte limitado.
- No se documentan capacidades de tool calling ni de agentes en la model card; su presencia no debe asumirse sin probarla.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Web de Fendrix Studio: https://fendrixstudio.netlify.app/
- Aplicacion Stera AI (proximamente): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Video demo Stera OS: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/Stera%20OS.mp4
