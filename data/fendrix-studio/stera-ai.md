# Fendrix-Studio/Stera-AI

## Resumen

Stera AI (identificador `Fendrix-Studio/Stera-AI`, version 16.0.2) es un modelo multimodal de vision y lenguaje desarrollado por Fendrix Studio, un equipo frances sin animo de lucro formado por personas menores de 17 anos. El modelo deriva de `Qwen/Qwen3-VL-4B-Instruct` y se publica en formato GGUF cuantizado (Q4_K_M) junto con un proyector de vision en F16, orientado a su uso en local mediante herramientas de escritorio como LM Studio.

Con 4.022.468.096 parametros en los pesos completos del Hub, el modelo ocupa un repositorio de 10,1 GB y acumula 4.618 descargas y 9 likes en el momento de redactar esta ficha. Se distribuye bajo licencia Apache 2.0, lo que faculta su uso comercial y su redistribucion con atribucion.

Su relevancia practica reside en ofrecer un modelo de 4B con soporte de imagen y texto en un unico paquete GGUF, ejecutable en GPU de consumo. No obstante, la model card presenta cifras de benchmark etiquetadas como "estimadas" y comparadas con modelos de escala muy superior, por lo que deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de Qwen3-VL-4B-Instruct, familia vision-lenguaje) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal) y F16 (proyector de vision, mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal y proyector de vision) |

## Arquitectura y entrenamiento

No se dispone de informacion de detalle sobre la arquitectura interna del modelo en la informacion proporcionada. Los metadatos del Hub indican que se trata de un modelo derivado de `Qwen/Qwen3-VL-4B-Instruct`, lo que lo situa en la familia Qwen3-VL de modelos vision-lenguaje, con aproximadamente 4.000 millones de parametros. La model card no describe el tipo de transformer, el mecanismo de atencion ni la configuracion de las capas.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, la existencia de etapas de RLHF o DPO ni innovaciones tecnicas adicionales. El autor describe el proyecto como un "modelo multimodal personal", version 16.0.2 con fecha 25 de diciembre de 2026, y recomienda su uso a traves de la aplicacion Stera AI (aun no publicada) o de LM Studio. La model card destaca que la cuantizacion Q4_K_M busca un equilibrio entre precision y rendimiento, y que el proyector de vision en F16 es necesario para el analisis de imagenes.

## Capacidades

- Generacion de texto conversacional en un unico turno o multi-turno (tag `conversational`).
- Analisis de imagenes y comprension visual mediante el proyector `mmproj` en formato F16.
- Compatibilidad con endpoints al estilo de API de inferencia (`endpoints_compatible` en los tags del Hub).
- Capacidades de codigo y agentes: la model card incluye cifras estimadas para tareas de programacion agentica, SWE-bench, generacion de codigo a nivel de repositorio y uso de herramientas, si bien no se documenta explicitamente el soporte de tool calling en la model card.
- Multilingue: no se especifican los idiomas soportados.
- Funcionamiento en local mediante GGUF y LM Studio.

## Casos de uso

- Asistente de escritorio con entrada de imagen: el modelo puede gestionar conversaciones con texto e imagenes desde LM Studio, cargando el archivo principal Q4_K_M y el proyector `mmproj`, lo que permite usarlo en local sin conexion a servicios externos.
- Clasificacion y descripcion de imagenes en procesos batch: dado su tamano de 4B y formato GGUF, se puede integrar en pipelines que describan o etiqueten capturas de pantalla, documentos escaneados o fotografias desde una GPU de consumo.
- Prototipado de aplicaciones conversacionales: los tags `conversational` y `endpoints_compatible` permiten conectarlo a clientes compatibles con APIs de chat para validar flujos de usuario antes de optar por modelos mayores.
- Evaluacion de tareas de programacion asistida: la model card reporta metricas estimadas en SWE-bench Pro y NL2Repo-Bench; puede emplearse en entornos de investigacion para comparar rendimiento de modelos de 4B frente a alternativas de mayor escala.
- Documentacion de soporte tecnico con capturas: al combinar vision y texto, resulta adecuado para responder consultas de usuarios donde la informacion critica aparece en imagenes (errores en pantalla, formularios, interfaces).
- Uso educativo en entornos sin animo de lucro: la licencia Apache 2.0 y el formato GGUF facilitan desplegarlo en aulas o laboratorios con hardware modesto para explicar conceptos de modelos multimodales.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento etiquetada como comparativa "estimada" (Estimated Performance Benchmarks) de Stera-AI (4B) frente a Qwen3-32B, DeepSeek-V4-Flash y Claude Opus 5. No se han publicado resultados de benchmarks verificables con metodologia detallada en la informacion disponible.

| Metrica / Benchmark | Stera-AI (4B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---:|---:|---:|---:|
| Agentic coding (DeepSWE 1.1) | 23.8 | 31.5 | 54.4 | 57.2 |
| Agentic coding (SWE-bench Pro) | 35.2 | 55.8 | 56.0 | 58.1 |
| Multilingual software engineering (SWE-bench Multilingual) | 39.4 | 75.8 | No disponible | 79.4 |
| Repo-level code generation (NL2Repo-Bench) | 29.6 | 41.1 | 54.2 | 50.8 |
| Long-horizon office work (CoWorkBench) | 42.1 | 65.1 | 45.1 | 71.3 |
| Professional job tasks (JobBench) | 28.6 | 27.6 | 41.3 | 39.8 |
| Frontier agentic tasks (Agents' Last Exam) | 24.9 | 33.6 | No disponible | 38.5 |
| Real-world tool use (Toolathlon Verified) | 45.7 | 50.6 | 70.3 | 73.1 |

Advertencia: estas cifras son declaradas por el autor como estimaciones, no se describe el protocolo de evaluacion y las comparaciones se hacen contra modelos de 30B o superior, no contra modelos de 4B. No se incluyen resultados de benchmarks estandar de vision-lenguaje (MMLU, HumanEval, GSM8K, VQAv2, MMMU) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con el archivo Q4_K_M del modelo principal (repositorio total de 10,1 GB, incluyendo el proyector F16 y otros archivos), el modelo debe caber en torno a 3-4 GB de VRAM para el LLM cuantizado, mas aproximadamente 1-2 GB para el proyector `mmproj` en F16, en funcion de la longitud de contexto y la resolucion de imagen. No se proporcionan cifras oficiales.
- GPU recomendadas: no se especifican. Por tamano de modelo (4B en Q4_K_M), cabe razonablemente en GPU de consumo con 8 GB o mas de VRAM (RTX 3060 Ti/4060 en adelante); para mayor margen y contexto, se recomienda 12-24 GB (RTX 4070/4090).
- GPU de datacenter: no se documenta compatibilidad ni rendimiento en A100, H100 u otras.
- Opciones de despliegue: LM Studio (recomendado en la model card) y aplicacion Stera AI (anunciada como proxima). Dado el formato GGUF, deberia ser compatible con llama.cpp y derivados, aunque no se documenta en la ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Stera-AI V16.0.2 | ~4B (deriva de Qwen3-VL-4B-Instruct) | No disponible | Apache 2.0 | GGUF en Hugging Face | Vision-lenguaje; benchmarks propios estimados |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face | Modelo base de Stera-AI; documentacion oficial mas completa |
| Qwen3-32B | 32B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face | Usado como referencia en la tabla de la model card; 8x mas parametros |
| DeepSeek-V4-Flash / Claude Opus 5 | No disponible | No disponible | No disponible | API / Hugging Face (no verificable) | Referencias de la model card con escala mucho mayor |

Comparativa limitada: no se dispone de datos de contexto, licencia ni resultados de evaluacion verificables de los modelos alternativos en la informacion proporcionada, por lo que la comparacion debe considerarse orientativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos. No obstante, al derivar de Qwen3-VL-4B-Instruct hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se evalua formalmente; modelos de 4B suelen presentar tasas de alucinacion superiores a modelos de mayor escala.
- Limitaciones de contexto e idioma: no se indica la longitud de contexto ni los idiomas soportados; no se garantiza calidad multilingue ni procesamiento de documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion y aviso de cambios; no se especifican restricciones adicionales del autor.
- Caveat de benchmarks: la model card califica las metricas como "estimadas" (Estimated Performance Benchmarks) y las compara con modelos de escala muy superior (32B, frontier APIs); no se describe el protocolo de evaluacion ni se ofrecen resultados en benchmarks de vision estandar, lo que reduce la fiabilidad de las cifras.
- Caveat de version: identificado como version 16.0.2 con fecha 25 de diciembre de 2026; el proyecto se describe como personal y en fase temprana (aplicacion Stera AI "coming soon"), por lo que la estabilidad y el soporte a medio plazo no estan garantizados.
- Proyector de vision: el modelo requiere cargar el archivo `mmproj` en F16 para el analisis de imagenes; no se documenta que el proyector este cuantizado, lo que incrementa el consumo de memoria frente al LLM.
- Calidad de la documentacion: la model card no incluye arquitectura, contexto, datos de entrenamiento ni guia de prompt/tool calling, lo que limita su evaluacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI
- Proyecto Stera AI (aplicacion, proximamente): https://stera-ai-fendrix-studio.netlify.app/
- Fendrix Studio: https://fendrixstudio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Video demo Stera OS: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/Stera%20OS.mp4
