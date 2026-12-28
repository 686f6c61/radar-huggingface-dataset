# flintglass/PrismDev-v3-27B-GGUF

## Resumen

PrismDev-v3-27B-GGUF es la distribucion cuantizada en formato GGUF del modelo flintglass/PrismDev-v3-27B, un ajuste fino sobre Qwen/Qwen3.8-27B orientado a un hiperdominio muy concreto: generacion y validacion de codigo de infraestructura, DevOps, politicas e IaC, junto con compiladores de sistemas y utilidades de linea de comandos. El autor (flintglass) lo presenta como un "Unified 23-Engine Full-Stack Cloud, IaC, Systems Compiler, Shell & Data Super-Specialist", entrenado sobre 8.050 tareas verificadas por ejecucion real contra 23 motores de validacion (GitHub Actions, Kubernetes, Docker, Terraform, protoc, PostgreSQL 17, CEL, PromQL, NGINX, CloudFormation, Compose, Ansible, GitLab CI, OPA Rego, Helm, GCC C++20, Go, Rust, TypeScript, FastAPI, ShellCheck/Bash, DuckDB y jq).

El modelo base tiene 27.320.697.856 parametros y esta bajo licencia Apache-2.0, lo que permite uso comercial y modificacion. Esta version GGUF concreta es un merge standalone cuantizado en Q4_K_M con un archivo de 15,84 GB, pensado para ejecutarse localmente con llama.cpp u Ollama. Su relevancia radica en ser un caso de estudio de ajuste fino basado en distribuido con verificacion por compilador y runtime, que reporta una mejora de +20,17 puntos porcentuales de pass@1 medio sobre el modelo base (de 60,00% a 80,17%) en 1.150 casos held-out repartidos entre los 23 dominios.

Conviene matizar el contexto de este lanzamiento: el repositorio es muy reciente (creado el 28 de diciembre de 2026), tiene cero descargas y cero "likes", y los datos de rendimiento proceden exclusivamente del autor, sin evaluacion independiente ni comparacion con benchmarks generalistas como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base Qwen/Qwen3.8-27B; no se detalla en la informacion disponible) |
| Parametros totales | 27.320.697.856 (27,32 B) |
| Parametros activos | No disponible (no se indica que el modelo sea de tipo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuadruplicacion publicada en este repo; archivo de 15,84 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen/Qwen3.8-27B, aunque la model card no detalla la configuracion de capas, el mecanismo de atencion ni si se emplea atencion lineal o decodificacion especulativa. El ajuste fino ha sido un proceso de "wave" (Wave 56) sobre el modelo base, con un adaptador PEFT LoRA publicado por separado en flintglass/PrismDev-v3-27B; la version GGUF aqui descrita es el merge standalone de ese adaptador cuantizado a Q4_K_M.

Los datos de entrenamiento son 8.050 tareas verificadas por ejecucion real, repartidas entre 23 alimentos de corpus (los 23 datasets "Prism*-Hard-Corpus" enlazados como fuentes del Hub). Cada tarea se valida con un motor real: alguna de las herramientas de compilacion o linters? No, en sentido especifico: compiladores y validadores reales como GCC C++20 con `-Werror -fsanitize=undefined -D_GLIBCXX_DEBUG`, `go vet` mas `go test -race`, `rustc -D warnings` con `forbid(unsafe_code)`, `tsc --strict` con Node 22, `TestClient` de FastAPI con Pydantic v2, ShellCheck v0.10.0 sobre un `bash -euo pipefail` en sandbox, DuckDB 1.5.6, `jq-1.7.1`, `libpg_query` de PostgreSQL 17, `protoc`, Rust `promql-parser`, `crossplane` de NGINX, `cfn-lint` de AWS Labs, `ansible-core`, `promql` con TSDB y las herramientas de Helm v3.16.4, OPA v1.0.1 y Compose Spec. No se reporta si hubo RLHF, DPO u otras fases de alineamiento posteriores al ajuste supervisado.

La seleccion de checkpoint fue estricta sobre el conjunto de validacion (`best_epoch=1`), y el autor reconoce explicitamente regresiones en tres dominios tras el entrenamiento: PostgreSQL, Compose y jq.

## Capacidades

- Generacion de codigo especializado en 23 dominios DevOps, infraestructura como codigo, politicas, compiladores de sistemas y SQL analitico.
- Generacion de workflows de GitHub Actions y GitLab CI, manifiestos de Kubernetes, Dockerfiles multi-etapa, Terraform HCL2 para AWS/GCP/Azure, CloudFormation, Compose Spec, playbooks de Ansible, charts de Helm, politicas Rego/OPA, definiciones Proto3 con gRPC, reglas NGINX, consultas PromQL, SQL de PostgreSQL 17 con `libpg_query` y politicas CEL.
- Generacion de codigo de sistemas y backend: C++20, Go, Rust, TypeScript y Python/FastAPI.
- Generacion de scripts de shell validos frente a ShellCheck y de pipelines JSON con jq, asi como consultas analiticas con DuckDB.
- Verificacion implicita: el modelo se ha entrenado para producir codigo que pasa los motores reales de compilacion y validacion, no solo que resulte sintacticamente plausible.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito con etiquetas think. El tag "conversational" aparece en los metadatos del Hub, y "endpoints_compatible" sugiere compatibilidad con endpoints tipo API, pero no hay detalle funcional.
- Multilingue: solo ingles, segun el campo `language` de la model card y los metadatos.

## Casos de uso

- Revisión y generacion de Infrastructure as Code en pipelines: el modelo produce HCL2 de Terraform y plantillas de CloudFormation validadas con `cfn-lint`, por lo que puede integrarse en revisiones de pull requests para proponer cambios que superen los validadores antes de combinarse.
- Autoria de manifiestos de Kubernetes y Helm: con un 100% de pass@1 en K8s y un 88% en Helm (graficos de tres entornos), es util para generar o corregir manifiestos multi-documento y charts versionados.
- Politicas de seguridad y cumplimiento: generacion de reglas Rego para OPA v1.0.1 y politicas CEL, verificadas contra el motor real; queda como dominio con margen de mejora (68% en OPA).
- Integracion continua: sintesis y depuracion de workflows de GitHub Actions (86%) y GitLab CI (100%) con validacion contra esquemas y DAG.
- Contenedores y despliegue: generacion de Dockerfiles multi-etapa (96%) y ficheros Compose (94%), con la precaucion de que Compose empeora ligeramente respecto al modelo base.
- Analisis de datos y operaciones: consultas SQL analiticas en DuckDB y transformaciones JSON con jq; el rendimiento en jq es bajo (10%) y en DuckDB modesto (38%), por lo que estos dominios requieren revision humana.
- Programacion de sistemas: generacion de codigo C++20, Go, Rust y TypeScript que compila y pasa tests; los mejores resultados en Go (90%) y C++ (68%), mas debiles en Rust (50%) y TypeScript (56%).
- Automatizacion de operaciones Unix: scripts de bash verificados con ShellCheck y ejecutados con `-euo pipefail`, con una mejora de +46 puntos respecto al base pero aun en el 58%.
- Despliegue local con Ollama o llama.cpp en entornos con una GPU de gama profesional de alrededor de 24 GB, al no requerir API externa y usar licencia Apache-2.0.

## Benchmarks y rendimiento

Los unicos datos publicados son los del autor en 23 dominios, con `n=1.150` casos held-out y comparacion directa entre modelo base y ajustado. No hay cifras de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas.

| Dominio / motor de validacion | Base pass@1 | PrismDev-v3-27B pass@1 | Delta | Referencia frontier (n=500) |
|---|---:|---:|---:|---:|
| PrismGHA (GitHub Actions CI/CD) | 76,00% | 86,00% | +10,00 pts | No disponible |
| PrismK8s (Kubernetes multi-doc YAML) | 96,00% | 100,00% | +4,00 pts | No disponible |
| PrismDocker (Dockerfiles multi-etapa) | 84,00% | 96,00% | +12,00 pts | No disponible |
| PrismTerraform (HCL2 AWS/GCP/Azure) | 68,00% | 84,00% | +16,00 pts | GPT-OSS-120B (87,60%) |
| PrismProto (protoc Proto3 + gRPC) | 40,00% | 94,00% | +54,00 pts | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (libpg_query PG17 + RLS) | 100,00% | 98,00% | -2,00 pts | Gemma-4-31B-IT (99,80%) |
| PrismCEL (Google CEL, 12 casos) | 86,00% | 96,00% | +10,00 pts | Qwen3.8-27B (90,00%) |
| PrismPromQL (Rust promql-parser + TSDB) | 58,00% | 82,00% | +24,00 pts | Gemma-4-31B-IT (68,00%) |
| PrismNginx (NGINX crossplane AST) | 92,00% | 100,00% | +8,00 pts | Qwen3.8-27B (89,20%) |
| PrismCFN (cfn-lint CloudFormation) | 34,00% | 100,00% | +66,00 pts | DeepSeek-V3.2 (49,60%) |
| PrismCompose (Compose Spec Draft 2020-12) | 98,00% | 94,00% | -4,00 pts | DeepSeek-V3.2 (100,00%) |
| PrismAnsible (ansible-core) | 64,00% | 100,00% | +36,00 pts | Gemma-4-31B-IT (77,60%) |
| PrismGitLabCI (Draft-07 + DAG) | 84,00% | 100,00% | +16,00 pts | DeepSeek-V3.2 (88,20%) |
| PrismOPA (Rego v1, 12 casos) | 36,00% | 68,00% | +32,00 pts | Gemma-4-31B-IT (50,60%) |
| PrismHelm (Helm v3.16.4, 3 entornos) | 30,00% | 88,00% | +58,00 pts | Qwen3.6-35B-A3B (57,80%) |
| PrismGo (go vet + go test -race) | 66,00% | 90,00% | +24,00 pts | GPT-OSS-120B (80,40%) |
| PrismRust (rustc -D warnings + forbid unsafe) | 34,00% | 50,00% | +16,00 pts | No disponible |
| PrismTS (tsc --strict + Node 22) | 52,00% | 56,00% | +4,00 pts | Gemma-4-31B-IT (59,20%) |
| PrismFastAPI (TestClient + Pydantic v2) | 78,00% | 88,00% | +10,00 pts | Qwen3.8-27B (61,40%) |
| PrismCpp (GCC C++20 -Werror -fsanitize) | 42,00% | 68,00% | +26,00 pts | Gemma-4-31B-IT (61,40%) |
| PrismShell (ShellCheck + bash -euo pipefail) | 12,00% | 58,00% | +46,00 pts | Qwen3.6-35B-A3B (35,20%) |
| PrismDuckDB (DuckDB 1.5.6) | 32,00% | 38,00% | +6,00 pts | Gemma-4-31B-IT (37,40%) |
| PrismJQ (jq-1.7.1) | 18,00% | 10,00% | -8,00 pts | Qwen3.8-27B (13,20%) |
| Media macro 23 dominios (n=1.150) | 60,00% | 80,17% | +20,17 pts | No disponible |

Ademas, el autor reporta una reduccion de tokens de salida del 17,2% (de 812,0 a 672,3 de media). Los datos proceden de una unica evaluacion del autor y no han sido replicados por terceros.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M tiene 15,84 GB; a esta cuantizacion, se necesita espacio para los pesos mas la clave-valor de contexto. Con contexto moderado, 18-20 GB de VRAM son un margen seguro; para despliegues con contexto largo puede requerirse mas.
- GPU recomendadas: A100 40/80 GB, H100, L40S y RTX A6000 para produccion. En discos de consumo, las RTX 4090 (24 GB) y RTX 3090 (24 GB) caben con esta cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090 o la RTX 3090. No cabe en GPUs de 16 GB con el conjunto completo de pesos en VRAM, aunque puede ejecutarse con capas en CPU.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf flintglass/PrismDev-v3-27B-GGUF:PrismDev-v3-27B-Q4_K_M.gguf`), Ollama (`ollama run hf.co/flintglass/PrismDev-v3-27B-GGUF:Q4_K_M`) y, presumiblemente, cualquier servidor compatible con GGUF (llama-server, vLLM con soporte GGUF limitado). No se documenta despliegue con TensorRT-LLM ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada. Unico dato relacionado: reduccion del 17,2% en tokens de salida generados respecto al modelo base.
- Requisitos de disco: 17,0 GB de tamano total del repositorio; 15,84 GB para el archivo Q4_K_M.

## Comparativa con modelos similares

La comparacion con referencias frontier aparece en la tabla de benchmarks del autor (GPT-OSS-120B, DeepSeek-V3.2, Gemma-4-31B-IT, Qwen3.6-35B-A3B y Qwen3.8-27B en dominios concretos). A modo de comparativa estructural:

| Modelo | Parametros | Contexto | Licencia | Perfil | Rendimiento clave |
|---|---|---|---|---|---|
| flintglass/PrismDev-v3-27B | 27,32 B | No disponible | Apache-2.0 | 23 dominios DevOps/IaC/sistemas | 80,17% medio; base 60,00% |
| Qwen/Qwen3.8-27B | 27 B | No disponible | No disponible en esta ficha | Modelo general base | 60,00% en los mismos 23 dominios; 90,00% en CEL y 61,40% en FastAPI como referencia |
| Gemma-4-31B-IT | 31 B | No disponible | No disponible en esta ficha | Modelo general instruct | Hasta 61,40% en C++ o 99,80% en PostgreSQL en dominios selectos |
| DeepSeek-V3.2 | No disponible | No disponible | No disponible en esta ficha | Frontier (MoE) | 86,60% en Proto, 100% en Compose, pero 49,60% en CFN |
| GPT-OSS-120B | 120 B | No disponible | No disponible en esta ficha | Frontier abierto | 87,60% en Terraform, 80,40% en Go |

Conclusion: el modelo de 27,32 B supera a referencias frontier de hasta 120 B en varios dominios especializados (Proto, CFN, Helm, GitLab CI), pero no en Terraform, Go o Compose, y se queda por debajo en dominios mas generales. La comparativa muestra un ajuste muy eficaz en la especializacion, no una mejora generalista.

## Limitaciones y advertencias

- No hay evaluacion independiente: todos los resultados son del autor, en un repositorio con 0 descargas y 0 likes publicado el mismo dia de esta ficha.
- Regresiones reconocidas: PostgreSQL (100% a 98%), Compose (98% a 94%) y jq (18% a 10%) empeoran respecto al modelo base. jq cae un 8% absoluto y se queda en un 10%.
- Actuaciones aun debiles o medias: jq (10%), DuckDB (38%), Rust (50%), TypeScript (56%), Shell (58%), OPA (68%) y C++ (68%) requieren validacion humana en produccion.
- Un solo checkpoint (`best_epoch=1`) sobre validacion; indica sobreajuste rapido o una estrategia de seleccion limitada, y no se informa de la varianza entre ejecuciones.
- Idiomas: solo ingles. Cualquier requisito de soporte en castellano, catalan, euskera o gallego queda fuera del alcance declarado.
- Licencia: Apache-2.0 en este repo, pero las condiciones del modelo base Qwen/Qwen3.8-27B no se detallan en la informacion disponible; conviene verificar la licencia del base antes de uso comercial.
- Riesgo de alucinacion en dominios no cubiertos: al estar el ajuste muy centrado en IaC y sistemas, el modelo puede degradar su rendimiento en tareas de conversacion general o conocimientos no verificables con compilador.
- No se documentan capacidades de tool calling, function calling ni de razonamiento agente; no debe asumirse que las herede del base sin pruebas.
- Formato GGUF cuantizado en Q4_K_M: la cuantizacion introduce perdida de precision. Los benchmarks se reportan, presumiblemente, para el modelo fusionado completo en precision superior, no necesariamente para el GGUF Q4_K_M aqui publicado; no se aclara esta correspondencia.
- El archivo GGUF es un merge standalone de un adaptador LoRA que se publica aparte; hay que distinguir el repositorio GGUF de flintglass/PrismDev-v3-27B (PEFT) para evitar confusiones.
- Contexto: no se publica la longitud de contexto soportada; en produccion debe probarse con cargas reales antes de fijar una ventana.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/flintglass/PrismDev-v3-27B-GGUF
- Adaptador PEFT LoRA (referenciado en la model card): https://huggingface.co/flintglass/PrismDev-v3-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorios de datos de entrenamiento (23 corpus "Prism*-Hard-Corpus", bajo la cuenta flintglass en Hugging Face), listados en los metadatos del repositorio.
- No se encontraron papers, blogs, demos ni otros enlaces externos en la informacion disponible.
