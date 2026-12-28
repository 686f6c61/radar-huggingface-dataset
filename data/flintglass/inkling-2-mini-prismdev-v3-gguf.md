# flintglass/Inkling-2-Mini-PrismDev-v3-GGUF

## Resumen

Inkling-2-Mini-PrismDev-v3-GGUF es la distribucion cuantizada en formato GGUF del modelo flintglass/Inkling-2-Mini-PrismDev-v3, un ajuste fino (PEFT LoRA fusionado) sobre el modelo base thinkingmachines/Inkling-2-Mini, que segun la model card es un modelo MoE. El autor, flintglass, lo presenta como un "super-especialista" en DevOps, infraestructura como codigo, compiladores de sistemas, shell y SQL analitico, entrenado sobre 23 dominios con verificacion real mediante compiladores y validadores.

La relevancia de este lanzamiento reside en su metodologia: cada tarea de entrenamiento (8.050 tareas segun la model card) fue validada con herramientas reales (GCC, go vet, rustc, tsc, cfn-lint, OPA, Helm, DuckDB, ShellCheck, etc.), y los resultados held-out se reportan por dominio con el motor de verificacion concreto. El paquete GGUF concreto publicado es un Q4_K_M de 16,28 GB, pensado para ejecucion local con llama.cpp u Ollama.

El modelo tiene 26.070.385.152 parametros segun los metadatos del Hub, esta orientado exclusivamente al ingles y se distribuye bajo licencia Apache-2.0. La longitud de contexto y el numero de parametros activos no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun la model card, "Inkling-2-Mini MoE"); detalle de capas no disponible |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo, 16,28 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama); adaptador LoRA PEFT original en el repo flintglass/Inkling-2-Mini-PrismDev-v3 |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, descrito en la model card como MoE. Sobre el se aplico un ajuste fino LoRA (PEFT) que fue fusionado para producir el checkpoint standalone Inkling-2-Mini-PrismDev-v3, del que este repositorio es la conversion a GGUF en cuantizacion Q4_K_M. No se dispone de informacion sobre el numero de capas, dimensiones, numero de expertos ni mecanismo de atencion.

El entrenamiento se realizo sobre 23 dominios con verificacion real mediante compiladores, validadores y runtimes: 15 motores de cloud, DevOps, politicas e IaC (GitHub Actions, Kubernetes YAML, Dockerfiles, Terraform HCL2, Proto3/gRPC con protoc, PostgreSQL 17 con libpg_query, Google CEL, PromQL con promql-parser, NGINX crossplane, AWS cfn-lint, Compose Spec, ansible-core, GitLab CI, OPA v1.0.1 Rego y Helm v3.16.4), 5 compiladores de sistemas y backend (GCC C++20 con -Werror y sanitizers, Go 1.23.4 con go vet y go test -race, Rust 1.84.0 con -D warnings y forbid(unsafe_code), TypeScript 5.7.2 con tsc --strict y Node 22, Python FastAPI con TestClient y Pydantic v2) y 3 motores de SRE, SQL analitico y CLI JSON (ShellCheck v0.10.0 con bash -euo pipefail en sandbox, DuckDB 1.5.6 y jq 1.7.1). Segun la model card, se usaron 8.050 tareas verificadas por ejecucion y la seleccion de checkpoint se hizo estrictamente sobre validacion (best_epoch=1). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de codigo y configuracion verificable en 23 dominios: GitHub Actions, Kubernetes, Docker, Terraform, Proto3/gRPC, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Compose, Ansible, GitLab CI, OPA Rego, Helm, C++20, Go, Rust, TypeScript, FastAPI/Pydantic, Bash, DuckDB SQL y jq.
- Especializacion en "compiler-verified": el modelo fue entrenado y evaluado contra compiladores y validadores reales, no solo contra tests de similitud textual.
- Conversacional (tag conversational en el Hub) y compatible con endpoints.
- Formato de ejecucion local via llama.cpp y Ollama.
- Capacidades multilingues: solo ingles segun el campo language del Hub.
- No hay informacion disponible sobre tool calling, function calling, uso como agente, modo de razonamiento extendido, vision o audio.

## Casos de uso

- Generacion de manifiestos de Kubernetes multi-documento: el modelo alcanza el 98% de Pass@1 con verificacion contra el motor de validacion de K8s en el conjunto held-out, por lo que es adecuado para producir YAML de despliegue, servicios e ingress en pipelines internos.
- Reescritura y generacion de Dockerfiles multi-etapa: con un 98% de Pass@1 en su dominio, encaja en flujos de estandarizacion de imagenes y reduccion de tamano en repositorios con muchos servicios.
- Automatizacion de pipelines CI/CD: GitHub Actions (82%) y GitLab CI (100%) permiten generar y migrar definiciones de pipeline en tareas de mantenimiento masivo de repositorios.
- Infraestructura como codigo: Terraform HCL2 (58%) para AWS, GCP y Azure, CloudFormation (94%) y Helm (90%) para generacion de plantillas y revisiones asistidas en entornos multi-entorno.
- Politicas y observabilidad: OPA Rego (82%), Google CEL (94%) y PromQL (68%) para escribir reglas de admision, expresiones de autorizacion y consultas de metricas.
- Bases de datos y transformacion de datos: PostgreSQL 17 con RLS (96%), DuckDB (42%) y jq (sin cifra de Pass@1 en la informacion disponible; el dominio figura en la lista de 23 motores) para migraciones, consultas analiticas y filtrado de JSON en scripts de datos.
- Correccion de codigo en lenguajes de sistemas: Go (84%), Rust (64%), TypeScript (60%), C++20 (60%) y Python FastAPI (92%), con verificacion contra compiladores reales, util en revisiones automaticas de pull requests o como asistente en el IDE con validacion posterior.
- Scripting de shell en infraestructura: Bash con ShellCheck (48%) y NGINX (100%) para auditoria y generacion de scripts y configuraciones de servidor.

## Benchmarks y rendimiento

Resultados held-out publicados en la model card (n=1.150, comparacion base frente a ajustado):

| Dominio / motor de verificacion | Base Pass@1 | PrismDev-v3 Pass@1 | Delta | Referencia frontier (n=500) |
|---|---:|---:|---:|---:|
| PrismGHA (GitHub Actions) | 0,00% | 82,00% | +82,00 | no disponible |
| PrismK8s (Kubernetes YAML) | 0,00% | 98,00% | +98,00 | no disponible |
| PrismDocker (Dockerfiles) | 2,00% | 98,00% | +96,00 | no disponible |
| PrismTerraform (HCL2) | 0,00% | 58,00% | +58,00 | GPT-OSS-120B (87,60%) |
| PrismProto (protoc Proto3 + gRPC) | 0,00% | 84,00% | +84,00 | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (libpg_query PG17) | 0,00% | 96,00% | +96,00 | Gemma-4-31B-IT (99,80%) |
| PrismCEL (Google CEL) | 0,00% | 94,00% | +94,00 | Qwen3.8-27B (90,00%) |
| PrismPromQL (promql-parser) | 0,00% | 68,00% | +68,00 | Gemma-4-31B-IT (68,00%) |
| PrismNginx (crossplane AST) | 0,00% | 100,00% | +100,00 | Qwen3.8-27B (89,20%) |
| PrismCFN (cfn-lint) | 6,00% | 94,00% | +88,00 | DeepSeek-V3.2 (49,60%) |
| PrismCompose (Compose Spec) | 0,00% | 98,00% | +98,00 | DeepSeek-V3.2 (100,00%) |
| PrismAnsible (ansible-core) | 12,00% | 100,00% | +88,00 | Gemma-4-31B-IT (77,60%) |
| PrismGitLabCI (Draft-07 + DAG) | 0,00% | 100,00% | +100,00 | DeepSeek-V3.2 (88,20%) |
| PrismOPA (Rego v1) | 0,00% | 82,00% | +82,00 | Gemma-4-31B-IT (50,60%) |
| PrismHelm (Helm v3.16.4) | 0,00% | 90,00% | +90,00 | Qwen3.6-35B-A3B (57,80%) |
| PrismGo (go vet + race) | 0,00% | 84,00% | +84,00 | GPT-OSS-120B (80,40%) |
| PrismRust (rustc -D warnings) | 10,00% | 64,00% | +54,00 | no disponible |
| PrismTS (tsc --strict + Node 22) | 4,00% | 60,00% | +56,00 | Gemma-4-31B-IT (59,20%) |
| PrismFastAPI (TestClient + Pydantic v2) | 4,00% | 92,00% | +88,00 | Qwen3.8-27B (61,40%) |
| PrismCpp (GCC C++20 + sanitizers) | 0,00% | 60,00% | +60,00 | Gemma-4-31B-IT (61,40%) |
| PrismShell (ShellCheck + Bash) | 0,00% | 48,00% | +48,00 | Qwen3.6-35B-A3B (35,20%) |
| PrismDuckDB (DuckDB 1.5.6) | 0,00% | 42,00% | +42,00 | Gemma-4-31B-IT (37,...) |

Resumen agregado de la model card: macro Pass@1 en 23 dominios de 1,65% a 78,43% (+76,78 puntos), y reduccion media de tokens de salida de 1.371,9 a 781,6 (-43,0%). La tabla de la model card aparece truncada en la fila de DuckDB y no muestra cifras para los dominios PrismJQ ni el resto; los datos de referencia estan cortados en la fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M pesa 16,28 GB, por lo que se necesita algo mas de 16 GB de VRAM o memoria unificada para cargar pesos y dejar margen para la KV cache (dependiente de la longitud de contexto, no disponible).
- GPU recomendadas: A100 (40/80 GB), H100, H200 o L40S/S4 para despliegue en servidor; multiples RTX 4090 (24 GB) no permiten cargar el archivo completo en una sola tarjeta.
- GPU de consumo: no cabe en GPUs consumer de 8, 12 o 16 GB. En RTX 3090/4090 (24 GB) cabe en VRAM pero con margen limitado; en GPUs de 24 GB con contexto largo el uso de la KV cache puede obligar a reducir contexto.
- Opciones de despliegue: llama.cpp (llama-cli con -hf apuntando al archivo GGUF) y Ollama (ollama run hf.co/flintglass/Inkling-2-Mini-PrismDev-v3-GGUF:Q4_K_M), segun la model card. Despliegue con vLLM o TGI no esta documentado en la informacion disponible (el formato GGUF es nativo de llama.cpp/Ollama, no de vLLM).
- Latencia y throughput: no disponibles. La model card solo reporta una reduccion media de 43,0% en tokens de salida respecto al modelo base en el benchmark propio.

## Comparativa con modelos similares

La model card incluye referencias frontier del mismo dominio (GPT-OSS-120B, DeepSeek-V3.2, Gemma-4-31B-IT, Qwen3.8-27B, Qwen3.6-35B-A3B), pero no se dispone de sus especificaciones de contexto, licencia ni parametros activos en esta fuente. Comparacion en terminos de lo disponible:

| Modelo | Parametros | Contexto | Macro dominios / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismDev-v3 (Q4_K_M) | 26.070.385.152 (total) | no disponible | 78,43% Pass@1 en 23 dominios propios | apache-2.0 | repo GGUF publicado, 16,28 GB |
| GPT-OSS-120B | no disponible | no disponible | 80,40% Go, 87,60% Terraform | no disponible | referenciado en model card |
| DeepSeek-V3.2 | no disponible | no disponible | 86,60% Proto, 49,60% CFN, 88,20% GitLab CI, 100% Compose | no disponible | referenciado en model card |
| Gemma-4-31B-IT | no disponible | no disponible | 99,80% Postgres, 68,00% PromQL, 77,60% Ansible, 50,60% OPA, 59,20% TS, 61,40% C++ | no disponible | referenciado en model card |
| Qwen3.8-27B / Qwen3.6-35B-A3B | no disponible | no disponible | 90,00% CEL, 89,20% Nginx, 61,40% FastAPI; 57,80% Helm, 35,20% Shell | no disponible | referenciado en model card |

Nota: la comparativa se limita a las cifras que el autor publica; no hay datos verificables de contexto, licencia ni despliegue de los modelos de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado en un conjunto de dominios muy acotado; su rendimiento fuera de esos 23 dominios probablemente sea inferior, aunque no hay datos publicados.
- Rendimiento bajo en algunos dominios del propio benchmark: DuckDB (42,00%) y Bash/ShellCheck (48,00%) son los puntos mas debiles, por debajo de las referencias frontier en varios casos.
- Solo soporta ingles; no se garantiza calidad en castellano ni otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el autor no documenta restricciones adicionales ni datos de procedencia del modelo base mas alla de su nombre.
- No hay informacion sobre longitud de contexto, lo que impide planificar con seguridad casos multi-turno o repositorios grandes.
- Riesgo de alucinacion: no hay datos de evaluaciones fuera del benchmark propio; al ser un modelo altamente especializado, puede producir configuraciones plausibles pero incorrectas cuando se sale del dominio, por lo que se recomienda validar siempre con los motores reales.
- La metodologia y las cifras proceden exclusivamente de la model card del autor; no hay evaluacion independiente publicada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismDev-v3-GGUF
- Repositorio LoRA original: https://huggingface.co/flintglass/Inkling-2-Mini-PrismDev-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Datasets de entrenamiento (prefijo comun): https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus (y los 22 restantes con el prefijo flintglass/Prism*-Hard-Corpus)
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
