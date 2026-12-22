# Fendrix-Studio/Stera-AI

## Resumen

Stera-AI (Version 16.0.2) es un modelo multimodal vision-lenguaje de 4.022 millones de parametros desarrollado por Fendrix-Studio, un equipo sin animo de lucro con sede en Francia. Es un ajuste (fine-tuning) del modelo base Qwen/Qwen3-VL-4B-Instruct, orientado a tareas conversacionales que combinan texto e imagen. La distribucion se realiza exclusivamente en formato GGUF cuantizado (Q4_K_M) junto con un proyector de vision en F16, lo que facilita su ejecucion en hardware de consumo mediante LM Studio o llama.cpp.

El modelo se presenta como una alternativa ligera para tareas de agentes y programacion agentica, aunque los datos publicados son estimaciones comparativas sin metodologia detallada. Su relevancia practica radica en que ocupa aproximadamente 10,1 GB en disco y puede ejecutarse en GPUs de consumo con cuantizacion Q4_K_M, manteniendo capacidades de vision integradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), derivada de Qwen/Qwen3-VL-4B-Instruct; detalles internos no disponibles |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal), F16 (proyector de vision mmproj) |
| Idiomas soportados | no disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model-Stera_V16.0.2-Q4_K_M.gguf y mmproj-Stera_V16.0.2-f16.gguf) |

## Arquitectura y entrenamiento

Stera-AI es un ajuste del modelo Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal de 4.022 millones de parametros que procesa texto e imagenes. La arquitectura concreta (atencion, capas, dimensiones) no se detalla en la model card; la informacion disponible indica unicamente el modelo base y el desglose de archivos: el modelo de lenguaje cuantizado en Q4_K_M y un proyector de vision en F16 (`mmproj`) necesario para el analisis de imagenes.

No se publican datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas propias del ajuste. La model card menciona que el modelo fue entrenado y desarrollado por Fendrix Studio, con ultima version fechada el 21 de diciembre de 2026.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Comprension de imagenes y razonamiento visual, mediante el proyector de vision en F16.
- Capacidades de programacion y tareas agenticas, segun las estimaciones declaradas por el autor (ver seccion de benchmarks).
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Soporte multilingue: no documentado en la model card.
- Tool calling / function calling: no documentado explicitamente.
- Modo de razonamiento (thinking): no documentado.
- Audio: no disponible.

## Casos de uso

- Asistente conversacional local con vision: el modelo puede mantener conversaciones multi-turno e interpretar imagenes desde LM Studio o llama.cpp, sin depender de APIs externas, gracias a su tamano de 4 B y cuantizacion Q4_K_M.
- Analisis de capturas y documentos escaneados: al cargar el proyector de vision F16 junto al modelo principal, se pueden extraer descripciones y responder preguntas sobre imagenes en un flujo local.
- Prototipado de agentes en hardware de consumo: con 4 B de parametros, sirve para experimentar con flujos de razonamiento multi-paso y tareas agenticas en una GPU de gama media, segun las estimaciones del autor.
- Educacion y experimentacion: al ser un ajuste de Qwen3-VL-4B-Instruct con licencia Apache 2.0, es adecuado para investigacion academica y proyectos de aprendizaje con modelos multimodales.
- Integracion en aplicaciones de escritorio: la model card documenta el uso previsto a traves de la aplicacion Stera AI (proximamente) y LM Studio, lo que facilita su inclusion en herramientas de escritorio.
- Evaluacion comparativa de modelos pequenos: util como punto de referencia de 4 B con vision frente a modelos mayores en tareas de codigo agentico, si se dispone de un entorno de evaluacion propio.

## Benchmarks y rendimiento

Los datos publicados por el autor se presentan como "Estimated Performance Benchmarks" (estimaciones comparativas), sin metodologia detallada. Se reproducen tal cual:

| Metric / Benchmark | Stera-AI (4B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
| :--- | :---: | :---: | :---: | :---: |
| Agentic coding (DeepSWE 1.1) | 23.8 | 31.5 | 54.4 | 57.2 |
| Agentic coding (SWE-bench Pro) | 35.2 | 55.8 | 56.0 | 58.1 |
| Multilingual software engineering (SWE-bench Multilingual) | 39.4 | 75.8 | -- | 79.4 |
| Repo-level code generation (NL2Repo-Bench) | 29.6 | 41.1 | 54.2 | 50.8 |
| Long-horizon office work (CoWorkBench) | 42.1 | 65.1 | 45.1 | 71.3 |
| Professional job tasks (JobBench) | 28.6 | 27.6 | 41.3 | 39.8 |
| Frontier agentic tasks (Agents' Last Exam) | 24.9 | 33.6 | -- | 38.5 |
| Real-world tool use (Toolathlon Verified) | 45.7 | 50.6 | 70.3 | 73.1 |

Nota: estos valores son estimaciones declaradas por el autor; no se ha publicado informacion sobre el protocolo de evaluacion ni sobre resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal Q4_K_M ocupa aproximadamente 4-5 GB y el proyector de vision F16 anade un volumen adicional; el repositorio completo mide 10,1 GB. Para inferencia con vision se recomienda al menos 8 GB de VRAM.
- GPU recomendadas: GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) para el modelo cuantizado; GPUs de datacenter (A100, H100) no son necesarias para un modelo de 4 B.
- Cabe en consumer GPU: si, en GPUs con 8 GB o mas de VRAM con cuantizacion Q4_K_M.
- Opciones de despliegue: LM Studio (documentado en la model card) y llama.cpp (formato GGUF); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Stera-AI (4B) | 4,02 B | no disponible | Apache 2.0 | GGUF en Hugging Face | Ajuste de Qwen3-VL-4B-Instruct con vision |
| Qwen/Qwen3-VL-4B-Instruct | ~4 B | no disponible | Apache 2.0 (heredada del modelo base) | Hugging Face | Modelo base original; referencia directa |
| Qwen3-32B | 32 B | no disponible | Apache 2.0 | Hugging Face | Incluido en la tabla comparativa del autor; 8 veces mayor |
| DeepSeek-V4-Flash | no disponible | no disponible | no disponible | no disponible | Referencia del autor; datos insuficientes |

La comparativa mas relevante es frente a su modelo base Qwen3-VL-4B-Instruct, ya que Stera-AI es un ajuste del mismo; sin embargo, no se publican metricas del modelo base en la informacion disponible para cuantificar la mejora del ajuste.

## Limitaciones y advertencias

- Los benchmarks publicados son estimaciones del autor sin metodologia verificable; no deben tomarse como resultados reproducibles.
- No se documenta la longitud de contexto, lo que impide planificar tareas que requieran ventanas largas.
- No se documentan los idiomas soportados ni el comportamiento multilingue.
- Riesgo de alucinacion: inherente a modelos de 4 B; no se han publicado evaluaciones de fidelidad.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- El modelo esta disponible unicamente en GGUF Q4_K_M; no se ofrecen pesos en safetensors ni otras cuantizaciones, lo que limita el ajuste fino adicional.
- La aplicacion Stera AI se anuncia como "proximamente", por lo que el uso documentado se reduce a LM Studio o llama.cpp.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-VL-4B-Instruct conviene verificar las condiciones del modelo base.
- El proyecto lo desarrolla un equipo de menores de 17 anos sin animo de lucro; no hay garantia de soporte ni mantenimiento a largo plazo.
- La fecha de creacion (2026-10-26) y actualizacion (2026-12-21) son posteriores a la fecha actual conocida; conviene verificar la autenticidad de los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Web del proyecto: https://fendrixstudio.netlify.app/
- Aplicacion Stera AI (proximamente): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Video demo: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/Stera%20OS.mp4
