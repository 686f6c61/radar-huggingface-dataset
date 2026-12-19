# Fendrix-Studio/Stera-AI-Lite

## Resumen

Stera-AI-Lite (identificado en la model card como Stera AI Version 16.0.2) es un modelo multimodal texto-imagen desarrollado por Fendrix Studio, un equipo sin animo de lucro con sede en Francia. Se distribuye como fine-tuning del modelo base Qwen/Qwen3-VL-4B-Instruct, aunque los metadatos del Hub registran 1.720.574.976 parametros en los pesos publicados, lo que corresponde a una variante de aproximadamente 1,7 mil millones de parametros.

El modelo se publica unicamente en formato GGUF cuantizado (Q4_K_M para el modelo de lenguaje y F16 para el proyector de vision), orientado a su ejecucion local en equipos de consumo mediante LM Studio o, en el futuro, la aplicacion propia de Stera AI. Incluye soporte de generacion de texto, codigo y comprension de imagenes.

Su relevancia actual es limitada pero practica: ofrece un modelo multimodal pequeno y con licencia Apache 2.0 que puede ejecutarse en hardware modesto, aunque la documentacion publicada es escasa en cuanto a arquitectura, datos de entrenamiento y evaluaciones verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tuning de Qwen/Qwen3-VL-4B-Instruct; arquitectura del base no detallada en la informacion proporcionada) |
| Parametros totales | 1.720.574.976 (metadatos del Hub); la model card lo denomina "Stera-AI-Lite (2B)" |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y F16 (proyector de vision) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model-Stera_Lite_V16-Q4_K_M.gguf y mmproj-Stera_Lite_V16-f16.gguf) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo. Los metadatos indican que es un fine-tuning de Qwen/Qwen3-VL-4B-Instruct, un modelo vision-language de la familia Qwen3-VL, por lo que hereda su estructura multimodal con un proyector de vision separado (publicado aqui como `mmproj-Stera_Lite_V16-f16.gguf`). El modelo de lenguaje se distribuye cuantizado en Q4_K_M, lo que reduce el peso en disco a cambio de una ligera perdida de precision.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas. La model card se limita a indicar que el modelo fue "entrenado y desarrollado" por Fendrix Studio y que la ultima version data del 18 de diciembre de 2026.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Comprension de imagenes y analisis visual (requiere cargar el proyector `mmproj` en F16).
- Generacion de codigo (etiqueta `code` en los metadatos del Hub).
- Integracion con endpoints compatibles con text-generation-inference (etiqueta `endpoints_compatible`).
- Uso en LM Studio como interfaz de chat con entradas de texto y vision.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Asistente local de vision para escritorio: cargando el modelo Q4_K_M junto con el proyector F16 en LM Studio, se pueden analizar capturas de pantalla o fotografias y obtener descripciones o respuestas en texto sin enviar datos a la nube.
- Prototipado rapido de aplicaciones multimodales: al ser un GGUF pequeno y con licencia Apache 2.0, sirve para validar pipelines de vision-lenguaje en local antes de migrar a modelos mayores.
- Generacion de codigo asistida en entornos sin conexion: la etiqueta `code` y el formato GGUF permiten usarlo como autocompletado o chat de programacion en estaciones de trabajo aisladas.
- Educacion y experimentacion: un modelo de ~1,7B parametros cuantizado a Q4_K_M cabe en GPUs de consumo, lo que lo hace adecuado para practicas de fine-tuning, cuantizacion e inferencia con llama.cpp.
- Analisis de imagenes en aplicaciones de accesibilidad: descripcion de escenas o lectura de texto en imagenes para usuarios con discapacidad visual, ejecutandose en hardware local.
- Chat conversacional integrado en herramientas de escritorio: la etiqueta `conversational` y el formato GGUF permiten incrustarlo en asistentes de productividad que combinen texto e imagenes.

## Benchmarks y rendimiento

La model card incluye una tabla titulada "Estimated Performance Benchmarks" con resultados estimados (no verificados de forma independiente) que comparan Stera-AI-Lite (2B) con Qwen3-32B, DeepSeek-V4-Flash y Claude Opus 5:

| Metrica / Benchmark | Stera-AI-Lite (2B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---:|---:|---:|---:|
| Agentic coding (DeepSWE 1.1) | 15.4 | 31.5 | 54.4 | 57.2 |
| Agentic coding (SWE-bench Pro) | 18.6 | 55.8 | 56.0 | 58.1 |
| Multilingual software engineering (SWE-bench Multilingual) | 24.1 | 75.8 | -- | 79.4 |
| Repo-level code generation (NL2Repo-Bench) | 16.3 | 41.1 | 54.2 | 50.8 |
| Long-horizon office work (CoWorkBench) | 22.7 | 65.1 | 45.1 | 71.3 |
| Professional job tasks (JobBench) | 16.2 | 27.6 | 41.3 | 39.8 |
| Frontier agentic tasks (Agents' Last Exam) | 14.5 | 33.6 | -- | 38.5 |
| Real-world tool use (Toolathlon Verified) | 25.9 | 50.6 | 70.3 | 73.1 |

Advertencia: el propio autor califica estos datos como "estimados". No se han publicado resultados de benchmarks independientes ni verificables en la informacion disponible, y las puntuaciones de Stera-AI-Lite son sustancialmente inferiores a las de los modelos de referencia en todas las categorias.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB para el modelo Q4_K_M (1,72B parametros a ~4,5 bits por peso) mas el proyector de vision F16 (decenas o cientos de MB adicionales, no especificado). En total, cabe holgadamente en GPUs con 4 GB o mas.
- GPU recomendadas: cualquier GPU de consumo con 4-8 GB de VRAM (RTX 3050, RTX 4060, RTX 3060, RTX 4090 sobrada). Tambien puede ejecutarse en CPU con llama.cpp.
- Cabe en GPU de consumo: si.
- Opciones de despliegue: LM Studio (metodo documentado por el autor), llama.cpp (formato GGUF nativo), endpoints compatibles con text-generation-inference (etiqueta del Hub). La aplicacion Stera AI propia esta marcada como "coming soon".
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Stera-AI-Lite | ~1,7B (metadatos) | No disponible | Apache 2.0 | GGUF (Q4_K_M) | Fine-tuning de Qwen3-VL-4B-Instruct; benchmarks estimados por el autor |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | No disponible en la informacion | No disponible en la informacion | Safetensors / GGUF | Modelo base del que deriva Stera-AI-Lite |
| Qwen3-32B | 32B | No disponible en la informacion | No disponible en la informacion | No disponible | Referencia usada en la tabla de benchmarks del autor |
| DeepSeek-V4-Flash | No disponible | No disponible | No disponible | No disponible | Referencia usada en la tabla de benchmarks del autor |

No se dispone de datos suficientes para una comparativa detallada con modelos de la misma categoria (vision-language de ~2B) como Gemma 3 4B o Llama 3.2 Vision 11B, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Los benchmarks publicados son "estimados" por el autor y no han sido verificados de forma independiente; las puntuaciones son muy inferiores a las de los modelos de referencia.
- No se documentan sesgos conocidos, pero al derivar de un modelo base de Qwen, puede heredar sesgos de su dataset de entrenamiento.
- Riesgo de alucinacion: no cuantificado; en modelos de ~2B es habitualmente alto, especialmente en tareas de codigo y agentes.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3-VL-4B-Instruct, no incluida en la informacion proporcionada.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original en safetensors.
- La documentacion es escasa: no hay detalles de arquitectura, entrenamiento ni evaluacion; el proyecto esta desarrollado por un equipo de menores de 17 anos y la aplicacion Stera AI aun no esta disponible.
- El repo ocupa 15,1 GB, muy por encima de lo esperable para un modelo de ~1,7B en Q4_K_M, lo que sugiere archivos adicionales no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Web de Fendrix Studio: https://fendrixstudio.netlify.app/
- Aplicacion Stera AI (proximamente): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Video demo Stera OS: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/Stera%20OS.mp4
