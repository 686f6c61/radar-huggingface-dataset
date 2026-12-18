# flintglass/PrismCloud-9B

## Resumen

PrismCloud-9B es un adaptador LoRA (PEFT) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-9B, especializado en ocho dominios de infraestructura cloud, DevOps, datos y politicas: GitHub Actions, Kubernetes YAML, Dockerfiles multi-stage, Terraform HCL2, Proto3 con gRPC, PostgreSQL 16/17 con RLS, Google CEL y Prometheus PromQL. El adaptador se entrena sobre 12.000 tareas sinteticas verificadas por ejecucion y distribuidas en ocho corpus propios (uno por dominio), todos bajo licencia Apache-2.0.

El modelo resuelve un problema concreto: los LLM generalistas fallan de forma sistematica al generar artefactos de infraestructura que deben compilar o pasar validadores reales (por ejemplo, `protoc`, `libpg_query`, `promql-parser` o `python-hcl2`). PrismCloud-9B eleva la tasa de exito macro en los ocho dominios del 58,81% del modelo base al 90,00%, con un incremento de 31,19 puntos porcentuales medido sobre 1.600 tareas held-out.

Su relevancia practica radica en que ofrece cobertura multi-dominio en un unico adaptador de ~0,5 GB que se puede cargar sobre el modelo base en local, con licencia Apache-2.0 y sin dependencia de APIs externas. Existe ademas una version empaquetada en GGUF para Ollama, llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (adaptador de ~0,5 GB; el modelo base Qwen3.5-9B tiene 9.000 millones de parametros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; la version GGUF de PrismCloud-9B-GGUF ofrece cuantizaciones para llama.cpp/Ollama (niveles no especificados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio PrismCloud-9B-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante PEFT sobre el checkpoint Qwen/Qwen3.5-9B. No se publican detalles sobre rango LoRA, modulos objetivo, hiperparametros de entrenamiento ni numero exacto de tokens vistos. La informacion disponible indica que el entrenamiento se realizo sobre 12.000 tareas sinteticas verificadas por ejecucion, repartidas en ocho corpus (PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL y PrismPromQL), con separacion estricta entre `train` y `validation`/`hard_test`.

La innovacion tecnica principal es el uso de oraculos de ejecucion reales para filtrar y validar los datos de entrenamiento y evaluacion: `pyyaml` con validadores de Kubernetes y GitHub Actions, AST de Dockerfiles, `python-hcl2` para Terraform, `protoc` de Google para Proto3, `libpg_query`/`pglast` para PostgreSQL, `celpy` para CEL y `promql-parser` en Rust junto a un TSDB de cuatro snapshots para PromQL. Todas las evaluaciones se realizan a `temperature=0.0`. No se documenta si hubo RLHF, DPO u otras fases de alineacion.

## Capacidades

- Generacion de YAML de GitHub Actions validado por parser y esquema.
- Generacion de manifiestos multi-documento de Kubernetes YAML.
- Generacion de Dockerfiles multi-stage con AST valido.
- Generacion de Terraform HCL2 para AWS, GCP y Azure, validado con `python-hcl2`.
- Generacion de definiciones Proto3 y servicios gRPC que compilan con `protoc`.
- Generacion de SQL para PostgreSQL 16/17, incluidas politicas de Row-Level Security, validado con `libpg_query`.
- Generacion de politicas en Google CEL (casos de 12 condiciones).
- Generacion de consultas PromQL validas contra `promql-parser` y un TSDB de cuatro snapshots.
- Capacidad multilingue limitada al ingles (`en`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Generacion asistida de pipelines de CI/CD: el modelo produce YAML de GitHub Actions que pasa validacion de esquema y parser, adecuado para autocompletar o revisar workflows en repositorios con muchos jobs.
- Plantillas de despliegue en Kubernetes: genera manifiestos multi-documento (Deployment, Service, ConfigMap, HPA) que se pueden aplicar directamente en staging tras revision, con una tasa de exito del 100% en el benchmark PrismK8s.
- Definicion de APIs gRPC: redacta archivos `.proto` con mensajes y servicios que compilan con `protoc`, util para prototipar contratos entre microservicios.
- Infraestructura como codigo multi-cloud: genera modulos Terraform HCL2 para AWS, GCP y Azure, util en equipos que mantienen plantillas reutilizables y necesitan variantes por proveedor.
- Politicas de autorizacion en bases de datos: produce sentencias SQL de PostgreSQL 16/17 con RLS, adecuado para revision de politicas de acceso multi-tenant antes de aplicarlas.
- Politicas de control de acceso y reglas de negocio en CEL: genera expresiones CEL para gateways y sistemas de autorizacion (por ejemplo, Envoy o IAP) que se validan con `celpy`.
- Alertas y dashboards de observabilidad: genera consultas PromQL validas contra `promql-parser`, util para construir reglas de alerta y paneles reproducibles.
- Contenerizacion de aplicaciones: produce Dockerfiles multi-stage correctos sintacticamente, util en pipelines de migracion de aplicaciones legacy a contenedores.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.600 tareas held-out `hard_test` (200 por dominio), evaluadas con oraculos de ejecucion reales a `temperature=0.0`:

| Dominio y oraculo de verificacion | Base Qwen/Qwen3.5-9B | PrismCloud-9B | Ganancia | Mejor frontier zero-shot (n=500) |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions CI/CD) | 68,00% | 90,50% | +22,50 pts | No disponible |
| PrismK8s (Kubernetes multi-doc YAML) | 83,00% | 100,00% | +17,00 pts | No disponible |
| PrismDocker (Dockerfiles multi-stage) | 97,50% | 100,00% | +2,50 pts | No disponible |
| PrismTerraform (AWS/GCP/Azure HCL2) | 60,00% | 77,00% | +17,00 pts | GPT-OSS-120B (87,60%) |
| PrismProto (protoc Proto3 + gRPC) | 9,50% | 87,50% | +78,00 pts | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (libpg_query PG17 + RLS) | 66,00% | 96,50% | +30,50 pts | Gemma-4-31B-IT (99,80%) |
| PrismCEL (Google CEL, 12 casos) | 58,00% | 86,50% | +28,50 pts | Qwen3.8-27B (90,00%) |
| PrismPromQL (promql-parser + TSDB) | 28,50% | 82,00% | +53,50 pts | Gemma-4-31B-IT (68,00%) |
| Media macro 8 dominios (n=1.600) | 58,81% | 90,00% | +31,19 pts | No disponible |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa ~0,5 GB en disco; el modelo base Qwen/Qwen3.5-9B debe cargarse aparte en `bfloat16` (aproximadamente 18 GB de VRAM) o cuantizado.
- Para inferencia en `bfloat16` se recomienda una GPU con al menos 24 GB de VRAM (RTX 4090, A10, L4, A100 40/80 GB, H100).
- Con cuantizacion de 4 bits el modelo base cabe en GPUs consumer de 8-12 GB (RTX 3070/3080/4070), aunque no se publican cifras especificas de VRAM para el adaptador.
- La version `flintglass/PrismCloud-9B-GGUF` permite despliegue en CPU o GPU mediante Ollama, llama.cpp y LM Studio.
- Para despliegue con el adaptador PEFT se usa `transformers` + `peft`; para servidores de alto throughput se puede fusionar el adaptador y servir con vLLM o TGI (no documentado por el autor).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en estos 8 dominios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCloud-9B (adaptador sobre Qwen3.5-9B) | 9B base + LoRA | No disponible | 90,00% macro (8 dominios) | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | 58,81% macro (8 dominios) | No disponible en la informacion | Hugging Face |
| GPT-OSS-120B (zero-shot) | 120B | No disponible | 87,60% en PrismTerraform | No disponible en la informacion | No disponible |
| DeepSeek-V3.2 (zero-shot) | No disponible | No disponible | 86,60% en PrismProto | No disponible en la informacion | No disponible |
| Gemma-4-31B-IT (zero-shot) | 31B | No disponible | 99,80% en PrismPostgres; 68,00% en PrismPromQL | No disponible en la informacion | No disponible |
| Qwen3.8-27B (zero-shot) | 27B | No disponible | 90,00% en PrismCEL | No disponible en la informacion | No disponible |

La comparativa muestra que PrismCloud-9B supera en PrismProto y PrismPromQL a modelos frontier mucho mayores en regimen zero-shot, y queda por debajo en PrismTerraform, PrismPostgres y PrismCEL frente a esos modelos.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos generados por el autor; el rendimiento en infraestructura real puede diferir del reportado en los benchmarks.
- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- La longitud de contexto no esta documentada y depende del modelo base Qwen3.5-9B.
- El adaptador se distribuye como PEFT LoRA; requiere cargar el modelo base por separado y no es un checkpoint autonomo.
- Los benchmarks se evaluaron a `temperature=0.0`; el comportamiento con muestreo puede degradarse.
- El autor recomienda validar los artefactos generados (IaC, SQL, politicas, observabilidad) en staging o CI antes de desplegarlos en produccion.
- Riesgo de alucinacion en APIs, campos o versiones de proveedor no presentes en los corpus de entrenamiento.
- Solo se han publicado tasas de exito en los ocho dominios especializados; no hay evaluaciones de capacidades generales del modelo tras el ajuste.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCloud-9B
- Version GGUF: https://huggingface.co/flintglass/PrismCloud-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus de entrenamiento (8 repositorios):
  - https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus
