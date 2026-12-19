# flintglass/Gemma-4-26B-A4B-PrismCloud-v3

## Resumen

Gemma-4-26B-A4B-PrismCloud-v3 es un adaptador LoRA (PEFT) desarrollado por flintglass sobre el modelo base `google/gemma-4-26b-a4b-it`, orientado a tareas de infraestructura como codigo, DevOps y cloud-native. El adaptador se entrena sobre 21.000 tareas sinteticas verificadas por ejecucion de 14 dominios distintos: GitHub Actions, Kubernetes, Dockerfiles, Terraform HCL2, Proto3/gRPC, PostgreSQL, Google CEL, PromQL, NGINX, CloudFormation, Docker Compose, Ansible, GitLab CI y OPA Rego.

El modelo base es un transformer Mixture-of-Experts de 26.000 millones de parametros totales con aproximadamente 4.000 millones activos (de ahi el sufijo A4B), lo que permite inferencia con un coste computacional cercano al de un modelo denso de 4B pese a la capacidad de representacion de uno de 26B. El adaptador ocupa solo 0,3 GB en el repositorio, lo que facilita su distribucion y aplicacion sobre los pesos del modelo base.

Su relevancia radica en que cubre de forma unificada 14 lenguajes de configuracion e infraestructura con verificacion por compilador real en cada dominio, obteniendo una mejora agregada de +47,24 puntos en All-Pass@1 respecto al modelo base (43,21% a 90,45%). Esta disenado para uso local en entornos donde no se puede depender de APIs externas por motivos de privacidad o cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base Gemma-4-26B-A4B); adaptador PEFT LoRA |
| Parametros totales | 26.000 millones (modelo base); adaptador LoRA no disponible en detalle |
| Parametros activos | Aproximadamente 4.000 millones (modelo base, sufijo A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio LoRA; existe version GGUF publicada aparte |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); version GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre `google/gemma-4-26b-a4b-it`, un transformer Mixture-of-Experts con 26B de parametros totales y unos 4B activos por token. El adaptador se entrena sobre 14 corpus sinteticos propios del autor (PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI y PrismOPA), todos ellos con licencia Apache-2.0 y con separacion estricta entre conjuntos de entrenamiento, validacion y `hard_test`.

El entrenamiento se apoya en verificacion por ejecucion: cada tarea se valida contra el compilador o parser real del dominio correspondiente (por ejemplo, `protoc` para Proto3, `cfn-lint` para CloudFormation, `libpg_query` para PostgreSQL, `ansible-core` para playbooks). El total de tareas asciende a 21.000 y el conjunto de evaluacion `hard_test` contiene 1.120 tareas (80 por dominio). No se especifica si hubo RLHF, DPO u otra fase de alineacion adicional sobre el modelo base.

## Capacidades

- Generacion de configuracion para 14 lenguajes de infraestructura: GitHub Actions, Kubernetes, Dockerfiles, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL, PromQL, NGINX, CloudFormation, Docker Compose v2, Ansible, GitLab CI y OPA Rego v1.
- Generacion de manifiestos multi-documento YAML y pipelines CI/CD con sintaxis validada.
- Escritura de consultas SQL con politicas de seguridad a nivel de fila (RLS) y de expresiones de politica en CEL y Rego.
- Generacion de configuraciones de proxy NGINX y consultas PromQL para series temporales.
- Soporte de function calling y tool calling heredado del modelo base Gemma-4.
- Razonamiento multi-paso para tareas de planificacion de infraestructura.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito ("thinking mode") en la informacion disponible.

## Casos de uso

- Generacion de pipelines de CI/CD en GitHub Actions o GitLab CI: el modelo produce ficheros YAML con sintaxis validada por esquema, util para equipos que necesitan prototipar workflows sin salir del entorno local.
- Provision de infraestructura como codigo en Terraform HCL2 para AWS, GCP o Azure: se usa como asistente que genera modulos y recursos completos, con verificacion posterior mediante `terraform validate` en el pipeline.
- Definicion de manifiestos de Kubernetes multi-documento: el modelo alcanza un 98,75% en All-Pass@1 sobre pruebas mantenidas, lo que lo hace adecuado para generar Deployments, Services, ConfigMaps y NetworkPolicies en entornos con requisitos de privacidad.
- Auditoria y generacion de politicas de seguridad en OPA Rego o Google CEL: util para escribir reglas de admision en Kubernetes o control de acceso, con verificacion contra los compiladores oficiales.
- Escritura de Dockerfiles multi-etapa y ficheros Docker Compose v2: el modelo puede proponer imagenes optimizadas y servicios completos, util en procesos de migracion de entornos locales a contenedores.
- Generacion de playbooks de Ansible y validacion de configuraciones NGINX: se emplea en automatizacion de aprovisionamiento de servidores y en revisiones de configuracion de proxy inverso.
- Consultas SQL sobre PostgreSQL 17 con RLS: el modelo puede redactar consultas complejas y politicas de acceso a nivel de fila, verificado contra `libpg_query`.
- Monitorizacion y alertas con PromQL: generacion de consultas para series temporales y reglas de alerta sobre Prometheus.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto `hard_test` (n = 1.120, 80 tareas por dominio):

| Dominio | Base Gemma-4-26B-A4B-IT | PrismCloud-v3 | Ganancia | Mejor modelo frontier zero-shot (n=500) |
|---|---:|---:|---:|---|
| GitHub Actions (PrismGHA) | 43,75% | 90,00% | +46,25 pts | no disponible |
| Kubernetes (PrismK8s) | 25,00% | 98,75% | +73,75 pts | no disponible |
| Dockerfiles (PrismDocker) | 95,00% | 93,75% | -1,25 pts | no disponible |
| Terraform HCL2 (PrismTerraform) | 46,25% | 72,50% | +26,25 pts | GPT-OSS-120B (87,60%) |
| Proto3/gRPC (PrismProto) | 35,00% | 90,00% | +55,00 pts | DeepSeek-V3.2 (86,60%) |
| PostgreSQL 17 + RLS (PrismPostgres) | 100,00% | 98,75% | -1,25 pts | Gemma-4-31B-IT (99,80%) |
| Google CEL (PrismCEL) | 45,00% | 95,00% | +50,00 pts | Qwen3.8-27B (90,00%) |
| PromQL (PrismPromQL) | 13,75% | 81,25% | +67,50 pts | Gemma-4-31B-IT (68,00%) |
| NGINX (PrismNginx) | 6,25% | 100,00% | +93,75 pts | Qwen3.8-27B (89,20%) |
| CloudFormation (PrismCFN) | 10,00% | 100,00% | +90,00 pts | DeepSeek-V3.2 (49,60%) |
| Docker Compose v2 (PrismCompose) | 57,50% | 92,50% | +35,00 pts | DeepSeek-V3.2 (100,00%) |
| Ansible (PrismAnsible) | 51,25% | 83,75% | +32,50 pts | Gemma-4-31B-IT (77,60%) |
| GitLab CI (PrismGitLabCI) | 61,25% | 100,00% | +38,75 pts | DeepSeek-V3.2 (88,20%) |
| OPA Rego v1 (PrismOPA) | 15,00% | 70,00% | +55,00 pts | Gemma-4-31B-IT (50,60%) |
| **Macro promedio 14 dominios** | **43,21%** | **90,45%** | **+47,24 pts** | — |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; los pesos del modelo base Gemma-4-26B-A4B en precision completa (BF16) rondarian unos 52 GB de VRAM, aunque no se especifica en la model card.
- Con cuantizacion de 8 bits el modelo base se situa en torno a 26 GB; con 4 bits, en torno a 13-15 GB. Estas cifras son estimaciones basadas en el tamano de 26B y no estan confirmadas en la documentacion del autor.
- GPU recomendadas para inferencia en BF16: A100 80GB, H100 80GB o configuraciones multi-GPU. Para cuantizacion 4-bit cabe en GPUs consumer de gama alta como RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Existe una version GGUF publicada aparte (`flintglass/Gemma-4-26B-A4B-PrismCloud-v3-GGUF`) para su uso en Ollama, llama.cpp y LM Studio.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y LM Studio (estas ultimas requieren la version GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominios cloud (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismCloud-v3 | 26B totales / ~4B activos + LoRA | no disponible | 90,45% macro All-Pass@1 en 14 dominios | Apache-2.0 | Hugging Face (LoRA y GGUF) |
| google/gemma-4-26b-a4b-it | 26B totales / ~4B activos | no disponible | 43,21% macro All-Pass@1 en los mismos 14 dominios | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | Mejor modelo zero-shot en 5 de 14 dominios segun la model card (p. ej. 99,80% en PostgreSQL, 77,60% en Ansible) | Apache-2.0 | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | Mejor zero-shot en Compose (100%) y GitLab CI (88,20%) | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | Mejor zero-shot en CEL (90,00%) y NGINX (89,20%) | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | Mejor zero-shot en Terraform (87,60%) | no disponible | no disponible |

## Limitaciones y advertencias

- El entrenamiento se realizo exclusivamente sobre datos sinteticos generados por el propio autor; el modelo puede degradarse frente a configuraciones reales con dependencias, plugins o extensiones no presentes en los corpus.
- El idioma soportado es unicamente el ingles; las peticiones o contenidos en castellano pueden degradar la calidad de las respuestas.
- El autor recomienda validar las configuraciones generadas en staging o CI antes de desplegarlas en produccion, dado que la verificacion por compilador no garantiza correccion semantica.
- En dos dominios (Dockerfiles y PostgreSQL) el adaptador empeora ligeramente respecto al modelo base (-1,25 puntos en ambos), por lo que puede ser preferible usar el modelo base para esas tareas.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar tareas con ficheros de configuracion extensos.
- Al ser un adaptador LoRA, requiere cargar primero el modelo base `google/gemma-4-26b-a4b-it`; no es un modelo autocontenido.
- Aunque la licencia del adaptador es Apache-2.0, el uso debe respetar tambien la licencia del modelo base Gemma-4.
- No se han publicado evaluaciones independientes ni resultados en benchmarks generales; todas las cifras proceden del autor del modelo.

## Enlaces

- Repositorio Hugging Face del adaptador LoRA: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v3
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus de entrenamiento (14 repositorios `flintglass/Prism*-Hard-Corpus`): https://huggingface.co/flintglass
