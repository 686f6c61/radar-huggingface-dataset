# Fendrix-Studio/Stera-AI

## Resumen

Stera-AI es un modelo multimodal de tipo vision-language desarrollado por Fendrix Studio, un equipo no lucrativo con sede en Francia. Se distribuye como un fine-tuning del modelo base Qwen/Qwen3-VL-4B-Instruct, con 4.022.468.096 parametros totales, y se publica principalmente en formato GGUF cuantizado para su uso en entornos de escritorio. La version documentada en la model card es la 15.0.2, con fecha de actualizacion de diciembre de 2026.

El modelo resuelve tareas de conversacion multimodal (texto e imagen) y, segun la model card, esta orientado a tareas de codificacion agentica y uso autonomo de herramientas. Su relevancia practica radica en que cabe en equipos de consumo gracias a la cuantizacion Q4_K_M y a un proyector visual en F16, lo que facilita el despliegue local mediante LM Studio o llama.cpp sin infraestructura dedicada.

La informacion publica es limitada: no se detallan la composicion del dataset de entrenamiento, el numero de tokens utilizados ni los idiomas soportados de forma explicita. Los datos de rendimiento que aparecen en la model card se presentan como estimaciones comparativas, no como resultados verificados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), derivada de Qwen3-VL-4B-Instruct |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal); F16 (proyector visual mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model-Stera_V15.0.2-Q4_K_M.gguf y mmproj-Stera_V15.0.2-f16.gguf) |

## Arquitectura y entrenamiento

Stera-AI se construye sobre Qwen3-VL-4B-Instruct, un transformer multimodal que procesa entradas de texto e imagen. La distribucion incluye dos componentes: el modelo de lenguaje cuantizado en Q4_K_M y un proyector visual (mmproj) en F16, necesario para habilitar la comprension de imagenes. Esta separacion es habitual en el ecosistema GGUF para modelos vision-language, donde el proyector se mantiene en mayor precision para preservar la calidad de la representacion visual.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del fine-tuning. La model card no documenta el proceso de entrenamiento ni las tecnicas de alineacion aplicadas, por lo que estos aspectos deben considerarse no disponibles.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y analisis visual gracias al proyector mmproj en F16.
- Tareas de codificacion, incluida codificacion agentica segun las estimaciones de la model card.
- Uso de herramientas y tareas agenticas de horizonte largo (segun las metricas estimadas publicadas).
- Razonamiento multi-paso en escenarios de agentes autonomos.
- Capacidades multilingues: no documentadas explicitamente; no disponible.
- Modo de razonamiento extendido (thinking mode): no documentado; no disponible.

## Casos de uso

- Asistente conversacional local con vision: el modelo puede mantener dialogos multi-turno e interpretar imagenes adjuntas, adecuado para su despliegue en escritorio mediante LM Studio con los dos ficheros GGUF.
- Analisis de capturas y documentos visuales: gracias al proyector visual en F16, puede describir o extraer informacion de imagenes en flujos de trabajo personales o de prototipado.
- Prototipado de agentes de codificacion: las estimaciones de la model card lo situan en tareas de codificacion agentica, por lo que sirve para experimentar con pipelines de generacion y revision de codigo en local.
- Automatizacion de tareas de oficina de horizonte largo: las metricas estimadas de CoWorkBench y JobBench sugieren su uso en asistentes que ejecutan secuencias de tareas administrativas.
- Uso de herramientas en entornos controlados: las estimaciones de Toolathlon Verified indican capacidad de invocar herramientas, util para construir asistentes que consultan APIs o ejecutan acciones.
- Educacion y experimentacion sin coste de infraestructura: al ser un modelo de 4B cuantizado a Q4_K_M con licencia Apache 2.0, es apto para entornos academicos y proyectos no lucrativos que requieran inferencia local.
- Despliegue en aplicaciones de escritorio: la model card menciona una aplicacion propia (Stera AI) y compatibilidad con LM Studio, lo que facilita integrarlo en herramientas de usuario final.

## Benchmarks y rendimiento

La model card presenta una tabla de rendimiento estimado comparativo. Estos valores son estimaciones del autor y no resultados verificados de benchmarks estandar, por lo que deben interpretarse con cautela.

| Metrica / Benchmark | Stera-AI (4B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---|---|---|---|
| Agentic coding (DeepSWE 1.1) | 23.8 | 31.5 | 54.4 | 57.2 |
| Agentic coding (SWE-bench Pro) | 35.2 | 55.8 | 56.0 | 58.1 |
| Multilingual software engineering (SWE-bench Multilingual) | 39.4 | 75.8 | -- | 79.4 |
| Repo-level code generation (NL2Repo-Bench) | 29.6 | 41.1 | 54.2 | 50.8 |
| Long-horizon office work (CoWorkBench) | 42.1 | 65.1 | 45.1 | 71.3 |
| Professional job tasks (JobBench) | 28.6 | 27.6 | 41.3 | 39.8 |
| Frontier agentic tasks (Agents' Last Exam) | 24.9 | 33.6 | -- | 38.5 |
| Real-world tool use (Toolathlon Verified) | 45.7 | 50.6 | 70.3 | 73.1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal Q4_K_M de un modelo de 4B ocupa aproximadamente 2,5-3 GB, y el proyector visual F16 anade un consumo adicional; en total, se estima un uso de VRAM en torno a 4-6 GB con contexto moderado.
- GPU recomendadas: tarjetas de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090; tambien GPU de datacenter como A100 o H100 si se requiere mayor throughput.
- Cabe en GPU de consumo: si, en la mayoria de GPU con 6 GB o mas de VRAM, dado el tamano reducido del modelo cuantizado.
- Opciones de despliegue: LM Studio (mencionado en la model card), llama.cpp, Ollama y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Stera-AI (4B) | ~4B | no disponible | Apache 2.0 | GGUF | Vision-language, fine-tuning de Qwen3-VL-4B |
| Qwen3-VL-4B-Instruct | ~4B | no disponible | no disponible | safetensors, GGUF | Modelo base del que deriva Stera-AI |
| Qwen3-32B | 32B | no disponible | no disponible | no disponible | Referencia de mayor tamano en la tabla de benchmarks del autor |
| DeepSeek-V4-Flash | no disponible | no disponible | no disponible | no disponible | Referencia en la tabla de benchmarks del autor |

La comparacion con alternativas de la misma categoria (modelos vision-language de ~4B) no esta documentada en la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks publicados son estimaciones del autor, no resultados verificados de evaluaciones estandar; no deben usarse como referencia de rendimiento en produccion.
- No se documenta la composicion del dataset de entrenamiento ni el proceso de alineacion, lo que impide evaluar sesgos conocidos.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B, especialmente en tareas de razonamiento complejo y codificacion agentica.
- Idiomas soportados no documentados; el rendimiento multilingue no esta garantizado.
- Longitud de contexto no disponible, lo que limita la planificacion de casos de uso con documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct puede tener condiciones adicionales que conviene revisar.
- La model card menciona una aplicacion propia "coming soon"; su disponibilidad y soporte no estan confirmados.
- Proyecto de un equipo no lucrativo con recursos limitados; el soporte y las actualizaciones pueden ser irregulares.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI
- Web del estudio: https://fendrixstudio.netlify.app/
- Aplicacion Stera AI (proximamente): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
