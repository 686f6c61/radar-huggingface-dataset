# flintglass/PrismCloud-v2-4B

## Resumen

PrismCloud-v2-4B es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-4B, especializado en 12 dominios de infraestructura cloud, DevOps, IaC y configuración. Cubre GitHub Actions, Kubernetes, Dockerfiles, Terraform HCL2, Proto3 con gRPC, PostgreSQL 16/17 con RLS, Google CEL, PromQL, NGINX, AWS CloudFormation, Docker Compose v2 y Ansible Playbooks. El adaptador se ha entrenado sobre 18.000 tareas sintéticas verificadas por ejecución (compiladores reales), extraídas de 12 corpus Apache-2.0 del propio autor.

El modelo resuelve un problema concreto: la generación fiable de artefactos de infraestructura que deben pasar validaciones sintácticas y semánticas estrictas (por ejemplo, `protoc`, `cfn-lint`, `ansible-core`, `libpg_query` o el parser de PromQL). El autor reporta una mejora de la tasa de aprobación macro en 12 dominios del 37,67 % al 90,00 % respecto al modelo base, lo que lo convierte en una alternativa local y de licencia permisiva frente a modelos frontera mucho más grandes en tareas de configuración e IaC.

Al estar distribuido como adaptador LoRA de 0,3 GB sobre un modelo base de 4B, el despliegue es ligero y puede ejecutarse en hardware de consumo, algo relevante para equipos que necesitan generación de infraestructura sin enviar configuración sensible a APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen/Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; tamano del adaptador LoRA no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (existe una variante GGUF publicada por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio PrismCloud-v2-4B-GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El adaptador se entrena sobre 18.000 tareas sinteticas verificadas por ejecucion, repartidas entre 12 corpus especificos del autor: PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus y PrismAnsible-Hard-Corpus. Los splits de entrenamiento y de evaluacion (`validation`/`hard_test`) son estrictamente disjuntos.

La innovacion tecnica principal es el uso de verificacion por ejecucion con compiladores reales para filtrar las tareas de entrenamiento y evaluacion: `protoc` para Proto3/gRPC, `libpg_query` para PostgreSQL 17, el parser de PromQL en Rust, el AST de crossplane de NGINX, `cfn-lint` de AWS Labs, `ansible-core` de Red Hat, el parser de CEL de Google y la especificacion Compose Draft 2020-12. No se menciona en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de configuracion de infraestructura en 12 dominios: GitHub Actions, Kubernetes (YAML multi-documento), Dockerfiles multi-stage, Terraform HCL2 (AWS/GCP/Azure), Proto3 + gRPC, PostgreSQL 16/17 con Row-Level Security, Google CEL, Prometheus PromQL, NGINX, AWS CloudFormation, Docker Compose v2 y Ansible Playbooks.
- Generacion de codigo de configuracion sujeto a validacion por compilador o linter en cada dominio.
- Razonamiento tecnico orientado a infraestructura y operaciones (SRE, IaC, CI/CD).
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- No se documenta generacion de codigo generalista fuera de los 12 dominios especializados.

## Casos de uso

- Generacion de manifiestos de Kubernetes multi-documento: el adaptador alcanza un 99,20 % de aprobacion en el dominio PrismK8s, por lo que puede utilizarse para producir despliegues, servicios, ingress y configuraciones de RBAC validables con `kubectl apply --dry-run` o `kubeconform` antes de aplicarlos en staging.
- Redaccion de pipelines de CI/CD en GitHub Actions: con un 85,60 % de aprobacion en PrismGHA, encaja en flujos de autoria asistida de workflows para repositorios con validacion previa mediante `actionlint`.
- Provision de infraestructura como codigo en Terraform: util para generar modulos HCL2 para AWS, GCP o Azure con un 61,60 % de aprobacion, integrable en un pipeline que ejecute `terraform validate` y `tflint` antes de fusionar el PR.
- Definicion de APIs gRPC y esquemas Proto3: con un 86,40 % de aprobacion en PrismProto, sirve para generar ficheros `.proto` que pasan `protoc` y se incorporan a un flujo de generacion de stubs.
- Politicas de autorizacion y consultas de observabilidad: con un 85,60 % en CEL y un 78,40 % en PromQL, es adecuado para redactar reglas de IAM condicionales y alertas de Prometheus que se validan con `promtool`.
- Configuracion de servidores web y balanceadores: con un 100 % de aprobacion en PrismNginx, puede generar bloques `server`, `location` y configuraciones de proxy inverso validables con `nginx -t`.
- Plantillas de CloudFormation y playbooks de Ansible: con un 100 % en ambos dominios, resulta util para generar stacks de AWS y automatizacion de configuracion de hosts con validacion previa mediante `cfn-lint` y `ansible-lint`.
- Consultas SQL con Row-Level Security en PostgreSQL: con un 96,80 % de aprobacion, puede asistir en la redaccion de politicas RLS y consultas complejas validadas con `libpg_query` antes de ejecutarse en produccion.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 1.500 tareas held-out de `hard_test` (125 por dominio), evaluados con el compilador o linter correspondiente a cada dominio.

| Dominio (compilador de verificacion) | Base Qwen/Qwen3.5-4B | PrismCloud-v2-4B | Ganancia |
|---|---:|---:|---:|
| PrismGHA (GitHub Actions CI/CD) | 62,40 % | 85,60 % | +23,20 pts |
| PrismK8s (Kubernetes multi-doc YAML) | 16,00 % | 99,20 % | +83,20 pts |
| PrismDocker (Dockerfiles multi-stage) | 86,40 % | 96,80 % | +10,40 pts |
| PrismTerraform (HCL2 AWS/GCP/Azure) | 32,00 % | 61,60 % | +29,60 pts |
| PrismProto (protoc Proto3 + gRPC) | 9,60 % | 86,40 % | +76,80 pts |
| PrismPostgres (libpg_query PG17 + RLS) | 62,40 % | 96,80 % | +34,40 pts |
| PrismCEL (Google CEL, 12 casos) | 14,40 % | 85,60 % | +71,20 pts |
| PrismPromQL (promql-parser + TSDB) | 20,00 % | 78,40 % | +58,40 pts |
| PrismNginx (crossplane AST) | 50,40 % | 100,00 % | +49,60 pts |
| PrismCFN (cfn-lint CloudFormation) | 0,00 % | 100,00 % | +100,00 pts |
| PrismCompose (Compose Spec Draft 2020-12) | 92,80 % | 89,60 % | -3,20 pts |
| PrismAnsible (ansible-core Playbooks) | 5,60 % | 100,00 % | +94,40 pts |
| Media macro 12 dominios (n=1.500) | 37,67 % | 90,00 % | +52,33 pts |

El autor incluye tambien referencias a modelos frontera zero-shot por dominio (GPT-OSS-120B, DeepSeek-V3.2, Gemma-4-31B-IT, Qwen3.8-27B), con resultados que van del 49,60 % al 100 %. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, un modelo base de 4B en precision BF16 requiere aproximadamente 8 GB de VRAM; en cuantizacion de 4 bits, del orden de 2,5-3 GB, aunque el autor no publica cifras concretas.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: si, al tratarse de un adaptador LoRA sobre un modelo base de 4B; el autor publica una variante GGUF para Ollama, llama.cpp y LM Studio.
- Opciones de despliegue: PEFT con la libreria `peft` sobre el modelo base Qwen/Qwen3.5-4B; la variante GGUF del autor esta pensada para Ollama, llama.cpp y LM Studio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

El autor compara el modelo con modelos frontera zero-shot en varios dominios, pero no con modelos especializados de tamano comparable. La siguiente tabla recoge las referencias publicadas.

| Modelo | Parametros | Contexto | Rendimiento en dominios clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCloud-v2-4B | 4B (base) + LoRA | No disponible | Media macro 90,00 % en 12 dominios | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Media macro 37,67 % en los mismos 12 dominios | No disponible en la informacion | Hugging Face |
| GPT-OSS-120B | 120B | No disponible | Terraform 87,60 % | No disponible | No disponible |
| DeepSeek-V3.2 | No disponible | No disponible | Proto 86,60 %; CFN 49,60 %; Compose 100,00 % | No disponible | No disponible |
| Gemma-4-31B-IT | 31B | No disponible | Postgres 99,80 %; PromQL 68,00 %; Ansible 77,60 % | No disponible | No disponible |
| Qwen3.8-27B | 27B | No disponible | CEL 90,00 %; NGINX 89,20 % | No disponible | No disponible |

No se dispone de comparativas con otros modelos especializados de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento 100 % sintetico: el autor advierte explicitamente de que el modelo se ha entrenado solo con splits sinteticos verificados por ejecucion, por lo que recomienda validar el IaC, SQL, configuraciones y playbooks generados en staging o CI antes de llevarlos a produccion.
- Regresion en Docker Compose: el dominio PrismCompose empeora 3,20 puntos respecto al modelo base (92,80 % a 89,60 %), por lo que no es recomendable para ese dominio sin revision manual.
- Terraform es el dominio mas debil tras el ajuste (61,60 %), muy por debajo de modelos frontera como GPT-OSS-120B (87,60 %).
- Solo ingles: el modelo no esta entrenado ni evaluado para otros idiomas, incluido el castellano.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se documenta de forma especifica, pero la naturaleza generativa del modelo base implica riesgo en configuraciones no cubiertas por los 12 dominios.
- Restricciones de licencia: Apache-2.0 en el adaptador; el uso comercial esta permitido siempre que se respete la licencia del modelo base Qwen/Qwen3.5-4B, cuyos terminos no se detallan en la informacion disponible.
- Dependencia del modelo base: el adaptador PEFT no es autonomo; requiere cargar Qwen/Qwen3.5-4B y aplicar el LoRA, o bien usar la variante GGUF publicada por el autor.
- Modelo de nicho: fuera de los 12 dominios de infraestructura cubiertos, no se documentan capacidades generalistas de codigo, matematicas o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCloud-v2-4B
- Variante GGUF: https://huggingface.co/flintglass/PrismCloud-v2-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus de entrenamiento (12 repositorios): flintglass/PrismGHA-Hard-Corpus, flintglass/PrismK8s-Hard-Corpus, flintglass/PrismDocker-Hard-Corpus, flintglass/PrismTerraform-Hard-Corpus, flintglass/PrismProto-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus, flintglass/PrismCEL-Hard-Corpus, flintglass/PrismPromQL-Hard-Corpus, flintglass/PrismNginx-Hard-Corpus, flintglass/PrismCFN-Hard-Corpus, flintglass/PrismCompose-Hard-Corpus, flintglass/PrismAnsible-Hard-Corpus
- Paper, blog o demo: no disponible en la informacion proporcionada.
