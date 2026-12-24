# flintglass/Gemma-4-E4B-PrismDev-v2-GGUF

## Resumen

Gemma-4-E4B-PrismDev-v2-GGUF es la cuantización `Q4_K_M` en formato GGUF del modelo `flintglass/Gemma-4-E4B-PrismDev-v2`, un ajuste fino sobre `google/gemma-4-e4b-it` orientado a tareas de DevOps, cloud-native e infraestructura como código. Lo publica el usuario de Hugging Face `flintglass` y está pensado para ejecución local con Ollama, llama.cpp y LM Studio, sin dependencia de API externa.

El modelo cubre 19 dominios concretos: GitHub Actions, Kubernetes, Docker, Terraform, Protobuf/gRPC, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Docker Compose, Ansible, GitLab CI, OPA/Rego, Helm, Go, Rust, TypeScript y FastAPI. Según la model card, la evaluación se realizó con compiladores y validadores reales por dominio (por ejemplo `protoc`, `cfn-lint`, `helm`, `go vet`, `tsc --strict`), lo que da una métrica de "all-pass" verificada de forma ejecutable en lugar de solo comparación textual.

Los metadatos del Hub indican 7.463.013.674 parámetros en los pesos completos y un repositorio de 5,3 GB. La model card no detalla la arquitectura interna ni la longitud de contexto, por lo que esos datos figuran como no disponibles. Es relevante ahora porque ofrece, en un único modelo local de tamaño pequeño, cobertura amplia de lenguajes de configuración e infraestructura donde los modelos generalistas suelen fallar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-e4b-it; ajuste fino sobre flintglass/Gemma-4-E4B-PrismDev-v2) |
| Parametros totales | 7.463.013.674 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en formato no disponible |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada; el modelo deriva de `google/gemma-4-e4b-it` y ha sido ajustado por `flintglass` como `Gemma-4-E4B-PrismDev-v2`, del que esta publicación es únicamente la cuantización `Q4_K_M` en GGUF. La cuantización se aplicó, según la model card, sobre el modelo fusionado en BF16 antes de convertir a Q4_K_M.

El ajuste fino se realizó sobre 19 corpus propietarios del autor, uno por dominio: `PrismGHA-Hard-Corpus`, `PrismK8s-Hard-Corpus`, `PrismDocker-Hard-Corpus`, `PrismTerraform-Hard-Corpus`, `PrismProto-Hard-Corpus`, `PrismPostgres-Hard-Corpus`, `PrismCEL-Hard-Corpus`, `PrismPromQL-Hard-Corpus`, `PrismNginx-Hard-Corpus`, `PrismCFN-Hard-Corpus`, `PrismCompose-Hard-Corpus`, `PrismAnsible-Hard-Corpus`, `PrismGitLabCI-Hard-Corpus`, `PrismOPA-Hard-Corpus`, `PrismHelm-Hard-Corpus`, `PrismGo-Hard-Corpus`, `PrismRust-Hard-Corpus`, `PrismTS-Hard-Corpus` y `PrismFastAPI-Hard-Corpus`. No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona "execution-verified" como rasgo distintivo: las evaluaciones de cada dominio se validan con el compilador, linter o validador oficial correspondiente, no solo con coincidencia textual.

## Capacidades

- Generación de configuración de infraestructura como código: manifiestos de Kubernetes multi-documento, Helm charts v3, Terraform HCL2, CloudFormation, Dockerfiles multi-etapa, Docker Compose y playbooks de Ansible.
- Generación y corrección de pipelines de CI/CD: GitHub Actions y GitLab CI con esquema Draft-07 y DAG.
- Configuración de red y políticas: NGINX (validado con el analizador AST de NGINX Inc.), políticas OPA/Rego v1 y expresiones CEL.
- Consultas y esquemas de datos: SQL para PostgreSQL 17 con validación `libpg_query` y RLS, y consultas PromQL validadas con `promql-parser`.
- Definiciones de interfaz y contratos: Proto3 y gRPC validados con `protoc`.
- Programación en lenguajes compilados y tipados: Go 1.23.4 (validado con `go vet` y `go test -race`), Rust 1.84.0 (`rustc -D warnings`, `forbid(unsafe)`) y TypeScript 5.7.2 (`tsc --strict`, Node 22).
- Desarrollo de APIs: aplicaciones FastAPI con Pydantic v2 y validación mediante `TestClient`.
- Formato conversacional (`conversational` en los tags del Hub).
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Generación de manifiestos de Kubernetes en entornos de plataforma interna: el modelo produce YAML multi-documento validado por el corpus PrismK8s, que obtuvo un 100 % de all-pass en la evaluación del autor; adecuado para plantillas de despliegue que luego se aplican con `kubectl` o Argo CD.
- Revisión automatizada de pull requests con Terraform: el modelo puede proponer HCL2 para AWS, GCP y Azure con un 70 % de validación (frente al 36,67 % del base), útil como primer filtro en un pipeline de revisión de cambios de infraestructura.
- Generación de pipelines de CI/CD en GitHub Actions y GitLab CI: con 86,67 % y 100 % de all-pass respectivamente, puede redactar workflows completos a partir de una descripción del proyecto y reducir el trabajo manual de configuración.
- Escritura de Helm charts para despliegues multi-entorno: el corpus PrismHelm exige charts v3.16.4 con tres entornos Kubernetes, y el modelo alcanza 85 % de all-pass, por lo que sirve para generar charts base que después se revisan a mano.
- Definición de APIs gRPC y mensajes Protobuf: con 81,67 % frente al 11,67 % del base, es adecuado para generar archivos `.proto` y stubs que se compilan con `protoc` en un pipeline de integración.
- Desarrollo de microservicios en Go, Rust y TypeScript: el modelo puntúa 71,67 % en Go, 31,67 % en Rust y 28,33 % en TypeScript con validación estricta, lo que lo hace apropiado para generar borradores de código que pasan por `go vet`, `rustc -D warnings` o `tsc --strict` antes de aceptarse.
- Redacción de consultas PromQL y reglas de alerta para SRE: con 75 % de all-pass validado con `promql-parser`, el modelo puede proponer paneles y alertas a partir de la descripción de una métrica o incidente.
- Configuración de NGINX con directivas complejas: el modelo alcanza 98,33 % de all-pass contra el AST oficial, útil para generar bloques `server`, `location` y directivas de proxy reverso.
- Políticas de autorización con OPA Rego v1: pese a un 61,67 % de all-pass (sobre un 0 % del base), puede servir como asistente para escribir reglas de control de acceso en entornos CNCF.
- Automatización de infraestructura con Ansible: con 90 % de all-pass validado con `ansible-core`, resulta apropiado para generar playbooks de aprovisionamiento y configuración de servidores.
- Generación de aplicaciones FastAPI con Pydantic v2: con un 70 % de all-pass frente a `TestClient`, el modelo puede producir endpoints y modelos de datos que se validan en la fase de test.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a una evaluación "all-pass" con validadores ejecutables por dominio (`n = 60` por dominio, `n = 1.140` en total), comparando el modelo base `google/gemma-4-e4b-it` con `Gemma-4-E4B-PrismDev-v2` (la versión antes de cuantizar). No se publican resultados específicos del GGUF cuantizado Q4_K_M.

| Dominio | Base | PrismDev-v2 | Ganancia | Mejor modelo frontier zero-shot citado |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 53,33 % | 86,67 % | +33,34 pts | no disponible |
| PrismK8s (Kubernetes multi-doc YAML) | 85,00 % | 100,00 % | +15,00 pts | no disponible |
| PrismDocker (Dockerfiles multi-etapa) | 93,33 % | 93,33 % | +0,00 pts | no disponible |
| PrismTerraform (AWS/GCP/Azure HCL2) | 36,67 % | 70,00 % | +33,33 pts | GPT-OSS-120B (87,60 %) |
| PrismProto (protoc Proto3 + gRPC) | 11,67 % | 81,67 % | +70,00 pts | DeepSeek-V3.2 (86,60 %) |
| PrismPostgres (libpg_query PG17 + RLS) | 100,00 % | 93,33 % | -6,67 pts | Gemma-4-31B-IT (99,80 %) |
| PrismCEL (Google CEL Policy 12-Case) | 36,67 % | 80,00 % | +43,33 pts | Qwen3.8-27B (90,00 %) |
| PrismPromQL (promql-parser + TSDB) | 16,67 % | 75,00 % | +58,33 pts | Gemma-4-31B-IT (68,00 %) |
| PrismNginx (crossplane AST) | 65,00 % | 98,33 % | +33,33 pts | Qwen3.8-27B (89,20 %) |
| PrismCFN (cfn-lint CloudFormation) | 0,00 % | 100,00 % | +100,00 pts | DeepSeek-V3.2 (49,60 %) |
| PrismCompose (Compose Spec Draft 2020-12) | 71,67 % | 90,00 % | +18,33 pts | DeepSeek-V3.2 (100,00 %) |
| PrismAnsible (ansible-core) | 18,33 % | 90,00 % | +71,67 pts | Gemma-4-31B-IT (77,60 %) |
| PrismGitLabCI (Draft-07 Schema + DAG) | 56,67 % | 100,00 % | +43,33 pts | DeepSeek-V3.2 (88,20 %) |
| PrismOPA (OPA v1.0.1 Rego v1 12-Case) | 0,00 % | 61,67 % | +61,67 pts | Gemma-4-31B-IT (50,60 %) |
| PrismHelm (Helm v3.16.4 3-Env K8s Charts) | 1,67 % | 85,00 % | +83,33 pts | Qwen3.6-35B-A3B (57,80 %) |
| PrismGo (Go 1.23.4 go vet + race) | 41,67 % | 71,67 % | +30,00 pts | GPT-OSS-120B (80,40 %) |
| PrismRust (Rust 1.84.0 rustc -D warnings) | 1,67 % | 31,67 % | +30,00 pts | no disponible |
| PrismTS (TypeScript 5.7.2 tsc --strict) | 3,33 % | 28,33 % | +25,00 pts | Gemma-4-31B-IT (59,20 %) |
| PrismFastAPI (FastAPI TestClient + Pydantic v2) | 26,67 % | 70,00 % | +43,33 pts | Qwen3.8-27B (61,40 %) |
| **Macro medio (n=1.140)** | **37,90 %** | **79,30 %** | **+41,40 pts** | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 4,5-5,5 GB de pesos, más overhead de contexto y caché KV; el repositorio ocupa 5,3 GB en disco.
- GPU recomendadas: cualquier GPU con 8 GB de VRAM o más puede ejecutar el Q4_K_M con contexto moderado; modelos como RTX 3060 12 GB, RTX 4070, RTX 4090, L4, A10, A100 y H100 son suficientes.
- Cabe en GPU de consumo: sí, cabe en tarjetas de 8 GB o más; en 6 GB puede requerir contexto reducido y, en su defecto, ejecución parcial en CPU.
- Opciones de despliegue: Ollama, llama.cpp (`llama-cli`), LM Studio y cualquier runtime compatible con GGUF; los tags del Hub indican compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la prueba del autor | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Gemma-4-E4B-PrismDev-v2-GGUF (Q4_K_M) | 7,46 B | no disponible | 79,30 % macro all-pass (n=1.140) | Apache-2.0 | Hugging Face (GGUF), Ollama |
| google/gemma-4-e4b-it (base) | no disponible | no disponible | 37,90 % macro all-pass (n=1.140) | no disponible | Hugging Face |
| DeepSeek-V3.2 (referencia zero-shot en la model card) | no disponible | no disponible | Mejor resultado en Proto (86,60 %), CFN (49,60 %), Compose (100 %), GitLabCI (88,20 %) | no disponible | no disponible |
| Gemma-4-31B-IT (referencia zero-shot) | 31 B (según nombre) | no disponible | Mejor en Postgres (99,80 %), Ansible (77,60 %), OPA (50,60 %), TS (59,20 %) | no disponible | no disponible |
| Qwen3.8-27B (referencia zero-shot) | 27 B (según nombre) | no disponible | Mejor en CEL (90,00 %), PromQL (90,00 %), NGINX (89,20 %), FastAPI (61,40 %) | no disponible | no disponible |

No se dispone de comparativas frente a otros modelos GGUF especializados en DevOps de tamaño similar.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero el modelo se ha entrenado exclusivamente en inglés (`language: en`) y con corpus técnicos del autor, por lo que su comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación en salidas de configuración: aunque los evaluadores por dominio filtran muchos errores, dominios como Rust (31,67 %), TypeScript (28,33 %) y OPA (61,67 %) siguen teniendo una tasa alta de fallos; no conviene desplegar código generado sin revisión humana y sin pasar los linters y compiladores correspondientes.
- La evaluación publicada se hizo sobre la versión BF16 fusionada antes de la cuantización; el rendimiento real del GGUF Q4_K_M puede ser inferior y no se ha medido.
- Los datos de entrenamiento proceden de corpus propietarios del autor; no se detalla su procedencia, licencia ni posibles sesgos específicos de dominio (por ejemplo, versiones concretas de herramientas: Kubernetes, Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2 y Helm v3.16.4), lo que limita su exactitud en versiones más nuevas.
- Limitaciones de contexto: no se ha publicado la longitud de contexto del modelo base ni si el ajuste la modifica.
- Licencia: el Hub la declara Apache-2.0, pero el modelo deriva de `google/gemma-4-e4b-it`, cuyos términos de uso originales no se detallan en la información disponible; conviene revisar la licencia del modelo base antes de uso comercial.
- No se ofrecen garantías de soporte, mantenimiento ni actualizaciones; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- No hay evidencia documentada de soporte de tool calling, funciones de agente o modo de razonamiento extendido, lo que limita su uso en pipelines agénticos sin un framework externo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-E4B-PrismDev-v2-GGUF
- Modelo base del GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDev-v2
- Corpus de entrenamiento en el Hub: `flintglass/PrismGHA-Hard-Corpus`, `flintglass/PrismK8s-Hard-Corpus`, `flintglass/PrismDocker-Hard-Corpus`, `flintglass/PrismTerraform-Hard-Corpus`, `flintglass/PrismProto-Hard-Corpus`, `flintglass/PrismPostgres-Hard-Corpus`, `flintglass/PrismCEL-Hard-Corpus`, `flintglass/PrismPromQL-Hard-Corpus`, `flintglass/PrismNginx-Hard-Corpus`, `flintglass/PrismCFN-Hard-Corpus`, `flintglass/PrismCompose-Hard-Corpus`, `flintglass/PrismAnsible-Hard-Corpus`, `flintglass/PrismGitLabCI-Hard-Corpus`, `flintglass/PrismOPA-Hard-Corpus`, `flintglass/PrismHelm-Hard-Corpus`, `flintglass/PrismGo-Hard-Corpus`, `flintglass/PrismRust-Hard-Corpus`, `flintglass/PrismTS-Hard-Corpus`, `flintglass/PrismFastAPI-Hard-Corpus`
- Modelo base original: `google/gemma-4-e4b-it` (no se proporciona URL en la información disponible)
