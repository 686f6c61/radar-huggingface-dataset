# flintglass/PrismCloud-v4-9B

## Resumen

PrismCloud-v4-9B es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-9B, especializado en 15 dominios de infraestructura cloud, IaC, CI/CD y políticas. El modelo cubre GitHub Actions, Kubernetes, Helm v3, Dockerfiles, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL, OPA Rego v1, PromQL, NGINX, AWS CloudFormation, Docker Compose v2, Ansible y GitLab CI. Se entrenó sobre 22.500 tareas sintéticas verificadas por ejecución, con licencia Apache-2.0.

Su relevancia radica en que, según los datos del autor, eleva la tasa de acierto medio en 15 dominios del 44,07 % (modelo base) al 91,53 % (adaptador), una mejora de 47,46 puntos. Al ser un adaptador LoRA sobre un modelo de 9B, el repositorio ocupa solo 0,5 GB y puede combinarse con el modelo base para despliegue local en entornos con recursos moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B (transformer) |
| Parametros totales | No disponible (adaptador LoRA; modelo base de 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; existe una variante GGUF publicada aparte (flintglass/PrismCloud-v4-9B-GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en la variante -GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante PEFT sobre el modelo base Qwen/Qwen3.5-9B. No se especifica en la informacion disponible la configuracion exacta del adaptador (rango, alpha, modulos objetivo) ni la arquitectura interna del modelo base mas alla de ser un transformer de 9B.

El entrenamiento se realizo sobre 22.500 tareas sinteticas verificadas por ejecucion, procedentes de 15 corpus independientes de Flintglass (PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI, PrismOPA y PrismHelm). Los splits de entrenamiento y de evaluacion (validation/hard_test) son estrictamente disjuntos. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La verificacion por ejecucion (execution-verified) implica que las tareas se validaron con compiladores o herramientas reales de cada dominio (por ejemplo, protoc, cfn-lint, ansible-core, promql-parser, Helm v3.16.4).

## Capacidades

- Generacion de configuracion y manifiestos para 15 lenguajes y dominios de infraestructura: GitHub Actions, Kubernetes, Helm v3, Dockerfiles, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL, OPA Rego v1, PromQL, NGINX, AWS CloudFormation, Docker Compose v2, Ansible y GitLab CI.
- Generacion de codigo de infraestructura (IaC) y politicas sujetas a validacion sintactica y de ejecucion.
- Razonamiento tecnico especifico de cada dominio (por ejemplo, reglas de politicas CEL de 12 casos, consultas PromQL validadas con parser Rust y TSDB).
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de pipelines de CI/CD: el modelo puede producir ficheros de GitHub Actions y GitLab CI validos sintacticamente (86 % y 100 % en los benchmarks del autor respectivamente), integrables en repositorios como plantillas revisables antes de fusionar.
- Provision de infraestructura como codigo: generacion de modulos Terraform HCL2 para AWS, GCP y Azure (86 % de acierto reportado), util para acelerar la creacion de plantillas en equipos de plataforma.
- Definicion de infraestructura Kubernetes y Helm: produccion de manifiestos multi-documento YAML (99 %) y charts de Helm v3 (83 %) para entornos de tres etapas, reduciendo el trabajo manual de configuracion.
- Politicas de seguridad y cumplimiento: redaccion de reglas OPA Rego v1 (71 %) y expresiones Google CEL (89 %) para validaciones de acceso, autorizacion y politicas de admision.
- Consultas y esquemas de bases de datos: generacion de SQL para PostgreSQL 16/17 con row-level security (97 %) y definiciones de servicios Proto3/gRPC (88 %).
- Observabilidad y monitorizacion: construccion de consultas PromQL (76 %) y configuraciones de NGINX (100 %) para paneles y alertas.
- Orquestacion de configuracion: generacion de playbooks de Ansible (100 %) y ficheros Docker Compose v2 (100 %) para despliegues de aplicaciones.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 1.500 tareas held-out hard_test (100 por dominio):

| Dominio | Base Qwen3.5-9B | PrismCloud-v4-9B | Ganancia | Mejor frontier zero-shot |
|---|---:|---:|---:|---|
| GitHub Actions | 72,00 % | 86,00 % | +14,00 pts | no disponible |
| Kubernetes | 86,00 % | 99,00 % | +13,00 pts | no disponible |
| Dockerfiles | 96,00 % | 98,00 % | +2,00 pts | no disponible |
| Terraform HCL2 | 64,00 % | 86,00 % | +22,00 pts | GPT-OSS-120B (87,60 %) |
| Proto3 + gRPC | 7,00 % | 88,00 % | +81,00 pts | DeepSeek-V3.2 (86,60 %) |
| PostgreSQL 17 + RLS | 59,00 % | 97,00 % | +38,00 pts | Gemma-4-31B-IT (99,80 %) |
| Google CEL | 57,00 % | 89,00 % | +32,00 pts | Qwen3.8-27B (90,00 %) |
| PromQL | 29,00 % | 76,00 % | +47,00 pts | Gemma-4-31B-IT (68,00 %) |
| NGINX | 99,00 % | 100,00 % | +1,00 pts | Qwen3.8-27B (89,20 %) |
| CloudFormation | 5,00 % | 100,00 % | +95,00 pts | DeepSeek-V3.2 (49,60 %) |
| Docker Compose | 86,00 % | 100,00 % | +14,00 pts | DeepSeek-V3.2 (100,00 %) |
| Ansible | 0,00 % | 100,00 % | +100,00 pts | Gemma-4-31B-IT (77,60 %) |
| GitLab CI | 0,00 % | 100,00 % | +100,00 pts | DeepSeek-V3.2 (88,20 %) |
| OPA Rego v1 | 1,00 % | 71,00 % | +70,00 pts | Gemma-4-31B-IT (50,60 %) |
| Helm v3 | 0,00 % | 83,00 % | +83,00 pts | Qwen3.6-35B-A3B (57,80 %) |
| Media macro 15 dominios | 44,07 % | 91,53 % | +47,46 pts | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al ser un adaptador LoRA sobre un modelo base de 9B, los requisitos de inferencia son los del modelo base Qwen/Qwen3.5-9B mas el pequeno coste del adaptador (repositorio de 0,5 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible. Existe una variante GGUF (flintglass/PrismCloud-v4-9B-GGUF) pensada para Ollama, llama.cpp y LM Studio, lo que sugiere despliegue en equipos locales, pero no se detallan los requisitos concretos.
- Opciones de despliegue: PEFT con el modelo base; variante GGUF para Ollama, llama.cpp y LM Studio segun la model card. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 15 dominios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCloud-v4-9B | 9B (adaptador LoRA) | no disponible | 91,53 % | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 44,07 % | no disponible | Hugging Face |
| GPT-OSS-120B | 120B | no disponible | no disponible (Terraform 87,60 %) | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | no disponible (Proto 86,60 %, CloudFormation 49,60 %) | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | no disponible (PostgreSQL 99,80 %, PromQL 68,00 %) | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos generados por Flintglass (100 % Apache-2.0, execution-verified). El autor recomienda validar en staging/CI todo el IaC, charts de Helm, SQL, politicas y playbooks generados antes de desplegar en produccion.
- Soporte de idiomas limitado al ingles; no se garantiza calidad en castellano ni en otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base Qwen/Qwen3.5-9B para su uso.
- Aunque la licencia es Apache-2.0, conviene verificar la licencia del modelo base Qwen/Qwen3.5-9B antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia externa de uso en produccion.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/flintglass/PrismCloud-v4-9B
- Variante GGUF: https://huggingface.co/flintglass/PrismCloud-v4-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus de entrenamiento (15 datasets): flintglass/PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus, PrismOPA-Hard-Corpus, PrismHelm-Hard-Corpus (todos bajo https://huggingface.co/datasets/flintglass/)
