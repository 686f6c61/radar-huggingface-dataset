# flintglass/PrismDev-v3-35B-A3B-GGUF

## Resumen
PrismDev-v3-35B-A3B-GGUF es la distribucion cuantizada en GGUF del modelo flintglass/PrismDev-v3-35B-A3B, un ajuste fino por LoRA de Qwen/Qwen3.6-35B-A3B orientado a ingenieria de plataforma: DevOps, infraestructura como codigo, policy-as-code, compiladores de sistemas, shell y SQL analitico. Lo publica el usuario flintglass bajo licencia Apache-2.0 y el repositorio contiene un unico fichero Q4_K_M de 20,25 GB, listo para llama.cpp y Ollama.

El modelo base es un Mixture-of-Experts de 35.505.251.456 parametros totales y unos 3.000 millones activos por token, segun la model card del autor. El ajuste se realizo sobre 8.050 tareas verificadas por ejecucion en 23 motores reales (compiladores, validadores y sandboxes), con seleccion de checkpoint unicamente sobre validacion. Segun el autor, la tasa macro de aprobacion pasa de 51,30% a 75,22% con una reduccion del 22,6% en tokens de salida.

Es relevante porque cubre un nicho poco atendido por los modelos generalistas: ficheros de Terraform, Helm, Rego, CloudFormation, Proto3 o recetas de compilacion C++/Rust/Go validados sintacticamente, no solo generados. La distribucion GGUF permite ejecutarlo en un unico servidor o estacion de trabajo, aunque el repositorio tenga cero descargas en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (derivada de Qwen/Qwen3.6-35B-A3B) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3.000 millones (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M en este repositorio; el modelo solo publica esta cuantizacion |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (merged standalone, 20,25 GB) |

## Arquitectura y entrenamiento
La arquitectura es un transformer Mixture-of-Experts procedente de Qwen/Qwen3.6-35B-A3B: 35,5 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Sobre esta base se aplico un adaptador PEFT LoRA (publicado en flintglass/PrismDev-v3-35B-A3B) y posteriormente se fusiono para producir el GGUF de este repositorio. Los detalles de dimensiones, cabezas y funcion de activacion no estan disponibles en la informacion facilitada.

El entrenamiento se hizo con 8.050 tareas de 23 dominios, cada una asociada a un motor de verificacion real: GitHub Actions, Kubernetes, Dockerfiles multi-etapa, Terraform HCL2, protoc Proto3/gRPC, libpg_query PostgreSQL 17, Google CEL, promql-parser, NGINX crossplane, cfn-lint, Compose Spec, ansible-core, GitLab CI, OPA Rego v1.0.1, Helm v3.16.4, GCC C++20 con -Werror -fsanitize=undefined, Go 1.23.4 (go vet y race detector), Rust 1.84.0 con forbid(unsafe_code), TypeScript 5.7.2 con tsc --strict, FastAPI con Pydantic v2, ShellCheck v0.10.0 con bash -euo pipefail, DuckDB 1.5.6 y jq 1.7.1. La politica de seleccion fue estrictamente sobre validacion (best_epoch=1), con una regresion reconocida en el dominio compose. No se informa del numero de tokens de entrenamiento, de composicion del dataset ni de la existencia de RLHF o DPO.

## Capacidades
- Generacion y reparacion de configuracion de infraestructura validada por herramientas: YAML de Kubernetes, Terraform HCL2, CloudFormation, Dockerfiles multi-etapa, Compose, playbooks de Ansible, pipeline de GitHub Actions y GitLab CI.
- Policy-as-code: Rego v1 de OPA, Google CEL y consultas PromQL para reglas de alerta.
- Codigo compilado y verificado: C++20, Go, Rust, TypeScript y Python/FastAPI, con salidas pensadas para pasar compilador y linter.
- Shell scripting robusto (bash con -euo pipefail) y SQL analitico sobre DuckDB.
- Transformaciones JSON con jq 1.7.x.
- Razonamiento conversacional de un turno o varios turnos (el tag conversacional esta presente en el repositorio), con el modo de pensamiento heredado del modelo base.
- Ajuste de verbosidad: el autor reporta una reduccion del 22,6% de tokens de salida tras alineamiento verificado.
- Tool calling o function calling: no disponible como dato explicito en la informacion proporcionada.
- Capacidades de agentes multi-paso: no disponible como declaracion explicita; las tareas evaluadas son de generacion de artefactos por dominio.
- Vision y audio: no disponibles; el modelo es solo texto.
- Multilingue: limitado a ingles segun el campo language del repositorio.

## Casos de uso
- Generacion de modulos de Terraform revisables: el modelo produce HCL2 que pasa validacion de esquema con una tasa del 80% frente al 60% del base, por lo que encaja en un flujo que propone cambios y los somete a terraform validate y plan antes de la revision humana.
- Migracion de CloudFormation a IaC moderno: con un 100% de aprobacion en cfn-lint frente al 30% del base, es util para convertir plantillas heredadas a Terraform o a plantillas ya conformes con el esquema.
- Generacion de contratos gRPC: el salto de 8% a 80% en Proto3 validado con protoc lo hace viable para scaffolding de servicios definidos por contrato.
- Autorizacion con Rego y CEL: el 68% de aprobacion en Rego v1 de OPA (frente al 26% del base) permite redactar policies de admision y de acceso que se testean automaticamente dentro de un pipeline.
- Mantenimiento de charts de Helm y manifiestos: 84% en charts multi-entorno validados con Helm 3.16.4 frente al 40% del base, adecuado para plantillas parametrizadas por entorno.
- Shell y automatizacion de SRE: 56% con ShellCheck y sandbox de bash frente al 18% base, aplicable a scripts de operaciones que se validan en pre-produccion antes de desplegar.
- Analisis ad hoc sobre DuckDB: con 46% frente a 28% en consultas analiticas ejecutadas sobre motores vivos, sirve para exploracion de datos en notebooks y CLI.
- Reparacion asistida de errores de compilacion en Go, Rust, C++ y TypeScript: los dominios de compiladores muestran mejoras de entre 6 y 26 puntos, lo que permite integrarlo en linters y revisiones de PR para sugerir parches que se comprueban con el propio toolchain.
- Generacion de pipelines de CI/CD: 90% en GitHub Actions y 100% en GitLab CI, util para crear workflows completos con DAG y validacion de esquema Draft-07.

## Benchmarks y rendimiento
El autor publica resultados held-out sobre n=1.150 tareas, comparando el modelo base Qwen/Qwen3.6-35B-A3B y PrismDev-v3-35B-A3B con verificacion real. Agregado: 51,30% -> 75,22% de macro Pass@1 (+23,92 puntos) y 874,4 -> 676,6 tokens de salida medios (-22,6%).

| Dominio (motor de verificacion) | Base | PrismDev-v3 | Delta | Mejor referencia de dominio (n=500) |
|---|---:|---:|---:|---:|
| PrismGHA (GitHub Actions) | 78,00% | 90,00% | +12,00 | no disponible |
| PrismK8s (YAML multi-documento) | 94,00% | 100,00% | +6,00 | no disponible |
| PrismDocker (multi-etapa) | 98,00% | 98,00% | 0,00 | no disponible |
| PrismTerraform (HCL2) | 60,00% | 80,00% | +20,00 | GPT-OSS-120B 87,60% |
| PrismProto (protoc Proto3/gRPC) | 8,00% | 80,00% | +72,00 | DeepSeek-V3.2 86,60% |
| PrismPostgres (libpg_query PG17) | 96,00% | 98,00% | +2,00 | Gemma-4-31B-IT 99,80% |
| PrismCEL | 76,00% | 82,00% | +6,00 | Qwen3.8-27B 90,00% |
| PrismPromQL (promql-parser) | 56,00% | 72,00% | +16,00 | Gemma-4-31B-IT 68,00% |
| PrismNginx (crossplane) | 86,00% | 100,00% | +14,00 | Qwen3.8-27B 89,20% |
| PrismCFN (cfn-lint) | 30,00% | 100,00% | +70,00 | DeepSeek-V3.2 49,60% |
| PrismCompose | 98,00% | 92,00% | -6,00 | DeepSeek-V3.2 100,00% |
| PrismAnsible (ansible-core) | 16,00% | 92,00% | +76,00 | Gemma-4-31B-IT 77,60% |
| PrismGitLabCI | 78,00% | 100,00% | +22,00 | DeepSeek-V3.2 88,20% |
| PrismOPA (Rego v1) | 26,00% | 68,00% | +42,00 | Gemma-4-31B-IT 50,60% |
| PrismHelm (Helm 3.16.4) | 40,00% | 84,00% | +44,00 | Qwen3.6-35B-A3B 57,80% |
| PrismGo (go vet, race) | 54,00% | 80,00% | +26,00 | GPT-OSS-120B 80,40% |
| PrismRust (rustc -D warnings) | 34,00% | 40,00% | +6,00 | no disponible |
| PrismTS (tsc --strict) | 18,00% | 44,00% | +26,00 | Gemma-4-31B-IT 59,20% |
| PrismFastAPI (TestClient) | 54,00% | 64,00% | +10,00 | Qwen3.8-27B 61,40% |
| PrismCpp (GCC C++20, UBSan) | 26,00% | 50,00% | +24,00 | Gemma-4-31B-IT 61,40% |
| PrismShell (ShellCheck, bash) | 18,00% | 56,00% | +38,00 | Qwen3.6-35B-A3B 35,20% |
| PrismDuckDB | 28,00% | 46,00% | +18,00 | Gemma-4-31B-IT 37,40% |
| PrismJQ (jq 1.7.1) | 8,00% | 14,00% | +6,00 | Qwen3.8-27B 13,20% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden exclusivamente de la evaluacion propia del autor y conviene tratarlas como tales.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 20,25 GB de pesos en Q4_K_M, mas overhead de contexto y cache KV; con 8k de contexto se puede trabajar en torno a 22-24 GB, aunque el dato exacto no esta publicado.
- GPU recomendadas: para la cuantizacion publicada, A100 40/80 GB, H100, L40S o RTX A6000 48 GB cubren con holgura; una RTX 4090 de 24 GB entra en el limite y puede requerir contexto reducido o offload parcial.
- Consumer GPU: si cabe en GPUs de 24 GB (RTX 3090/4090) con cuantizacion Q4_K_M y contexto moderado; en GPUs de 12-16 GB no cabe completa y exigiria offload a CPU, con caida notable de rendimiento.
- Despliegue: llama.cpp (llama-cli y servidor compatible con endpoints), Ollama (ollama run hf.co/flintglass/PrismDev-v3-35B-A3B-GGUF:Q4_K_M). vLLM y TGI requieren el modelo en safetensors, que no esta en este repositorio.
- Latencia y throughput: no disponibles. Al ser un MoE con aproximadamente 3.000 millones de parametros activos, el coste por token es mas parecido al de un modelo de 3B que al de uno denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento verificado (macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDev-v3-35B-A3B-GGUF | 35,5B MoE (aproximadamente 3B activos) | no disponible | 75,22% Pass@1 en 23 dominios, verificacion propia | Apache-2.0 | GGUF Q4_K_M en HF |
| Qwen/Qwen3.6-35B-A3B (base) | 35,5B MoE (aproximadamente 3B activos) | no disponible | 51,30% en el mismo conjunto de evaluacion | Apache-2.0 | safetensors en HF |
| GPT-OSS-120B | no disponible en la informacion | no disponible | 87,60% Terraform, 80,40% Go, 49,60% CloudFormation (referencias por dominio) | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible en la informacion | no disponible | 86,60% Proto3, 88,20% GitLab CI, 100% Compose, 49,60% CloudFormation | no disponible | no disponible |
| Gemma-4-31B-IT | no disponible en la informacion | no disponible | 99,80% Postgres, 77,60% Ansible, 50,60% OPA, 61,40% C++ | no disponible | no disponible |

La comparativa de referencias por dominio proviene de la propia model card del autor y solo cubre columnas donde se publico ese dato; para el resto de dominios el autor no informa de valores. En general, PrismDev-v3 supera al base en 22 de los 23 dominios, con una regresion en Compose (92% frente a 98%), y queda por detras de modelos de referencia de mayor tamano en C++ (50% frente a 61,40%), TypeScript (44% frente a 59,20%) y Terraform (80% frente a 87,60%).

## Limitaciones y advertencias
- Unico idioma declarado: ingles. Aunque la salida de codigo y configuracion es independiente del idioma, las instrucciones y explicaciones pueden degradarse en castellano.
- La evaluacion publicada es autoinformada por el autor sobre 8.050 tareas propias, con n por dominio de 50 elementos en varios casos; los intervalos de confianza son amplios y no existe verificacion independiente.
- Algunos dominios tienen tasa de aprobacion baja en terminos absolutos: jq 14%, Rust 40%, TypeScript 44%, DuckDB 46%, C++ 50%, Shell 56%. En estos casos no conviene usarlo como generador ciego en produccion.
- Regresion conocida en el dominio Compose de Docker: 92% frente al 98% del modelo base, documentada por el autor.
- Riesgo de alucinacion en sintaxis y APIs: la verificacion con motores reales proporciona un mecanismo de control, pero debe mantenerse siempre (linter, compilador, sandbox) antes de aplicar cambios.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo en safetensors; no se han publicado mediciones del impacto en la tasa de aprobacion.
- Longitud de contexto no publicada en este repositorio: hay que verificarla en el modelo base antes de disenar flujos con ficheros grandes.
- Licencia Apache-2.0: permite uso comercial con obligaciones de atribucion y de conservacion del aviso de licencia; las condiciones del modelo base Qwen/Qwen3.6-35B-A3B deben respetarse igualmente.
- Modelo recien publicado (creado el 28 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta: no hay evidencia de campo ni adopcion verificable.
- Es un modelo solo de texto: no procesa imagenes, audio ni diagramas de arquitectura.

## Enlaces
- Repositorio GGUF: https://huggingface.co/flintglass/PrismDev-v3-35B-A3B-GGUF
- Adaptador LoRA del autor: https://huggingface.co/flintglass/PrismDev-v3-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
