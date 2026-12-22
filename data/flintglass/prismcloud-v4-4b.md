# flintglass/PrismCloud-v4-4B

## Resumen

PrismCloud-v4-4B es un adaptador LoRA (PEFT) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B, especializado en 15 dominios de infraestructura cloud, IaC, CI/CD, Helm y politicas. El modelo cubre GitHub Actions, Kubernetes, Helm v3, Dockerfiles, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL, OPA Rego v1, PromQL, NGINX, AWS CloudFormation, Docker Compose v2, Ansible y GitLab CI.

El problema que resuelve es la generacion local de configuraciones y manifiestos tecnicos con verificacion de ejecucion: segun la model card, se entreno sobre 22.500 tareas sinteticas Apache-2.0 verificadas por compiladores reales, y reporta una mejora de 30,07% a 89,07% de All-Pass@1 en la media macro de los 15 dominios frente al modelo base. Es relevante porque ofrece una alternativa local y con licencia Apache-2.0 a modelos frontera para tareas de SRE y plataforma, con un tamano de 4B parametros que cabe en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B) con adaptador PEFT LoRA |
| Parametros totales | 4B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo LoRA; existe variante GGUF publicada aparte |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-4B. No se publican detalles de la arquitectura interna del base ni del rango, alpha o modulos objetivo del adaptador. El entrenamiento se realizo sobre 22.500 tareas sinteticas Apache-2.0 "execution-verified" extraidas de 15 corpus independientes (PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI, PrismOPA, PrismHelm), con particiones train y validation/hard_test estrictamente disjuntas.

La verificacion de ejecucion se realiza con compiladores y validadores reales por dominio: por ejemplo, `protoc` para Proto3, `libpg_query` para PostgreSQL 17, `promql-parser` (Rust) para PromQL, crossplane AST de NGINX, `cfn-lint` de AWS Labs para CloudFormation, `ansible-core` de Red Hat, esquema Draft-07 de GitLab CI, OPA v1.0.1 para Rego v1 y Helm v3.16.4 para charts de tres entornos. No se mencionan fases de RLHF o DPO.

## Capacidades

- Generacion de configuracion y manifiestos en 15 dominios de infraestructura y DevOps.
- Generacion de workflows de GitHub Actions y pipelines de GitLab CI con DAG.
- Manifiestos multi-documento de Kubernetes y charts de Helm v3 multi-entorno.
- Dockerfiles multi-stage y ficheros docker-compose v2.
- Terraform HCL2 para AWS, GCP y Azure.
- Esquemas Proto3 y definiciones gRPC.
- SQL para PostgreSQL 16/17 con row-level security.
- Politicas en Google CEL y OPA Rego v1.
- Consultas PromQL para Prometheus.
- Configuracion de NGINX, plantillas de CloudFormation y playbooks de Ansible.
- Salida orientada a validacion por compilador (execution-verified), pensada para pasar linters y validadores reales.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Generacion de pipelines de CI/CD: el modelo produce workflows de GitHub Actions y GitLab CI con dependencias DAG, validables con esquemas Draft-07 antes de fusionar en el repositorio.
- Provision de infraestructura como codigo: redacta modulos de Terraform HCL2 para AWS, GCP o Azure y plantillas de CloudFormation que pasan `cfn-lint`, utiles como borrador en revisiones de PR.
- Despliegue en Kubernetes: genera manifiestos multi-documento y charts de Helm v3 con valores separados por entorno (dev/staging/prod), listos para `helm lint` y `helm template`.
- Politicas de seguridad y compliance: escribe reglas OPA Rego v1 y expresiones CEL para control de acceso y validacion de admision en clusters.
- Observabilidad: construye consultas PromQL complejas para dashboards y alertas, verificables con `promql-parser`.
- Modelado de datos y API: define esquemas Proto3 con servicios gRPC y sentencias SQL para PostgreSQL 17 con politicas RLS.
- Automatizacion de configuracion: genera playbooks de Ansible y configuraciones de NGINX para aprovisionamiento de servidores y balanceadores.
- Asistente local para SRE: al ser un adaptador de 4B con licencia Apache-2.0, puede desplegarse en estaciones de trabajo o entornos air-gapped para consultas sobre infraestructura sin enviar datos a terceros.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre `hard_test` (n=100 por dominio, 1.500 tareas en total). La columna "Frontier zero-shot" refleja el mejor modelo frontera citado por el autor en cada dominio (n=500); no se especifica el modelo exacto en todos los casos.

| Dominio (compilador de verificacion) | Base Qwen3.5-4B | PrismCloud-v4-4B | Ganancia | Mejor frontera zero-shot |
|---|---:|---:|---:|---|
| GitHub Actions | 64,00% | 90,00% | +26,00 pts | no disponible |
| Kubernetes multi-doc YAML | 16,00% | 99,00% | +83,00 pts | no disponible |
| Dockerfiles multi-stage | 84,00% | 96,00% | +12,00 pts | no disponible |
| Terraform HCL2 | 32,00% | 72,00% | +40,00 pts | GPT-OSS-120B (87,60%) |
| Proto3 + gRPC | 10,00% | 87,00% | +77,00 pts | DeepSeek-V3.2 (86,60%) |
| PostgreSQL 17 + RLS | 61,00% | 92,00% | +31,00 pts | Gemma-4-31B-IT (99,80%) |
| Google CEL | 15,00% | 88,00% | +73,00 pts | Qwen3.8-27B (90,00%) |
| PromQL | 20,00% | 70,00% | +50,00 pts | Gemma-4-31B-IT (68,00%) |
| NGINX | 49,00% | 100,00% | +51,00 pts | Qwen3.8-27B (89,20%) |
| CloudFormation (`cfn-lint`) | 0,00% | 100,00% | +100,00 pts | DeepSeek-V3.2 (49,60%) |
| Docker Compose v2 | 94,00% | 84,00% | -10,00 pts | DeepSeek-V3.2 (100,00%) |
| Ansible Playbooks | 6,00% | 100,00% | +94,00 pts | Gemma-4-31B-IT (77,60%) |
| GitLab CI | 0,00% | 100,00% | +100,00 pts | DeepSeek-V3.2 (88,20%) |
| OPA Rego v1 | 0,00% | 71,00% | +71,00 pts | Gemma-4-31B-IT (50,60%) |
| Helm v3 | 0,00% | 87,00% | +87,00 pts | Qwen3.6-35B-A3B (57,80%) |
| **Media macro 15 dominios** | **30,07%** | **89,07%** | **+59,00 pts** | — |

Nota: en Docker Compose el adaptador empeora respecto al base (-10 pts), y en Terraform, PromQL y OPA queda por debajo del mejor modelo frontera citado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador LoRA sobre un base de 4B, la huella es la del modelo base mas el adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no se especifica, pero un modelo base de 4B parametros es compatible en principio con GPU de consumo de gama media-alta; el repo no lo confirma.
- Opciones de despliegue: el repo publica un adaptador PEFT (libreria `peft`); existe una variante GGUF publicada aparte (`flintglass/PrismCloud-v4-4B-GGUF`) orientada a Ollama, llama.cpp y LM Studio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa estructurada con modelos de la misma categoria (especialistas de IaC/DevOps). El autor cita resultados de modelos frontera genericos en zero-shot, pero no se han publicado comparativas con otros adaptadores especializados equivalentes.

| Modelo | Parametros | Contexto | Rendimiento (media 15 dominios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCloud-v4-4B | 4B (base) + LoRA | no disponible | 89,07% (hard_test, n=1.500) | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 30,07% | Apache-2.0 (segun repo base) | Hugging Face |
| Modelos frontera citados (GPT-OSS-120B, DeepSeek-V3.2, Gemma-4-31B-IT, Qwen3.8-27B) | 27B-120B | no disponible | variable por dominio (ver tabla de benchmarks) | variable | no disponible en detalle |

## Limitaciones y advertencias

- Entrenamiento 100% sintetico: el autor recomienda validar todo output en staging/CI antes de llevar a produccion.
- Sesgos conocidos: no documentados; al entrenarse solo en ingles, el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: presente como en cualquier LLM; la verificacion por compilador reduce pero no elimina errores semanticos o de seguridad.
- Rendimiento desigual: en Docker Compose el adaptador empeora respecto al base (-10 pts) y en Terraform, PromQL y OPA queda por debajo de modelos frontera.
- Contexto: no se especifica la longitud de contexto soportada, lo que dificulta planificar tareas con ficheros largos.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del modelo base Qwen/Qwen3.5-4B.
- El repo solo contiene el adaptador LoRA (0,3 GB); para inferencia hay que cargar el base y aplicar el adaptador, o usar la variante GGUF.
- El modelo no esta disenado para tareas generales fuera de los 15 dominios cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCloud-v4-4B
- Variante GGUF: https://huggingface.co/flintglass/PrismCloud-v4-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus de entrenamiento (referenciados en la model card): flintglass/PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus, PrismOPA-Hard-Corpus, PrismHelm-Hard-Corpus (todos bajo https://huggingface.co/flintglass/)
