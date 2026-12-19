# Fendrix-Studio/Stera-AI

## Resumen

Stera-AI (version 16.0.2) es un modelo multimodal vision-lenguaje de 4.022 millones de parametros desarrollado por Fendrix-Studio, un equipo frances sin animo de lucro formado por personas menores de 17 anos. El modelo parte de la base Qwen/Qwen3-VL-4B-Instruct y se distribuye unicamente en formato GGUF cuantizado (Q4_K_M para el modelo de lenguaje y F16 para el proyector de vision), lo que facilita su ejecucion en hardware de consumo mediante LM Studio u otros runners compatibles con GGUF.

El modelo esta orientado a tareas conversacionales y de analisis de imagen, con soporte declarado para razonamiento agente y generacion de codigo. Su relevancia practica radica en que ofrece capacidades multimodales en un tamano de 4B que cabe en GPU de consumo, con licencia Apache 2.0 y mas de 4.100 descargas en el Hub. No obstante, la informacion tecnica publicada por el autor es escasa: no se documentan datos de entrenamiento, longitud de contexto, idiomas soportados ni resultados de benchmarks verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen/Qwen3-VL-4B-Instruct (transformer multimodal con proyector de vision) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje), F16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Stera-AI se construye sobre Qwen3-VL-4B-Instruct, un modelo multimodal de tipo transformer que combina un codificador de vision con un modelo de lenguaje y un proyector que conecta ambos espacios. En esta distribucion, el modelo de lenguaje se ofrece cuantizado en Q4_K_M y el proyector de vision en F16, lo que refleja un pipeline de inferencia tipico de llama.cpp (archivo principal mas archivo mmproj).

No se han publicado detalles sobre el proceso de entrenamiento o ajuste: se desconoce el numero de tokens utilizados, la composicion del dataset, si hubo RLHF, DPO o fine-tuning supervisado, y que tecnicas de optimizacion se aplicaron. Tampoco se documentan innovaciones tecnicas propias mas alla del ajuste del modelo base. Toda la informacion disponible procede de la model card del autor, que describe el modelo como "entrenado y desarrollado" por Fendrix Studio sin aportar metodologia.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Comprension de imagenes y analisis visual mediante el proyector mmproj en F16.
- Razonamiento y generacion de codigo, segun la model card (orientado a tareas de coding agente).
- Uso de herramientas y tareas agente de multiples pasos, segun los benchmarks declarados por el autor.
- Capacidades multilingues: no disponibles en los metadatos.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta modo de razonamiento explicito ni capacidades de audio.

## Casos de uso

- Asistente conversacional multimodal local: el modelo puede mantener dialogos de texto e imagen en un equipo de consumo gracias a su cuantizacion Q4_K_M y a un tamano de 4B, integrándose en LM Studio para prototipado rapido.
- Analisis de imagenes en escritorio: con el proyector mmproj F16 se pueden describir capturas, diagramas o documentos escaneados sin depender de servicios en la nube.
- Generacion de codigo asistida en entornos locales: su base Qwen3-VL y el soporte declarado de tool calling permiten integrarlo en editores o scripts de automatizacion para sugerencias de codigo.
- Automatizacion de tareas agente de corta duracion: los benchmarks declarados de agentes sugieren uso en flujos de varios pasos con llamadas a herramientas, aunque con rendimiento inferior a modelos mayores.
- Prototipado de aplicaciones vision-lenguaje: al ser Apache 2.0 y GGUF, es adecuado para pruebas de concepto de OCR, clasificacion de imagenes o VQA en entornos sin GPU dedicada.
- Educacion y experimentacion: por su licencia permisiva y su facil despliegue en LM Studio, sirve para ensenar conceptos de modelos multimodales y cuantizacion.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento "estimado" (no verificado) frente a Qwen3-32B, DeepSeek-V4-Flash y Claude Opus 5:

| Metrica / Benchmark | Stera-AI (4B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---:|---:|---:|---:|
| Agentic coding (DeepSWE 1.1) | 23.8 | 31.5 | 54.4 | 57.2 |
| Agentic coding (SWE-bench Pro) | 35.2 | 55.8 | 56.0 | 58.1 |
| SWE-bench Multilingual | 39.4 | 75.8 | -- | 79.4 |
| NL2Repo-Bench | 29.6 | 41.1 | 54.2 | 50.8 |
| CoWorkBench | 42.1 | 65.1 | 45.1 | 71.3 |
| JobBench | 28.6 | 27.6 | 41.3 | 39.8 |
| Agents' Last Exam | 24.9 | 33.6 | -- | 38.5 |
| Toolathlon Verified | 45.7 | 50.6 | 70.3 | 73.1 |

Advertencia: el autor etiqueta estos datos como "estimated comparative performance" y no aporta metodologia, prompts ni configuracion de evaluacion. Deben tratarse como cifras no verificadas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para el modelo Q4_K_M de 4B, mas el proyector de vision F16 (alrededor de 0,5-1 GB adicional), por lo que el total ronda 3-4 GB.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090); tambien funciona en Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o superiores con cuantizacion Q4_K_M.
- Opciones de despliegue: LM Studio (documentado por el autor), llama.cpp y cualquier runner compatible con GGUF y mmproj (por ejemplo, Ollama si se adapta el archivo). La aplicacion propia "Stera AI" esta marcada como "coming soon".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Stera-AI 16.0.2 | ~4B | no disponible | Apache 2.0 | GGUF | Derivado de Qwen3-VL-4B-Instruct, multimodal |
| Qwen3-VL-4B-Instruct | ~4B | no disponible en esta ficha | Apache 2.0 (segun modelo base) | safetensors/GGUF | Modelo base oficial; referencia directa |
| Qwen3-32B | 32B | no disponible en esta ficha | Apache 2.0 | safetensors/GGUF | Usado como comparador en la model card; mucho mayor |
| DeepSeek-V4-Flash | no disponible | no disponible | no disponible | no disponible | Comparador citado por el autor; sin datos verificables |

La comparativa directa mas util es con el propio Qwen3-VL-4B-Instruct, del que Stera-AI hereda arquitectura y tamano; la diferencia principal es la cuantizacion GGUF empaquetada y el ajuste declarado por el autor. Frente a modelos de 32B como Qwen3-32B, Stera-AI es sustancialmente mas pequeno y, segun la propia tabla del autor, rinde por debajo en la mayoria de benchmarks.

## Limitaciones y advertencias

- Los benchmarks publicados son "estimados" y no verificables; no deben usarse para decisiones de produccion sin evaluacion propia.
- No se documentan datos de entrenamiento, composicion del dataset ni proceso de ajuste, lo que impide evaluar sesgos y calidad real.
- Riesgo de alucinacion propio de modelos de 4B, especialmente en tareas de razonamiento largo y codigo.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar un buen rendimiento multilingue.
- El proyector de vision va en F16, lo que anade requisitos de memoria y puede limitar el despliegue en GPUs muy justas.
- La aplicacion "Stera AI" anunciada esta "coming soon"; el despliegue practico depende de LM Studio o llama.cpp.
- Equipo desarrollador muy joven y sin animo de lucro; soporte y mantenimiento a largo plazo inciertos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-4B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI
- Web del estudio: https://fendrixstudio.netlify.app/
- Aplicacion Stera AI (anunciada, "coming soon"): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
