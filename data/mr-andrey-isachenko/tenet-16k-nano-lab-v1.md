# mr-andrey-isachenko/Tenet-16K-Nano-Lab-v1

## Resumen

Tenet-16K-Nano-Lab-v1 es un checkpoint de referencia publicado por el desarrollador independiente mr-andrey-isachenko dentro del proyecto Tenet Lab (originalmente Small Model Lab, con CLI `sml`). Se trata de un modelo de lenguaje de tipo decoder transformer compatible con la arquitectura Llama/Qwen, derivado de Qwen2.5-3B-Instruct, con una ventana de contexto ampliada a 16K tokens y orientado a tareas de razonamiento sobre incidentes en pipelines de datos, uso de herramientas y generacion de SQL sobre DuckDB.

El modelo forma parte de una familia mas amplia (Tenet-3B, Tenet-8B y Tenet-12B, basados respectivamente en Qwen2.5-3B-Instruct, Llama-3.1-8B-Instruct y Mistral-Nemo-Instruct-2407) y se apoya en tecnicas propias del autor: cirugia de subespacios bi-proyectada (`Lancet`), RL con recompensas verificables (`Tenet`) mediante GRPO y un entorno de herramientas con estado (`StatefulToolEnv`). El checkpoint publicado en este repositorio es el "reference mini-checkpoint" (`sml-nano`) pensado para pruebas de humo reproducibles y compatibilidad con `transformers`.

Es relevante ahora porque propone un enfoque de modelos pequenos (3B) especializados en razonamiento operativo verificable, con cuantizacion FP8 segura y sin degradacion del razonamiento, un area donde la mayoria de las alternativas open source prioriza escala bruta sobre eficiencia y control del "slop" (respuestas vacias o rechazos falsos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder compatible con Llama/Qwen (RMSNorm, RoPE, GQA, SwiGLU, KV-cache) |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct); metadatos del Hub indican 16.384 parametros de pesos completos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K tokens (segun el nombre del modelo) |
| Tipos de cuantizacion | FP8 (mencionado como "FP8-safe"); no se detallan otros formatos en la informacion disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `lancet_basis.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer moderno compatible con Llama/Qwen, con normalizacion RMSNorm, embeddings rotatorios (RoPE), atencion con query grouping (GQA), activacion SwiGLU, enmascaramiento causal intra-documento y soporte de KV-cache. El proyecto incluye kernels personalizados `@triton.jit` fusionados para RMSNorm, SwiGLU y entropia cruzada por chunks, validados contra los logits de GPT-2 (124M) con una diferencia inferior a 1e-4.

El entrenamiento combina varias fases: preentrenamiento en `FineWeb-Edu` con 4.000 millones de tokens y un tokenizador BPE de 32K, seguido de una rama de cooldown de 1.500 millones de tokens (optimo Chinchilla); adaptacion y destilacion sobre pesos abiertos de 1.5B a 3B; y RL multi-turno con GRPO sobre un entorno de herramientas con estado (`StatefulToolEnv`) construido sobre dbt Core, DuckDB y sqlglot, con inyeccion de fallos contrafactuales multi-semilla y una rubrica multiplicativa (`R_total = R_outcome · R_evidence · R_process`). Destacan como innovaciones la cirugia de subespacios `Lancet` (con archivo `lancet_recipe.json` y `lancet_basis.safetensors`) y la fusion TIES con cirugia de shards en streaming, con diferencias maximas absolutas de 7,45e-9 y 0,0 respectivamente.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento sobre incidentes en pipelines de datos (product_bug, data_pipeline_artifact, mix_shift y confounders).
- Generacion y depuracion de SQL sobre DuckDB.
- Uso de herramientas (tool calling) en entornos multi-turno con estado.
- Razonamiento multi-paso orientado a agentes.
- RL con recompensas verificables (GRPO) para reducir rechazos falsos y respuestas vacias.
- Cuantizacion FP8 sin degradacion del razonamiento (segun el autor).
- Capacidades multilingues: limitadas al ingles.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Diagnostico de incidentes en pipelines de datos: el modelo puede recibir trazas, logs y esquemas de tablas y razonar sobre la causa raiz (bug de producto, artefacto de pipeline o cambio de distribucion) usando su contexto de 16K tokens para incluir multiples fuentes de evidencia en una sola pasada.
- Generacion de SQL sobre DuckDB en produccion: dado un esquema y una pregunta de negocio, el modelo produce consultas SQL verificables, adecuado por su entrenamiento especifico con dbt Core y sqlglot.
- Agente de soporte a operaciones (SRE/DataOps): integrado en un bucle de tool calling, puede consultar metricas, ejecutar consultas de diagnostico y proponer remediaciones paso a paso.
- Automatizacion de revision de calidad de datos: el modelo puede evaluar reglas de validacion y explicar desviaciones, apoyandose en su rubrica de proceso y evidencia.
- Asistente de documentacion tecnica interna: con contexto de 16K puede resumir runbooks, postmortems y esquemas de bases de datos en una sola ventana.
- Prototipado rapido en entornos con GPU limitada: su tamano de 3B permite desplegarlo en GPUs de consumo para experimentar con agentes de datos antes de escalar a modelos mayores de la familia Tenet.
- Evaluacion comparativa de tecnicas de RL: util como checkpoint de referencia para reproducir experimentos de GRPO y cirugia Lancet en laboratorios de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6-7 GB para los pesos de 3B, mas overhead de KV-cache para 16K de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3-4 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con contexto completo; RTX 4090, RTX 3090 o RTX A6000 para desarrollo.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 y superiores, especialmente con cuantizacion.
- Opciones de despliegue: `transformers`, Text Generation Inference (TGI, etiqueta `text-generation-inference`), vLLM, llama.cpp y Ollama (previa conversion a GGUF, no incluida en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-16K-Nano-Lab-v1 | 3B | 16K | Apache 2.0 | Especializado en razonamiento de incidentes y SQL; solo ingles |
| Qwen2.5-3B-Instruct | 3B | 32K (segun modelo base) | Apache 2.0 | Modelo base; capacidades generales y multilingues |
| Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community License | Mayor escala y contexto, licencia con restricciones de uso |
| Mistral-Nemo-Instruct-2407 | 12B | 128K | Apache 2.0 | Mayor capacidad general, requiere mas VRAM |

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Al estar especializado en dominios de datos e incidentes, su rendimiento en tareas generales puede ser inferior al de su modelo base Qwen2.5-3B-Instruct.
- Riesgo de alucinacion en la generacion de SQL y en el razonamiento sobre esquemas no vistos durante el entrenamiento.
- La model card contiene enlaces promocionales y de pago (AppSec Pro Pack, creditos Foundry) que no deben interpretarse como parte tecnica del modelo.
- El repositorio ocupa 0.0 GB segun los metadatos del Hub, lo que sugiere que el checkpoint completo puede no estar incluido o que los pesos son de referencia; conviene verificar antes de desplegar.
- La etiqueta de parametros del Hub (16.384) es inconsistente con el tamano real del modelo base (3B); tratarla como metadato no fiable.
- No se han publicado resultados de benchmarks independientes que validen las afirmaciones del autor.
- Aunque la licencia es Apache 2.0, el modelo base Qwen2.5-3B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-16K-Nano-Lab-v1
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Tenet-3B: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Tenet-8B: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Tenet-12B: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
