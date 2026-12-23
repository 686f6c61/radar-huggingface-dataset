# flintglass/PrismCloud-v4-9B-GGUF

## Resumen

PrismCloud-v4-9B-GGUF es la cuantizacion Q4_K_M en formato GGUF del modelo flintglass/PrismCloud-v4-9B, un modelo de 8.953.803.264 parametros (~9B) especializado en generacion y verificacion de artefactos de infraestructura cloud, DevOps e IaC. Lo desarrolla el usuario flintglass y esta pensado para ejecutarse en local con Ollama, llama.cpp o LM Studio. Su base es Qwen/Qwen3.5-9B, segun la model card, y se distribuye bajo licencia Apache-2.0.

El modelo cubre 15 dominios concretos: GitHub Actions, Kubernetes, Dockerfiles multi-stage, Terraform, protobuf/gRPC, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Docker Compose, Ansible, GitLab CI, OPA/Rego y Helm. La propuesta diferencial es que cada dominio se evalua contra un compilador o validador real (por ejemplo, cfn-lint, libpg_query, ansible-core o el parser de promql), lo que el autor denomina "execution-verified". Segun la model card, la macro media de 15 dominios pasa de 44,07% en el modelo base a 91,53% tras el ajuste, una mejora de 47,46 puntos.

Es relevante porque empaqueta en un solo modelo de ~9B capacidades que normalmente se reparten entre varios modelos o entre un LLM grande y herramientas externas, y lo hace en un GGUF Q4_K_M de unos 5,7 GB, apto para hardware de consumo. La informacion disponible es la de la model card y los metadatos del Hub; no hay pipeline declarado ni datos de contexto o arquitectura detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B, transformer segun la nomenclatura del base) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base no cuantizado) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni del ajuste. Se sabe que PrismCloud-v4-9B deriva de Qwen/Qwen3.5-9B y que la cuantizacion Q4_K_M se genero a partir de los pesos fusionados en BF16 ("BF16 merged before Q4_K_M"). No se indican numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF, DPO u otras tecnicas de alineacion.

El entrenamiento se apoya en 15 datasets propios del autor, uno por dominio: PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus, PrismOPA-Hard-Corpus y PrismHelm-Hard-Corpus. La innovacion declarada es la verificacion por ejecucion ("execution-verified"): las respuestas se validan contra compiladores o validadores reales de cada dominio (protoc, cfn-lint, libpg_query PG17, ansible-core, parser de promql en Rust, esquema Draft-07 de GitLab CI, OPA v1.0.1, Helm v3.16.4, etc.). No se detalla el metodo exacto de generacion de datos ni el proceso de verificacion.

## Capacidades

- Generacion de configuracion y codigo de infraestructura en 15 dominios: GitHub Actions, Kubernetes (YAML multi-documento), Dockerfiles multi-stage, Terraform (HCL2 para AWS/GCP/Azure), protobuf Proto3 y gRPC, PostgreSQL (consultas y RLS), CEL, PromQL, NGINX, CloudFormation, Docker Compose, Ansible, GitLab CI, OPA Rego v1 y Helm v3.
- Generacion de manifiestos y charts completos: bundles de Kubernetes, charts de Helm con tres entornos, pipelines de CI/CD con DAG.
- Politicas y reglas: politicas Rego v1 para OPA y expresiones CEL.
- Consultas y esquemas de base de datos: SQL para PostgreSQL 17 con row-level security.
- Monitorizacion: consultas PromQL orientadas a TSDB.
- Capacidad conversacional (tag `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de pipelines de CI/CD: el modelo produce flujos de GitHub Actions y GitLab CI validos contra los esquemas oficiales (Draft-07 y DAG en GitLab CI), con 86% y 100% de acierto respectivamente en la evaluacion del autor. Se usaria como generador de YAML en un flujo de trabajo de desarrollo o como asistente en el editor.
- Aprovisionamiento de infraestructura como codigo: genera HCL2 de Terraform para AWS, GCP y Azure (86% de acierto) y plantillas de CloudFormation validadas con cfn-lint (100%). Util para prototipar modulos y para revisiones automaticas en pull requests.
- Definicion de cargas en Kubernetes y Helm: produce manifiestos multi-documento de Kubernetes (99%) y charts de Helm v3 con tres entornos (83%), lo que permite generar o completar charts en repositorios de plataforma.
- Politicas de seguridad y cumplimiento: redacta politicas Rego v1 para OPA (71%) y expresiones CEL (89%), aplicables a control de acceso, admission control o validacion de configuracion.
- Contenerizacion de aplicaciones: genera Dockerfiles multi-stage (98%) y ficheros docker-compose conformes a la Compose Spec Draft 2020-12 (100%), util en tareas de migracion o estandarizacion de imagenes.
- Automatizacion de configuracion con Ansible: escribe playbooks validos contra ansible-core (100%), adecuado para generar roles y tareas repetitivas en entornos gestionados.
- Observabilidad y bases de datos: construye consultas PromQL (76%) y SQL de PostgreSQL 17 con RLS (97%), util para asistentes de monitorizacion y para revision de consultas.
- Proxy y APIs: genera configuraciones de NGINX (100%) y definiciones Proto3/gRPC (88%), aplicable a la generacion de contratos de API y configuracion de balanceadores.
- Asistente local de SRE/DevOps sin conexion: al ser un GGUF Q4_K_M de ~5,7 GB, puede desplegarse en estaciones de trabajo o portatiles para consultas sobre infraestructura sin enviar datos a la nube.

## Benchmarks y rendimiento

Resultados declarados en la model card (n = 1.500, 100 casos por dominio, pesos BF16 fusionados antes de la cuantizacion Q4_K_M). La columna "Top frontier zero-shot" corresponde a un modelo frontera no identificado por dominio, con n = 500.

| Dominio (compilador de verificacion) | Base Qwen/Qwen3.5-9B | PrismCloud-v4-9B | Ganancia | Top frontier zero-shot |
|---|---:|---:|---:|---:|
| PrismGHA (GitHub Actions) | 72,00% | 86,00% | +14,00 pts | no disponible |
| PrismK8s (Kubernetes multi-doc YAML) | 86,00% | 99,00% | +13,00 pts | no disponible |
| PrismDocker (Dockerfiles multi-stage) | 96,00% | 98,00% | +2,00 pts | no disponible |
| PrismTerraform (HCL2 AWS/GCP/Azure) | 64,00% | 86,00% | +22,00 pts | GPT-OSS-120B (87,60%) |
| PrismProto (protoc Proto3 + gRPC) | 7,00% | 88,00% | +81,00 pts | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (libpg_query PG17 + RLS) | 59,00% | 97,00% | +38,00 pts | Gemma-4-31B-IT (99,80%) |
| PrismCEL (Google CEL, 12 casos) | 57,00% | 89,00% | +32,00 pts | Qwen3.8-27B (90,00%) |
| PrismPromQL (promql-parser Rust + TSDB) | 29,00% | 76,00% | +47,00 pts | Gemma-4-31B-IT (68,00%) |
| PrismNginx (crossplane AST) | 99,00% | 100,00% | +1,00 pts | Qwen3.8-27B (89,20%) |
| PrismCFN (cfn-lint) | 5,00% | 100,00% | +95,00 pts | DeepSeek-V3.2 (49,60%) |
| PrismCompose (Compose Spec Draft 2020-12) | 86,00% | 100,00% | +14,00 pts | DeepSeek-V3.2 (100,00%) |
| PrismAnsible (ansible-core) | 0,00% | 100,00% | +100,00 pts | Gemma-4-31B-IT (77,60%) |
| PrismGitLabCI (Draft-07 + DAG) | 0,00% | 100,00% | +100,00 pts | DeepSeek-V3.2 (88,20%) |
| PrismOPA (OPA v1.0.1 Rego v1, 12 casos) | 1,00% | 71,00% | +70,00 pts | Gemma-4-31B-IT (50,60%) |
| PrismHelm (Helm v3.16.4, 3 entornos) | 0,00% | 83,00% | +83,00 pts | Qwen3.6-35B-A3B (57,80%) |
| Macro media 15 dominios | 44,07% | 91,53% | +47,46 pts | — |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son autoinformados por el autor y no se ha verificado su reproducibilidad de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 5,7 GB en Q4_K_M, por lo que se necesita aproximadamente 6-8 GB de VRAM o memoria unificada para cargar los pesos, mas la memoria de la ventana de contexto (no disponible).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo cabe en GPUs de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4090) y en GPUs de datacenter (A100, H100) si se quiere mayor throughput o contexto.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M y al menos ~8 GB de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismCloud-v4-9B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio, y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados, aunque no se detalla.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card incluye comparaciones frente a modelos frontera en modo zero-shot, pero no frente a modelos del mismo tamano (~9B) ni a modelos especializados en DevOps. Los datos disponibles son los siguientes:

| Modelo | Parametros | Contexto | Rendimiento en los 15 dominios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCloud-v4-9B-GGUF | ~9B (8.953.803.264) | no disponible | 91,53% macro (autoinformado) | Apache-2.0 | Hugging Face, GGUF Q4_K_M |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 44,07% macro | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | Terraform 87,60% (zero-shot) | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | Proto 86,60%, CFN 49,60%, Compose 100%, GitLabCI 88,20% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | Postgres 99,80%, PromQL 68,00%, Ansible 77,60%, OPA 50,60% | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | CEL 90,00%, Nginx 89,20% | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B (MoE) | no disponible | Helm 57,80% | no disponible | no disponible |

No hay comparativa con modelos de tamano similar especializados en IaC o DevOps en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card. Al estar entrenado exclusivamente en ingles, el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: aunque las respuestas se verifican contra compiladores en la evaluacion, en produccion el modelo puede generar configuraciones sintacticamente validas pero semanticamente incorrectas o inseguras; se recomienda validar siempre con las herramientas reales antes de aplicar cambios.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta disponible, lo que impide planificar tareas con documentos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no hay restricciones adicionales declaradas. Conviene revisar la licencia del modelo base Qwen/Qwen3.5-9B, no disponible en esta ficha.
- Caveats para produccion: los resultados de benchmarks son autoinformados por el autor y no se han reproducido de forma independiente; el modelo tiene 0 descargas y 0 likes en el momento de la consulta; la cuantizacion Q4_K_M puede degradar ligeramente el rendimiento respecto a BF16 (la model card no reporta la evaluacion tras cuantizar); no hay informacion sobre tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse su soporte.
- El modelo esta especializado en 15 dominios de DevOps; fuera de ellos su comportamiento puede ser inferior al de un modelo generalista del mismo tamano.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismCloud-v4-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCloud-v4-9B
- Modelo base original (segun la model card): Qwen/Qwen3.5-9B (no se proporciona URL en la informacion disponible)
- Datasets de entrenamiento: flintglass/PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus, PrismOPA-Hard-Corpus, PrismHelm-Hard-Corpus (en https://huggingface.co/flintglass)
- Papers, blogs, repos y demos adicionales: no disponible en la informacion proporcionada.
