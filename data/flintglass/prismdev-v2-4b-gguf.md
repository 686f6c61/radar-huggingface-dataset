# flintglass/PrismDev-v2-4B-GGUF

## Resumen

PrismDev-v2-4B-GGUF es la cuantizacion en formato GGUF (Q4_K_M, "Wave 51") del modelo flintglass/PrismDev-v2-4B, un modelo de 4.205.751.296 parametros (~4B) afinado para tareas de DevOps, cloud-native, infraestructura como codigo (IaC), politicas y SRE, con soporte adicional para Go, Rust, TypeScript y FastAPI. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0. El modelo base declarado en la model card es Qwen/Qwen3.5-4B.

El objetivo del modelo es cubrir 19 dominios tecnicos concretos (GitHub Actions, Kubernetes, Docker, Terraform, CloudFormation, Ansible, Helm, OPA/Rego, PromQL, CEL, protobuf, PostgreSQL, NGINX, GitLab CI, Compose, Go, Rust, TypeScript y FastAPI) con verificacion ejecutable de las salidas mediante compiladores y linters reales (por ejemplo `protoc`, `cfn-lint`, `ansible-core`, `go vet`, `rustc`, `tsc --strict`). Segun la model card, la macro media de acierto en los 19 dominios pasa de 25,88% en el modelo base a 80,61% en PrismDev-v2-4B (n=1.140), una mejora de +54,73 puntos.

La relevancia practica es que ofrece un modelo local de ~4B cuantizado a Q4_K_M (repo de 2,7 GB) ejecutable con Ollama, llama.cpp o LM Studio, pensado para generar configuracion de infraestructura y codigo de sistemas verificable sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; arquitectura exacta no detallada) |
| Parametros totales | 4.205.751.296 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama / LM Studio) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base mas alla de identificarlo como Qwen/Qwen3.5-4B. El proceso de entrenamiento documentado consiste en un ajuste fino (fine-tuning) sobre 19 corpus propios etiquetados como "Hard-Corpus": PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI, PrismOPA, PrismHelm, PrismGo, PrismRust, PrismTS y PrismFastAPI. No se indica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

El rasgo tecnico diferencial es la verificacion ejecutable ("execution-verified"): las salidas se validan con herramientas reales de cada dominio (compiladores, linters, esquemas y suites de test), lo que permite medir All-Pass@1 sobre 60 casos por dominio. La cuantizacion Q4_K_M se realizo a partir del modelo fusionado en BF16. No se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de configuracion de infraestructura y codigo en 19 dominios verificables: Kubernetes (YAML multi-documento), Helm (charts v3), Dockerfiles multi-stage, Docker Compose, Terraform HCL2 (AWS/GCP/Azure), CloudFormation, Ansible, NGINX, GitHub Actions y GitLab CI.
- Generacion de politicas y consultas: OPA/Rego v1, Google CEL, PromQL y esquema de PostgreSQL (PG17, RLS).
- Generacion de codigo en Go (1.23), Rust (1.84), TypeScript (5.7, modo `--strict`) y Python con FastAPI y Pydantic v2, ademas de protobuf Proto3 y gRPC.
- Salidas orientadas a compilacion y validacion: el modelo esta afinado para producir artefactos que pasan linters y compiladores (por ejemplo `go vet`, `go test -race`, `rustc -D warnings`, `tsc --strict`).
- Conversacional, con soporte de endpoints compatibles (`endpoints_compatible` en los metadatos del Hub).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Soporte de tool calling, agentes y modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de manifiestos de Kubernetes en pipelines de despliegue: el modelo produce YAML multi-documento validado con el compilador PrismK8s (98,33% All-Pass@1 segun la model card), adecuado para plantillas y revisiones automatizadas en entornos con muchos microservicios.
- Creacion y auditoria de charts de Helm: con 85,00% en PrismHelm (charts v3.16.4 con tres entornos), se puede usar para generar charts parametrizados y detectar errores de plantilla antes de aplicarlos al cluster.
- Infraestructura como codigo en Terraform y CloudFormation: util para generar modulos HCL2 y plantillas cfn-lint-validas en equipos que mantienen infraestructura multi-cloud, reduciendo iteraciones manuales de correccion.
- Automatizacion de CI/CD: generacion de workflows de GitHub Actions (85,00%) y GitLab CI (100,00% en el corpus evaluado), incluyendo DAGs y esquemas Draft-07, para estandarizar pipelines entre repositorios.
- Politicas de seguridad y gobierno: redaccion de reglas Rego v1 para OPA (75,00%) y expresiones CEL (85,00%), aplicables a admission control en Kubernetes o validaciones de autorizacion.
- Observabilidad y SRE: construccion de consultas PromQL (70,00%) y revision de configuraciones NGINX (100,00%), util en la creacion de alertas y dashboards o en la migracion de configuraciones de proxy.
- Provisionamiento con Ansible: generacion de playbooks validados con ansible-core (96,67%), adecuado para tareas de configuracion de servidores y automatizacion de despliegues.
- Generacion de APIs y servicios: codigo FastAPI con Pydantic v2 (68,33%) y contratos protobuf/gRPC (86,67%) para prototipado rapido de servicios backend.
- Desarrollo en Go, Rust y TypeScript: asistencia en la escritura de codigo que compila con `go vet`, `rustc -D warnings` y `tsc --strict`, util como copiloto local en entornos sin acceso a APIs externas.

## Benchmarks y rendimiento

Resultados de la model card (All-Pass@1, n=60 por dominio, n=1.140 total; BF16 fusionado antes de Q4_K_M). La columna "Top frontier zero-shot" recoge el mejor resultado frontier citado por el autor (n=500) cuando existe.

| Dominio (compilador de verificacion) | Base Qwen3.5-4B | PrismDev-v2-4B | Ganancia | Top frontier zero-shot |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 51,67% | 85,00% | +33,33 pts | no disponible |
| PrismK8s (Kubernetes multi-doc YAML) | 16,67% | 98,33% | +81,66 pts | no disponible |
| PrismDocker (Dockerfiles multi-stage) | 81,67% | 100,00% | +18,33 pts | no disponible |
| PrismTerraform (HCL2) | 31,67% | 68,33% | +36,66 pts | GPT-OSS-120B (87,60%) |
| PrismProto (protoc Proto3 + gRPC) | 11,67% | 86,67% | +75,00 pts | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (libpg_query PG17 + RLS) | 63,33% | 95,00% | +31,67 pts | Gemma-4-31B-IT (99,80%) |
| PrismCEL (Google CEL) | 15,00% | 85,00% | +70,00 pts | Qwen3.8-27B (90,00%) |
| PrismPromQL (promql-parser + TSDB) | 16,67% | 70,00% | +53,33 pts | Gemma-4-31B-IT (68,00%) |
| PrismNginx (crossplane AST) | 48,33% | 100,00% | +51,67 pts | Qwen3.8-27B (89,20%) |
| PrismCFN (cfn-lint CloudFormation) | 0,00% | 100,00% | +100,00 pts | DeepSeek-V3.2 (49,60%) |
| PrismCompose (Compose Spec 2020-12) | 90,00% | 100,00% | +10,00 pts | DeepSeek-V3.2 (100,00%) |
| PrismAnsible (ansible-core) | 10,00% | 96,67% | +86,67 pts | Gemma-4-31B-IT (77,60%) |
| PrismGitLabCI (Draft-07 + DAG) | 0,00% | 100,00% | +100,00 pts | DeepSeek-V3.2 (88,20%) |
| PrismOPA (OPA v1.0.1 Rego v1) | 0,00% | 75,00% | +75,00 pts | Gemma-4-31B-IT (50,60%) |
| PrismHelm (Helm v3.16.4) | 0,00% | 85,00% | +85,00 pts | Qwen3.6-35B-A3B (57,80%) |
| PrismGo (go vet + go test -race) | 20,00% | 63,33% | +43,33 pts | GPT-OSS-120B (80,40%) |
| PrismRust (rustc -D warnings + forbid unsafe) | 3,33% | 16,67% | +13,34 pts | no disponible |
| PrismTS (tsc --strict + Node 22) | 0,00% | 38,33% | +38,33 pts | Gemma-4-31B-IT (59,20%) |
| PrismFastAPI (TestClient + Pydantic v2) | 31,67% | 68,33% | +36,66 pts | Qwen3.8-27B (61,40%) |
| Macro media 19 dominios | 25,88% | 80,61% | +54,73 pts | — |

No se han publicado en la informacion disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF Q4_K_M ocupa 2,7 GB, por lo que la inferencia completa cabe en torno a 3-4 GB de VRAM o memoria unificada, con margen para la ventana de contexto (longitud no publicada).
- GPU recomendadas: al ser un modelo de ~4B en Q4_K_M, es ejecutable en GPUs de consumo como RTX 3060 (12 GB), RTX 4060/4070/4090, y tambien en Apple Silicon con memoria unificada. Para despliegues en servidor, A100, H100 o L40S quedan sobredimensionadas para este tamano y solo se justificarian por concurrencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien corre en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismDev-v2-4B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf flintglass/PrismDev-v2-4B-GGUF -hff PrismDev-v2-4B-Q4_K_M.gguf`), LM Studio. vLLM y TGI no estan mencionados en la informacion disponible (vLLM requiere pesos sin cuantizar o formatos alternativos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDev-v2-4B-GGUF (este) | ~4B | no disponible | 80,61% macro en 19 dominios DevOps/IaC/codigo (verificacion ejecutable) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | 25,88% macro en los mismos 19 dominios | no disponible en esta ficha | Hugging Face |
| Gemma-4-31B-IT (referencia frontier citada) | ~31B | no disponible | 99,80% Postgres, 77,60% Ansible, 68,00% PromQL, 59,20% TS, 50,60% OPA | no disponible en esta ficha | citado por el autor |
| DeepSeek-V3.2 (referencia frontier citada) | no disponible | no disponible | 100% Compose, 88,20% GitLab CI, 86,60% Proto, 49,60% CFN | no disponible en esta ficha | citado por el autor |
| GPT-OSS-120B (referencia frontier citada) | ~120B | no disponible | 87,60% Terraform, 80,40% Go | no disponible en esta ficha | citado por el autor |

La comparativa se limita a los datos que el autor incluye en la model card; no se dispone de informacion independiente sobre los modelos frontier citados ni de otros modelos especializados en DevOps de tamano comparable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado exclusivamente con corpus tecnicos en ingles, el rendimiento fuera de esos dominios y en otros idiomas puede degradarse notablemente.
- Riesgo de alucinacion: las metricas se basan en verificacion ejecutable, pero un 19,39% de fallo medio en los dominios evaluados implica que una parte significativa de las salidas no pasa la validacion; toda configuracion generada debe validarse antes de aplicarse en produccion.
- Dominios con rendimiento bajo: Rust (16,67%) y TypeScript (38,33%) son los puntos mas debiles del conjunto evaluado, muy por debajo de los dominios de infraestructura; Go (63,33%) y Terraform (68,33%) tambien quedan lejos del 100%.
- Limitacion de idioma: etiquetado solo como `en`; no hay evidencia de soporte multilingue.
- Longitud de contexto no publicada: no se puede planificar el uso con documentos o repositorios extensos sin verificar el limite real.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (Qwen/Qwen3.5-4B) y de los datasets de entrenamiento, cuya licencia no se detalla en esta informacion.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado; el modelo es reciente (creado el 2026-12-23) y carece de validacion independiente por parte de la comunidad.
- La cuantizacion Q4_K_M puede introducir perdida de precision frente al BF16 fusionado; las metricas reportadas corresponden al modelo fusionado antes de cuantizar, no al GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismDev-v2-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismDev-v2-4B
- Modelo de referencia del ajuste: https://huggingface.co/Qwen/Qwen3.5-4B
- Datasets de entrenamiento (19 corpus Prism*-Hard-Corpus): https://huggingface.co/flintglass (perfil del autor, no se proporcionan URLs individuales)
