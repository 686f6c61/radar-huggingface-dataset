# flintglass/PrismDev-v3-27B

## Resumen

PrismDev-v3-27B es un adaptador LoRA (PEFT) publicado por flintglass sobre el modelo base Qwen/Qwen3.8-27B. Su proposito es especializar al modelo base en un conjunto acotado y muy concreto de dominios de ingenieria: infraestructura como codigo, DevOps, configuracion cloud-native, compiladores de sistemas y pipelines de datos en linea de comandos. Frente a un ajuste generico, el autor lo presenta como un "superespecialista" entrenado contra 23 motores reales de validacion (compiladores, linters y runtimes ejecutados de verdad), no contra criterios subjetivos.

El activo diferencial es el metodo de verificacion: cada tarea de entrenamiento se ejecuta contra herramientas reales (GCC C++20 con sanitizadores, `go vet` y `go test -race`, `rustc -D warnings`, `tsc --strict`, `shellcheck`, `cfn-lint`, `libpg_query`, `protoc`, OPA, Helm, entre otras). Segun la model card, sobre un conjunto held-out de `n=1.150` tareas, la tasa de aprobacion macro pasa del 60,00 % del base al 80,17 % tras el ajuste, con una reduccion del 17,2 % en tokens de salida.

Es relevante ahora porque propone un formato de publicacion poco habitual: pesos base y adaptador separados, licencia Apache-2.0 tanto en el corpus sintetico como en el adaptador, y una evaluacion por dominio con el motor concreto empleado en cada uno. El repo pesa 0,9 GB, coherente con un adaptador LoRA y no con los pesos completos del modelo de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer denso; arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | Modelo base de 27B; tamano exacto de los parametros del adaptador no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (PEFT). Existe una variante GGUF `Q4_K_M` de 15,84 GB en `flintglass/PrismDev-v3-27B-GGUF` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (modelo y corpus de entrenamiento) |
| Formato de pesos | Safetensors con configuracion PEFT/LoRA; pesos fusionados disponibles en GGUF por separado |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA sobre Qwen/Qwen3.8-27B, entrenado sobre una "Wave 56" de 8.050 tareas verificadas por ejecucion. Los datos provienen de 23 corpus sinteticos propios del autor, todos con licencia Apache-2.0: PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI, PrismOPA, PrismHelm, PrismGo, PrismRust, PrismTS, PrismFastAPI, PrismCpp, PrismShell, PrismDuckDB y PrismJQ.

La innovacion tecnica esta en la verificacion, no en la arquitectura: cada tarea se valida con el motor real descrito (por ejemplo `cfn-lint` de AWS Labs para CloudFormation, `crossplane` de NGINX Inc. para configuracion de nginx, `promql-parser` combinado con un TSDB para PromQL, `TestClient` y Pydantic v2 para FastAPI, o un contenedor con `bash -euo pipefail` para shell). La seleccion de checkpoint es estrictamente sobre validacion (`best_epoch=1`), y el autor declara explicitamente tres dominios con regresion.

## Capacidades

- Generacion de ficheros de configuracion para infraestructura: Kubernetes multi-documento, Dockerfiles multi-etapa, Terraform HCL2 sobre AWS/GCP/Azure, Compose, Helm, CloudFormation, Ansible Playbooks, pipelines de GitHub Actions y GitLab CI.
- Generacion de politicas: Rego (OPA v1.0.1) y Google CEL.
- Codigo de sistemas y backend: C++20, Go, Rust con `forbid(unsafe_code)`, TypeScript estricto y FastAPI con Pydantic v2.
- Definiciones de interfaz: Proto3/gRPC.
- Consultas y transformacion: SQL analitico sobre DuckDB y pipelines de `jq`.
- Scripts de shell verificables con ShellCheck y ejecucion real.
- Operacion sobre consultas PostgreSQL 17 con `libpg_query`.
- Soporte de tool calling, agentes y razonamiento multietapa: no disponible en la informacion proporcionada.
- Capacidades multimodales o de audio: no disponibles.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Revision automatica de pipelines de CI/CD: el adaptador esta entrenado contra schemas y validadores de GitHub Actions y GitLab CI; puede generar o corregir ficheros `workflow` y `.gitlab-ci.yml` antes de que fallen en el runner.
- Generacion de Dockerfiles multi-etapa: la tasa declarada en PrismDocker (96,00 % frente al 84,00 % base) justifica usarlo como generador de Dockerfiles con etapas de build y runtime separadas dentro de herramientas de scaffolding.
- Plantillas de Kubernetes y Helm: con 100,00 % en PrismK8s y 88,00 % en PrismHelm, encaja en generadores de manifiestos multi-entorno para charts con `values` por entorno.
- Generacion de infraestructura Terraform y CloudFormation: util como primer eslabon en pipelines de revision de PR, con `terraform validate` o `cfn-lint` como segundo filtro obligatorio.
- Migracion de configuraciones entre motores: casos tipicos como pasar de un Dockerfile a Compose, de Ansible a Helm o de GitHub Actions a GitLab CI, donde el modelo conoce ambos lenguajes.
- Politica como codigo: redaccion de reglas Rego y expresiones CEL para admision y control de acceso, con la salvedad de que OPA es uno de los dominios con resultado mas bajo (68,00 %).
- Asistencia a desarrollo Go, Rust y C++: generacion de codigo que debe pasar `go vet`, `rustc -D warnings` o `-fsanitize=undefined`, integrable en un bucle de compilacion y correccion automatica.
- Analitica ad hoc con SQL sobre DuckDB y transformacion de JSON con `jq` en scripts de procesos de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto held-out de `n=1.150` tareas, con el mismo motor de verificacion para base y adaptador. La ultima columna recoge la referencia de un solo dominio citada en la model card (`n=500`).

| Dominio y motor de verificacion | Base Pass@1 | PrismDev-v3 | Delta | Referencia citada |
|---|---:|---:|---:|---:|
| PrismGHA (GitHub Actions) | 76,00 % | 86,00 % | +10,00 | - |
| PrismK8s (Kubernetes multi-doc YAML) | 96,00 % | 100,00 % | +4,00 | - |
| PrismDocker (Dockerfiles multi-etapa) | 84,00 % | 96,00 % | +12,00 | - |
| PrismTerraform (HCL2) | 68,00 % | 84,00 % | +16,00 | GPT-OSS-120B (87,60 %) |
| PrismProto (protoc Proto3 + gRPC) | 40,00 % | 94,00 % | +54,00 | DeepSeek-V3.2 (86,60 %) |
| PrismPostgres (libpg_query PG17 + RLS) | 100,00 % | 98,00 % | -2,00 | Gemma-4-31B-IT (99,80 %) |
| PrismCEL (Google CEL) | 86,00 % | 96,00 % | +10,00 | Qwen3.8-27B (90,00 %) |
| PrismPromQL (promql-parser + TSDB) | 58,00 % | 82,00 % | +24,00 | Gemma-4-31B-IT (68,00 %) |
| PrismNginx (crossplane) | 92,00 % | 100,00 % | +8,00 | Qwen3.8-27B (89,20 %) |
| PrismCFN (cfn-lint) | 34,00 % | 100,00 % | +66,00 | DeepSeek-V3.2 (49,60 %) |
| PrismCompose (Compose Spec) | 98,00 % | 94,00 % | -4,00 | DeepSeek-V3.2 (100,00 %) |
| PrismAnsible (ansible-core) | 64,00 % | 100,00 % | +36,00 | Gemma-4-31B-IT (77,60 %) |
| PrismGitLabCI (Draft-07 + DAG) | 84,00 % | 100,00 % | +16,00 | DeepSeek-V3.2 (88,20 %) |
| PrismOPA (OPA v1.0.1 Rego v1) | 36,00 % | 68,00 % | +32,00 | Gemma-4-31B-IT (50,60 %) |
| PrismHelm (Helm v3.16.4) | 30,00 % | 88,00 % | +58,00 | Qwen3.6-35B-A3B (57,80 %) |
| PrismGo (go vet + go test -race) | 66,00 % | 90,00 % | +24,00 | GPT-OSS-120B (80,40 %) |
| PrismRust (rustc -D warnings) | 34,00 % | 50,00 % | +16,00 | - |
| PrismTS (tsc --strict + Node 22) | 52,00 % | 56,00 % | +4,00 | Gemma-4-31B-IT (59,20 %) |
| PrismFastAPI (TestClient + Pydantic v2) | 78,00 % | 88,00 % | +10,00 | Qwen3.8-27B (61,40 %) |
| PrismCpp (GCC C++20 + sanitizers) | 42,00 % | 68,00 % | +26,00 | Gemma-4-31B-IT (61,40 %) |
| PrismShell (ShellCheck + bash) | 12,00 % | 58,00 % | +46,00 | Qwen3.6-35B-A3B (35,20 %) |
| PrismDuckDB (DuckDB 1.5.6) | 32,00 % | 38,00 % | +6,00 | Gemma-4-31B-IT (37,40 %) |
| PrismJQ (jq-1.7.1) | 18,00 % | 10,00 % | -8,00 | Qwen3.8-27B (13,20 %) |
| Macro 23 dominios | 60,00 % | 80,17 % | +20,17 | - |

Metricas agregadas adicionales: tokens medios de salida de 812,0 a 672,3 (-17,2 %). No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador LoRA: al ser un adaptador PEFT sobre un modelo base de 27B, los pesos base deben cargarse igualmente. El adaptador suma aproximadamente 0,9 GB en disco.
- Variante cuantizada: la version GGUF `Q4_K_M` ocupa 15,84 GB, un tamano manejable en GPU de consumo de 24 GB (RTX 4090, RTX 3090) o en una Apple Silicon con memoria unificada de 32 GB o mas.
- Inferencia en BF16/FP16 sin cuantizar: 27B requiere del orden de 54 GB de VRAM solo para pesos, mas lo que consuma el contexto. No cabe en GPU de consumo; encaja en A100 80 GB, H100 y GPUs de 48 GB o superiores con cuantizacion parcial.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante la variante GGUF; vLLM o TGI con el adaptador PEFT sobre el modelo base si se necesita batching y throughput alto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 en dominio comparable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDev-v3-27B (LoRA) | 27B base | No disponible | Macro 80,17 % en 23 dominios propios | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Macro 60,00 % en los mismos 23 dominios | Apache-2.0 | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 49,60 % en PrismCFN; 100,00 % en PrismCompose; 88,20 % en PrismGitLabCI | No disponible en la informacion | Citado como referencia por el autor |
| Gemma-4-31B-IT | No disponible | No disponible | 77,60 % en PrismAnsible; 99,80 % en PrismPostgres; 61,40 % en PrismCpp | No disponible en la informacion | Citado como referencia por el autor |
| GPT-OSS-120B | 120B | No disponible | 87,60 % en PrismTerraform; 80,40 % en PrismGo | No disponible en la informacion | Citado como referencia por el autor |

La comparativa entre modelos generalistas grandes y un adaptador especializado de 27B debe leerse con cautela: las cifras provienen del mismo autor y de dominios definidos por el propio autor.

## Limitaciones y advertencias

- Idiomas: el modelo solo soporta ingles (`en`). No esta orientado a generacion en castellano.
- Dominios con regresion: PostgreSQL (-2,00 puntos), Compose (-4,00 puntos) y, de forma notable, `jq` (-8,00 puntos, pasando de 18,00 % a 10,00 %). Para estas tareas conviene usar el modelo base.
- Rendimiento absoluto bajo en algunos dominios: Rust (50,00 %), TypeScript (56,00 %), shell (58,00 %), DuckDB (38,00 %) y `jq` (10,00 %). No son fiables como generadores sin validacion posterior.
- Toda la evaluacion procede de un conjunto held-out definido y ejecutado por el autor, sobre corpus sinteticos propios. No hay validacion independiente ni resultados en benchmarks publicos estandar.
- Sesgo de distribucion: el entrenamiento es integramente sintetico; el comportamiento ante codigo real de repositorios publicos no esta medido en la informacion disponible.
- Riesgo de alucinacion: en dominio IaC y declining un fichero que pasa el validador sintactico no garantiza que la configuracion sea semanticamente correcta o segura en produccion. Se recomienda pasar siempre el linter o compilador y una revision humana.
- Licencia: Apache-2.0 declarada, con la salvedad de que el autor declara que el corpus sintetico tambien lo es; conviene verificar `Qwen/Qwen3.8-27B` como base para el uso comercial efectivo del adaptador.
- El apartado de "Synthetic Distribution Disclosure" de la model card aparece truncado en la informacion disponible, por lo que no se puede evaluar la composicion completa de los datos.
- Metricas de adopcion nulas en el momento de la consulta (0 descargas, 0 likes) y creacion el mismo dia de la ficha; no existe todavia evidencia de la comunidad sobre su comportamiento real.
- Longitud de contexto, soporte de tool calling y modo de razonamiento no documentados: no deben asumirse.

## Enlaces

- Ficha del adaptador en Hugging Face: https://huggingface.co/flintglass/PrismDev-v3-27B
- Variante GGUF (`Q4_K_M`, 15,84 GB): https://huggingface.co/flintglass/PrismDev-v3-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Corpus de entrenamiento (23 repositorios `flintglass/Prism*-Hard-Corpus`), por ejemplo: https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
