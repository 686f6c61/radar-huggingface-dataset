# flintglass/PrismDev-v2-9B-GGUF

## Resumen

PrismDev-v2-9B-GGUF es la cuantización Q4_K_M en formato GGUF del modelo flintglass/PrismDev-v2-9B, publicada por flintglass. Se trata de un modelo de 9B parámetros (~8,95 mil millones según los metadatos del Hub) especializado en dominios de DevOps, cloud-native, infraestructura como código (IaC), políticas y lenguajes de programación, pensado para ejecutarse en local con Ollama, llama.cpp o LM Studio.

El modelo cubre 19 dominios verificados con compiladores y validadores reales: GitHub Actions, Kubernetes, Docker, Terraform, protobuf/gRPC, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Docker Compose, Ansible, GitLab CI, OPA/Rego, Helm, Go, Rust, TypeScript y FastAPI. Según la model card, la cuantización se realizó sobre el modelo fusionado en BF16 y mantiene los resultados de evaluación declarados por el autor.

Su relevancia radica en la combinación de un tamaño contenido (9B) con un rendimiento declarado en el 19-Domain Macro All-Pass@1 que pasa del 37,98% del modelo base (Qwen/Qwen3.5-9B según la model card) al 82,46% tras el ajuste, con casos destacados como CloudFormation (6,67% a 100%), Ansible (0% a 100%) o GitLab CI (0% a 100%). No obstante, el modelo es de publicación muy reciente (24 de diciembre de 2026), con 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que se trata de resultados declarados por el autor y no replicados de forma independiente.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la model card solo indica el modelo base Qwen/Qwen3.5-9B) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama / LM Studio) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo base más allá de la referencia a Qwen/Qwen3.5-9B. El modelo original PrismDev-v2-9B se presentó como una versión ajustada del modelo base con entrenamiento específico sobre 19 corpus de dominio publicados por el autor (PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus, PrismOPA-Hard-Corpus, PrismHelm-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus).

El rasgo técnico más destacable es el uso de verificación ejecutiva ("execution-verified" en las etiquetas): cada dominio se evalúa con un compilador o validador real (por ejemplo, `go vet` + `go test -race` para Go, `rustc -D warnings` con `forbid(unsafe)` para Rust, `tsc --strict` con Node 22 para TypeScript, `libpg_query` PG17 para PostgreSQL, `cfn-lint` para CloudFormation, el parser de NGINX, `ansible-core` o `protoc`). No se especifica en la información disponible el volumen total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La cuantización Q4_K_M se aplicó sobre el modelo fusionado en BF16 según la model card, y el repositorio ocupa 5,7 GB.

## Capacidades

- Generación de configuración de infraestructura como código: ficheros YAML de Kubernetes, charts de Helm, HCL2 de Terraform (AWS/GCP/Azure), CloudFormation, Dockerfiles multietapa, ficheros Docker Compose y playbooks de Ansible.
- Generación y revisión de pipelines de CI/CD: GitHub Actions y GitLab CI con esquemas Draft-07 y DAG.
- Políticas y expresiones: OPA Rego v1, Google CEL y NGINX.
- Observabilidad y bases de datos: consultas PromQL y SQL/DDL de PostgreSQL con soporte de RLS.
- Definiciones de interfaz: proto3 y gRPC validables con `protoc`.
- Programación en Go, Rust, TypeScript y Python/FastAPI (con Pydantic v2), con el correspondiente ajuste a los compiladores y herramientas de validación de cada ecosistema.
- Generación de texto y razonamiento de carácter conversacional (etiqueta `conversational` en el Hub).
- Todos los dominios están orientados al inglés (`en`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Generación de manifiestos de Kubernetes y charts de Helm: el modelo produce YAML multi-documento y charts con 3 entornos K8s, con un 100% declarado en PrismK8s y un 85% en PrismHelm, lo que permite integrarlo en un pipeline que valide con `kubeconform` o `helm lint` antes de abrir un PR.
- Revisión de pipelines CI/CD: puede generar workflows de GitHub Actions y GitLab CI y se ha entrenado contra esquemas oficiales, útil para automatizar la creación de jobs ante una descripción en lenguaje natural.
- Infraestructura como código en Terraform y CloudFormation: los resultados declarados (88,33% en Terraform y 100% en CloudFormation) lo hacen candidato para asistentes de migración o generación de módulos revisados por `terraform validate` o `cfn-lint`.
- Autoría de playbooks de Ansible y Dockerfiles multietapa: con 100% declarado en Ansible y 96,67% en Docker, puede actuar como primer borrador en pipelines que ejecutan `ansible-lint` o `hadolint`.
- Generación de políticas OPA/Rego y CEL: útil para producir políticas de admisión decompartiendo plantillas validadas con `opa test` o los validadores de CEL.
- Consultas PromQL y Postgres para SRE: adecuado para traducir alertas o descripciones operativas a consultas verificables con el parser de PromQL y `libpg_query`.
- Acompañamiento en código backend en Go, Rust, TypeScript y FastAPI: el modelo actúa como asistente local con comprobaciones taxativas (`go vet`, `rustc -D warnings`, `tsc --strict`, TestClient de FastAPI), si bien los resultados en Rust (21,67%) y TypeScript (35%) son sensiblemente más bajos que en el resto de dominios.
- Despliegue local en puestos de desarrollador: al estar en GGUF Q4_K_M y requerir hardware relativamente modesto, puede servir para autocompletado de infraestructura sin enviar datos a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, con `n = 60` por dominio (`n = 1.140` total), sobre el modelo fusionado en BF16 antes de la cuantización Q4_K_M:

| Dominio (validador de compilación en vivo) | Qwen/Qwen3.5-9B | PrismDev-v2-9B | Ganancia |
|---|---:|---:|---:|
| PrismGHA (GitHub Actions CI/CD) | 68,33% | 83,33% | +15,00 pts |
| PrismK8s (Kubernetes multi-doc YAML) | 91,67% | 100,00% | +8,33 pts |
| PrismDocker (Dockerfiles multietapa) | 93,33% | 96,67% | +3,34 pts |
| PrismTerraform (AWS/GCP/Azure HCL2) | 60,00% | 88,33% | +28,33 pts |
| PrismProto (protoc Proto3 + gRPC) | 10,00% | 86,67% | +76,67 pts |
| PrismPostgres (libpg_query PG17 + RLS) | 51,67% | 98,33% | +46,66 pts |
| PrismCEL (Google CEL Policy, 12 casos) | 51,67% | 86,67% | +35,00 pts |
| PrismPromQL (Rust promql-parser + TSDB) | 21,67% | 78,33% | +56,66 pts |
| PrismNginx (NGINX crossplane AST) | 98,33% | 98,33% | +0,00 pts |
| PrismCFN (AWS cfn-lint CloudFormation) | 6,67% | 100,00% | +93,33 pts |
| PrismCompose (Compose Spec Draft 2020-12) | 80,00% | 100,00% | +20,00 pts |
| PrismAnsible (ansible-core Playbooks) | 0,00% | 100,00% | +100,00 pts |
| PrismGitLabCI (GitLab Draft-07 Schema + DAG) | 0,00% | 100,00% | +100,00 pts |
| PrismOPA (OPA v1.0.1 Rego v1, 12 casos) | 0,00% | 68,33% | +68,33 pts |
| PrismHelm (Helm v3.16.4, 3 entornos K8s) | 0,00% | 85,00% | +85,00 pts |
| PrismGo (Go 1.23.4 `go vet` + `go test -race`) | 35,00% | 70,00% | +35,00 pts |
| PrismRust (rustc 1.84.0 `-D warnings` + `forbid(unsafe)`) | 6,67% | 21,67% | +15,00 pts |
| PrismTS (tsc 5.7.2 `--strict` + Node 22) | 8,33% | 35,00% | +26,67 pts |
| PrismFastAPI (FastAPI TestClient + Pydantic v2) | 38,33% | 70,00% | +31,67 pts |
| **Macro All-Pass@1 (19 dominios, n=1.140)** | **37,98%** | **82,46%** | **+44,48 pts** |

La model card incluye además referencias a modelos frontier en zero-shot (`n=500`) por dominio (GPT-OSS-120B, DeepSeek-V3.2, Gemma-4-31B-IT, Qwen3.6-35B-A3B, Qwen3.8-27B), aunque no se indica la metodología completa de esa comparación. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el fichero Q4_K_M: por el tamaño del repositorio (5,7 GB) y el número de parámetros (~9B), se estima cómodamente en torno a 6–7 GB de VRAM considerando overhead de contexto y de ejecución en llama.cpp/Ollama.
- Compatible con GPUs de consumo: cabe en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 8 GB, RTX 4070/4070 Ti) en el fichero Q4_K_M.
- GPUs de datacenter recomendadas para mayor throughput: A10G, L4, L40S, A100 y H100 (soportan holgadamente el modelo con mayor tamaño de contexto y batching).
- Despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/flintglass/PrismDev-v2-9B-GGUF:Q4_K_M`) y LM Studio, según indica la model card. También es compatible con endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| flintglass/PrismDev-v2-9B-GGUF | ~9B (8.953.803.264) | No disponible | Apache-2.0 | GGUF Q4_K_M | Especializado en DevOps/IaC/CI-CD; macro 82,46% declarado en 19 dominios |
| Qwen/Qwen3.5-9B (modelo base) | ~9B (según la model card) | No disponible | No disponible | No disponible | Modelo generalista; macro 37,98% declarado antes del ajuste |
| GPT-OSS-120B | ~120B | No disponible | No disponible | No disponible | Referencia frontier zero-shot en Terraform (87,60%) y Go (80,40%) |
| DeepSeek-V3.2 | No disponible | No disponible | No disponible | No disponible | Referencia frontier zero-shot en Proto (86,60%), CFN (49,60%), Compose (100,00%), GitLab CI (88,20%) |
| Gemma-4-31B-IT | ~31B | No disponible | No disponible | No disponible | Referencia frontier zero-shot en Postgres (99,80%), PromQL (68,00%), Ansible (77,60%), OPA (50,60%), TS (59,20%) |

Los modelos de referencia frontier se citan tal como aparecen en la model card; sus parámetros activos, contexto y licencias no figuran en la información disponible. La ventaja diferencial de PrismDev-v2-9B-GGUF es el tamaño reducido (apto para GPUs de consumo) junto a un rendimiento declarado alto en tareas de infraestructura.

## Limitaciones y advertencias

- Resultados declarados por el autor: todos los porcentajes proceden de la model card y no se han replicado de forma independiente. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de esta ficha.
- Idiomas: solo se declara inglés (`en`). No hay evidencia de rendimiento en castellano.
- Dominios débiles: Rust (21,67%) y TypeScript (35,00%) presentan resultados sustancialmente más bajos que el resto, por lo que no son adecuados como generadores autónomos sin revisión.
- Contexto: no se publica la longitud de contexto soportada; hay que verificarla antes de usos que requieran ventanas largas.
- Sesgos y alucinaciones: no hay información publicada sobre sesgos; en un modelo de 9B especializado en configuración de infraestructura, persiste el riesgo de generar manifiestos plausibles pero incorrectos, por lo que la validación con compiladores oficiales es imprescindible.
- Arquitectura y entrenamiento: no se publican detalles sobre arquitectura, dataset exacto ni si se usó RLHF/DPO, lo que limita la evaluación técnica rigurosa.
- Licencia: Apache-2.0 permite uso comercial, pero deben revisarse las atribuciones de los corpus y del modelo base según las condiciones de publicación del autor.
- Formato: el repositorio solo contiene GGUF Q4_K_M; si se necesita precisión BF16 hace falta el repositorio base `flintglass/PrismDev-v2-9B`.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/flintglass/PrismDev-v2-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismDev-v2-9B
- Corpus de entrenamiento mencionados en la model card: `flintglass/PrismGHA-Hard-Corpus`, `flintglass/PrismK8s-Hard-Corpus`, `flintglass/PrismDocker-Hard-Corpus`, `flintglass/PrismTerraform-Hard-Corpus`, `flintglass/PrismProto-Hard-Corpus`, `flintglass/PrismPostgres-Hard-Corpus`, `flintglass/PrismCEL-Hard-Corpus`, `flintglass/PrismPromQL-Hard-Corpus`, `flintglass/PrismNginx-Hard-Corpus`, `flintglass/PrismCFN-Hard-Corpus`, `flintglass/PrismCompose-Hard-Corpus`, `flintglass/PrismAnsible-Hard-Corpus`, `flintglass/PrismGitLabCI-Hard-Corpus`, `flintglass/PrismOPA-Hard-Corpus`, `flintglass/PrismHelm-Hard-Corpus`, `flintglass/PrismGo-Hard-Corpus`, `flintglass/PrismRust-Hard-Corpus`, `flintglass/PrismTS-Hard-Corpus`, `flintglass/PrismFastAPI-Hard-Corpus` (todos bajo https://huggingface.co/datasets/).
- Paper: no disponible.
- Blog o demo del autor: no disponible.
