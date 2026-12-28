# flintglass/Inkling-2-Mini-PrismDev-v3

## Resumen

Inkling-2-Mini-PrismDev-v3 es un adaptador LoRA (PEFT) publicado por flintglass sobre el modelo base thinkingmachines/Inkling-2-Mini, que segun la model card es un modelo MoE. El adaptador especializa el modelo base en tareas de ingenieria de plataforma: infraestructura como codigo, DevOps, compiladores de sistemas, shell y datos, cubriendo 23 dominios verificados con herramientas reales.

El autor declara un entrenamiento sobre 8.050 tareas verificadas por ejecucion con compiladores y validadores reales (entre ellos `protoc`, `libpg_query` de PostgreSQL 17, `shellcheck`, `DuckDB 1.5.6`, `jq-1.7.1`, `cfn-lint`, `ansible-core`, Helm, OPA y compiladores de C++, Go, Rust y TypeScript). El resultado declarado es un salto en la macro media de Pass@1 de 1,65 % a 78,43 % sobre un conjunto held-out de 1.150 tareas.

Es relevante ahora porque propone un enfoque distinto al ajuste generico: cada dominio se valida con el motor real que usaria en produccion, y el adaptador se distribuye con licencia Apache-2.0 y en formato PEFT, con una variante GGUF publicada aparte para ejecucion local. El repositorio ocupa 1,5 GB, lo que corresponde al adaptador y no a los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Inkling-2-Mini); adaptador LoRA via PEFT |
| Parametros totales | no disponible (el adaptador LoRA ocupa 1,5 GB en el repositorio; los pesos del modelo base no se detallan) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (PEFT). Variante GGUF publicada en `flintglass/Inkling-2-Mini-PrismDev-v3-GGUF` con cuantizacion `Q4_K_M` (16,28 GB segun la model card) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF en el repositorio derivado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre thinkingmachines/Inkling-2-Mini, que la model card identifica como un modelo MoE. El adaptador se carga con la libreria `peft` y modifica los pesos del modelo base sin redistribuir una copia completa de ellos. No se detallan en la informacion disponible el rango del LoRA, los modulos objetivo, la tasa de aprendizaje ni otros hiperparametros.

El entrenamiento se realizo sobre 23 corpus propios publicados por el autor (`PrismGHA`, `PrismK8s`, `PrismDocker`, `PrismTerraform`, `PrismProto`, `PrismPostgres`, `PrismCEL`, `PrismPromQL`, `PrismNginx`, `PrismCFN`, `PrismCompose`, `PrismAnsible`, `PrismGitLabCI`, `PrismOPA`, `PrismHelm`, `PrismGo`, `PrismRust`, `PrismTS`, `PrismFastAPI`, `PrismCpp`, `PrismShell`, `PrismDuckDB` y `PrismJQ`), con 8.050 tareas verificadas por ejecucion contra motores reales. La seleccion de checkpoint se hizo exclusivamente con el conjunto de validacion (`best_epoch=1`), y el autor afirma que no hay regresiones en ninguno de los 23 motores. La model card indica que el contenido disponible alcanza la seccion de procedencia y distribucion sintetica, sin que consten detalles sobre RLHF o DPO.

## Capacidades

- Generacion de configuracion de infraestructura: GitHub Actions, Kubernetes YAML multi-documento, Dockerfiles multi-etapa, Terraform HCL2, Compose Spec, GitLab CI, Helm y Ansible.
- Generacion de politicas y expresiones verificables: Rego v1 (OPA v1.0.1), Google CEL, CloudFormation validado con `cfn-lint`, PromQL validado con el parser de Rust y simulacion de TSDB.
- Generacion de codigo en lenguajes de sistemas y backend: C++20 verificado con GCC y `-Werror -fsanitize=undefined`, Go 1.23.4 con `go vet` y `go test -race`, Rust 1.84.0 con `rustc -D warnings`, TypeScript 5.7.2 con `tsc --strict` y Node 22, y Python FastAPI con `TestClient` y Pydantic v2.
- Dominio de datos y shell: SQL analitico ejecutado en DuckDB 1.5.6, pipelines de transformacion JSON con `jq-1.7.1` y scripts de shell validados con ShellCheck v0.10.0 y ejecucion real con `bash -euo pipefail`.
- Esquemas y protocolos: Proto3/gRPC validados con `protoc`, y esquema SQL y politicas RLS de PostgreSQL 17 validados con `libpg_query`.
- Capacidad de tool calling, agentes, modo de razonamiento o vision: no disponible en la informacion proporcionada.
- Capacidad multilingue: el modelo declara unicamente ingles; no se detalla cobertura para otros idiomas.

## Casos de uso

- Revision automatizada de pull requests de infraestructura: el adaptador generaria y validaria manifiestos de Kubernetes, Dockerfiles, Helm charts y Terraform en la misma tarea, usando las herramientas reales como filtro previo a la fusion. Es adecuado porque `PrismK8s` y `PrismDocker` alcanzan un 98 % de Pass@1 y `PrismCFN` un 94 % frente a motores de validacion especificos.
- Generacion de pipelines de CI/CD: permite redactar workflows de GitHub Actions y GitLab CI con esquema y DAG validos, donde el modelo obtiene 82 % y 100 % respectivamente en los conjuntos held-out del autor.
- Migracion y autoria de Terraform para AWS, GCP y Azure: generacion de HCL2 en un contexto de IaC donde el modelo alcanza 58 % de Pass@1, por encima de la linea base pero lejos aun de modelos frontera como GPT-OSS-120B (87,60 % segun la tabla del autor).
- Politicas de acceso y seguridad: redaccion de reglas Rego v1 para OPA y expresiones CEL verificables, con 82 % y 94 % de Pass@1 respectivamente, aplicables a controles de admision en Kubernetes o a autorizacion de API.
- Generacion de microservicios y controladores: creacion de servidores FastAPI con modelos Pydantic v2 (92 % de Pass@1) o servicios en Go y Rust que pasan `go vet`, `go test -race` o `rustc -D warnings`.
- Analisis de datos ad hoc: consultas SQL analitico ejecutables en DuckDB y pipelines de `jq` para normalizar JSON; es el punto mas debil del adaptador, con 42 % en DuckDB y 12 % en `jq`.
- Automatizacion de operaciones con shell: scripts validados con ShellCheck y ejecutados en sandbox con `bash -euo pipefail`, con 48 % de Pass@1, util como primer borrador pero con revision humana obligatoria.
- Asistencia a SRE en observabilidad: redaccion de expresiones PromQL y configuraciones de NGINX verificadas con `crossplane`; el modelo obtiene 68 % en PromQL y 100 % en NGINX.

## Benchmarks y rendimiento

Los unicos datos disponibles son los publicados en la model card del autor, sobre un conjunto held-out de 1.150 tareas (n=500 en las referencias por dominio). Se reproduce la tabla tal como la publica el autor.

| Dominio / motor de verificacion | Base Pass@1 | PrismDev-v3 Pass@1 | Delta | Ref. frontera por dominio (n=500) |
|---|---:|---:|---:|---:|
| PrismGHA (GitHub Actions) | 0,00 % | 82,00 % | +82,00 pts | no disponible |
| PrismK8s (Kubernetes YAML) | 0,00 % | 98,00 % | +98,00 pts | no disponible |
| PrismDocker (Dockerfiles) | 2,00 % | 98,00 % | +96,00 pts | no disponible |
| PrismTerraform (HCL2) | 0,00 % | 58,00 % | +58,00 pts | GPT-OSS-120B (87,60 %) |
| PrismProto (protoc Proto3/gRPC) | 0,00 % | 84,00 % | +84,00 pts | DeepSeek-V3.2 (86,60 %) |
| PrismPostgres (libpg_query PG17) | 0,00 % | 96,00 % | +96,00 pts | Gemma-4-31B-IT (99,80 %) |
| PrismCEL (Google CEL) | 0,00 % | 94,00 % | +94,00 pts | Qwen3.8-27B (90,00 %) |
| PrismPromQL (promql-parser) | 0,00 % | 68,00 % | +68,00 pts | Gemma-4-31B-IT (68,00 %) |
| PrismNginx (crossplane) | 0,00 % | 100,00 % | +100,00 pts | Qwen3.8-27B (89,20 %) |
| PrismCFN (cfn-lint) | 6,00 % | 94,00 % | +88,00 pts | DeepSeek-V3.2 (49,60 %) |
| PrismCompose (Compose Spec) | 0,00 % | 98,00 % | +98,00 pts | DeepSeek-V3.2 (100,00 %) |
| PrismAnsible (ansible-core) | 12,00 % | 100,00 % | +88,00 pts | Gemma-4-31B-IT (77,60 %) |
| PrismGitLabCI (Draft-07 + DAG) | 0,00 % | 100,00 % | +100,00 pts | DeepSeek-V3.2 (88,20 %) |
| PrismOPA (OPA v1.0.1 Rego v1) | 0,00 % | 82,00 % | +82,00 pts | Gemma-4-31B-IT (50,60 %) |
| PrismHelm (Helm v3.16.4) | 0,00 % | 90,00 % | +90,00 pts | Qwen3.6-35B-A3B (57,80 %) |
| PrismGo (go vet + race) | 0,00 % | 84,00 % | +84,00 pts | GPT-OSS-120B (80,40 %) |
| PrismRust (rustc -D warnings) | 10,00 % | 64,00 % | +54,00 pts | no disponible |
| PrismTS (tsc --strict + Node 22) | 4,00 % | 60,00 % | +56,00 pts | Gemma-4-31B-IT (59,20 %) |
| PrismFastAPI (TestClient + Pydantic v2) | 4,00 % | 92,00 % | +88,00 pts | Qwen3.8-27B (61,40 %) |
| PrismCpp (GCC C++20 + sanitizers) | 0,00 % | 60,00 % | +60,00 pts | Gemma-4-31B-IT (61,40 %) |
| PrismShell (ShellCheck + bash) | 0,00 % | 48,00 % | +48,00 pts | Qwen3.6-35B-A3B (35,20 %) |
| PrismDuckDB (DuckDB 1.5.6) | 0,00 % | 42,00 % | +42,00 pts | Gemma-4-31B-IT (37,40 %) |
| PrismJQ (jq-1.7.1) | 0,00 % | 12,00 % | +12,00 pts | Qwen3.8-27B (13,20 %) |
| Media macro 23 dominios (n=1.150) | 1,65 % | 78,43 % | +76,78 pts | no disponible |

Datos adicionales publicados por el autor: la media de tokens de salida baja de 1.371,9 a 781,6 (reduccion del 43,0 %), y la seleccion de checkpoint se realiza solo con validacion (`best_epoch=1`). No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma exacta, ya que no constan los parametros del modelo base. La model card indica que la variante GGUF `Q4_K_M` ocupa 16,28 GB, lo que sirve como referencia del espacio necesario en disco y en memoria.
- Para ejecutar el adaptador PEFT es necesario cargar el modelo base completo en precision original y aplicar el LoRA encima; el repositorio de 1,5 GB solo contiene el adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada. Con un GGUF `Q4_K_M` de 16,28 GB, una GPU con 24 GB de VRAM o mas (por ejemplo, RTX 4090) es un objetivo razonable, pero el autor no publica requisitos oficiales.
- Opciones de despliegue: la variante GGUF esta pensada para `llama.cpp`, Ollama y LM Studio, segun la model card. El adaptador PEFT se usa con la libreria `peft` sobre el modelo base; no se mencionan integraciones con vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en los dominios comparados (fuente: model card del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismDev-v3 | LoRA sobre MoE | no disponible | Media macro 78,43 % en 23 dominios | Apache-2.0 | Adaptador PEFT en HF y GGUF derivado |
| GPT-OSS-120B | Modelo frontera | no disponible | Terraform 87,60 %; Go 80,40 % | no disponible en la informacion | Referencia en la tabla del autor |
| DeepSeek-V3.2 | Modelo frontera | no disponible | Proto 86,60 %; CFN 49,60 %; Compose 100,00 %; GitLab CI 88,20 % | no disponible en la informacion | Referencia en la tabla del autor |
| Gemma-4-31B-IT | Modelo denso | no disponible | Postgres 99,80 %; PromQL 68,00 %; Ansible 77,60 %; Rust n/d | no disponible en la informacion | Referencia en la tabla del autor |
| Qwen3.8-27B | Modelo denso | no disponible | CEL 90,00 %; Nginx 89,20 %; FastAPI 61,40 %; JQ 13,20 % | no disponible en la informacion | Referencia en la tabla del autor |
| Qwen3.6-35B-A3B | MoE | no disponible | Helm 57,80 %; Shell 35,20 % | no disponible en la informacion | Referencia en la tabla del autor |

La comparativa debe interpretarse con cautela: los modelos frontera solo se evaluaron con `n=500` en su dominio de referencia y no hay resultados cruzados publicados con el modelo base Inkling-2-Mini en todos los dominios.

## Limitaciones y advertencias

- El adaptador solo habla ingles; no hay soporte declarado para castellano ni otros idiomas.
- Los dominios de `jq` (12 %), DuckDB (42 %) y shell (48 %) tienen tasas de acierto bajas; conviene evitar su uso en produccion sin validacion adicional.
- El rendimiento en Rust (64 %), TypeScript (60 %), C++ (60 %) y Terraform (58 %) queda por debajo de modelos frontera mas grandes en varios casos.
- El checkpoint seleccionado es `best_epoch=1` sobre validacion; no se publican curvas de aprendizaje ni resultados de validacion cruzada, por lo que el riesgo de sobreajuste a los corpus propios no puede descartarse con la informacion disponible.
- Es un adaptador, no un modelo completo: requiere descargar y ejecutar thinkingmachines/Inkling-2-Mini, cuyas condiciones y parametros no se detallan aqui.
- La model card esta truncada en la seccion de procedencia y distribucion sintetica; no se puede confirmar la composicion completa de los datos de entrenamiento.
- Riesgo de alucinacion inherente a modelos de generacion de codigo, especialmente en configuraciones de red o seguridad que parecen validas sintacticamente pero tienen semantica incorrecta. La verificacion con ejecutadores reales mitiga este riesgo, pero no lo elimina.
- Licencia Apache-2.0 en el adaptador y los corpus, pero la licencia y terminos del modelo base deben verificarse por separado antes de uso comercial.
- Repositorio recien creado (28 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta; no hay validacion independiente de los resultados declarados.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Inkling-2-Mini-PrismDev-v3
- Variante GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismDev-v3-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Corpus declarados en la model card: `flintglass/PrismGHA-Hard-Corpus`, `flintglass/PrismK8s-Hard-Corpus`, `flintglass/PrismDocker-Hard-Corpus`, `flintglass/PrismTerraform-Hard-Corpus`, `flintglass/PrismProto-Hard-Corpus`, `flintglass/PrismPostgres-Hard-Corpus`, `flintglass/PrismCEL-Hard-Corpus`, `flintglass/PrismPromQL-Hard-Corpus`, `flintglass/PrismNginx-Hard-Corpus`, `flintglass/PrismCFN-Hard-Corpus`, `flintglass/PrismCompose-Hard-Corpus`, `flintglass/PrismAnsible-Hard-Corpus`, `flintglass/PrismGitLabCI-Hard-Corpus`, `flintglass/PrismOPA-Hard-Corpus`, `flintglass/PrismHelm-Hard-Corpus`, `flintglass/PrismGo-Hard-Corpus`, `flintglass/PrismRust-Hard-Corpus`, `flintglass/PrismTS-Hard-Corpus`, `flintglass/PrismFastAPI-Hard-Corpus`, `flintglass/PrismCpp-Hard-Corpus`, `flintglass/PrismShell-Hard-Corpus`, `flintglass/PrismDuckDB-Hard-Corpus` y `flintglass/PrismJQ-Hard-Corpus`.
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
