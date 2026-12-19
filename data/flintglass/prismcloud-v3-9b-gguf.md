# flintglass/PrismCloud-v3-9B-GGUF

## Resumen

PrismCloud-v3-9B-GGUF es la cuantizacion GGUF en formato Q4_K_M del modelo flintglass/PrismCloud-v3-9B, un modelo de 9B parametros (~8.953.803.264 pesos) especializado en generacion y validacion de configuraciones de infraestructura cloud, DevOps, IaC, politicas y SRE. Lo desarrolla el usuario flintglass y esta disenado para ejecutarse en local con Ollama, llama.cpp o LM Studio.

El modelo parte de una base Qwen/Qwen3.5-9B y se ha afinado sobre 14 corpus especificos (GitHub Actions, Kubernetes, Dockerfiles, Terraform, protobuf/gRPC, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Docker Compose, Ansible, GitLab CI y OPA Rego). Su propuesta diferencial es que las salidas se han verificado contra compiladores y validadores reales (protoc, libpg_query, cfn-lint, ansible-core, schemas de GitLab/Compose, etc.), lo que explica las mejoras reportadas frente al modelo base.

Es relevante porque demuestra que un modelo de ~9B cuantizado a Q4_K_M puede superar en tareas muy acotadas de configuracion a modelos frontera mucho mayores, con la ventaja de ejecutarse en hardware consumer y sin exponer credenciales o infraestructura a APIs externas. La licencia es Apache-2.0 y el idioma soportado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en este repo) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos de la arquitectura interna en la informacion proporcionada; el modelo deriva de Qwen/Qwen3.5-9B y se distribuye como cuantizacion Q4_K_M de un merge en BF16. El autor indica que la cuantizacion se aplica despues del merge en BF16, y que los resultados de evaluacion se obtuvieron con el modelo BF16 antes de cuantizar.

El entrenamiento se realizo sobre 14 corpus propios ("Hard-Corpus") uno por dominio: PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI y PrismOPA. La innovacion destacada es que las respuestas se verifican contra compiladores y validadores reales (el tag "execution-verified" y los nombres de compilador en la tabla de resultados apuntan a un pipeline de verificacion ejecutable). No se indica numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de configuraciones de infraestructura y DevOps en 14 dominios: GitHub Actions, Kubernetes, Dockerfiles multi-stage, Terraform (AWS/GCP/Azure), protobuf/gRPC, PostgreSQL (incluido RLS), CEL, PromQL, NGINX, CloudFormation, Docker Compose, Ansible, GitLab CI y OPA Rego.
- Generacion de codigo y configuracion con verificacion sintactica/semantica contra herramientas reales (protoc, libpg_query, cfn-lint, ansible-core, schemas de GitLab y Compose, promql-parser, OPA v1.0.1).
- Conversacional (tag "conversational"), apto para interacciones multi-turno.
- Compatible con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido; no disponible.

## Casos de uso

- Generacion de manifiestos de Kubernetes: el modelo produce YAML multi-documento validado contra el esquema de Kubernetes, con una tasa de exito del 98% en la evaluacion del autor; util para equipos que necesitan borradores de Deployments, Services o NetworkPolicies sin salir del entorno local.
- Plantillas de Terraform para AWS/GCP/Azure: genera HCL2 validado, con 84% de acierto frente al 64% del modelo base; encaja en revisiones previas a `terraform plan` o en la generacion de modulos repetitivos.
- Politicas y reglas de seguridad: OPA Rego v1, CEL y RLS de PostgreSQL se generan con tasas del 74%, 88% y 97% respectivamente, lo que permite usarlo como asistente para politicas de autorizacion y control de acceso.
- Pipelines de CI/CD: GitHub Actions (89%) y GitLab CI (100%) se generan con alta fidelidad; puede integrarse en revisiones de PR o en la creacion de workflows estandarizados.
- Playbooks de Ansible y Dockerfiles: con 100% y 97% respectivamente, es util para migrar configuraciones manuales a automatizacion reproducible.
- Observabilidad y consultas: PromQL (83% frente al 29% del base) para generar alertas y queries de TSDB, y NGINX (100%) para configuracion de proxy y balanceo.
- Asistencia offline en entornos air-gapped: al ser un GGUF Q4_K_M de ~5,7 GB ejecutable con Ollama o llama.cpp, puede desplegarse sin conexion ni envio de datos a terceros, relevante para infraestructura sensible.

## Benchmarks y rendimiento

Resultados publicados por el autor (n = 1.400, 100 por dominio, evaluados en BF16 antes de cuantizar a Q4_K_M):

| Dominio | Base Qwen3.5-9B | PrismCloud-v3-9B | Mejora | Mejor modelo frontera zero-shot (n=500) |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 72,00% | 89,00% | +17,00 pts | no disponible |
| PrismK8s (Kubernetes) | 86,00% | 98,00% | +12,00 pts | no disponible |
| PrismDocker (Dockerfiles) | 96,00% | 97,00% | +1,00 pts | no disponible |
| PrismTerraform (HCL2) | 64,00% | 84,00% | +20,00 pts | GPT-OSS-120B (87,60%) |
| PrismProto (protobuf/gRPC) | 7,00% | 84,00% | +77,00 pts | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (PG17 + RLS) | 59,00% | 97,00% | +38,00 pts | Gemma-4-31B-IT (99,80%) |
| PrismCEL (CEL Policy) | 57,00% | 88,00% | +31,00 pts | Qwen3.8-27B (90,00%) |
| PrismPromQL (PromQL/TSDB) | 29,00% | 83,00% | +54,00 pts | Gemma-4-31B-IT (68,00%) |
| PrismNginx (NGINX AST) | 99,00% | 100,00% | +1,00 pts | Qwen3.8-27B (89,20%) |
| PrismCFN (CloudFormation) | 5,00% | 98,00% | +93,00 pts | DeepSeek-V3.2 (49,60%) |
| PrismCompose (Compose Spec) | 86,00% | 93,00% | +7,00 pts | DeepSeek-V3.2 (100,00%) |
| PrismAnsible (ansible-core) | 0,00% | 100,00% | +100,00 pts | Gemma-4-31B-IT (77,60%) |
| PrismGitLabCI (Draft-07 + DAG) | 0,00% | 100,00% | +100,00 pts | DeepSeek-V3.2 (88,20%) |
| PrismOPA (OPA v1.0.1 Rego v1) | 1,00% | 74,00% | +73,00 pts | Gemma-4-31B-IT (50,60%) |
| Macro media 14 dominios | 47,21% | 91,79% | +44,58 pts | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 5,7 GB, por lo que el Q4_K_M necesita en torno a 6-7 GB de VRAM para cargar pesos y overhead de contexto; el modelo base BF16 (~18 GB) requiere bastante mas.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti/4060 Ti 8 GB, RTX 4070, RTX 4090) para el Q4_K_M; A100/H100 sobredimensionadas para este tamano, utiles solo si se sirven muchas instancias.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con cuantizacion Q4_K_M (con contexto reducido en el limite de 8 GB).
- Despliegue: Ollama (`ollama run hf.co/flintglass/PrismCloud-v3-9B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio. No se documentan configuraciones para vLLM o TGI en formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominios Prism | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCloud-v3-9B-GGUF | ~9B | no disponible | 91,79% macro (14 dominios) | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 47,21% macro | no disponible en la ficha | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | Mejor frontera en Terraform, Proto, CFN, Compose, GitLabCI | no disponible | no disponible |
| Gemma-4-31B-IT | ~31B | no disponible | Mejor frontera en Postgres, PromQL, Ansible, OPA | no disponible | no disponible |
| GPT-OSS-120B | ~120B | no disponible | Mejor frontera en Terraform (87,60%) | no disponible | no disponible |

La comparativa con modelos frontera solo cubre los dominios donde el autor los evaluo; no se dispone de datos para el resto.

## Limitaciones y advertencias

- Idioma: solo ingles; no hay soporte multilingue documentado, incluido el castellano.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar tareas que requieran ventanas largas.
- Cuantizacion: los resultados publicados corresponden al modelo BF16; el rendimiento del Q4_K_M puede degradarse respecto a esas cifras.
- Evaluacion sesgada: los benchmarks son propios del autor, sobre sus propios corpus y con sus propios validadores; no hay evaluacion independiente.
- Dominios no cubiertos: el modelo esta afinado exclusivamente para 14 dominios DevOps/cloud; fuera de ellos su rendimiento puede ser inferior al de un modelo generalista de su tamano.
- Alucinacion: como cualquier LLM, puede generar configuraciones sintacticamente validas pero semanticamente incorrectas; se recomienda validar con las herramientas reales antes de aplicar en produccion.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets y del modelo base Qwen3.5-9B, no detalladas en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin senales de comunidad ni mantenimiento continuado.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/flintglass/PrismCloud-v3-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCloud-v3-9B
- Datasets del autor (14 corpus): flintglass/PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus, PrismOPA-Hard-Corpus (todos en https://huggingface.co/flintglass)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
