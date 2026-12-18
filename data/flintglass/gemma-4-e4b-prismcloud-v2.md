# flintglass/Gemma-4-E4B-PrismCloud-v2

## Resumen

Gemma-4-E4B-PrismCloud-v2 es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base google/gemma-4-e4b-it. Su objetivo es especializar un modelo compacto en la generacion y validacion de lenguajes de infraestructura y configuracion cloud-native: GitHub Actions, Kubernetes, Dockerfiles, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL, PromQL, NGINX, AWS CloudFormation, Docker Compose v2 y Ansible Playbooks. El autor lo presenta como un "superespecialista" unico para todo el stack DevOps/SRE/IaC, entrenado sobre 18.000 tareas sinteticas verificadas por ejecucion.

El modelo se distribuye como adaptador LoRA en formato safetensors (0,6 GB de repositorio), por lo que requiere cargar el modelo base y aplicar el adaptador. La propuesta de valor es mejorar de forma sustancial el rendimiento zero-shot del modelo base en lenguajes de infraestructura donde los modelos generalistas suelen fallar, con una macro media de acierto que pasa del 48,80 % al 88,20 % en el conjunto de evaluacion del autor. La licencia declarada es Apache-2.0 y el unico idioma soportado es ingles.

Es relevante ahora porque los lenguajes de IaC y configuracion tienen gramaticas estrictas y validadores deterministas, lo que permite entrenar con verificacion por compilador o parser; el autor reporta ganancias muy grandes en dominios como CloudFormation (+100 puntos), Proto3 (+83,2) o Ansible (+77,6), lo que sugiere un nicho util para asistentes locales de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer google/gemma-4-e4b-it; arquitectura del base no disponible en la informacion |
| Parametros totales | No disponible (repositorio del adaptador: 0,6 GB); parametros del modelo base no disponibles |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo del adaptador; el autor enlaza una version GGUF para Ollama, llama.cpp y LM Studio |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio Gemma-4-E4B-PrismCloud-v2-GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning mediante LoRA del checkpoint google/gemma-4-e4b-it, cargado con la libreria PEFT. No se detalla en la informacion disponible la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones) ni el rango o modulos objetivo del adaptador LoRA. El repositorio ocupa 0,6 GB, coherente con un adaptador de bajo rango mas ficheros de configuracion.

El entrenamiento se realizo sobre 18.000 tareas sinteticas verificadas por ejecucion, procedentes de 12 corpus Apache-2.0 del autor: PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus y PrismAnsible-Hard-Corpus. La model card indica que los splits de entrenamiento son estrictamente disjuntos de validacion y hard_test, y que toda la distribucion es sintetica. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de configuracion y codigo de infraestructura en 12 dominios: GitHub Actions, Kubernetes (YAML multi-documento), Dockerfiles multi-stage, Terraform HCL2 (AWS/GCP/Azure), Proto3 + gRPC, PostgreSQL 16/17 con Row-Level Security, Google CEL, Prometheus PromQL, NGINX, AWS CloudFormation, Docker Compose v2 y Ansible Playbooks.
- Generacion orientada a validacion por compilador o parser: el entrenamiento con verificacion por ejecucion apunta a producir artefactos sintacticamente validos frente a protoc, cfn-lint, ansible-core, promql-parser, libpg_query, crossplane AST de NGINX, Compose Spec Draft 2020-12, entre otros.
- Razonamiento y generacion de texto general heredados del modelo base google/gemma-4-e4b-it (no detallados en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata del repositorio.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de pipelines de CI/CD en GitHub Actions: el modelo produce workflows YAML validos frente al esquema de GitHub Actions, con acierto reportado del 84,00 % en hard_test, util para autocompletar o redactar jobs en repositorios con convenciones propias.
- Provision de infraestructura como codigo en Terraform: genera HCL2 para AWS, GCP o Azure con un 63,20 % de acierto frente al 39,20 % del base; encaja como asistente local en revisiones de modulos y plantillas de nuevos servicios.
- Definicion de APIs gRPC: la mejora en Proto3 (+83,2 puntos, hasta 88,80 %) lo hace adecuado para redactar ficheros .proto y stubs de servicio a partir de descripciones funcionales, reduciendo errores de sintaxis antes de ejecutar protoc.
- Politicas de autorizacion y reglas de negocio con Google CEL: con un 82,40 % de acierto en el conjunto de 12 casos del autor, sirve para escribir expresiones CEL en sistemas de control de acceso o validacion de admission en Kubernetes.
- Consultas y alertas en Prometheus: la mejora en PromQL (76,80 % frente a 17,60 % del base) permite generar queries de metricas y reglas de alerta para dashboards y SRE, aunque conviene validarlas contra el parser de Prometheus.
- Configuracion de PostgreSQL con Row-Level Security: util para redactar politicas RLS y DDL sobre PostgreSQL 16/17, con la cautela de que el rendimiento reportado en este dominio baja respecto al base (92,00 % frente a 100,00 %).
- Plantillas de CloudFormation: el salto de 0,00 % a 100,00 % en cfn-lint lo hace especialmente indicado para generar stacks de AWS validos en entornos donde no se usa Terraform.
- Automatizacion de configuracion con Ansible: playbooks validos frente a ansible-core (92,00 %), utiles para tareas de aprovisionamiento y gestion de configuracion en flotas de servidores.
- Proxy inverso con NGINX: generacion de bloques server, upstream y reglas de reescritura con validacion mediante crossplane AST (91,20 % reportado).
- Orquestacion local con Docker Compose v2: redaccion de ficheros compose para entornos de desarrollo y pruebas, con un 98,40 % de acierto reportado.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor, sobre un conjunto held-out hard_test de 1.500 tareas (125 por dominio). No se han verificado de forma independiente.

| Dominio (compilador de verificacion) | Base gemma-4-e4b-it | PrismCloud-v2 | Ganancia | Mejor zero-shot citado |
|---|---:|---:|---:|---|
| GitHub Actions (PrismGHA) | 54,40 % | 84,00 % | +29,60 | no disponible |
| Kubernetes (PrismK8s) | 80,80 % | 100,00 % | +19,20 | no disponible |
| Dockerfiles (PrismDocker) | 94,40 % | 89,60 % | -4,80 | no disponible |
| Terraform HCL2 (PrismTerraform) | 39,20 % | 63,20 % | +24,00 | GPT-OSS-120B: 87,60 % |
| Proto3 + gRPC (PrismProto) | 5,60 % | 88,80 % | +83,20 | DeepSeek-V3.2: 86,60 % |
| PostgreSQL 17 + RLS (PrismPostgres) | 100,00 % | 92,00 % | -8,00 | Gemma-4-31B-IT: 99,80 % |
| Google CEL (PrismCEL) | 35,20 % | 82,40 % | +47,20 | Qwen3.8-27B: 90,00 % |
| PromQL (PrismPromQL) | 17,60 % | 76,80 % | +59,20 | Gemma-4-31B-IT: 68,00 % |
| NGINX (PrismNginx) | 64,80 % | 91,20 % | +26,40 | Qwen3.8-27B: 89,20 % |
| CloudFormation (PrismCFN) | 0,00 % | 100,00 % | +100,00 | DeepSeek-V3.2: 49,60 % |
| Docker Compose v2 (PrismCompose) | 79,20 % | 98,40 % | +19,20 | DeepSeek-V3.2: 100,00 % |
| Ansible (PrismAnsible) | 14,40 % | 92,00 % | +77,60 | Gemma-4-31B-IT: 77,60 % |
| Macro media 12 dominios | 48,80 % | 88,20 % | +39,40 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador LoRA ocupa 0,6 GB; el modelo base google/gemma-4-e4b-it debe cargarse aparte y su huella en memoria no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado en la informacion; el autor publica una version GGUF pensada para Ollama, llama.cpp y LM Studio, lo que sugiere despliegue en equipos locales, pero sin cifras de VRAM.
- Opciones de despliegue: PEFT sobre el modelo base (libreria peft), y la variante GGUF para Ollama, llama.cpp y LM Studio. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominios cloud | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismCloud-v2 | No disponible (adaptador sobre gemma-4-e4b-it) | No disponible | Macro 88,20 % en 12 dominios propios | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| google/gemma-4-e4b-it (base) | No disponible | No disponible | Macro 48,80 % en los mismos 12 dominios | No disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | No disponible | No disponible | Mejor zero-shot citado en Postgres (99,80 %), CEL (90,00 %), PromQL (68,00 %) y Ansible (77,60 %) | No disponible en la informacion | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | Mejor zero-shot citado en Proto3 (86,60 %), CloudFormation (49,60 %) y Compose (100,00 %) | No disponible en la informacion | No disponible en la informacion |
| Qwen3.8-27B | No disponible | No disponible | Mejor zero-shot citado en CEL (90,00 %) y NGINX (89,20 %) | No disponible en la informacion | No disponible en la informacion |
| GPT-OSS-120B | No disponible | No disponible | Mejor zero-shot citado en Terraform (87,60 %) | No disponible en la informacion | No disponible en la informacion |

La comparativa se basa en los datos de la model card del autor; los modelos de referencia se citan como "top frontier zero-shot" sin detallar configuracion de evaluacion.

## Limitaciones y advertencias

- Entrenamiento 100 % sintetico: el autor advierte que el modelo se entreno exclusivamente con datos sinteticos de sus propios corpus; conviene validar los artefactos generados en staging o CI antes de llevarlos a produccion.
- Degradacion en dos dominios: Dockerfiles (89,60 % frente a 94,40 % del base) y PostgreSQL con RLS (92,00 % frente a 100,00 %) empeoran respecto al modelo base, por lo que no son dominios recomendados para este adaptador.
- Idioma: solo ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Alucinacion: como todo modelo generativo, puede producir configuraciones plausibles pero incorrectas; la verificacion con compiladores y parsers (protoc, cfn-lint, ansible-core, promql-parser, libpg_query, crossplane) es imprescindible.
- Licencia: Apache-2.0 declarada para el adaptador; las condiciones del modelo base google/gemma-4-e4b-it no se detallan en la informacion disponible y deben revisarse antes de uso comercial.
- Dependencia del modelo base: al ser un adaptador PEFT, no es un modelo autonomo; requiere descargar y cargar google/gemma-4-e4b-it, con los requisitos de hardware asociados que no se especifican.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia independiente de uso en produccion.
- No se detallan capacidades de tool calling, agentes, vision ni modo thinking; no deben asumirse.
- Los benchmarks son autoinformados por el autor sobre conjuntos propios; no hay evaluacion independiente.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud-v2
- Repositorio GGUF para Ollama, llama.cpp y LM Studio: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud-v2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Corpus de entrenamiento citados (todos bajo https://huggingface.co/datasets/flintglass/): PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
