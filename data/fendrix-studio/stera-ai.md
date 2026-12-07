# Fendrix-Studio/Stera-AI

## Resumen

Stera-AI es un modelo multimodal (vision-lenguaje) de 4.022 millones de parametros desarrollado por Fendrix-Studio, un equipo sin animo de lucro con sede en Francia. Se trata de un ajuste fino del modelo base Qwen/Qwen3-VL-4B-Instruct, distribuido principalmente en formato GGUF cuantizado Q4_K_M junto con un proyector visual en F16, lo que lo hace directamente desplegable en herramientas de inferencia local como LM Studio.

El modelo se presenta como un asistente conversacional con capacidad de analisis de imagenes, orientado a tareas de codigo agentico y uso de herramientas. Su relevancia practica radica en que ofrece capacidades multimodales en un tamano de 4B parametros que cabe en hardware de consumo, con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

La informacion publicada por el autor es limitada en cuanto a detalles de entrenamiento, composicion del dataset y evaluacion independiente; los datos de rendimiento que aparecen en la model card son estimaciones del propio autor y no estan verificados de forma externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), derivada de Qwen3-VL-4B-Instruct |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal), F16 (proyector visual) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, una arquitectura transformer multimodal que combina un codificador visual con un modelo de lenguaje para procesar entradas de imagen y texto. Stera-AI se distribuye con dos componentes separados: el modelo de lenguaje cuantizado en Q4_K_M y un proyector visual (mmproj) en F16, siguiendo el esquema habitual de llama.cpp para modelos de vision.

No se dispone de informacion publica sobre el volumen de tokens de entrenamiento, la composicion del dataset de ajuste fino, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se detallan innovaciones tecnicas propias mas alla de la herencia del modelo base. El tamano del repositorio es de 10,1 GB, coherente con la distribucion en GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Analisis y comprension de imagenes (vision) mediante el proyector visual incluido.
- Generacion de codigo y tareas de ingenieria de software, segun las metricas declaradas por el autor.
- Uso de herramientas (tool calling) y tareas agenticas de varios pasos, segun los benchmarks estimados.
- Capacidades multilingues: no se especifica la lista de idiomas soportados.
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional local: el modelo puede gestionar dialogos multi-turno en un equipo de sobremesa gracias a su tamano de 4B y su cuantizacion Q4_K_M, sin necesidad de GPU de datacenter.
- Analisis de imagenes en local: con el proyector visual F16, puede describir capturas, diagramas o fotografias, util para prototipos de aplicaciones de vision por computador sin enviar datos a la nube.
- Generacion de codigo en entornos con privacidad: al ejecutarse en local, permite autocompletar y generar codigo sin exponer el repositorio a servicios externos.
- Automatizacion de tareas agenticas ligeras: sus capacidades declaradas de tool use lo hacen apto para flujos de varios pasos en los que se invocan APIs o funciones, siempre con validacion humana dado su tamano reducido.
- Educacion y experimentacion: equipo pequeno o investigador que quiera estudiar el comportamiento de un VLM de 4B ajustado, con licencia Apache 2.0 que facilita la modificacion y redistribucion.
- Integracion en LM Studio: el formato GGUF y las instrucciones del autor permiten cargarlo directamente en LM Studio para pruebas de concepto rapidas con entrada de texto e imagen.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y son estimaciones declaradas, no verificadas de forma independiente.

| Benchmark | Stera-AI (4B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---|---|---|---|
| Agentic coding (DeepSWE 1.1) | 23,8 | 31,5 | 54,4 | 57,2 |
| Agentic coding (SWE-bench Pro) | 35,2 | 55,8 | 56,0 | 58,1 |
| Multilingual software engineering (SWE-bench Multilingual) | 39,4 | 75,8 | -- | 79,4 |
| Repo-level code generation (NL2Repo-Bench) | 29,6 | 41,1 | 54,2 | 50,8 |
| Long-horizon office work (CoWorkBench) | 42,1 | 65,1 | 45,1 | 71,3 |
| Professional job tasks (JobBench) | 28,6 | 27,6 | 41,3 | 39,8 |
| Frontier agentic tasks (Agents' Last Exam) | 24,9 | 33,6 | -- | 38,5 |
| Real-world tool use (Toolathlon Verified) | 45,7 | 50,6 | 70,3 | 73,1 |

No se han publicado resultados independientes de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M de un modelo de 4B ocupa aproximadamente 2,5-3 GB, mas el proyector visual F16 (unos cientos de MB). Con overhead de contexto, se recomienda al menos 6-8 GB de VRAM o memoria unificada.
- GPU recomendadas: cualquier GPU con 8 GB o mas, como RTX 3060 Ti, RTX 4060, RTX 4070 o superiores. En datacenter, A100 o H100 no son necesarias pero funcionarian sobradamente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 8 GB o mas; tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: LM Studio (recomendado por el autor), llama.cpp, y cualquier runtime compatible con GGUF y mmproj para vision. vLLM y TGI no soportan directamente este formato GGUF sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Stera-AI | 4,02B | no disponible | Si | Apache 2.0 | GGUF |
| Qwen3-VL-4B-Instruct (base) | ~4B | no disponible | Si | Apache 2.0 | safetensors, GGUF |
| Qwen3-32B | 32B | no disponible | No | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V4-Flash | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con su modelo base Qwen3-VL-4B-Instruct: Stera-AI anade un ajuste fino conversacional y una distribucion GGUF lista para usar, pero no se documentan mejoras medibles frente al base. Frente a modelos de mayor tamano como Qwen3-32B, las metricas declaradas son inferiores en la mayoria de tareas, lo cual es esperable por la diferencia de parametros.

## Limitaciones y advertencias

- Los benchmarks de la model card son estimaciones del autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- No se documenta la composicion del dataset de ajuste fino, por lo que se desconocen posibles sesgos introducidos.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de razonamiento complejo o generacion de codigo a nivel de repositorio.
- No se especifican los idiomas soportados ni la calidad por idioma; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta publicada, lo que dificulta planificar su uso en tareas de contexto largo.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base Qwen3-VL-4B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; conviene verificar la licencia del modelo base en su repositorio oficial.
- El soporte de vision depende del proyector mmproj en F16; sin el, el modelo solo procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Web del autor: https://fendrixstudio.netlify.app/
- Aplicacion Stera AI (proximamente): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
