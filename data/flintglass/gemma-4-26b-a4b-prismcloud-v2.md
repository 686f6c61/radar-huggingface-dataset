# flintglass/Gemma-4-26B-A4B-PrismCloud-v2

## Resumen

Gemma-4-26B-A4B-PrismCloud-v2 es un adaptador PEFT LoRA publicado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it. Su objetivo es especializar un modelo de arquitectura Mixture-of-Experts (26B parametros totales, ~4B activos por token segun la nomenclatura A4B) en doce dominios de infraestructura cloud, DevOps y configuracion: GitHub Actions, Kubernetes, Dockerfiles, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL, Prometheus PromQL, NGINX, AWS CloudFormation, Docker Compose v2 y Ansible.

El adaptador se entrena sobre 18.000 tareas sinteticas verificadas por ejecucion (compiladores reales como protoc, libpg_query, cfn-lint, ansible-core, promql-parser o el AST de NGINX) y se distribuye con licencia Apache-2.0. El autor reporta una mejora de 45,42% a 91,25% en el macro promedio de Pass@1 sobre 1.200 tareas held-out, lo que lo convierte en una propuesta relevante para equipos que quieran un modelo local especializado en IaC y configuracion sin depender de APIs externas.

Al ser un adaptador LoRA (repo de 0,3 GB), no es un modelo autonomo: requiere cargar el base google/gemma-4-26b-a4b-it y aplicar los pesos PEFT. El autor publica ademas una version GGUF empaquetada para Ollama, llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada del base google/gemma-4-26b-a4b-it) |
| Parametros totales | 26B (modelo base); el adaptador LoRA ocupa 0,3 GB |
| Parametros activos | ~4B (denominacion A4B del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta ficha; el autor referencia una version GGUF aparte para llama.cpp/Ollama |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); GGUF en el repo hermano Gemma-4-26B-A4B-PrismCloud-v2-GGUF |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26b-a4b-it es un transformer con arquitectura Mixture-of-Experts de 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. Sobre el se aplica un adaptador LoRA (PEFT) que especializa el comportamiento en generacion de artefactos de infraestructura y configuracion.

El entrenamiento se realizo exclusivamente sobre datos sinteticos Apache-2.0 verificados por ejecucion, procedentes de doce corpus independientes (PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose y PrismAnsible), con particiones train/validation/hard_test estrictamente disjuntas. La verificacion se hace con los compiladores o linters reales de cada dominio (protoc, libpg_query, cfn-lint, ansible-core, promql-parser, crossplane AST de NGINX, Compose Spec Draft 2020-12, etc.), lo que reduce el riesgo de artefactos sintacticamente plausibles pero invalidos. No se documenta en la informacion disponible el uso de RLHF, DPO ni datos humanos.

## Capacidades

- Generacion de configuracion y codigo de infraestructura en doce dominios: GitHub Actions, Kubernetes YAML multi-documento, Dockerfiles multi-stage, Terraform HCL2 (AWS/GCP/Azure), Proto3 + gRPC, PostgreSQL 16/17 con Row-Level Security, Google CEL, Prometheus PromQL, NGINX, AWS CloudFormation, Docker Compose v2 y Ansible Playbooks.
- Razonamiento tecnico orientado a validacion: los datos de entrenamiento estan verificados por compiladores reales, por lo que el modelo tiende a producir artefactos que pasan linters y parsers.
- Generacion de consultas y politicas (SQL con RLS, CEL, PromQL) sujetas a validacion de parser.
- Capacidad multilingue limitada al ingles segun la metadata del modelo.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de pipelines de CI/CD en GitHub Actions: el modelo produce workflows YAML validos sintacticamente y con estructura coherente de jobs, triggers y matrices, util como borrador asistido en repositorios con muchos servicios.
- Manifiestos de Kubernetes multi-documento: generacion de Deployments, Services, ConfigMaps, HPA y NetworkPolicies coherentes entre si, con validacion posterior con kubectl o kubeconform.
- Infraestructura como codigo en Terraform: redaccion de modulos HCL2 para AWS, GCP o Azure, con providers y recursos correctamente tipados, util para prototipado rapido de stacks.
- Definiciones de API en Proto3 y gRPC: generacion de ficheros .proto con mensajes, servicios y campos bien tipados que compilan con protoc.
- Consultas PostgreSQL con RLS: redaccion de politicas de seguridad a nivel de fila y consultas complejas verificables con libpg_query.
- Politicas de autorizacion en Google CEL: generacion de expresiones CEL para control de acceso en sistemas tipo IAM o Envoy, validables con el compilador de CEL.
- Alertas y consultas PromQL: creacion de expresiones de agregacion, funciones de rate y reglas de alerta para Prometheus, verificables con promql-parser.
- Configuracion de NGINX y Docker Compose: generacion de bloques server, upstream, location y ficheros compose multi-servicio con volumenes y redes.
- Plantillas de CloudFormation y playbooks de Ansible: redaccion de stacks YAML/JSON validables con cfn-lint y playbooks ejecutables con ansible-core.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 1.200 tareas held-out hard_test (100 por dominio), medidos como Pass@1 con verificacion por compilador:

| Dominio | Base gemma-4-26b-a4b-it | PrismCloud-v2 | Ganancia |
|---|---:|---:|---:|
| GitHub Actions | 40,00% | 88,00% | +48,00 pts |
| Kubernetes | 33,00% | 100,00% | +67,00 pts |
| Dockerfiles | 93,00% | 94,00% | +1,00 pts |
| Terraform HCL2 | 48,00% | 70,00% | +22,00 pts |
| Proto3 + gRPC | 39,00% | 92,00% | +53,00 pts |
| PostgreSQL + RLS | 100,00% | 100,00% | +0,00 pts |
| Google CEL | 48,00% | 90,00% | +42,00 pts |
| PromQL | 15,00% | 84,00% | +69,00 pts |
| NGINX | 4,00% | 100,00% | +96,00 pts |
| CloudFormation | 7,00% | 100,00% | +93,00 pts |
| Docker Compose | 58,00% | 90,00% | +32,00 pts |
| Ansible | 60,00% | 87,00% | +27,00 pts |
| **Macro promedio** | **45,42%** | **91,25%** | **+45,83 pts** |

El autor incluye ademas referencias de modelos frontier zero-shot (n=500) en algunos dominios: GPT-OSS-120B en Terraform (87,60%), DeepSeek-V3.2 en Proto (86,60%), CEL (90,00% con Qwen3.8-27B), Compose (100,00%) y CloudFormation (49,60%), Gemma-4-31B-IT en PostgreSQL (99,80%), PromQL (68,00%) y Ansible (77,60%), y Qwen3.8-27B en NGINX (89,20%). No se publican resultados en benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un MoE de 26B totales y ~4B activos, en precision BF16 se situa en torno a 52-56 GB de pesos; en cuantizacion 8-bit aproximadamente 28-30 GB; en 4-bit aproximadamente 15-17 GB. El adaptador LoRA anade solo 0,3 GB.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16 con contexto largo; L40S 48GB o RTX 6000 Ada para 8-bit; dos RTX 4090 24GB o una RTX 5090 32GB para cuantizacion 4-bit.
- Cabe en GPU consumer: si, en configuraciones 4-bit con 24 GB o mas de VRAM, siempre que el runtime soporte el modelo base Gemma-4 MoE.
- Opciones de despliegue: vLLM y TGI para el adaptador PEFT sobre el base; llama.cpp, Ollama y LM Studio usando el repo hermano GGUF del autor; transformers con peft para carga directa del adaptador.
- Latencia y throughput: no disponible en la informacion proporcionada. Al ser MoE con ~4B activos, el throughput esperado es sustancialmente mayor que el de un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismCloud-v2 | 26B totales / ~4B activos + LoRA | no disponible | Apache-2.0 | Especialista en IaC/DevOps (12 dominios) | PEFT LoRA + GGUF |
| google/gemma-4-26b-a4b-it (base) | 26B / ~4B activos | no disponible | Apache-2.0 | Generalista | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | no disponible | Generalista | Hugging Face (referenciado en benchmarks) |
| DeepSeek-V3.2 | no disponible | no disponible | no disponible | Generalista frontier | Referenciado en benchmarks |
| Qwen3.8-27B | 27B | no disponible | no disponible | Generalista | Referenciado en benchmarks |

La comparativa directa con alternativas especializadas en IaC no esta disponible en la informacion proporcionada; los modelos frontier citados se usan en la model card como referencia zero-shot, no como especialistas.

## Limitaciones y advertencias

- Es un adaptador LoRA: no funciona de forma autonoma, requiere cargar google/gemma-4-26b-a4b-it y aplicar los pesos PEFT con versiones compatibles de transformers y peft.
- Entrenado exclusivamente con datos sinteticos: aunque verificados por compilador, pueden existir sesgos de distribucion que no cubran configuraciones reales de produccion.
- El autor recomienda validar todo artefacto generado (IaC, SQL, configuraciones, playbooks) en staging o CI antes de desplegarlo en produccion.
- Riesgo de alucinacion en parametros, nombres de recursos o versiones de API no presentes en el corpus de entrenamiento.
- Idioma: solo ingles. No se garantiza calidad en castellano ni en otros idiomas.
- Ventana de contexto: no disponible; no se puede asumir un contexto largo sin verificacion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-26b-a4b-it tiene sus propios terminos que deben respetarse al combinarse con el adaptador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v2
- Version GGUF para Ollama/llama.cpp/LM Studio: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus de entrenamiento (ejemplos): https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCompose-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
