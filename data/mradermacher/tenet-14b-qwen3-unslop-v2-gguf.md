# mradermacher/Tenet-14B-Qwen3-Unslop-v2-GGUF

## Resumen

Tenet-14B-Qwen3-Unslop-v2-GGUF es la distribucion en formato GGUF del modelo Tenet-14B-Qwen3-Unslop-v2, un ajuste fino de la familia Qwen3 orientado a razonamiento, uso de herramientas y generacion de codigo. El modelo original lo desarrolla mr-andrey-isachenko y esta version cuantizada la publica mradermacher, un conocido empaquetador de cuantizaciones GGUF para la comunidad. El repositorio ofrece once variantes de cuantizacion estatica, desde Q2_K (5,9 GB) hasta Q8_0 (15,8 GB), lo que permite desplegar un modelo de 14.768 millones de parametros en hardware de consumo.

El modelo se apoya en la arquitectura transformer densa de Qwen3, con 14.768.307.200 parametros totales, y anade tecnicas de entrenamiento especificas del autor: GRPO, datos de preferencia tipo "unslop" y conjuntos de datos propios como Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La model card declara capacidades de razonamiento con etiquetas think, tool calling, comportamiento agentico y generacion de codigo, ademas de soporte para FP8 y vLLM.

La relevancia actual radica en que combina un modelo base moderno (Qwen3) con un ajuste fino orientado a agentes y a reducir el "slop" (verbosidad y relleno en las respuestas), y se distribuye bajo licencia Apache 2.0 con cuantizaciones listas para llama.cpp, Ollama y otros runners compatibles con GGUF. No obstante, la informacion publica disponible es escasa en cuanto a benchmarks y detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (no se detalla la variante exacta en la informacion disponible) |
| Parametros totales | 14.768.307.200 (14,77 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF estaticos: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; existen tambien cuantizaciones ponderadas/imatrix en un repo hermano (-i1-GGUF) |
| Idiomas soportados | Ingles, chino y ruso (segun la model card); la ficha de Hugging Face solo lista "en" |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo original en safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3, un transformer denso con atencion por cabezas de consulta agrupadas (GQA) y mecanismos de razonamiento con etiquetas think, segun la informacion de la model card. Tenet-14B-Qwen3-Unslop-v2 aplica un ajuste fino adicional sobre esa base. Los tags del repositorio indican el uso de GRPO (Group Relative Policy Optimization) para el alineamiento, junto con un proceso denominado "unslop" orientado a eliminar relleno y respuestas genericas, y datos propios de contraste y evaluacion.

Los conjuntos de datos declarados son Tenet-Contrast-TriAnchor (probablemente pares o tripletas de contraste para preferencias), Tenet-Unslop-Arena-Bench (evaluacion tipo arena) y Tenet-Incident-SQL-RLVR (entrenamiento con refuerzo verificable sobre tareas de SQL e incidentes). No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF adicional. Tampoco se detallan innovaciones de decodificacion especulativa ni de atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito con etiquetas think (modo de pensamiento).
- Generacion de codigo y tareas de programacion.
- Tool calling y function calling.
- Comportamiento agentico y razonamiento multi-paso.
- Consultas y tareas sobre SQL (segun el dataset Tenet-Incident-SQL-RLVR).
- Capacidades multilingues limitadas a ingles, chino y ruso segun la model card.
- Compatibilidad con despliegue en vLLM y con endpoints tipo OpenRouter (segun tags).
- Soporte de inferencia en FP8 (segun tags).

## Casos de uso

- Asistente de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para revisar parches, generar tests y explicar errores, apoyandose en tool calling para invocar linters o ejecutar comandos.
- Agente de operaciones con SQL: dado su entrenamiento con Tenet-Incident-SQL-RLVR, es adecuado para generar y depurar consultas SQL en tareas de diagnostico de incidentes, con el modelo razonando paso a paso antes de emitir la consulta.
- Atencion al cliente automatizada: puede gestionar conversaciones multi-turno con modo de razonamiento para resolver dudas complejas, aunque el contexto maximo no esta documentado y debe validarse en despliegue.
- Automatizacion de analisis de datos: combinado con tool calling, puede encadenar llamadas a APIs de analitica y resumir resultados en lenguaje natural.
- Generacion de documentacion tecnica: su orientacion "unslop" reduce el relleno, lo que resulta util para producir documentacion concisa a partir de codigo o especificaciones.
- Despliegue en local con Ollama o llama.cpp: las cuantizaciones Q4_K_M (9,1 GB) y Q5_K_M (10,6 GB) permiten ejecutar el modelo en GPUs de consumo de 12-16 GB de VRAM para prototipado y uso personal.
- Evaluacion de agentes en entornos controlados: el modelo puede servir como base para experimentos de razonamiento multi-paso y tool use en investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 29,5 GB solo para pesos (14,77 B x 2 bytes), mas overhead de contexto y KV cache; requiere GPUs de 40 GB o mas (A100 40 GB, A6000 48 GB, H100 80 GB).
- Cuantizacion Q8_0 (15,8 GB): cabe en GPUs de 24 GB (RTX 3090, RTX 4090, A10G 24 GB) con contexto moderado.
- Cuantizacion Q6_K (12,2 GB): cabe en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) con contexto limitado.
- Cuantizacion Q5_K_M (10,6 GB) y Q4_K_M (9,1 GB): aptas para GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4080); Q4_K_M marcada como "fast, recommended" por el autor de la cuantizacion.
- Cuantizacion Q2_K (5,9 GB): permite ejecucion en GPUs de 8 GB, con perdida de calidad notable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; para el modelo original en safetensors, vLLM y Transformers (segun tags).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-14B-Qwen3-Unslop-v2 | 14,77 B | No disponible | Apache 2.0 | GGUF, safetensors | Ajuste fino de Qwen3 con GRPO y datos propios |
| Qwen3-14B (base) | ~14 B | No disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo base de referencia; sin el ajuste "unslop" ni los datos de Tenet |
| Qwen2.5-14B-Instruct | ~14 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Generacion anterior de la familia; sin modo de razonamiento explicito |
| Mistral-Nemo-12B-Instruct | ~12 B | 128.000 tokens (segun documentacion publica de Mistral) | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar con contexto largo, sin entrenamiento especifico en SQL/agentes |

La comparacion con Qwen2.5-14B-Instruct y Mistral-Nemo-12B se basa en datos publicos de sus respectivas documentaciones; no se dispone de comparaciones de rendimiento directas con Tenet-14B en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real frente a Qwen3-14B base o alternativas no esta verificado de forma independiente.
- La model card declara tres idiomas (ingles, chino y ruso), pero la ficha de Hugging Face solo lista "en"; el soporte multilingue real, especialmente en castellano, no esta documentado.
- La longitud de contexto no se especifica; debe validarse antes de usarlo en produccion con contextos largos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo de razonamiento con etiquetas think no elimina este riesgo.
- El proceso "unslop" y los datos propios del autor no estan descritos en detalle, lo que dificulta evaluar sesgos introducidos por el ajuste fino.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M marcada como "lower quality") degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3 y de los datasets empleados.
- El repositorio tiene un tamano de 102 GB y multiples archivos; la descarga y el almacenamiento requieren planificacion.
- El modelo tiene pocas descargas (1902) y cero likes en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-14B-Qwen3-Unslop-v2-GGUF
- Modelo original: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Tenet-14B-Qwen3-Unslop-v2-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-14B-Qwen3-Unslop-v2-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
