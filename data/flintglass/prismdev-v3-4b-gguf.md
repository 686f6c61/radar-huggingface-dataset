# flintglass/PrismDev-v3-4B-GGUF

## Resumen

PrismDev-v3-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo flintglass/PrismDev-v3-4B, un ajuste fino (LoRA PEFT) de Qwen/Qwen3.5-4B orientado a tareas de DevOps, infraestructura como codigo (IaC), compiladores de sistemas y analisis de datos. Lo desarrolla el usuario flintglass y se publica bajo licencia Apache-2.0, con pesos en formato GGUF listos para llama.cpp y Ollama.

El modelo cubre 23 dominios tecnicos verificados con herramientas reales (compiladores, validadores y motores de ejecucion) y se entreno con 34.500 tareas verificadas por ejecucion procedentes de 23 corpus de datos propios. El checkpoint GGUF incluido es un Q4_K_M fusionado de 2,55 GB, y el autor declara una mejora de la tasa de acierto macro (Pass@1) del 23,13% al 67,57% sobre el modelo base en un conjunto de evaluacion de 1.150 tareas.

Su relevancia practica es que ofrece un modelo de 4.205.751.296 parametros (4B aproximadamente) con licencia permisiva, ejecutable en hardware de consumo, especializado en generacion de configuraciones y codigo verificable en dominios donde el modelo base acierta poco (CloudFormation, GitLab CI, Ansible, Helm, Rego, Kubernetes YAML).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer autoregresivo (heredada de Qwen/Qwen3.5-4B, detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: PrismDev-v3-4B-Q4_K_M.gguf, 2,55 GB) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado, compatible con llama.cpp y Ollama); el adaptador PEFT LoRA de origen esta en formato separado |

Datos adicionales del repositorio: tamano total del repo 2,7 GB, creado y actualizado el 2026-12-28, 0 descargas y 0 likes en el momento de la consulta, pipeline no disponible, endpoints compatibles con la API estandar.

## Arquitectura y entrenamiento

Se parte de Qwen/Qwen3.5-4B como modelo base y se aplica un ajuste fino con LoRA PEFT (adaptador publicado en flintglass/PrismDev-v3-4B) que posteriormente se fusiona y cuantiza a Q4_K_M. La model card no detalla la arquitectura interna del base (tipo de atencion, uso de GQA, ventana deslizante, etc.), por lo que ese dato figura como no disponible.

El entrenamiento se realizo sobre 23 corpus propios de tareas "Hard" (llamados Prism* -Hard-Corpus) agrupados en tres bloques: 15 dominios cloud, DevOps, politicas e IaC (GitHub Actions, Kubernetes YAML, Dockerfiles, Terraform HCL2, Proto3/gRPC, PostgreSQL 17, CEL, PromQL, NGINX, CloudFormation, Compose, Ansible, GitLab CI, OPA Rego v1.0.1, Helm v3.16.4); 5 dominios de compiladores y backend (C++20 con GCC, Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2 con Node 22, Python FastAPI con Pydantic v2); y 3 dominios de SRE, SQL analitico y CLI JSON (ShellCheck v0.10.0 con bash, DuckDB 1.5.6 y jq-1.7.1). En total son 34.500 tareas verificadas por ejecucion con las herramientas reales.

La seleccion de checkpoint fue estricta sobre el conjunto de validation (best_epoch=1), y el autor afirma que no hubo regresiones en ninguno de los 23 motores de verificacion respecto al base. No se documenta uso de RLHF ni DPO, ni el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de configuraciones de infraestructura y CI/CD: GitHub Actions, GitLab CI, Kubernetes multi-documento, Helm, Ansible, Dockerfiles multi-stage, Terraform HCL2 para AWS/GCP/Azure, CloudFormation, Compose.
- Generacion de politicas y consultas semanticas: Rego (OPA v1.0.1), Google CEL, PromQL, SQL analitico en dialecto DuckDB, transformaciones JSON con jq.
- Generacion de codigo en lenguajes de sistemas y backend: C++20 con `-Werror` y sanitizers, Go 1.23.4 con `go vet` y `go test -race`, Rust 1.84.0 con `forbid(unsafe_code)`, TypeScript 5.7.2 con `--strict`, Python FastAPI con Pydantic v2.
- Generacion de scripts de shell que superan ShellCheck v0.10.0 y ejecucion con `bash -euo pipefail`.
- Definiciones de servicio en Proto3 y gRPC validadas con `protoc`.
- Esquemas de PostgreSQL 17 (row level security y queries) verificados con `libpg_query`.
- Ajuste de configuracion de NGINX validado contra el parser oficial `crossplane`.
- Conversacion multi-turno (etiqueta `conversational` y `endpoints_compatible` en el Hub).
- Reduccion de verbosidad declarada por el autor: 666,6 tokens de salida de media frente a 823,5 del base (reduccion del 19,1%).
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Generacion de manifiestos de Kubernetes en pipelines de despliegue: el modelo obtiene 100% de Pass@1 en el dominio PrismK8s del conjunto de evaluacion del autor, por lo que sirve para emitir YAML multi-documento que pase validacion antes de un `kubectl apply` en entornos de integracion.
- Plantillas de CloudFormation y stacks de Terraform: en los conjuntos evaluados alcanza 100% en CFN y 68% en Terraform; util para generar infraestructura revisable por humanos antes de pasar un plan, especialmente en equipos que no quieren enviar codigo a APIs externas.
- Politicas de autorizacion con OPA/Rego y CEL: 64% en Rego v1 y 70% en CEL en la evaluacion del autor; se puede integrar en un validador de admision para pre-generar reglas a partir de requisitos en lenguaje natural.
- CI/CD para GitHub Actions y GitLab CI: 82% en GHA y 100% en GitLab CI; permite crear y completar workflows en repositorios con esquema Draft-07 y DAG declarados.
- Playbooks de Ansible y charts de Helm: 100% y 92% respectivamente en los tests del autor; util para generar tareas de aprovisionamiento y releases de charts versionados v3.16.4.
- Analisis de datos y transformaciones CLI: consultas SQL analitico sobre DuckDB 1.5.6 (22% Pass@1) y expresiones jq-1.7.1 (4% Pass@1, sin mejora sobre base); aplicable como asistente para escribir consultas y filtros que se ejecutan y verifican en local antes de aplicarlos.
- Generacion de codigo Go y FastAPI: 60% en Go (verificado con `go vet` y `go test -race`) y 50% en FastAPI con Pydantic v2; encaja en un flujo de autocompletado restringido por tests en repositorios internos.
- Generacion de definiciones proto3/gRPC (82% Pass@1) para contratos de servicio que se validan con `protoc` en un paso de CI.
- Ejecucion local en estaciones de trabajo sin GPU dedicada: al ser un GGUF Q4_K_M de 2,55 GB, puede desplegarse con llama.cpp u Ollama en maquinas de desarrollo para revisiones rapidas de configuracion.

## Benchmarks y rendimiento

Resultados del autor en un conjunto held-out de 1.150 tareas (`n=1.150`, comparando el base Qwen3.5-4B con PrismDev-v3-4B bajo verificacion real). Pass@1:

| Dominio | Base | PrismDev-v3-4B | Delta |
|---|---:|---:|---:|
| PrismGHA (GitHub Actions) | 60,00% | 82,00% | +22,00 |
| PrismK8s (Kubernetes YAML) | 16,00% | 100,00% | +84,00 |
| PrismDocker (Dockerfiles) | 84,00% | 98,00% | +14,00 |
| PrismTerraform (HCL2) | 34,00% | 68,00% | +34,00 |
| PrismProto (Proto3/gRPC) | 14,00% | 82,00% | +68,00 |
| PrismPostgres (PG17 + RLS) | 66,00% | 96,00% | +30,00 |
| PrismCEL (Google CEL) | 16,00% | 70,00% | +54,00 |
| PrismPromQL | 18,00% | 72,00% | +54,00 |
| PrismNginx | 52,00% | 100,00% | +48,00 |
| PrismCFN (CloudFormation) | 0,00% | 100,00% | +100,00 |
| PrismCompose | 96,00% | 98,00% | +2,00 |
| PrismAnsible | 6,00% | 100,00% | +94,00 |
| PrismGitLabCI | 0,00% | 100,00% | +100,00 |
| PrismOPA (Rego v1) | 0,00% | 64,00% | +64,00 |
| PrismHelm (v3.16.4) | 0,00% | 92,00% | +92,00 |
| PrismGo (Go 1.23.4) | 12,00% | 60,00% | +48,00 |
| PrismRust (1.84.0) | 4,00% | 12,00% | +8,00 |
| PrismTS (TS 5.7.2 strict) | 0,00% | 26,00% | +26,00 |
| PrismFastAPI | 24,00% | 50,00% | +26,00 |
| PrismCpp (C++20 GCC) | 0,00% | 26,00% | +26,00 |
| PrismShell (ShellCheck) | 12,00% | 32,00% | +20,00 |
| PrismDuckDB (1.5.6) | 14,00% | 22,00% | +8,00 |
| PrismJQ (jq-1.7.1) | 4,00% | 4,00% | 0,00 |
| Media macro 23 dominios | 23,13% | 67,57% | +44,44 |

Referencias frontera que el autor cita en la model card (Pass@1 sobre n=500 por dominio, tomadas de su propia evaluacion): GPT-OSS-120B obtiene 87,60% en Terraform y 80,40% en Go; DeepSeek-V3.2 obtiene 86,60% en Proto, 49,60% en CFN, 100,00% en Compose y 88,20% en GitLab CI; Gemma-4-31B-IT obtiene 99,80% en Postgres, 68,00% en PromQL, 77,60% en Ansible, 50,60% en Rego, 59,20% en TypeScript, 61,40% en C++ y 37,40% en DuckDB; Qwen3.8-27B obtiene 90,00% en CEL, 89,20% en Nginx, 61,40% en FastAPI y 13,20% en jq; Qwen3.6-35B-A3B obtiene 57,80% en Helm y 35,20% en Shell. Todos estos valores son los publicados por el autor del modelo y no se han verificado de forma independiente. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: el unico archivo publicado (Q4_K_M, 2,55 GB) requiere aproximadamente 3-4 GB de memoria, contando pesos y overhead de la cache KV (el contexto no esta documentado, por lo que el consumo exacto de KV depende de la configuracion).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 3080, RTX 4090); tambien puede ejecutarse en CPU con llama.cpp o en Apple Silicon mediante Metal.
- Cabe en GPU de consumo: si, con margen amplio en cuantizacion Q4_K_M; tambien cabe en portatiles y mini-PC con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ...`), Ollama (`ollama run hf.co/flintglass/PrismDev-v3-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. No se documentan vLLM ni TGI para este archivo cuantizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en estos dominios |
|---|---|---|---|---|
| flintglass/PrismDev-v3-4B-GGUF | 4,2B | no disponible | Apache-2.0 | Media macro 67,57% en los 23 dominios del autor |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Apache-2.0 | 23,13% en los mismos 23 dominios |
| Gemma-4-31B-IT (referencia del autor) | 31B | no disponible | no disponible | Valores citados por el autor entre 37,40% y 99,80% segun dominio |
| DeepSeek-V3.2 (referencia del autor) | no disponible en esta ficha | no disponible | no disponible | 49,60%-100% segun dominio en la evaluacion del autor |
| Qwen3.6-35B-A3B (referencia del autor) | ~35B (A3B) | no disponible | no disponible | 35,20%-57,80% en Shell y Helm |

Las cifras de los modelos de referencia son las que aparecen en la model card del autor; no se dispone de resultados independientes ni de benchmarks generales que permitan una comparativa completa. Como alternativas de la misma categoria (modelos pequenos para codigo y configuracion ejecutables en local), no se dispone de datos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en 23 dominios tecnicos concretos (DevOps, IaC, compiladores de sistemas, SQL analitico y jq). El rendimiento en tareas generales de conversacion, razonamiento o conocimiento enciclopedico es inferior al del base en principio, aunque el autor no reporta medicion en esos dominios.
- Rendimientos bajos incluso en los dominios propios: Rust 12%, TypeScript 26%, C++ 26%, Shell 32%, DuckDB 22% y jq 4% de Pass@1. En TypeScript, C++ y jq no se recomienda uso sin revision humana y sin pasar los tests correspondientes.
- El dominio de jq no muestra mejora alguna sobre el base (4% en ambos).
- Solo se soporta ingles (`language: en`). No se documenta capacidad multilingue ni de castellano.
- No se documenta longitud de contexto, por lo que no se puede garantizar el manejo de ficheros o repositorios grandes fuera del rango practico que se valide por pruebas.
- Riesgo de alucinacion: como cualquier LM de 4B orientado a generacion de codigo, puede producir configuraciones sintacticamente correctas pero semanticamente incorrectas en dominios no cubiertos o en tareas combinadas.
- Los cambios de version de las herramientas verificadoras (por ejemplo, Terraform, Kubernetes, PostgreSQL) pueden invalidar parte del ajuste con el tiempo; el ajuste se realizo contra versiones muy concretas (Terraform HCL2 generico, K8s YAML sin version fijada, PostgreSQL 17, Helm v3.16.4, Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2, DuckDB 1.5.6, OPA 1.0.1, ShellCheck 0.10.0, jq 1.7.1).
- Licencia Apache-2.0: permisiva para uso comercial, siempre que se respeten las clausulas del modelo base Qwen/Qwen3.5-4B (Apache-2.0) y la atribucion correspondiente. No se documentan restricciones adicionales por parte del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue publicado el 2026-12-28: no hay validacion externa ni verificacion independiente de los resultados.
- Al estar cuantizado en Q4_K_M, puede existir una perdida de calidad respecto al adaptador original sin cuantizar; no se publican comparativas entre precisiones.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismDev-v3-4B-GGUF
- Adaptador LoRA PEFT de origen: https://huggingface.co/flintglass/PrismDev-v3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus de entrenamiento en el Hub (23 conjuntos): prefijo https://huggingface.co/datasets/flintglass/ con PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus, PrismOPA-Hard-Corpus, PrismHelm-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus, PrismFastAPI-Hard-Corpus, PrismCpp-Hard-Corpus, PrismShell-Hard-Corpus, PrismDuckDB-Hard-Corpus y PrismJQ-Hard-Corpus.
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales.
