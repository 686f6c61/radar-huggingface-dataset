# flintglass/PrismCloud-v3-4B-GGUF

## Resumen

PrismCloud-v3-4B-GGUF es la cuantizacion en formato GGUF (Q4_K_M) del modelo flintglass/PrismCloud-v3-4B, un modelo de lenguaje de 4.205.751.296 parametros especializado en generacion y validacion de artefactos de infraestructura cloud-native: Kubernetes, Terraform, Docker, Docker Compose, Ansible, NGINX, GitHub Actions, GitLab CI, CloudFormation, protobuf/gRPC, PostgreSQL, CEL, PromQL y Rego (OPA). Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0.

El modelo parte de una base Qwen/Qwen3.5-4B y ha sido ajustado sobre 14 corpus "Hard" propios (uno por dominio) con verificacion de ejecucion ("execution-verified") de los artefactos generados mediante compiladores y linters reales (por ejemplo, ansible-core, cfn-lint, promql-parser, libpg_query PG17, NGINX crossplane AST o el esquema de GitLab CI). El resultado declarado por el autor es un salto en la macro media de All-Pass@1 de 14 dominios del 32,21% al 88,29% respecto a la base, con n=1.400 evaluaciones.

Su relevancia practica es que empaqueta en un unico modelo local de ~4B parametros, ejecutable con Ollama o llama.cpp, una tarea que normalmente se reparte entre modelos frontera de decenas o cientos de miles de millones de parametros. El repositorio GGUF ocupa 2,7 GB. La model card no indica longitud de contexto, arquitectura detallada ni proceso de entrenamiento mas alla de los corpus y la verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; unicamente identifica como base a Qwen/Qwen3.5-4B y como modelo padre a flintglass/PrismCloud-v3-4B, del que este repositorio es una cuantizacion Q4_K_M standalone. Los pesos Q4_K_M se generaron a partir del merge en BF16, segun indica el autor ("BF16 merged before Q4_K_M").

El ajuste se realizo sobre 14 corpus etiquetados como "Hard": PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus y PrismOPA-Hard-Corpus. La caracteristica tecnica destacada es la verificacion por ejecucion ("execution-verified"): los artefactos se validan con compiladores, linters o parsers reales de cada dominio (por ejemplo, protoc para Proto3, cfn-lint de AWS Labs para CloudFormation, el parser de PromQL en Rust, libpg_query de PostgreSQL 17, el AST crossplane de NGINX Inc., ansible-core de Red Hat o el esquema Draft-07 de GitLab CI). No se indica el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si hubo RLHF o DPO.

## Capacidades

- Generacion de configuracion e infraestructura como codigo en 14 dominios: GitHub Actions, Kubernetes (YAML multi-documento), Dockerfiles multi-stage, Terraform (HCL2 para AWS/GCP/Azure), protobuf Proto3 y gRPC, PostgreSQL (incluyendo RLS), CEL (Google Common Expression Language), PromQL, NGINX, CloudFormation, Docker Compose, Ansible, GitLab CI y Rego v1 (OPA).
- Generacion orientada a conformidad sintactica y semantica: los artefactos se evaluan frente a parsers, linters y compiladores reales de cada dominio.
- Conversacional (tag `conversational` en el Hub) y compatible con endpoints.
- Ejecucion local en ingles; no se declaran capacidades multilingues adicionales.
- No se documentan tool calling, function calling, modo de razonamiento ni capacidades multimodales (vision, audio) en la informacion disponible.

## Casos de uso

- Generacion de manifiestos de Kubernetes: el modelo declara un 100% de All-Pass@1 en PrismK8s (n=100), por lo que es adecuado para producir bundles YAML multi-documento que pasan validacion de esquema y verificacion en vivo.
- Plantillas de CloudFormation y GitLab CI: ambos dominios alcanzan 100% de All-Pass@1, lo que lo hace util para generar stacks de CloudFormation validados con cfn-lint y pipelines GitLab con DAG y esquema Draft-07.
- Infraestructura como codigo en Terraform: con un 68% de All-Pass@1 en HCL2 para AWS/GCP/Azure, sirve como asistente de generacion de modulos y bloques que luego se validan con `terraform validate` en un pipeline de CI.
- Playbooks de Ansible: 82% de All-Pass@1 en playbooks validados con ansible-core, util para generar tareas de aprovisionamiento y configuracion que se comprueban con `ansible-playbook --syntax-check` o ejecucion en un entorno de pruebas.
- Politicas y consultas de observabilidad: 84% en CEL, 78% en PromQL y 69% en Rego v1, adecuado para redactar reglas de OPA, expresiones de autorizacion CEL y consultas PromQL que se validan con el parser correspondiente.
- Revision de Dockerfiles: 99% de All-Pass@1 en Dockerfiles multi-stage, util para generar y corregir Dockerfiles endurecidos en un flujo local con Ollama.
- Definiciones de API y esquemas de datos: 84% en Proto3/gRPC y 99% en PostgreSQL 17 con RLS, util para generar `.proto`, migraciones SQL y politicas de seguridad a nivel de fila verificables con `protoc` y `libpg_query`.

## Benchmarks y rendimiento

El autor publica resultados de All-Pass@1 por dominio con n=100 por dominio (n=1.400 total), comparando la base Qwen/Qwen3.5-4B con PrismCloud-v3-4B (BF16 fusionado antes de la cuantizacion Q4_K_M). Tambien incluye una columna de referencia "Top Frontier Zero-Shot" con n=500 por dominio, aunque no se indica el modelo concreto para cada celda (solo los nombres en algunas).

| Dominio (n=100) | Base Qwen/Qwen3.5-4B | PrismCloud-v3-4B | Ganancia | Referencia frontier zero-shot (n=500) |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 64,00% | 89,00% | +25,00 pts | - |
| PrismK8s (Kubernetes) | 16,00% | 100,00% | +84,00 pts | - |
| PrismDocker (Dockerfiles) | 84,00% | 99,00% | +15,00 pts | - |
| PrismTerraform (HCL2) | 32,00% | 68,00% | +36,00 pts | GPT-OSS-120B (87,60%) |
| PrismProto (Proto3 + gRPC) | 10,00% | 84,00% | +74,00 pts | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (PG17 + RLS) | 61,00% | 99,00% | +38,00 pts | Gemma-4-31B-IT (99,80%) |
| PrismCEL (Policy 12-Case) | 15,00% | 84,00% | +69,00 pts | Qwen3.8-27B (90,00%) |
| PrismPromQL (TSDB) | 20,00% | 78,00% | +58,00 pts | Gemma-4-31B-IT (68,00%) |
| PrismNginx (AST) | 49,00% | 100,00% | +51,00 pts | Qwen3.8-27B (89,20%) |
| PrismCFN (cfn-lint) | 0,00% | 100,00% | +100,00 pts | DeepSeek-V3.2 (49,60%) |
| PrismCompose (Compose Spec) | 94,00% | 84,00% | -10,00 pts | DeepSeek-V3.2 (100,00%) |
| PrismAnsible (ansible-core) | 6,00% | 82,00% | +76,00 pts | Gemma-4-31B-IT (77,60%) |
| PrismGitLabCI (Schema + DAG) | 0,00% | 100,00% | +100,00 pts | DeepSeek-V3.2 (88,20%) |
| PrismOPA (Rego v1) | 0,00% | 69,00% | +69,00 pts | Gemma-4-31B-IT (50,60%) |
| Macro media 14 dominios | 32,21% | 88,29% | +56,08 pts | - |

Nota: los resultados se reportan sobre el modelo BF16 fusionado antes de la cuantizacion Q4_K_M; la model card no publica metricas especificas del GGUF cuantizado. No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa 2,7 GB; con overhead de contexto y runtime, cabe en GPUs consumer de 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4090) para ejecucion local; tambien ejecutable en CPU via llama.cpp.
- Cabe en GPU consumer: si, dado el tamano de 2,7 GB en Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismCloud-v3-4B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf flintglass/PrismCloud-v3-4B-GGUF -hff PrismCloud-v3-4B-Q4_K_M.gguf`) y LM Studio, segun la model card. El tag `endpoints_compatible` indica compatibilidad con endpoints del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La model card incluye referencias a modelos frontier evaluados en zero-shot sobre los mismos dominios (n=500), aunque sin especificar el modelo concreto en todos los dominios. Se comparan a continuacion los datos disponibles:

| Modelo | Parametros | Contexto | Macro 14 dominios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCloud-v3-4B | 4,21B | no disponible | 88,29% (n=1.400) | Apache-2.0 | Hugging Face (GGUF y base) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | 32,21% (n=1.400) | no disponible en la informacion | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | no disponible como macro; destaca en Compose (100%), GitLabCI (88,20%), Proto (86,60%), CFN (49,60%) | no disponible en la informacion | no disponible en la informacion |
| GPT-OSS-120B | 120B (segun nombre) | no disponible | no disponible como macro; Terraform 87,60% | no disponible en la informacion | no disponible en la informacion |
| Gemma-4-31B-IT | 31B (segun nombre) | no disponible | no disponible como macro; Postgres 99,80%, CEL 90,00%, PromQL 68,00%, Ansible 77,60%, OPA 50,60% | no disponible en la informacion | no disponible en la informacion |
| Qwen3.8-27B | 27B (segun nombre) | no disponible | no disponible como macro; CEL 90,00%, Nginx 89,20% | no disponible en la informacion | no disponible en la informacion |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`language: en`); no se documenta rendimiento en castellano ni en otros idiomas.
- Dominio restringido: esta especializado en artefactos de infraestructura cloud-native; no se publican resultados en tareas generales de razonamiento, matematicas o codigo fuera de esos 14 dominios.
- Retroceso en Docker Compose: la cuantizacion/ajuste reduce el All-Pass@1 de 94% (base) a 84% (-10 pts), por lo que no es la mejor opcion para generar Compose frente a la base o a modelos frontier.
- Rendimiento desigual entre dominios: OPA (69%) y Terraform (68%) son los dominios mas debiles, con margen de mejora frente a referencias frontier (50,60% y 87,60% respectivamente); en Terraform, GPT-OSS-120B obtiene 87,60% frente al 68% del modelo.
- Riesgo de alucinacion: al ser un modelo de 4B especializado, la generacion de artefactos fuera de los dominios entrenados o con requisitos muy especificos puede producir configuraciones invalidas; se recomienda validar siempre con los linters/compiladores correspondientes.
- Cuantizacion Q4_K_M: los benchmarks reportados corresponden al modelo BF16 fusionado antes de cuantizar; no se publican metricas del GGUF Q4_K_M, por lo que puede haber una degradacion no cuantificada.
- Datos ausentes: no se documentan longitud de contexto, arquitectura interna, proceso de entrenamiento (RLHF/DPO), numero de tokens de entrenamiento ni sesgos conocidos.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Qwen/Qwen3.5-4B, no detalladas en esta model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCloud-v3-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCloud-v3-4B
- Corpus de entrenamiento (14 datasets):
  - https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismCompose-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismGitLabCI-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
