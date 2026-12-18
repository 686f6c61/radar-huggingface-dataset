# flintglass/Gemma-4-26B-A4B-PrismCloud

## Resumen

Gemma-4-26B-A4B-PrismCloud es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base `google/gemma-4-26b-a4b-it`. Su objetivo es especializar un modelo de propósito general en ocho dominios de infraestructura cloud, DevOps, datos y politicas: GitHub Actions, Kubernetes YAML, Dockerfiles multi-etapa, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL y Prometheus PromQL.

El adaptador se ha entrenado sobre 12.000 tareas sinteticas verificadas por ejecucion (compiladores y motores reales como `protoc`, `python-hcl2`, `pglast`, `celpy` o `promql-parser`), lo que permite medir el exito con oraculos deterministas en lugar de juicios subjetivos. El autor reporta una mejora de la tasa de exito macro en los ocho dominios del 52,60 % al 90,10 % respecto al modelo base, con `temperature=0.0` y `n=1.000` tareas held-out.

Es relevante porque propone un especialista local con licencia Apache-2.0 que cubre todo el stack de SRE/plataforma con un unico punto de despliegue, y porque el modelo base es un MoE de 26B con solo 4B de parametros activos, lo que reduce el coste de inferencia frente a alternativas densas de tamano similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE transformer `google/gemma-4-26b-a4b-it` |
| Parametros totales | 26B (modelo base); tamano del adaptador LoRA no disponible (repo de 0,3 GB) |
| Parametros activos | 4B (modelo base, segun nomenclatura A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en esta ficha; el autor enlaza una version GGUF separada (`flintglass/Gemma-4-26B-A4B-PrismCloud-GGUF`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con la libreria `peft` sobre `google/gemma-4-26b-a4b-it`, un transformer con arquitectura de mezcla de expertos (MoE) de 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. El adaptador no modifica la arquitectura del modelo base; se inyecta en las capas existentes y debe combinarse con los pesos originales en tiempo de carga.

El entrenamiento se realizo sobre 12.000 tareas sinteticas verificadas por ejecucion, procedentes de ocho corpus publicados por el mismo autor (`PrismGHA-Hard-Corpus`, `PrismK8s-Hard-Corpus`, `PrismDocker-Hard-Corpus`, `PrismTerraform-Hard-Corpus`, `PrismProto-Hard-Corpus`, `PrismPostgres-Hard-Corpus`, `PrismCEL-Hard-Corpus`, `PrismPromQL-Hard-Corpus`), con particiones `train` y `validation`/`hard_test` estrictamente disjuntas. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; la verificacion se basa en compiladores y motores reales (K8s/GHA, AST de Dockerfile, `python-hcl2`, `protoc`, `pglast`, `celpy`, `promql-parser` con TSDB de cuatro instantaneas).

## Capacidades

- Generacion de configuracion de GitHub Actions (workflows YAML) con validacion sintactica y semantica frente a esquemas de K8s/GHA.
- Generacion de manifiestos Kubernetes multi-documento en YAML.
- Generacion de Dockerfiles multi-etapa validados con un AST de Dockerfile.
- Generacion de Terraform HCL2 para AWS, GCP y Azure.
- Definicion de esquemas Proto3 y servicios gRPC validados con `protoc`.
- Consultas y politicas PostgreSQL 16/17, incluido Row Level Security, verificadas con `libpg_query`/`pglast`.
- Politicas Google CEL evaluadas con `celpy` en un conjunto de 12 casos.
- Consultas PromQL verificadas con `promql-parser` y un TSDB de cuatro instantaneas.
- Capacidades heredadas del modelo base (razonamiento general, codigo, matematicas, conversacion multi-turno), aunque el autor no las evalua especificamente.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking/etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de pipelines de CI/CD en GitHub Actions: el adaptador produce workflows YAML que el autor valida con el esquema oficial de GHA, lo que reduce errores de sintaxis y de referencias a acciones antes de abrir un pull request.
- Provision de infraestructura como codigo en Terraform: el modelo genera HCL2 para AWS, GCP y Azure con una tasa de exito verificada del 73,60 % en el benchmark del autor, util como primer borrador en revisiones de PR o en pipelines de `terraform plan` automatizados.
- Gestion de clusters Kubernetes: generacion de manifiestos multi-documento (Deployments, Services, ConfigMaps, RBAC) con un 99,20 % de exito reportado, adecuado para plantillas de Helm o Kustomize asistidas.
- Diseno de APIs gRPC: definicion de ficheros `.proto` con mensajes y servicios validados con `protoc`, util en equipos que prototipan contratos entre microservicios.
- Politicas de autorizacion y cuotas en Google CEL: generacion de expresiones CEL para control de acceso o validacion de recursos, verificadas con `celpy` sobre 12 casos de prueba.
- Observabilidad y alertado: redaccion de consultas PromQL para dashboards y reglas de alerta, validadas frente a un TSDB de cuatro instantaneas, con un 81,60 % de exito reportado.
- Auditoria de seguridad en PostgreSQL: generacion de politicas de Row Level Security y consultas complejas verificadas con `libpg_query`, util para revisiones de permisos en bases de datos multi-tenant.
- Contenerizacion de aplicaciones: creacion de Dockerfiles multi-etapa con un 95,20 % de exito, adecuado para estandarizar builds en repositorios con muchas imagenes.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `n=1.000` tareas held-out (`hard_test`), `temperature=0.0`, evaluadas con compiladores y motores reales:

| Dominio y oraculo de verificacion (`n=125` cada uno) | Base `google/gemma-4-26b-a4b-it` | PrismCloud | Ganancia | Mejor frontier zero-shot (`n=500`) |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions CI/CD) | 44,80 % | 87,20 % | +42,40 pts | no disponible |
| PrismK8s (Kubernetes multi-doc YAML) | 30,40 % | 99,20 % | +68,80 pts | no disponible |
| PrismDocker (Dockerfiles multi-etapa) | 93,60 % | 95,20 % | +1,60 pts | no disponible |
| PrismTerraform (AWS/GCP/Azure HCL2) | 52,00 % | 73,60 % | +21,60 pts | GPT-OSS-120B (87,60 %) |
| PrismProto (protoc Proto3 + gRPC) | 41,60 % | 95,20 % | +53,60 pts | DeepSeek-V3.2 (86,60 %) |
| PrismPostgres (libpg_query PG17 + RLS) | 100,00 % | 100,00 % | +0,00 pts | Gemma-4-31B-IT (99,80 %) |
| PrismCEL (Google CEL, 12 casos) | 44,00 % | 88,80 % | +44,80 pts | Qwen3.8-27B (90,00 %) |
| PrismPromQL (promql-parser + TSDB) | 14,40 % | 81,60 % | +67,20 pts | Gemma-4-31B-IT (68,00 %) |
| Media macro de 8 dominios (`n=1.000`) | 52,60 % | 90,10 % | +37,50 pts | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base: no disponible en la informacion proporcionada. Como referencia orientativa para un MoE de 26B totales y 4B activos, la carga en bf16 requiere del orden de 50-55 GB de VRAM, y en cuantizacion de 4 bits del orden de 15-18 GB; estos valores son estimaciones generales, no datos del autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para el modelo base en bf16 se necesitarian GPUs de clase A100 80GB, H100 80GB o H200; para cuantizacion 4-bit, GPUs consumer de 24 GB como RTX 4090 o RTX 3090.
- Cabe en GPU consumer: no confirmado por el autor. El adaptador LoRA en si ocupa 0,3 GB, pero requiere cargar el modelo base completo.
- Opciones de despliegue: `peft` + `transformers` (documentado en la model card); el autor enlaza una version GGUF independiente para Ollama, llama.cpp y LM Studio. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominios Prism | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismCloud | 26B totales / 4B activos (base) + LoRA | no disponible | 90,10 % macro (8 dominios) | Apache-2.0 | Hugging Face (`flintglass`) |
| `google/gemma-4-26b-a4b-it` (base) | 26B totales / 4B activos | no disponible | 52,60 % macro (8 dominios) | Apache-2.0 (segun la ficha) | Hugging Face (`google`) |
| GPT-OSS-120B | 120B (MoE, no detallado) | no disponible | 87,60 % en PrismTerraform | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 86,60 % en PrismProto | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 90,00 % en PrismCEL | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 99,80 % en PrismPostgres; 68,00 % en PrismPromQL | no disponible | no disponible |

Los datos de modelos frontier proceden de la tabla del autor y solo cubren un dominio cada uno; no hay comparativa completa de los ocho dominios frente a alternativas.

## Limitaciones y advertencias

- Entrenamiento 100 % sintetico: el autor declara que todos los datos son sinteticos y verificados por ejecucion; el rendimiento en codigo real de produccion puede diferir del benchmark.
- Solo ingles: el modelo declara `language: en`; no se garantiza calidad en castellano ni en otros idiomas.
- Validacion obligatoria: el autor recomienda validar los artefactos generados (IaC, SQL, politicas, observabilidad) en staging o CI antes de desplegarlos en produccion.
- Rendimiento desigual por dominio: Terraform (73,60 %) y PromQL (81,60 %) quedan por debajo del 90 % macro, y en Terraform el mejor frontier zero-shot reportado (GPT-OSS-120B, 87,60 %) supera al adaptador.
- Sin ganancia en PostgreSQL: el modelo base ya obtenia 100,00 % en el benchmark PrismPostgres, por lo que el adaptador no aporta mejora medible en ese dominio.
- Dependencia del modelo base: el adaptador no es autonomo; requiere descargar `google/gemma-4-26b-a4b-it` y aplicar el LoRA, lo que implica los requisitos de hardware del modelo base completo.
- Riesgo de alucinacion en configuraciones plausibles pero incorrectas: aunque la verificacion por compilador mitiga errores sintacticos, no garantiza correccion semantica de la infraestructura generada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `google/gemma-4-26b-a4b-it` antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia externa de uso en produccion ni validacion independiente de los resultados.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud
- Version GGUF para Ollama/llama.cpp/LM Studio: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud-GGUF
- Modelo base: `google/gemma-4-26b-a4b-it` (referenciado en la model card)
- Corpus de entrenamiento: `flintglass/PrismGHA-Hard-Corpus`, `flintglass/PrismK8s-Hard-Corpus`, `flintglass/PrismDocker-Hard-Corpus`, `flintglass/PrismTerraform-Hard-Corpus`, `flintglass/PrismProto-Hard-Corpus`, `flintglass/PrismPostgres-Hard-Corpus`, `flintglass/PrismCEL-Hard-Corpus`, `flintglass/PrismPromQL-Hard-Corpus` (referenciados en la model card)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
