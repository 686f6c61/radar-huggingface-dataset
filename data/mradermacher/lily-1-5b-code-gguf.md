# mradermacher/Lily-1.5B-Code-GGUF

## Resumen

Lily-1.5B-Code-GGUF es la distribucion en formato GGUF del modelo Lily-1.5B-Code, un modelo de lenguaje de 1.543.714.304 parametros construido sobre la arquitectura Qwen2 y especializado en generacion de codigo, analisis de datos, tool calling y razonamiento multi-turno orientado a agentes. El modelo original fue desarrollado por abhinav0231 y esta cuantizado por mradermacher, un autor habitual de cuantizaciones GGUF en Hugging Face.

El modelo resuelve el problema de disponer de un asistente de codigo y agentes ligero que pueda ejecutarse en hardware modesto, incluyendo GPUs de consumo, gracias a su reducido tamano. Su entrenamiento combina SFT sobre el dataset FineEnvs/SmolDataEnvs-sft con tecnicas de aprendizaje por refuerzo (GRPO y RLVR mediante la libreria TRL), lo que sugiere un enfasis en tareas verificables y entornos interactivos.

Es relevante ahora porque ofrece una alternativa compacta (menos de 1 GB en cuantizacion Q4_K_S) para pipelines de agentes y asistentes de codigo en local, con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales. La ficha se centra en la version GGUF, que es la que se distribuye en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo original en safetensors/transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, mecanismos de atencion con query-key normalization y activaciones SwiGLU. El tag `qwen2` y la pertenencia a la familia Qwen2 indican compatibilidad con el ecosistema transformers y con las implementaciones de inferencia que soportan dicha arquitectura (llama.cpp, vLLM, etc.).

El entrenamiento del modelo original combina varias fases: SFT sobre el dataset FineEnvs/SmolDataEnvs-sft, seguido de aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards), usando la libreria TRL. Los tags `code`, `data-analysis`, `tool-calling`, `multi-turn` y `agent` indican que el entrenamiento se oriento a entornos interactivos y tareas de codigo verificables. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset. La cuantizacion GGUF fue realizada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`.

## Capacidades

- Generacion de texto y codigo en ingles, con especializacion en tareas de programacion.
- Analisis de datos (tag `data-analysis`), orientado a manipular y razonar sobre datos estructurados.
- Tool calling / function calling, segun los tags del modelo.
- Razonamiento multi-turno y soporte para agentes (tags `multi-turn` y `agent`).
- Entrenamiento con RLVR, lo que sugiere capacidad para tareas con recompensas verificables (por ejemplo, tests de codigo).
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y completar codigo en ingles ejecutandose en una GPU de consumo gracias a su tamano de 1,5B parametros y cuantizaciones de ~1 GB.
- Agente de automatizacion con tool calling: puede integrarse en pipelines que requieran llamadas a funciones externas (APIs, ejecucion de comandos) en flujos multi-turno.
- Analisis de datos asistido: util para generar scripts de manipulacion de datos (pandas, SQL) a partir de descripciones en lenguaje natural.
- Entornos de evaluacion y prototipado: su naturaleza ligera permite desplegarlo en CI/CD para validar agentes de codigo sin coste elevado de GPU.
- Educacion y formacion: asistente de programacion en ingles para entornos con recursos limitados.
- Investigacion en RL para agentes: al estar entrenado con GRPO/RLVR, sirve como base para experimentos de refuerzo con recompensas verificables.
- Despliegue en dispositivos edge o portatiles sin GPU dedicada mediante llama.cpp con cuantizaciones Q4_K_S o Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_S/Q4_K_M, 1,7 GB con Q8_0 y 3,2 GB con f16 (pesos).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para el modelo original en safetensors), transformers, TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lily-1.5B-Code (este) | 1,54B | no disponible | Apache 2.0 | GGUF / safetensors | Especializado en codigo, agentes y tool calling; solo ingles |
| Qwen2.5-Coder-1.5B | 1,5B | 32K (tipico en la familia) | Apache 2.0 | safetensors / GGUF | Referencia de la familia Qwen2 para codigo; datos no verificados en esta busqueda |
| SmolLM2-1.7B | 1,7B | 8K (tipico) | Apache 2.0 | safetensors / GGUF | Modelo generalista ligero; datos no verificados en esta busqueda |

Nota: los datos de los modelos comparables no proceden de la informacion proporcionada y deben contrastarse antes de su uso.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades en castellano ni otros idiomas.
- Modelo de 1,5B parametros: capacidad de razonamiento y conocimiento limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion en generacion de codigo y en tool calling, especialmente en tareas complejas o fuera de distribucion.
- No se dispone de informacion sobre sesgos; al entrenarse en ingles, puede reflejar sesgos del corpus.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- No se han publicado benchmarks, por lo que el rendimiento real debe validarse en el caso de uso concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lily-1.5B-Code-GGUF
- Modelo base original: https://huggingface.co/abhinav0231/Lily-1.5B-Code
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Lily-1.5B-Code-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Lily-1.5B-Code-GGUF
- Dataset SFT: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-sft
- Dataset: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
