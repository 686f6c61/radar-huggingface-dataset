# flintglass/PrismDev-v3-35B-A3B

## Resumen

PrismDev-v3-35B-A3B es un adaptador LoRA de tipo PEFT publicado por flintglass sobre el modelo base Qwen/Qwen3.6-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos. Su proposito es especializar el modelo base en tareas de ingenieria de plataforma, DevOps, infraestructura como codigo (IaC), compiladores de sistemas y transformacion de datos, cubriendo 23 dominios verificados mediante compiladores, validadores y entornos de ejecucion reales.

El adaptador se entrena sobre 8.050 tareas sinteticas con verificacion de ejecucion y se distribuye bajo licencia Apache 2.0. Segun la model card, mejora la tasa de acierto agregada en los 23 dominios del 51,30 % al 75,22 % respecto al modelo base y reduce un 22,6 % la longitud media de salida.

Su relevancia radica en que combina verificacion real (shellcheck, tsc --strict, go vet, cfn-lint, ansible-core, entre otros) con un modelo MoE de activacion dispersa, lo que permite ejecutar tareas de generacion de configuracion y codigo con menor coste de inferencia que un modelo denso de tamano equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; adaptador LoRA (PEFT) sobre Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35.000 millones (modelo base); el repositorio contiene solo pesos de adaptador (2,2 GB) |
| Parametros activos | 3.000 millones (aproximadamente, segun el modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en este repositorio (version GGUF Q4_K_M de 20,25 GB publicada aparte) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. Sobre esa base se aplica un ajuste fino mediante adaptadores LoRA (libreria PEFT), cuyo resultado se publica como un repositorio de 2,2 GB de pesos safetensors.

El entrenamiento se realizo sobre corpus sinteticos propios de flintglass, todos bajo licencia Apache 2.0 y verificados mediante motores reales de compilacion, validacion y ejecucion. Los corpus cubren 23 dominios: GitHub Actions, Kubernetes YAML, Dockerfiles, Terraform HCL2, Proto3/gRPC con protoc, PostgreSQL 17 con libpg_query, Google CEL, PromQL con promql-parser, NGINX crossplane, CloudFormation con cfn-lint, Compose Spec, ansible-core, GitLab CI, OPA v1.0.1 (Rego v1), Helm v3.16.4, Go 1.23.4 (go vet y go test -race), Rust 1.84.0 (rustc -D warnings, forbid(unsafe_code)), TypeScript 5.7.2 (tsc --strict con Node 22), FastAPI con TestClient y Pydantic v2, GCC C++20 (-Werror, -fsanitize=undefined), shellcheck v0.10.0 con bash -euo pipefail, DuckDB 1.5.6 y jq 1.7.1.

La seleccion de checkpoint se realizo exclusivamente sobre el conjunto de validacion (best_epoch=1). La model card no indica el uso de RLHF ni DPO, ni detalla el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de configuraciones y codigo para 23 dominios de DevOps, IaC, sistemas y datos con validacion mediante compiladores y validadores reales.
- Generacion de pipelines de GitHub Actions, GitLab CI, manifiestos de Kubernetes, charts de Helm, Dockerfiles multi-etapa y ficheros Compose.
- Generacion de infraestructura como codigo: Terraform HCL2 (AWS, GCP, Azure) y CloudFormation validado con cfn-lint.
- Politicas y expresiones: Rego (OPA v1), Google CEL y consultas PromQL.
- Bases de datos y datos: SQL analitico para DuckDB 1.5.6, SQL de PostgreSQL 17 con RLS, pipelines de jq 1.7.1.
- Codigo de sistemas y backend: C++20 con sanitizers, Go con race detector, Rust con forbid(unsafe_code), TypeScript estricto y APIs FastAPI con Pydantic v2.
- Shell scripting verificado con shellcheck y ejecucion en bash con -euo pipefail.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Vision y audio: no disponibles.

## Casos de uso

- Generacion de pipelines de CI/CD: el modelo produce flujos de GitHub Actions y GitLab CI que pasan la validacion con los motores correspondientes (90 % y 100 % de acierto respectivamente en la evaluacion publicada), lo que permite integrarlo en asistentes de repositorio que crean o corrigen acciones.
- Provision de infraestructura como codigo: genera ficheros HCL2 de Terraform y plantillas de CloudFormation, con validacion cfn-lint, para acelerar la redaccion de modulos y revisiones en equipos de plataforma.
- Gestion de clústeres de Kubernetes: produce manifiestos multi-documento YAML, charts de Helm de tres entornos y ficheros Compose con validacion de esquema, util en asistentes de configuracion de despliegues.
- Politicas de seguridad y observabilidad: redacta reglas Rego v1 para OPA, expresiones CEL y consultas PromQL, tareas adecuadas porque el modelo se ha entrenado contra los parsers oficiales de esos lenguajes.
- Asistencia en desarrollo de microservicios: genera codigo Go, Rust, TypeScript, C++20 y FastAPI validado con compiladores estrictos, por lo que puede insertarse en revisores automatizados de pull requests o en generadores de plantillas internas.
- Automatizacion de operaciones Linux: escribe scripts de shell que pasan shellcheck y ejecucion real con bash -euo pipefail, apropiado para runbooks y tareas de mantenimiento automatizadas.
- Analitica de datos y transformacion JSON: genera consultas SQL para DuckDB y filtros de jq 1.7.1, util en herramientas de linea de comandos y procesos de extraccion de datos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.150 tareas retenidas, comparando el modelo base y el modelo entrenado. El autor indica regresion en un dominio (compose) y que la seleccion de checkpoint se hizo solo con validacion.

| Dominio (motor de verificacion) | Base Pass@1 | PrismDev-v3 Pass@1 | Delta |
|---|---:|---:|---:|
| PrismGHA (GitHub Actions CI/CD) | 78,00 % | 90,00 % | +12,00 pts |
| PrismK8s (Kubernetes YAML) | 94,00 % | 100,00 % | +6,00 pts |
| PrismDocker (Dockerfiles multi-etapa) | 98,00 % | 98,00 % | +0,00 pts |
| PrismTerraform (HCL2) | 60,00 % | 80,00 % | +20,00 pts |
| PrismProto (protoc Proto3/gRPC) | 8,00 % | 80,00 % | +72,00 pts |
| PrismPostgres (libpg_query PG17) | 96,00 % | 98,00 % | +2,00 pts |
| PrismCEL (CEL) | 76,00 % | 82,00 % | +6,00 pts |
| PrismPromQL (promql-parser) | 56,00 % | 72,00 % | +16,00 pts |
| PrismNginx (crossplane) | 86,00 % | 100,00 % | +14,00 pts |
| PrismCFN (cfn-lint) | 30,00 % | 100,00 % | +70,00 pts |
| PrismCompose (Compose Spec) | 98,00 % | 92,00 % | -6,00 pts |
| PrismAnsible (ansible-core) | 16,00 % | 92,00 % | +76,00 pts |
| PrismGitLabCI (schema Draft-07 + DAG) | 78,00 % | 100,00 % | +22,00 pts |
| PrismOPA (OPA v1.0.1 Rego v1) | 26,00 % | 68,00 % | +42,00 pts |
| PrismHelm (Helm v3.16.4) | 40,00 % | 84,00 % | +44,00 pts |
| PrismGo (go vet + race) | 54,00 % | 80,00 % | +26,00 pts |
| PrismRust (rustc -D warnings) | 34,00 % | 40,00 % | +6,00 pts |
| PrismTS (tsc --strict + Node 22) | 18,00 % | 44,00 % | +26,00 pts |
| PrismFastAPI (TestClient + Pydantic v2) | 54,00 % | 64,00 % | +10,00 pts |
| PrismCpp (GCC C++20 y sanitizers) | 26,00 % | 50,00 % | +24,00 pts |
| PrismShell (shellcheck v0.10.0) | 18,00 % | 56,00 % | +38,00 pts |
| PrismDuckDB (DuckDB 1.5.6) | 28,00 % | 46,00 % | +18,00 pts |
| PrismJQ (jq-1.7.1) | 8,00 % | 14,00 % | +6,00 pts |
| Media macro (23 dominios, n=1.150) | 51,30 % | 75,22 % | +23,92 pts |

Metricas adicionales indicadas en la model card: longitud media de salida de 874,4 a 676,6 tokens (+22,6 % de reduccion) y referencias de frontera por dominio con n=500, comparadas contra GPT-OSS-120B, DeepSeek-V3.2, Gemma-4-31B-IT, Qwen3.8-27B y Qwen3.6-35B-A3B. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio contiene solo el adaptador LoRA (2,2 GB); para inferencia hay que cargar el modelo base Qwen/Qwen3.6-35B-A3B (35B totales, 3B activos) junto con el adaptador.
- VRAM estimada: no disponible. Como orientacion estructural, el modelo base MoE de 35B requiere memoria para los 35.000 millones de parametros aunque active 3.000 millones por token; la cuantizacion a 4 bits reduce el requisito de forma sustancial, pero no hay cifras publicadas para este adaptador.
- La model card remite a la version GGUF Q4_K_M de 20,25 GB en flintglass/PrismDev-v3-35B-A3B-GGUF, que no cabe en GPU de consumo con 24 GB sin descarga parcial de capas a CPU.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base, encabezados como A100 80 GB o H100 encajan con el modelo sin cuantizar; en consumer GPU son necesarias cuantizaciones y offload parcial.
- Opciones de despliegue: PEFT/PyTorch con el adaptador sobre el modelo base; llama.cpp, Ollama y LM Studio mediante el repositorio GGUF hermano.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card incluye referencias de frontera por dominio con n=500. No hay datos de parametros, contexto ni licencia para esas referencias en la informacion disponible.

| Dominio | PrismDev-v3-35B-A3B | Referencia indicada por el autor |
|---|---:|---:|
| Terraform | 80,00 % | GPT-OSS-120B: 87,60 % |
| Proto3/gRPC | 80,00 % | DeepSeek-V3.2: 86,60 % |
| PostgreSQL | 98,00 % | Gemma-4-31B-IT: 99,80 % |
| CEL | 82,00 % | Qwen3.8-27B: 90,00 % |
| PromQL | 72,00 % | Gemma-4-31B-IT: 68,00 % |
| NGINX | 100,00 % | Qwen3.8-27B: 89,20 % |
| CloudFormation | 100,00 % | DeepSeek-V3.2: 49,60 % |
| Compose | 92,00 % | DeepSeek-V3.2: 100,00 % |
| Ansible | 92,00 % | Gemma-4-31B-IT: 77,60 % |
| GitLab CI | 100,00 % | DeepSeek-V3.2: 88,20 % |
| OPA Rego | 68,00 % | Gemma-4-31B-IT: 50,60 % |
| Helm | 84,00 % | Qwen3.6-35B-A3B: 57,80 % |
| Go | 80,00 % | GPT-OSS-120B: 80,40 % |
| TypeScript | 44,00 % | Gemma-4-31B-IT: 59,20 % |
| FastAPI | 64,00 % | Qwen3.8-27B: 61,40 % |
| C++ | 50,00 % | Gemma-4-31B-IT: 61,40 % |
| Shell | 56,00 % | Qwen3.6-35B-A3B: 35,20 % |
| DuckDB | 46,00 % | Gemma-4-31B-IT: 37,40 % |
| jq | 14,00 % | Qwen3.8-27B: 13,20 % |

El propio modelo base Qwen/Qwen3.6-35B-A3B es el punto de partida: el adaptador aporta +23,92 puntos de media macro agregada en los 23 dominios. Los resultados de las referencias externas corresponden a muestras de 500 tareas, distintas de las 1.150 usadas para la comparativa base frente al adaptador.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para 23 dominios tecnicos en ingles y puede degradarse en tareas generales de conversacion o en idiomas distintos del ingles.
- Los resultados son autorreportados por el retenedor flintglass sobre corpus sinteticos propios; no estan verificados de forma independiente.
- Regresion documentada: el dominio compose baja 6 puntos respecto al modelo base (98 % a 92 %).
- Los valores absolutos en varios dominios siguen siendo bajos (Rust 40 %, TypeScript 44 %, DuckDB 46 %, C++ 50 %, CEL 82 % pero OPA 68 %, jq 14 %), lo que desaconseja desplegarlo sin validacion propia en esos lenguajes.
- Riesgo de alucinacion: como cualquier LLM generativo, puede producir configuraciones sintacticamente correctas pero semanticamente incorrectas; los validadores usados en entrenamiento reducen el fallo de sintaxis, no el de seguridad o intencion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.6-35B-A3B debe consultarse por separado.
- El repositorio no incluye pesos completos: es necesario el modelo base para ejecutar el adaptador; el despliegue en llama.cpp/Ollama requiere el repositorio GGUF hermano.
- La model card menciona restriccion zero GPL/proprietary code en el corpus de entrenamiento, pero no se han auditado los datasets de forma externa.
- No se dispone de informacion sobre longitud de contexto, sesgos, capacidades de tool calling ni rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDev-v3-35B-A3B
- Version GGUF: https://huggingface.co/flintglass/PrismDev-v3-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Datasets de referencia (todos bajo flintglass, prefijo Prism*-Hard-Corpus): PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI, PrismOPA, PrismHelm, PrismGo, PrismRust, PrismTS, PrismFastAPI, PrismCpp, PrismShell, PrismDuckDB, PrismJQ. No se ha proporcionado URL directa para cada uno; siguen el patron https://huggingface.co/datasets/flintglass/<nombre>.
