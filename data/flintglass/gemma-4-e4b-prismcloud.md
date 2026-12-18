# flintglass/Gemma-4-E4B-PrismCloud

## Resumen

Gemma-4-E4B-PrismCloud es un adaptador LoRA (PEFT) especializado en dominios de infraestructura cloud, DevOps, datos y politicas, desarrollado por flintglass sobre el modelo base `google/gemma-4-e4b-it`. Cubre ocho lenguajes y configuraciones independientes: GitHub Actions, Kubernetes YAML, Dockerfiles multi-etapa, Terraform HCL2, Proto3 con gRPC, PostgreSQL 16/17 con RLS, Google CEL y Prometheus PromQL. El adaptador se entrena sobre 12.000 tareas sinteticas verificadas por ejecucion real (compiladores y motores como `protoc`, `pglast`, `celpy`, `promql-parser` o `python-hcl2`).

La propuesta es relevante porque permite disponer de un unico modelo local con licencia Apache-2.0 que cubre buena parte del stack de SRE y plataforma, con mejoras sustanciales frente al modelo base en tareas de validacion por compilador. El adaptador ocupa 0,6 GB en el repositorio y se distribuye en formato safetensors con PEFT, ademas de una variante GGUF publicada en un repositorio separado para Ollama, llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre `google/gemma-4-e4b-it` |
| Parametros totales | No disponible (no se detalla el tamano del adaptador ni del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; existe variante GGUF publicada por el autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado sobre el modelo base `google/gemma-4-e4b-it`. La arquitectura subyacente es un transformer causal de la familia Gemma 4 en su variante E4B, aunque la model card no detalla el numero de capas, dimensiones ni mecanismos de atencion. El adaptador se distribuye como un repositorio PEFT de 0,6 GB con pesos en safetensors.

El entrenamiento se realizo sobre 12.000 tareas sinteticas con verificacion por ejecucion, procedentes de ocho corpus Apache-2.0 del propio autor: PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus y PrismPromQL-Hard-Corpus. Los splits de entrenamiento y evaluacion son estrictamente disjuntos. No se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales. La verificacion se realizo con compiladores y motores reales: `pyyaml` y validadores de K8s/GHA, AST de Dockerfile, `python-hcl2`, `protoc` de Google, `libpg_query`/`pglast`, `celpy` de Google y `promql-parser` en Rust con TSDB de cuatro snapshots.

## Capacidades

- Generacion de configuracion de GitHub Actions (workflows YAML) con verificacion por parser.
- Generacion de manifiestos Kubernetes multi-documento YAML.
- Generacion de Dockerfiles multi-etapa.
- Generacion de Terraform HCL2 para AWS, GCP y Azure.
- Generacion de definiciones Proto3 y servicios gRPC.
- Generacion de SQL para PostgreSQL 16/17, incluida Row Level Security.
- Generacion de politicas en Google CEL (Common Expression Language).
- Generacion de consultas PromQL para Prometheus.
- Capacidad de razonamiento y generacion de codigo heredada del modelo base Gemma 4 E4B IT.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de pipelines de CI/CD en GitHub Actions: el modelo produce workflows YAML verificables por parser, util para equipos que necesitan plantillas de CI repetibles y correctas sintacticamente.
- Provisionamiento de infraestructura como codigo en Terraform: genera modulos HCL2 para AWS, GCP o Azure, con una mejora de +22,5 puntos frente al modelo base en el benchmark PrismTerraform.
- Definicion de APIs gRPC: produce archivos Proto3 coherentes con `protoc`, con una mejora de +84 puntos frente al modelo base, lo que lo hace adecuado para scaffolding de servicios.
- Politicas de autorizacion en Google CEL: genera expresiones CEL para control de acceso y reglas de negocio, con +49,5 puntos de mejora frente al base.
- Observabilidad y alertado: genera consultas PromQL para Prometheus con +67 puntos de mejora frente al base, util para definir alertas y dashboards.
- Diseno de esquemas y politicas en PostgreSQL: genera DDL con Row Level Security para PostgreSQL 16/17, aunque el modelo base ya obtenia 100% en este dominio y el adaptador lo reduce a 96%.
- Manifiestos de Kubernetes multi-documento: el adaptador alcanza 99,5% en PrismK8s, adecuado para generar despliegues, servicios e ingress con validacion previa.
- Asistencia local en entornos sin acceso a la nube: al distribuirse como GGUF, puede desplegarse con Ollama o llama.cpp en estaciones de trabajo de desarrolladores para generar y revisar configuracion sin enviar datos a terceros.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `hard_test` con `n=200` por dominio y `n=1.600` en total, a `temperature=0.0`, evaluados con compiladores y motores reales.

| Dominio (oraculo de verificacion) | Base `google/gemma-4-e4b-it` | Gemma-4-E4B-PrismCloud | Ganancia |
|---|---:|---:|---:|
| PrismGHA (GitHub Actions) | 49,00% | 86,00% | +37,00 pts |
| PrismK8s (Kubernetes YAML) | 79,00% | 99,50% | +20,50 pts |
| PrismDocker (Dockerfiles multi-etapa) | 93,00% | 92,50% | -0,50 pts |
| PrismTerraform (HCL2) | 39,00% | 61,50% | +22,50 pts |
| PrismProto (Proto3 + gRPC) | 4,00% | 88,00% | +84,00 pts |
| PrismPostgres (PG17 + RLS) | 100,00% | 96,00% | -4,00 pts |
| PrismCEL (politicas CEL) | 36,50% | 86,00% | +49,50 pts |
| PrismPromQL (PromQL + TSDB) | 18,00% | 85,00% | +67,00 pts |
| Media macro 8 dominios | 52,31% | 86,81% | +34,50 pts |

Referencias frontier zero-shot mencionadas por el autor (n=500): GPT-OSS-120B obtiene 87,60% en PrismTerraform; DeepSeek-V3.2 obtiene 86,60% en PrismProto; Gemma-4-31B-IT obtiene 99,80% en PrismPostgres y 68,00% en PrismPromQL; Qwen3.8-27B obtiene 90,00% en PrismCEL.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al tratarse de un adaptador LoRA sobre Gemma-4-E4B, el requisito dominante es el del modelo base, no el del adaptador (0,6 GB en disco).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la model card. Existe una variante GGUF que sugiere despliegue en entornos con recursos limitados, pero no se detallan tamanos ni cuantizaciones concretas.
- Opciones de despliegue: PEFT + `transformers` (mostrado en la model card), y GGUF mediante Ollama, llama.cpp o LM Studio a traves del repositorio `flintglass/Gemma-4-E4B-PrismCloud-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismCloud | LoRA sobre Gemma-4-E4B | No disponible | Media macro 86,81% en 8 dominios | Apache-2.0 | Hugging Face (PEFT + GGUF) |
| `google/gemma-4-e4b-it` (base) | Modelo completo | No disponible | Media macro 52,31% en los mismos dominios | No disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | Modelo completo de mayor tamano | No disponible | 99,80% en PrismPostgres, 68,00% en PrismPromQL | No disponible en la informacion | Hugging Face |
| DeepSeek-V3.2 | Modelo frontier | No disponible | 86,60% en PrismProto | No disponible en la informacion | No disponible |
| Qwen3.8-27B | Modelo frontier | No disponible | 90,00% en PrismCEL | No disponible en la informacion | No disponible |

La comparativa se limita a los datos publicados por el autor en la model card. No se dispone de informacion sobre contextos, parametros exactos ni licencias de los modelos frontier citados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card. Al estar entrenado solo con datos sinteticos, puede presentar sesgos derivados de la distribucion de los corpus.
- Riesgo de alucinacion: los datos de entrenamiento son 100% sinteticos, por lo que el modelo puede generar configuraciones plausibles pero incorrectas fuera de los patrones vistos. El autor recomienda validar los artefactos en staging/CI antes de llevarlos a produccion.
- Limitaciones de contexto e idioma: solo ingles. La longitud de contexto no se especifica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-e4b-it` tiene su propia licencia que debe verificarse por separado.
- Caveats de produccion: el adaptador degrada ligeramente el rendimiento en dos dominios respecto al base (Docker -0,5 pts y PostgreSQL -4,0 pts); para esos casos puede ser preferible usar el modelo base sin adaptador o combinarlo con validacion adicional. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud
- Variante GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud-GGUF
- Modelo base: google/gemma-4-e4b-it (referenciado en la model card)
- Corpus de entrenamiento: flintglass/PrismGHA-Hard-Corpus, flintglass/PrismK8s-Hard-Corpus, flintglass/PrismDocker-Hard-Corpus, flintglass/PrismTerraform-Hard-Corpus, flintglass/PrismProto-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus, flintglass/PrismCEL-Hard-Corpus, flintglass/PrismPromQL-Hard-Corpus (todos en Hugging Face bajo el autor flintglass)
- Paper, blog o demo: no disponibles en la informacion proporcionada
