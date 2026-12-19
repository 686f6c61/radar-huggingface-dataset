# flintglass/PrismCloud-v3-9B

## Resumen

PrismCloud-v3-9B es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-9B, especializado en 14 dominios de infraestructura cloud, DevOps, IaC, configuración, datos y políticas. El entrenamiento se realizó sobre 21.000 tareas sintéticas verificadas por ejecución, procedentes de 14 corpus propios del autor (GitHub Actions, Kubernetes, Dockerfiles, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL, PromQL, NGINX, CloudFormation, Docker Compose v2, Ansible, GitLab CI y OPA Rego).

El modelo destaca por su enfoque de verificación por compilador: cada tarea se valida con el parser o linter real del dominio (protoc, cfn-lint, ansible-core, promql-parser, crossplane para NGINX, libpg_query, OPA v1.0.1, esquemas Draft-07/2020-12, etc.), lo que permite medir Pass@1 de forma objetiva. Según la model card, la media macro de 14 dominios pasa del 47,21% del modelo base al 91,79% con el adaptador, una mejora de +44,58 puntos sobre 1.400 tareas held-out.

Es relevante porque ofrece una alternativa local y con licencia Apache-2.0 para tareas de generación de configuración e infraestructura, donde los modelos generalistas suelen fallar por sintaxis o semántica de dominio. El tamaño del repositorio (0,5 GB) corresponde a los pesos del adaptador LoRA, no al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parametros totales | 9B en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio; existe una version GGUF publicada por el autor (flintglass/PrismCloud-v3-9B-GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parametros. El adaptador se distribuye en formato PEFT con pesos safetensors, lo que implica cargar primero el modelo base y aplicar el adaptador encima. No se especifican rango, alpha ni modulos objetivo del LoRA en la informacion disponible.

El entrenamiento se realizo exclusivamente sobre datos sinteticos con licencia Apache-2.0, repartidos en 14 corpus independientes, uno por dominio, con particiones train y validation/hard_test estrictamente disjuntas. Cada ejemplo esta verificado por ejecucion contra el compilador o linter real del dominio, lo que reduce el ruido de etiquetas frente a datasets generados sin validacion. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de configuracion de infraestructura en 14 dominios: GitHub Actions, Kubernetes (YAML multi-documento), Dockerfiles multi-stage, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con Row Level Security, Google CEL, PromQL, NGINX, AWS CloudFormation, Docker Compose v2, Ansible Playbooks, GitLab CI y OPA Rego v1.
- Generacion de consultas y politicas en lenguajes de dominio especificos (SQL con RLS, Rego, CEL, PromQL).
- Capacidad multilingue limitada al ingles segun la metadata del modelo.
- No se documenta soporte de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- El modelo base Qwen3.5-9B puede aportar capacidades generales de razonamiento y codigo, pero la model card no las detalla para este adaptador.

## Casos de uso

- Generacion de pipelines de CI/CD en GitHub Actions y GitLab CI: el modelo produce YAML validado contra los esquemas Draft-07 y la logica DAG de GitLab, y puede integrarse en un flujo de revision de pull requests para proponer o corregir workflows antes de fusionar.
- Provision de infraestructura con Terraform HCL2: util para generar modulos y recursos multi-cloud (AWS, GCP, Azure) que pasan validacion sintactica, reduciendo iteraciones manuales en revisiones de IaC.
- Plantillas de CloudFormation: el salto de 5% a 98% en este dominio lo hace adecuado para equipos que mantienen stacks de AWS y necesitan borradores de plantillas que pasen cfn-lint antes de desplegar.
- Politicas y consultas de observabilidad: generacion de PromQL para alertas y dashboards, y de expresiones CEL para reglas de autorizacion, con verificacion previa contra el parser correspondiente.
- Definicion de APIs gRPC con Proto3: el modelo puede redactar ficheros .proto y stubs que compilan con protoc, util en equipos que disenan contratos entre microservicios.
- Politicas de seguridad y compliance en OPA Rego: generacion de reglas Rego v1 que pasan OPA v1.0.1, aplicable a controles de admission en Kubernetes o autorizacion de servicios.
- Configuracion de PostgreSQL con Row Level Security: generacion de politicas RLS y consultas validadas con libpg_query para entornos multi-tenant.
- Automatizacion con Ansible Playbooks: redaccion de playbooks que pasan ansible-core, util para equipos de SRE que mantienen configuracion de servidores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.400 tareas held-out `hard_test` (100 por dominio), con verificacion por compilador real:

| Dominio | Base Qwen/Qwen3.5-9B | PrismCloud-v3-9B | Ganancia |
|---|---:|---:|---:|
| GitHub Actions | 72,00% | 89,00% | +17,00 pts |
| Kubernetes | 86,00% | 98,00% | +12,00 pts |
| Dockerfiles | 96,00% | 97,00% | +1,00 pts |
| Terraform HCL2 | 64,00% | 84,00% | +20,00 pts |
| Proto3 + gRPC | 7,00% | 84,00% | +77,00 pts |
| PostgreSQL 17 + RLS | 59,00% | 97,00% | +38,00 pts |
| Google CEL | 57,00% | 88,00% | +31,00 pts |
| PromQL | 29,00% | 83,00% | +54,00 pts |
| NGINX | 99,00% | 100,00% | +1,00 pts |
| CloudFormation | 5,00% | 98,00% | +93,00 pts |
| Docker Compose v2 | 86,00% | 93,00% | +7,00 pts |
| Ansible | 0,00% | 100,00% | +100,00 pts |
| GitLab CI | 0,00% | 100,00% | +100,00 pts |
| OPA Rego v1 | 1,00% | 74,00% | +73,00 pts |
| Media macro 14 dominios | 47,21% | 91,79% | +44,58 pts |

La model card compara ademas con modelos frontier zero-shot (n=500) en algunos dominios: GPT-OSS-120B en Terraform (87,60%), DeepSeek-V3.2 en Proto (86,60%), CloudFormation (49,60%) y Compose (100,00%), Gemma-4-31B-IT en PostgreSQL (99,80%), PromQL (68,00%) y Ansible (77,60%), Qwen3.8-27B en CEL (90,00%) y NGINX (89,20%). No se detallan metodologias de esos modelos comparados.

## Requisitos de hardware

- VRAM estimada para el modelo base Qwen3.5-9B en BF16: alrededor de 18 GB; en cuantizacion 8-bit, aproximadamente 9-10 GB; en 4-bit, aproximadamente 5-6 GB. El adaptador LoRA anade un consumo marginal.
- GPU recomendadas para precision completa: A100 40GB, H100, L40S; para cuantizacion 4-bit puede ejecutarse en RTX 4090 (24 GB) y potencialmente en GPUs consumer de 12-16 GB con cuantizacion agresiva.
- Cabe en GPU consumer con cuantizacion 4-bit o 8-bit; el autor publica una version GGUF (flintglass/PrismCloud-v3-9B-GGUF) pensada para Ollama, llama.cpp y LM Studio.
- Opciones de despliegue: vLLM o TGI cargando el modelo base y aplicando el adaptador PEFT; llama.cpp/Ollama con la version GGUF; LM Studio con la version GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominios IaC/DevOps | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCloud-v3-9B | 9B (base) + LoRA | No disponible | Media macro 91,79% en 14 dominios verificados | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Media macro 47,21% en los mismos 14 dominios | Segun modelo base | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | Proto 86,60%, CloudFormation 49,60%, Compose 100,00%, GitLab CI 88,20% (zero-shot) | No disponible | Referenciado en model card |
| Gemma-4-31B-IT | 31B | No disponible | PostgreSQL 99,80%, PromQL 68,00%, Ansible 77,60%, OPA 50,60% (zero-shot) | No disponible | Referenciado en model card |

La comparativa con modelos frontier se basa en datos de la propia model card y no se detalla la metodologia; los modelos base y frontier tienen tamanos y contextos distintos.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos verificados por ejecucion; el autor recomienda validar toda IaC, SQL, configuracion y playbooks generados en staging o CI antes de llevarlos a produccion.
- Riesgo de alucinacion en dominios no cubiertos por los 14 corpus o en configuraciones que requieran conocimiento de infraestructura especifica del usuario.
- El adaptador solo esta entrenado en ingles; el soporte multilingue depende del modelo base y no esta garantizado.
- La evaluacion es sobre tareas held-out del mismo autor y mismo pipeline de verificacion; no hay evaluacion independiente publicada.
- El modelo es un adaptador PEFT: requiere cargar Qwen/Qwen3.5-9B por separado, lo que anade complejidad de despliegue frente a un modelo unico.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen3.5-9B antes de desplegar en produccion.
- No se documentan sesgos conocidos, longitud de contexto ni restricciones adicionales en la informacion disponible.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/PrismCloud-v3-9B
- Version GGUF (Ollama, llama.cpp, LM Studio): https://huggingface.co/flintglass/PrismCloud-v3-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus de entrenamiento (14 repositorios): flintglass/PrismGHA-Hard-Corpus, flintglass/PrismK8s-Hard-Corpus, flintglass/PrismDocker-Hard-Corpus, flintglass/PrismTerraform-Hard-Corpus, flintglass/PrismProto-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus, flintglass/PrismCEL-Hard-Corpus, flintglass/PrismPromQL-Hard-Corpus, flintglass/PrismNginx-Hard-Corpus, flintglass/PrismCFN-Hard-Corpus, flintglass/PrismCompose-Hard-Corpus, flintglass/PrismAnsible-Hard-Corpus, flintglass/PrismGitLabCI-Hard-Corpus, flintglass/PrismOPA-Hard-Corpus (todos en https://huggingface.co/datasets/).
