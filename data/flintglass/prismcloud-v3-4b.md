# flintglass/PrismCloud-v3-4B

## Resumen

PrismCloud-v3-4B es un adaptador LoRA de PEFT desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es especializar un modelo de 4B parametros en la generacion de artefactos de infraestructura y configuracion para 14 dominios independientes de cloud, DevOps, IaC, configuracion, datos y politicas: GitHub Actions, Kubernetes, Dockerfiles, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL, PromQL, NGINX, AWS CloudFormation, Docker Compose v2, Ansible Playbooks, GitLab CI y OPA/Rego.

El modelo se entrena sobre 21.000 tareas sinteticas verificadas por ejecucion (execution-verified) procedentes de 14 corpus Apache-2.0 del autor, con separacion estricta entre train y hard_test. La propuesta es ofrecer un unico modelo local Apache-2.0 que cubra todo el stack de infraestructura, en lugar de depender de modelos frontera para cada lenguaje de configuracion. El autor reporta una mejora de la macro media All-Pass@1 de 32,21% a 88,29% sobre 1.400 tareas held-out.

La relevancia practica reside en que un adaptador de 0,3 GB sobre un modelo de 4B puede ejecutarse en hardware modesto y en entornos air-gapped, algo dificil con alternativas de 27B a 120B que el propio autor usa como referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B) con adaptador LoRA/PEFT |
| Parametros totales | 4B (modelo base); adaptador LoRA de ~0,3 GB en repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo LoRA; existe variante GGUF publicada por el autor |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El adaptador se entrena sobre 21.000 tareas sinteticas verificadas por ejecucion, repartidas en 14 corpus independientes (PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI y PrismOPA). Cada corpus se divide de forma disjunta entre train y validation/hard_test.

La innovacion metodologica declarada es el uso de compiladores y validadores reales para verificar las salidas durante la generacion de datos: protoc para Proto3/gRPC, libpg_query para PostgreSQL 17, cfn-lint de AWS Labs para CloudFormation, crossplane AST de NGINX Inc., promql-parser en Rust, ansible-core de Red Hat, esquemas Draft-07/Draft 2020-12 para GitLab CI y Compose, y OPA v1.0.1 para Rego v1. No se menciona RLHF, DPO ni datos de entrenamiento adicionales fuera de los corpus sinteticos Apache-2.0.

## Capacidades

- Generacion de manifiestos Kubernetes multi-documento en YAML.
- Generacion de Dockerfiles multi-stage y ficheros docker-compose v2.
- Generacion de modulos Terraform HCL2 para AWS, GCP y Azure.
- Generacion de plantillas AWS CloudFormation validadas con cfn-lint.
- Generacion de playbooks Ansible compatibles con ansible-core.
- Definiciones Proto3 y servicios gRPC validables con protoc.
- Consultas PostgreSQL 16/17 con politicas RLS.
- Politicas Google CEL (12 casos) y reglas OPA/Rego v1 (12 casos).
- Consultas PromQL validables con promql-parser.
- Configuraciones NGINX parseables por crossplane.
- Pipelines de GitHub Actions y GitLab CI con DAG.
- Salidas verificables por ejecucion frente a compiladores reales, lo que reduce alucinacion sintactica en estos dominios.
- Capacidades generales heredadas del modelo base Qwen3.5-4B (razonamiento, codigo, tool calling), aunque no se documentan explicitamente en la model card.

## Casos de uso

- Generacion de manifiestos Kubernetes en pipelines de despliegue: el modelo produce YAML multi-documento que puede validarse con kubeconform o kubectl --dry-run antes de aplicarse, con una tasa reportada del 100% All-Pass@1 en PrismK8s (n=100).
- Revision y generacion de Dockerfiles en CI: util para proponer Dockerfiles multi-stage optimizados (99% All-Pass@1 en PrismDocker) y reducir tamano de imagen en pipelines de build.
- Generacion de modulos Terraform para infraestructura cloud: el modelo puede redactar HCL2 para AWS/GCP/Azure con 68% All-Pass@1, adecuado como borrador que se valida con terraform validate y terraform plan en staging.
- Autoría de pipelines de GitHub Actions y GitLab CI: con 89% y 100% All-Pass@1 respectivamente, el modelo puede proponer workflows completos que se validan con actionlint o el schema de GitLab antes de fusionar.
- Generacion de definiciones Proto3 y stubs gRPC: util en equipos que definen contratos de servicio, con validacion posterior con protoc y buf lint (84% All-Pass@1 en PrismProto).
- Redaccion de politicas OPA/Rego y Google CEL: el modelo puede proponer reglas de autorizacion que se validan con opa test o el evaluador de CEL (69% y 84% All-Pass@1 respectivamente).
- Generacion de consultas SQL con RLS para PostgreSQL: util para proponer politicas de seguridad a nivel de fila que se validan con libpg_query antes de migrar (99% All-Pass@1 en PrismPostgres).
- Generacion de configuraciones NGINX y consultas PromQL para observabilidad: el modelo produce configuraciones parseables (100% en NGINX, 78% en PromQL) que se pueden validar con nginx -t y promtool check rules.
- Despliegue en entornos air-gapped: al ser un adaptador de 0,3 GB sobre un modelo de 4B, puede ejecutarse en estaciones de trabajo sin acceso a APIs externas, lo que encaja en entornos regulados donde no se permite enviar infraestructura a servicios en la nube.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 1.400 tareas held-out hard_test (n=100 por dominio), comparando el modelo base Qwen/Qwen3.5-4B con el adaptador y con el mejor modelo frontera zero-shot (n=500):

| Dominio (compilador de verificacion) | Base Qwen3.5-4B | PrismCloud-v3-4B | Ganancia | Mejor frontera zero-shot |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 64,00% | 89,00% | +25,00 pts | no disponible |
| PrismK8s (Kubernetes YAML) | 16,00% | 100,00% | +84,00 pts | no disponible |
| PrismDocker (Dockerfiles multi-stage) | 84,00% | 99,00% | +15,00 pts | no disponible |
| PrismTerraform (HCL2) | 32,00% | 68,00% | +36,00 pts | GPT-OSS-120B (87,60%) |
| PrismProto (protoc Proto3 + gRPC) | 10,00% | 84,00% | +74,00 pts | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (libpg_query PG17 + RLS) | 61,00% | 99,00% | +38,00 pts | Gemma-4-31B-IT (99,80%) |
| PrismCEL (Google CEL 12 casos) | 15,00% | 84,00% | +69,00 pts | Qwen3.8-27B (90,00%) |
| PrismPromQL (promql-parser + TSDB) | 20,00% | 78,00% | +58,00 pts | Gemma-4-31B-IT (68,00%) |
| PrismNginx (crossplane AST) | 49,00% | 100,00% | +51,00 pts | Qwen3.8-27B (89,20%) |
| PrismCFN (cfn-lint) | 0,00% | 100,00% | +100,00 pts | DeepSeek-V3.2 (49,60%) |
| PrismCompose (Compose Spec 2020-12) | 94,00% | 84,00% | -10,00 pts | DeepSeek-V3.2 (100,00%) |
| PrismAnsible (ansible-core) | 6,00% | 82,00% | +76,00 pts | Gemma-4-31B-IT (77,60%) |
| PrismGitLabCI (Draft-07 + DAG) | 0,00% | 100,00% | +100,00 pts | DeepSeek-V3.2 (88,20%) |
| PrismOPA (OPA v1.0.1 Rego v1 12 casos) | 0,00% | 69,00% | +69,00 pts | Gemma-4-31B-IT (50,60%) |
| Macro media 14 dominios | 32,21% | 88,29% | +56,08 pts | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa ~0,3 GB; el modelo base Qwen3.5-4B requiere aproximadamente 8-9 GB en FP16/BF16, ~4-5 GB en cuantizacion 8-bit y ~2,5-3 GB en cuantizacion 4-bit (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con >= 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070, A10G, L4); para cuantizacion 4-bit cabe en GPUs de 4-6 GB (GTX 1660, RTX 3050).
- Cabe en GPU de consumo: si, en GPUs consumer con >= 6-8 GB segun cuantizacion.
- Opciones de despliegue: el repo principal es un adaptador PEFT que se carga con transformers + peft sobre el modelo base; el autor publica una variante GGUF en `flintglass/PrismCloud-v3-4B-GGUF` para Ollama, llama.cpp y LM Studio. Para serving concurrente se puede usar vLLM o TGI cargando el adaptador LoRA, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCloud-v3-4B | 4B (base) + LoRA | no disponible | Macro 14 dominios: 88,29% All-Pass@1 | apache-2.0 | Hugging Face (adaptador PEFT + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Macro 14 dominios: 32,21% All-Pass@1 | no disponible | Hugging Face |
| Gemma-4-31B-IT (referencia zero-shot) | 31B | no disponible | Mejor frontera en Postgres (99,80%), Ansible (77,60%), OPA (50,60%) | no disponible | no disponible |
| DeepSeek-V3.2 (referencia zero-shot) | no disponible | no disponible | Mejor frontera en Proto (86,60%), Compose (100%), GitLabCI (88,20%), CFN (49,60%) | no disponible | no disponible |
| GPT-OSS-120B (referencia zero-shot) | 120B | no disponible | Mejor frontera en Terraform (87,60%) | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente con datos sinteticos en ingles generados por el autor, lo que puede introducir sesgos hacia los patrones de los corpus Prism y no cubrir convenciones reales de equipos o proveedores.
- Riesgo de alucinacion: aunque las salidas se verifican por ejecucion en entrenamiento, la model card advierte explicitamente que las salidas deben validarse en staging/CI antes de desplegar en produccion. El rendimiento en PrismTerraform (68%) y PrismOPA (69%) es notablemente inferior al resto.
- Regresion en un dominio: en PrismCompose el modelo obtiene 84% frente al 94% del base, una perdida de 10 puntos, por lo que no es una mejora universal.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveat de produccion: el repo principal contiene solo el adaptador LoRA (0,3 GB); para despliegue real hay que descargar el modelo base Qwen/Qwen3.5-4B y fusionar o cargar el adaptador, lo que anade dependencia de un modelo externo no incluido en este repo.
- La model card no documenta tool calling, agentes ni capacidades generales del modelo base; cualquier uso fuera de los 14 dominios de infraestructura debe evaluarse empiricamente.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/PrismCloud-v3-4B
- Variante GGUF: https://huggingface.co/flintglass/PrismCloud-v3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus de entrenamiento (14 datasets): flintglass/PrismGHA-Hard-Corpus, flintglass/PrismK8s-Hard-Corpus, flintglass/PrismDocker-Hard-Corpus, flintglass/PrismTerraform-Hard-Corpus, flintglass/PrismProto-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus, flintglass/PrismCEL-Hard-Corpus, flintglass/PrismPromQL-Hard-Corpus, flintglass/PrismNginx-Hard-Corpus, flintglass/PrismCFN-Hard-Corpus, flintglass/PrismCompose-Hard-Corpus, flintglass/PrismAnsible-Hard-Corpus, flintglass/PrismGitLabCI-Hard-Corpus, flintglass/PrismOPA-Hard-Corpus (todos en https://huggingface.co/flintglass)
