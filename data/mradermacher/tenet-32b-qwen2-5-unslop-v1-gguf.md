# mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-GGUF

## Resumen

Tenet-32B-Qwen2.5-Unslop-v1-GGUF es la distribucion en formato GGUF del modelo Tenet-32B-Qwen2.5-Unslop-v1, desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 32.763.876.352 parametros (aproximadamente 32,8 mil millones) afinado a partir de Qwen2.5, orientado a tareas agenticas, uso de herramientas (tool calling) y generacion de codigo. La version GGUF permite ejecutar el modelo en entornos con llama.cpp y otras herramientas compatibles, sin necesidad de GPUs de datacenter.

El modelo se presenta con un enfasis claro en el razonamiento multi-paso, la integracion con herramientas externas y el codigo, apoyado por tecnicas de entrenamiento como GRPO (Group Relative Policy Optimization) y por datasets propios de contraste y evaluacion (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR). Su licencia Apache 2.0 facilita el uso comercial, y los tags indican compatibilidad con vLLM, OpenRouter y endpoints compatibles, ademas de una variante FP8 en el modelo base.

Esta ficha se centra en la version GGUF, que ofrece un abanico de cuantizaciones estaticas desde Q2_K (12,4 GB) hasta Q8_0 (34,9 GB), lo que permite desplegar el modelo en hardware de consumo con la cuantizacion adecuada. No se dispone de informacion detallada sobre la longitud de contexto, la composicion exacta del dataset de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5, segun el nombre y el modelo base) |
| Parametros totales | 32.763.876.352 (aproximadamente 32,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes con imatrix en el repo i1-GGUF |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible indica que Tenet-32B-Qwen2.5-Unslop-v1 se construye sobre Qwen2.5, por lo que hereda la arquitectura transformer decoder-only de esa familia, con 32,8 mil millones de parametros. No se detalla en la model card el numero de capas, dimensiones ocultas ni el mecanismo de atencion exacto; tampoco se especifica si emplea atencion lineal o alguna variante hibrida. El modelo base incluye una version FP8 y esta preparado para su uso con vLLM.

En cuanto al entrenamiento, los tags y datasets referenciados apuntan a un proceso de ajuste fino con GRPO (una variante de optimizacion por politica con recompensas relativas de grupo), orientado a mejorar el comportamiento agentico y el uso de herramientas. Los datasets propios incluyen Tenet-Contrast-TriAnchor (probablemente para aprendizaje por contraste), Tenet-Unslop-Arena-Bench (evaluacion tipo arena) y Tenet-Incident-SQL-RLVR (entrenamiento con refuerzo para consultas SQL). No se dispone del numero de tokens de entrenamiento ni de la composicion detallada del corpus. El termino "Unslop" sugiere un esfuerzo por reducir respuestas genericas o de baja calidad, aunque no se documenta el metodo exacto.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento multi-paso y comportamiento agentico (tag "agentic").
- Uso de herramientas y function calling (tags "tool-use").
- Generacion y asistencia en codigo (tag "coding").
- Entrenamiento orientado a tareas de SQL mediante RLVR (dataset Tenet-Incident-SQL-RLVR).
- Soporte multilingue limitado a ingles, chino y ruso segun la model card.
- Compatibilidad con vLLM y endpoints compatibles (tag "vllm", "endpoints_compatible").
- Variante FP8 disponible en el modelo base para despliegues de alta eficiencia.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistentes de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o en IDE mediante tool calling para generar, revisar y corregir codigo, aprovechando su entrenamiento especifico en coding y su compatibilidad con vLLM para servir peticiones concurrentes.
- Agentes autonomos multi-paso: gracias a su enfasis agentico y tool-use, puede orquestar llamadas a APIs, consultas a bases de datos y acciones encadenadas en flujos de automatizacion.
- Generacion y optimizacion de consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento especifico para tareas de SQL, util en herramientas de analitica o asistentes de bases de datos.
- Atencion al cliente automatizada: su naturaleza conversacional y su capacidad multi-turno permiten gestionar dialogos de soporte, aunque la longitud de contexto no esta documentada y debe validarse.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (20,0 GB) o IQ4_XS (18,0 GB) permiten ejecutar el modelo en GPUs de gama alta para consumo, facilitando prototipado local y pruebas sin infraestructura de datacenter.
- Evaluacion y experimentacion en investigacion: la disponibilidad de multiples cuantizaciones y de un repo con imatrix permite comparar calidad y rendimiento en distintos regimenes de compresion.
- Integracion via OpenRouter o endpoints compatibles: el tag correspondiente indica que puede servirse en plataformas de inferencia gestionada, simplificando el acceso para equipos sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 12,4 GB; Q3_K_S 14,5 GB; Q3_K_M 16,0 GB; Q3_K_L 17,3 GB; IQ4_XS 18,0 GB; Q4_K_S 18,9 GB; Q4_K_M 20,0 GB; Q5_K_S 22,7 GB; Q5_K_M 23,4 GB; Q6_K 27,0 GB; Q8_0 34,9 GB. A estas cifras hay que sumar la memoria para el contexto KV, no documentada.
- GPU recomendadas: para Q8_0 se requiere una GPU con al menos 40 GB (A100 40 GB, A6000 48 GB) o varias GPUs; para Q4_K_M y Q5_K_M, una RTX 4090 (24 GB) o A10G 24 GB puede ser suficiente; para Q2_K y Q3_K_S, GPUs de 16 GB como RTX 4080 o A4000.
- Cabe en GPU de consumo: si, en cuantizaciones Q4 y superiores en RTX 4090 (24 GB) o RTX 3090 (24 GB); en Q2_K y Q3_K_S en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), vLLM (para el modelo base en FP8/safetensors), TGI (si se convierte), y endpoints compatibles con la API de OpenAI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen2.5-Unslop-v1 (GGUF) | 32,8 B | no disponible | Apache 2.0 | GGUF en HF, base en safetensors/FP8 | Enfocado a agentes, tool-use y SQL |
| Qwen2.5-32B-Instruct | 32,8 B | 128K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF, multiples proveedores | Modelo base de referencia, ampliamente evaluado |
| Qwen2.5-Coder-32B-Instruct | 32,8 B | 128K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Especializado en codigo, sin enfasis agentico documentado |

La comparativa se limita a modelos de la misma familia por falta de datos de benchmarks del modelo Tenet. No se dispone de resultados que permitan afirmar una ventaja cuantitativa frente a Qwen2.5-32B-Instruct o Qwen2.5-Coder-32B-Instruct.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a modelos comparables no esta cuantificado.
- La longitud de contexto no esta documentada; no debe asumirse la de Qwen2.5 sin verificacion.
- El soporte multilingue se limita a ingles, chino y ruso segun la model card; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, agravado por la ausencia de evaluaciones publicas.
- Posibles sesgos derivados de los datos de entrenamiento, no documentados.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datasets utilizados.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente el rendimiento; se recomienda Q4_K_M o superior para produccion.
- El tag "unslop" sugiere un ajuste para reducir respuestas genericas, pero no hay documentacion tecnica que lo respalde.
- No se documentan capacidades multimodales ni modo de razonamiento explicito.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Variantes con imatrix: https://huggingface.co/mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-32B-Qwen2.5-Unslop-v1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24845085
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
