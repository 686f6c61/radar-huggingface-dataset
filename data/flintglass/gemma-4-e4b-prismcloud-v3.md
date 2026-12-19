# flintglass/Gemma-4-E4B-PrismCloud-v3

## Resumen

Gemma-4-E4B-PrismCloud-v3 es un adaptador LoRA (PEFT) desarrollado por el usuario flintglass sobre el modelo base `google/gemma-4-e4b-it`. Su objetivo es especializar un modelo pequeno de 4B parametros en la generacion y correccion de codigo de infraestructura y configuracion cloud-native: GitHub Actions, Kubernetes, Dockerfiles, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL, PromQL, NGINX, AWS CloudFormation, Docker Compose v2, Ansible Playbooks, GitLab CI y OPA Rego.

El adaptador se entrena sobre 21.000 tareas sinteticas verificadas por ejecucion, distribuidas en 14 corpus independientes (todos bajo licencia Apache-2.0). El autor reporta una mejora de macro media de 46,71% a 88,79% en Pass@1 sobre 1.400 tareas held-out, lo que lo convierte en un especialista de bajo coste para pipelines de DevOps que requieren validacion sintactica y semantica estricta sin depender de modelos frontera.

Es relevante porque demuestra que un modelo de 4B con un LoRA bien dirigido puede igualar o superar a modelos de 27B-120B en dominios de configuracion altamente estructurados, y porque el adaptador se distribuye bajo Apache-2.0 (aunque el modelo base Gemma tiene su propia licencia que debe respetarse).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma-4-E4B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador LoRA sobre base de ~4B; tamano del repo 0,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo PEFT; existe version GGUF publicada por el autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (adaptador); el modelo base Gemma tiene licencia propia |
| Formato de pesos | safetensors (PEFT LoRA); GGUF en repo hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado con la libreria PEFT sobre `google/gemma-4-e4b-it`. No se especifica en la informacion disponible el rango, alpha ni las capas objetivo del LoRA, ni la arquitectura interna exacta del base Gemma-4-E4B (transformer decoder-only con atencion estandar segun la familia Gemma).

El entrenamiento se realizo sobre 21.000 tareas sinteticas verificadas por ejecucion, repartidas en 14 corpus independientes: PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI y PrismOPA. Cada corpus usa un compilador o validador real (por ejemplo, `protoc`, `cfn-lint`, `libpg_query`, `promql-parser`, `ansible-core`, `OPA v1.0.1`, `crossplane AST` de NGINX) para verificar la salida generada. Los splits de train y validacion/hard_test son estrictamente disjuntos. No se indica si hubo RLHF, DPO o entrenamiento por preferencias; el autor solo menciona verificacion por ejecucion.

## Capacidades

- Generacion de manifiestos de Kubernetes multi-documento en YAML.
- Generacion de workflows de GitHub Actions y pipelines de GitLab CI con DAG.
- Generacion de Dockerfiles multi-stage y ficheros Docker Compose v2.
- Generacion de Terraform HCL2 para AWS, GCP y Azure.
- Generacion de esquemas Proto3 y definiciones gRPC.
- Generacion de SQL para PostgreSQL 16/17, incluidas politicas RLS.
- Generacion de expresiones Google CEL y reglas OPA Rego v1.
- Generacion de consultas PromQL y configuraciones NGINX.
- Generacion de plantillas AWS CloudFormation y playbooks Ansible.
- Capacidad de seguir instrucciones del modelo base (chat IT), heredada de `gemma-4-e4b-it`.
- No se documenta tool calling, function calling, modo thinking ni capacidades multimodales en la informacion disponible.
- Soporte multilingue limitado al ingles segun la metadata.

## Casos de uso

- Generacion de manifiestos de Kubernetes en pipelines de despliegue: el modelo produce YAML multi-documento validable con `kubectl --dry-run` o kubeconform, reduciendo el tiempo de escritura manual de Deployments, Services, HPA e Ingress.
- Revision de workflows de GitHub Actions y GitLab CI: puede generar y corregir ficheros YAML con sintaxis y DAG validos, util en repos con muchos pipelines y cambios frecuentes.
- Generacion de Terraform para aprovisionamiento multi-cloud: produce HCL2 para AWS, GCP y Azure que se valida con `terraform validate` antes de aplicar, adecuado para equipos de plataforma que mantienen modulos repetitivos.
- Escritura de Dockerfiles multi-stage optimizados: genera Dockerfiles con etapas de build y runtime separadas, verificables con `hadolint` y build real en CI.
- Definicion de APIs gRPC y esquemas Proto3: genera ficheros `.proto` compilables con `protoc`, util en equipos que disenan microservicios y necesitan contratos consistentes.
- Politicas de autorizacion en OPA Rego y expresiones CEL: genera reglas para control de acceso y validacion de admision en Kubernetes, verificables con `opa test` y el compilador CEL.
- Consultas PromQL y paneles de monitorizacion: genera queries complejas para alertas y dashboards, validadas contra `promql-parser` y el TSDB.
- Configuracion de NGINX y playbooks Ansible: produce configuraciones de proxy reverso y automatizacion de aprovisionamiento verificables con `nginx -t` y `ansible-lint`.
- Generacion de SQL con Row-Level Security en PostgreSQL: crea tablas, politicas y consultas validables con `libpg_query` y un servidor PG17 real.
- Infraestructura como codigo en CloudFormation: genera plantillas JSON/YAML validadas con `cfn-lint`, util en entornos AWS con requisitos de compliance.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 1.400 tareas held-out `hard_test` (100 por dominio), Pass@1 con verificacion por compilador real:

| Dominio (compilador de verificacion) | Base Gemma-4-E4B-IT | PrismCloud-v3 | Ganancia | Mejor frontera zero-shot (n=500) |
|---|---:|---:|---:|---|
| GitHub Actions | 57,00% | 85,00% | +28,00 pts | no disponible |
| Kubernetes multi-doc YAML | 84,00% | 100,00% | +16,00 pts | no disponible |
| Dockerfiles multi-stage | 95,00% | 92,00% | -3,00 pts | no disponible |
| Terraform HCL2 | 41,00% | 63,00% | +22,00 pts | GPT-OSS-120B (87,60%) |
| Proto3 + gRPC | 7,00% | 87,00% | +80,00 pts | DeepSeek-V3.2 (86,60%) |
| PostgreSQL 17 + RLS | 100,00% | 95,00% | -5,00 pts | Gemma-4-31B-IT (99,80%) |
| Google CEL | 35,00% | 82,00% | +47,00 pts | Qwen3.8-27B (90,00%) |
| PromQL | 20,00% | 81,00% | +61,00 pts | Gemma-4-31B-IT (68,00%) |
| NGINX | 67,00% | 99,00% | +32,00 pts | Qwen3.8-27B (89,20%) |
| CloudFormation | 0,00% | 100,00% | +100,00 pts | DeepSeek-V3.2 (49,60%) |
| Docker Compose v2 | 78,00% | 88,00% | +10,00 pts | DeepSeek-V3.2 (100,00%) |
| Ansible Playbooks | 16,00% | 100,00% | +84,00 pts | Gemma-4-31B-IT (77,60%) |
| GitLab CI | 54,00% | 100,00% | +46,00 pts | DeepSeek-V3.2 (88,20%) |
| OPA Rego v1 | 0,00% | 71,00% | +71,00 pts | Gemma-4-31B-IT (50,60%) |
| **Macro media 14 dominios** | **46,71%** | **88,79%** | **+42,08 pts** | — |

Nota: en Dockerfiles y PostgreSQL el adaptador retrocede ligeramente respecto al base, por lo que conviene validar esas dos areas en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Gemma-4-E4B con cuantizacion Q4 ronda 3-4 GB; en FP16 alrededor de 8-10 GB. El adaptador LoRA anade un overhead minimo (repo de 0,6 GB).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para cuantizacion Q4/Q5; A100/H100 solo si se sirve en FP16 con alto throughput.
- Cabe en GPU consumer: si, en GPUs con 8 GB o mas usando cuantizacion GGUF Q4.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante el repo hermano `flintglass/Gemma-4-E4B-PrismCloud-v3-GGUF`; vLLM y TGI para servir el base con el adaptador PEFT en FP16.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominios cloud | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismCloud-v3 | ~4B + LoRA | no disponible | Macro 88,79% (14 dominios) | Apache-2.0 (adaptador) | Hugging Face (PEFT y GGUF) |
| google/gemma-4-e4b-it | ~4B | no disponible | Macro 46,71% | Licencia Gemma | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | Mejor frontera en PG (99,8%) y Ansible (77,6%) | Licencia Gemma | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | Mejor en Compose (100%) y GitLab CI (88,2%) | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | Mejor en Terraform (87,6%) | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | Mejor en CEL (90%) y NGINX (89,2%) | no disponible | no disponible |

La ventaja clave de PrismCloud-v3 frente a los modelos frontera es el coste: ejecuta en una GPU consumer con cuantizacion Q4 y obtiene resultados competitivos o superiores en 12 de los 14 dominios evaluados.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el autor recomienda validar toda salida en staging o CI antes de desplegar en produccion.
- Retroceso medido respecto al base en Dockerfiles (-3 pts) y PostgreSQL (-5 pts); no asumir mejora uniforme en todos los dominios.
- Solo soporta ingles; no hay evaluacion en castellano ni otros idiomas.
- No se documenta tool calling, function calling, modo thinking ni capacidades multimodales.
- La licencia Apache-2.0 aplica al adaptador, pero el modelo base Gemma tiene su propia licencia con restricciones de uso comercial que deben respetarse.
- Riesgo de alucinacion en configuraciones no cubiertas por los 14 dominios de entrenamiento; fuera de ese conjunto el comportamiento es el del base.
- Longitud de contexto no documentada; conviene verificar en la model card del base Gemma-4-E4B-IT.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face (adaptador PEFT): https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud-v3
- Repositorio GGUF para Ollama/llama.cpp/LM Studio: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud-v3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Corpus de entrenamiento (14 datasets): flintglass/PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus, PrismOPA-Hard-Corpus (todos bajo el espacio de nombres flintglass en Hugging Face).
