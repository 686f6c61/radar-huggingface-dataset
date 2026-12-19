# flintglass/Gemma-4-26B-A4B-PrismCloud-v3-GGUF

## Resumen

Gemma-4-26B-A4B-PrismCloud-v3-GGUF es la cuantizacion Q4_K_M en formato GGUF del modelo flintglass/Gemma-4-26B-A4B-PrismCloud-v3, un ajuste fino de google/gemma-4-26b-a4b-it orientado a la generacion y validacion de artefactos de infraestructura como codigo, configuracion y politicas. Lo publica el usuario flintglass y esta pensado para ejecutarse en local con Ollama, llama.cpp o LM Studio, sin depender de APIs externas.

El modelo cubre 14 dominios tecnicos de DevOps y cloud-native: GitHub Actions, Kubernetes, Dockerfiles multi-etapa, Terraform (HCL2), protobuf/gRPC, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Docker Compose, Ansible, GitLab CI y OPA/Rego. Su propuesta diferencial es la verificacion ejecutiva ("execution-verified"): los datos de entrenamiento se construyeron con compiladores y linters reales (cfn-lint, ansible-core, promql-parser, libpg_query, crossplane AST, etc.) para validar las salidas.

Con 25.233.142.046 parametros totales y una arquitectura MoE con 4B activos (segun el sufijo A4B), el modelo reporta una mejora agregada de +47,24 puntos en la metrica All-Pass@1 sobre el modelo base, pasando de 43,21% a 90,45% en un conjunto de 1.120 casos. El repositorio GGUF ocupa 16,8 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de google/gemma-4-26b-a4b-it) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | 4B (segun el sufijo A4B del nombre; no detallado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-4-26b-a4b-it, una arquitectura Mixture-of-Experts con aproximadamente 25.200 millones de parametros totales y 4.000 millones activos por token. La model card no detalla la configuracion interna (numero de expertos, capas, atencion) ni la longitud de contexto nativa.

El ajuste se realizo sobre 14 corpus propietarios del autor, uno por dominio: PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus y PrismOPA-Hard-Corpus. La caracteristica tecnica principal es la verificacion ejecutiva: las respuestas se validan con compiladores, linters y parsers reales de cada dominio (cfn-lint de AWS Labs, ansible-core de Red Hat, promql-parser en Rust, libpg_query PG17, crossplane AST de NGINX Inc., protoc Proto3, esquemas Draft-07/Draft 2020-12, OPA v1.0.1, etc.). La cuantizacion Q4_K_M se aplico tras fusionar el modelo en BF16. No se especifica en la informacion disponible si hubo RLHF, DPO u otras etapas de alineacion, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de YAML de Kubernetes multi-documento con validacion estructural.
- Generacion de pipelines de GitHub Actions y GitLab CI (incluyendo DAGs).
- Generacion de Dockerfiles multi-etapa y ficheros docker-compose conformes al Compose Spec Draft 2020-12.
- Terraform HCL2 para AWS, GCP y Azure.
- Definiciones protobuf Proto3 y servicios gRPC.
- Consultas SQL para PostgreSQL 17 con Row Level Security (RLS).
- Politicas CEL (Google Common Expression Language) y Rego v1 para OPA.
- Consultas PromQL para sistemas de metricas tipo TSDB.
- Configuraciones de NGINX validadas con el AST de crossplane.
- Plantillas AWS CloudFormation validadas con cfn-lint.
- Playbooks de Ansible validados con ansible-core.
- Soporte conversacional (tag "conversational") y compatible con endpoints.
- Capacidad de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de manifiestos de Kubernetes en pipelines de GitOps: el modelo produce YAML multi-documento validado estructuralmente (98,75% All-Pass@1 en el benchmark PrismK8s), reduciendo errores de sintaxis y de campos obligatorios antes de llegar al cluster.
- Revision automatica de pull requests de infraestructura: integrado en un bot de CI que revisa cambios en Terraform, CloudFormation o Ansible y propone correcciones basadas en los linters reales usados durante el entrenamiento.
- Migracion entre proveedores cloud: el modelo puede traducir recursos entre Terraform HCL2, CloudFormation y manifiestos de Kubernetes manteniendo la semantica de red, IAM y almacenamiento.
- Generacion de playbooks de Ansible para aprovisionamiento: util en equipos que mantienen infraestructura on-premise con ansible-core y necesitan plantillas correctas sin depender de un LLM en la nube.
- Autoria de politicas de seguridad: generacion de reglas OPA/Rego v1 y expresiones CEL para control de acceso, validacion de admision en Kubernetes o autorizacion en gateways.
- Construccion de dashboards y alertas SRE: el modelo genera consultas PromQL correctas sintacticamente (81,25% en PrismPromQL) para paneles de Grafana y reglas de alerta.
- Configuracion de proxies y balanceadores NGINX: generacion de bloques server/location/upstream validados con el parser de crossplane (100% en PrismNginx).
- Diseno de esquemas de datos y migraciones PostgreSQL: generacion de DDL con RLS y politicas de acceso, util en revisiones de cambios de base de datos.
- Definicion de APIs gRPC: generacion de ficheros .proto compatibles con protoc y stubs de servicio, util en equipos que disenan contratos entre microservicios.

## Benchmarks y rendimiento

Resultados publicados en la model card (n = 80 por dominio, n = 1.120 agregado, evaluacion All-Pass@1 con verificacion ejecutiva):

| Dominio | Base google/gemma-4-26b-a4b-it | PrismCloud-v3 | Ganancia | Mejor frontier zero-shot (n=500) |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 43,75% | 90,00% | +46,25 pts | no disponible |
| PrismK8s (Kubernetes) | 25,00% | 98,75% | +73,75 pts | no disponible |
| PrismDocker (Dockerfiles) | 95,00% | 93,75% | -1,25 pts | no disponible |
| PrismTerraform (HCL2) | 46,25% | 72,50% | +26,25 pts | GPT-OSS-120B (87,60%) |
| PrismProto (Proto3 + gRPC) | 35,00% | 90,00% | +55,00 pts | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (PG17 + RLS) | 100,00% | 98,75% | -1,25 pts | Gemma-4-31B-IT (99,80%) |
| PrismCEL (CEL) | 45,00% | 95,00% | +50,00 pts | Qwen3.8-27B (90,00%) |
| PrismPromQL (PromQL) | 13,75% | 81,25% | +67,50 pts | Gemma-4-31B-IT (68,00%) |
| PrismNginx (NGINX) | 6,25% | 100,00% | +93,75 pts | Qwen3.8-27B (89,20%) |
| PrismCFN (CloudFormation) | 10,00% | 100,00% | +90,00 pts | DeepSeek-V3.2 (49,60%) |
| PrismCompose (Compose) | 57,50% | 92,50% | +35,00 pts | DeepSeek-V3.2 (100,00%) |
| PrismAnsible (Ansible) | 51,25% | 83,75% | +32,50 pts | Gemma-4-31B-IT (77,60%) |
| PrismGitLabCI (GitLab CI) | 61,25% | 100,00% | +38,75 pts | DeepSeek-V3.2 (88,20%) |
| PrismOPA (Rego v1) | 15,00% | 70,00% | +55,00 pts | Gemma-4-31B-IT (50,60%) |
| Macro 14 dominios | 43,21% | 90,45% | +47,24 pts | — |

Observaciones: en dos dominios (Docker y PostgreSQL) el modelo base ya rendia muy alto y el ajuste produce una ligera regresion (-1,25 pts). En Terraform el modelo queda por debajo de GPT-OSS-120B (72,50% frente a 87,60%) y en OPA por debajo de Gemma-4-31B-IT (70% frente a 50,60% del modelo base, pero el frontier reportado es 50,60%, inferior al ajustado). En Compose, DeepSeek-V3.2 alcanza 100% frente al 92,50% del modelo ajustado.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M: aproximadamente 14-16 GB considerando 25.200 millones de parametros a ~4 bits mas overhead de contexto y KV cache.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) para ejecucion comoda; A100 40/80 GB y H100 para despliegues con contexto largo o mayor concurrencia.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, RTX 5080/5090). En GPUs de 12 GB requeriria cuantizaciones mas agresivas no publicadas en este repo.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v3-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ... -hff Gemma-4-26B-A4B-PrismCloud-v3-Q4_K_M.gguf`), LM Studio. vLLM y TGI no soportan GGUF de forma nativa en todas las versiones; seria necesario usar el checkpoint BF16 base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento 14 dominios (All-Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismCloud-v3-GGUF | 25.233.142.046 totales / 4B activos | no disponible | 90,45% macro (n=1.120) | Apache-2.0 | GGUF en HF |
| google/gemma-4-26b-a4b-it (base) | 25.233.142.046 totales / 4B activos | no disponible | 43,21% macro (n=1.120) | Apache-2.0 | HF |
| Gemma-4-31B-IT (referencia frontier) | no disponible | no disponible | Mejor en Postgres (99,80%), PromQL (68%), Ansible (77,60%), OPA (50,60%) | no disponible | no disponible |
| DeepSeek-V3.2 (referencia frontier) | no disponible | no disponible | Mejor en Proto (86,60%), CFN (49,60%), Compose (100%), GitLab CI (88,20%) | no disponible | no disponible |
| Qwen3.8-27B (referencia frontier) | no disponible | no disponible | Mejor en CEL (90%), NGINX (89,20%) | no disponible | no disponible |
| GPT-OSS-120B (referencia frontier) | no disponible | no disponible | Mejor en Terraform (87,60%) | no disponible | no disponible |

Nota: las cifras frontier corresponden a evaluaciones zero-shot con n=500 reportadas por el autor del modelo; no se dispone de detalles sobre prompts, versiones o configuracion de inferencia.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles (language: en); el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea inferior.
- El ajuste es especifico de dominios DevOps/IaC; en tareas generales (razonamiento abierto, matematicas, codigo no relacionado con infraestructura) el modelo no muestra mejoras y podria degradar respecto al base.
- Regresion ligera en Dockerfiles (-1,25 pts) y PostgreSQL (-1,25 pts) frente al modelo base; en Terraform el resultado (72,50%) queda por debajo de GPT-OSS-120B (87,60%).
- Riesgo de alucinacion en APIs, campos y flags no presentes en los corpus de entrenamiento; la validacion con linters es una recomendacion operativa, no una garantia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso en produccion.
- La model card no documenta la longitud de contexto, la composicion exacta de los corpus, el numero de tokens de entrenamiento ni detalles de alineacion (RLHF/DPO).
- Aunque la licencia declarada es Apache-2.0, el modelo deriva de google/gemma-4-26b-a4b-it; conviene revisar los terminos de uso del modelo base antes de un despliegue comercial.
- Solo se publica la cuantizacion Q4_K_M; no hay variantes Q5, Q8 ni BF16 en este repositorio, lo que limita el ajuste de calidad frente a VRAM.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v3-GGUF
- Modelo base (BF16): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v3
- Corpus de entrenamiento (14 datasets): flintglass/PrismGHA-Hard-Corpus, flintglass/PrismK8s-Hard-Corpus, flintglass/PrismDocker-Hard-Corpus, flintglass/PrismTerraform-Hard-Corpus, flintglass/PrismProto-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus, flintglass/PrismCEL-Hard-Corpus, flintglass/PrismPromQL-Hard-Corpus, flintglass/PrismNginx-Hard-Corpus, flintglass/PrismCFN-Hard-Corpus, flintglass/PrismCompose-Hard-Corpus, flintglass/PrismAnsible-Hard-Corpus, flintglass/PrismGitLabCI-Hard-Corpus, flintglass/PrismOPA-Hard-Corpus (todos bajo https://huggingface.co/datasets/flintglass/)
- Modelo base original de Google: google/gemma-4-26b-a4b-it (no se proporciona URL directa en la informacion disponible)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
