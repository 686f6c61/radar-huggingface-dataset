# flintglass/PrismCloud-v2-9B

## Resumen

PrismCloud-v2-9B es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-9B. El modelo está especializado en doce dominios de infraestructura y operaciones: GitHub Actions, Kubernetes, Dockerfiles, Terraform HCL2, Proto3 con gRPC, PostgreSQL 16/17 con RLS, Google CEL, PromQL, NGINX, AWS CloudFormation, Docker Compose v2 y Ansible Playbooks. El problema que aborda es la generación de artefactos de configuración e infraestructura sintácticamente válidos y verificables por compilador, un terreno donde los modelos generalistas fallan con frecuencia.

El adaptador se entrenó sobre 18.000 tareas sintéticas verificadas por ejecución, distribuidas en doce corpus independientes (uno por dominio), con particiones estrictamente disjuntas entre entrenamiento y evaluación. El autor reporta una macro media All-Pass@1 de 93,40 % frente al 54,67 % del modelo base en 1.500 tareas held-out, lo que supone una mejora de 38,73 puntos. Es relevante ahora porque ofrece una alternativa local, con licencia Apache-2.0, para asistencia de infraestructura sin depender de APIs externas.

El modelo se distribuye como adaptador LoRA (0,5 GB de repositorio) y el autor publica además una versión GGUF independiente para Ollama, llama.cpp y LM Studio. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | 9B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la model card; existe version GGUF publicada aparte (cuantizaciones concretas no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio flintglass/PrismCloud-v2-9B-GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parámetros. El adaptador se entrenó sobre 18.000 tareas sintéticas generadas y verificadas por ejecución, procedentes de doce corpus independientes: PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus y PrismAnsible-Hard-Corpus. La verificación se realiza con compiladores reales por dominio (por ejemplo, protoc, libpg_query, cfn-lint, promql-parser, crossplane AST de NGINX, ansible-core y Compose Spec Draft 2020-12).

No se documentan en la información disponible detalles sobre hiperparámetros de entrenamiento, número de tokens, composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el entrenamiento es 100 % sintético y con licencia Apache-2.0, con particiones disjuntas entre train y validation/hard_test. No se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de manifiestos y configuraciones para doce lenguajes de infraestructura: GitHub Actions, Kubernetes (YAML multi-documento), Dockerfiles multi-stage, Terraform HCL2 (AWS/GCP/Azure), Proto3 con gRPC, PostgreSQL 16/17 con RLS, Google CEL, PromQL, NGINX, AWS CloudFormation, Docker Compose v2 y Ansible Playbooks.
- Generación orientada a validez sintáctica y semántica verificable por compilador, con énfasis en "execution-verified" según el autor.
- Capacidad de razonamiento y generación de código heredada del modelo base Qwen3.5-9B.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Generación de pipelines de CI/CD en GitHub Actions: el modelo produce flujos de trabajo YAML con sintaxis y estructura verificables, adecuado para equipos que necesitan borradores de pipelines revisables antes de integrarlos en repositorios.
- Autoría de manifiestos de Kubernetes: generación de YAML multi-documento (Deployments, Services, ConfigMaps) con validación estructural, útil para plantillas base en equipos de plataforma.
- Infraestructura como código con Terraform: generación de HCL2 para AWS, GCP y Azure, apropiada para prototipado rápido de módulos que luego se revisan en CI.
- Definición de APIs con Proto3 y gRPC: creación de ficheros .proto y stubs gRPC, donde el modelo base mostraba un rendimiento muy bajo (7,20 %) y el ajustado alcanza el 89,60 %.
- Consultas y políticas en PostgreSQL con RLS: generación de SQL para PostgreSQL 16/17 con row-level security, útil para revisión asistida de consultas y políticas de acceso.
- Reglas de monitorización con PromQL: redacción de consultas para Prometheus, un dominio donde el modelo base obtenía 26,40 % y el ajustado 78,40 %.
- Configuración de NGINX y Docker Compose: generación de bloques de configuración de servidor y ficheros compose v2, con tasas reportadas del 100 % en la evaluación held-out.
- Plantillas de CloudFormation y playbooks de Ansible: generación de infraestructura AWS y automatización de configuración, con mejoras reportadas de +96 y +100 puntos respectivamente frente al modelo base.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 1.500 tareas held-out (125 por dominio), medidos como All-Pass@1 con verificación por compilador:

| Dominio (compilador de verificacion) | Base Qwen/Qwen3.5-9B | PrismCloud-v2-9B | Ganancia |
|---|---:|---:|---:|
| PrismGHA (GitHub Actions CI/CD) | 68,00 % | 88,00 % | +20,00 pts |
| PrismK8s (Kubernetes multi-doc YAML) | 84,80 % | 98,40 % | +13,60 pts |
| PrismDocker (Dockerfiles multi-stage) | 96,00 % | 98,40 % | +2,40 pts |
| PrismTerraform (HCL2 AWS/GCP/Azure) | 63,20 % | 85,60 % | +22,40 pts |
| PrismProto (protoc Proto3 + gRPC) | 7,20 % | 89,60 % | +82,40 pts |
| PrismPostgres (libpg_query PG17 + RLS) | 64,00 % | 96,00 % | +32,00 pts |
| PrismCEL (Google CEL, 12 casos) | 58,40 % | 86,40 % | +28,00 pts |
| PrismPromQL (Rust promql-parser + TSDB) | 26,40 % | 78,40 % | +52,00 pts |
| PrismNginx (crossplane AST) | 97,60 % | 100,00 % | +2,40 pts |
| PrismCFN (cfn-lint CloudFormation) | 4,00 % | 100,00 % | +96,00 pts |
| PrismCompose (Compose Spec Draft 2020-12) | 86,40 % | 100,00 % | +13,60 pts |
| PrismAnsible (ansible-core) | 0,00 % | 100,00 % | +100,00 pts |
| Macro media 12 dominios (n=1.500) | 54,67 % | 93,40 % | +38,73 pts |

La model card incluye además referencias a modelos frontera zero-shot evaluados en subconjuntos de 500 tareas (GPT-OSS-120B, DeepSeek-V3.2, Gemma-4-31B-IT, Qwen3.8-27B) con resultados por dominio, pero no se detallan en la información disponible más allá de las cifras citadas en la tabla del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 9B, cabría esperar rangos de 6-8 GB en cuantización de 4 bits y 18-20 GB en FP16, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el autor menciona una versión GGUF para Ollama, llama.cpp y LM Studio, lo que sugiere viabilidad en hardware de consumo con cuantización, pero sin cifras concretas.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante la versión GGUF (flintglass/PrismCloud-v2-9B-GGUF). Para el adaptador PEFT se requiere cargar el modelo base Qwen/Qwen3.5-9B y aplicar el LoRA; no se documentan integraciones con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominios DevOps/IaC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCloud-v2-9B | 9B (base) + LoRA | No disponible | Macro 93,40 % en 12 dominios verificados | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Macro 54,67 % en los mismos 12 dominios | No disponible en la informacion | Hugging Face |
| Modelos frontera zero-shot citados por el autor (GPT-OSS-120B, DeepSeek-V3.2, Gemma-4-31B-IT, Qwen3.8-27B) | 27B-120B | No disponible | Resultados parciales por dominio (p. ej. DeepSeek-V3.2 en Compose 100 %, Gemma-4-31B-IT en Postgres 99,80 %) | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético: el autor recomienda validar en staging o CI cualquier IaC, SQL, configuración o playbook generado antes de desplegarlo en producción.
- Idioma: el modelo solo declara inglés, por lo que las peticiones o documentación en castellano pueden degradar la calidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; pese a las tasas de verificación por compilador, un artefacto sintácticamente válido puede ser semánticamente incorrecto o inseguro.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-9B, no detallada en la información disponible.
- Longitud de contexto: no documentada, lo que impide evaluar su idoneidad para repositorios o configuraciones extensas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa limitado.
- El adaptador requiere cargar el modelo base completo; el repositorio de 0,5 GB no es autosuficiente para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCloud-v2-9B
- Versión GGUF: https://huggingface.co/flintglass/PrismCloud-v2-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus de entrenamiento (referenciados en la model card): flintglass/PrismGHA-Hard-Corpus, flintglass/PrismK8s-Hard-Corpus, flintglass/PrismDocker-Hard-Corpus, flintglass/PrismTerraform-Hard-Corpus, flintglass/PrismProto-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus, flintglass/PrismCEL-Hard-Corpus, flintglass/PrismPromQL-Hard-Corpus, flintglass/PrismNginx-Hard-Corpus, flintglass/PrismCFN-Hard-Corpus, flintglass/PrismCompose-Hard-Corpus, flintglass/PrismAnsible-Hard-Corpus
