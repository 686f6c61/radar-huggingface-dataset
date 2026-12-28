# flintglass/PrismDev-v3-4B

## Resumen

PrismDev-v3-4B es un adaptador LoRA PEFT desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B. Se trata de un ajuste fino especializado en 23 dominios tecnicos de infraestructura cloud, DevOps, sistemas y datos: desde GitHub Actions, Kubernetes, Terraform o Dockerfile hasta compiladores reales de C++, Go, Rust y TypeScript, pasando por SQL analitico en DuckDB o pipelines de jq. El adaptador ocupa 0,3 GB, lo que refleja que solo contiene los pesos LoRA y no el modelo completo.

El problema que resuelve es la baja fiabilidad de los modelos generalistas al generar artefactos tecnicos verificables: manifiestos YAML, HCL2, reglas Rego, playbooks Ansible o codigo que debe compilar sin errores. El autor ha entrenado el adaptador con 34.500 tareas verificadas contra motores reales (compiladores, validadores de esquema y runtimes) y reporta una mejora agregada de 44,44 puntos porcentuales en la metrica macro Pass@1 sobre 1.150 casos held-out, pasando del 23,13 % del modelo base al 67,57 %.

Su relevancia actual reside en que combina licencia Apache-2.0, un tamano de 4B parametros que cabe en GPU de consumo y una evaluacion por dominio con motores de verificacion reales, lo que facilita su uso en pipelines de CI/CD, asistentes de infraestructura y automatizacion de revisiones de configuracion. El modelo esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B |
| Parametros totales | 4B en el modelo base; el adaptador LoRA pesa 0,3 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en safetensors; el autor publica una variante GGUF Q4_K_M de 2,55 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); GGUF disponible aparte |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado sobre el transformer Qwen/Qwen3.5-4B, que permanece congelado. La especializacion se aplica mediante un ajuste fino sobre 34.500 tareas de ejecucion verificada, construidas a partir de 23 corpus sinteticos propios del autor, todos bajo licencia Apache-2.0 y sin codigo GPL ni propietario: 15 dominios de cloud, DevOps, politicas e infraestructura como codigo (GitHub Actions, Kubernetes, Dockerfiles, Terraform HCL2, protoc Proto3/gRPC, PostgreSQL 17 con libpg_query, Google CEL, PromQL, NGINX crossplane, cfn-lint, Compose Spec, ansible-core, GitLab CI, OPA Rego v1 y Helm v3), 5 compiladores de sistemas y backend (GCC C++20 con -Werror y sanitizers, Go 1.23.4 con go vet y go test -race, Rust 1.84.0 con rustc -D warnings, TypeScript 5.7.2 con tsc --strict y Node 22, y Python FastAPI con TestClient y Pydantic v2) y 3 dominios de SRE, SQL analitico y JSON (ShellCheck v0.10.0 con bash en sandbox, DuckDB 1.5.6 y jq 1.7.1).

Cada tarea se valida con el motor real correspondiente (compilador, esquema o runtime), de modo que el entrenamiento esta guiado por ejecucion en lugar de por juicio humano. La seleccion del checkpoint se hizo estrictamente sobre el conjunto de validacion, con best_epoch=1, y el autor declara cero regresiones en los 23 motores. No se documenta en la informacion disponible si hubo fases de RLHF o DPO, ni detalles sobre composicion exacta del dataset o tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de configuracion de infraestructura como codigo: manifiestos Kubernetes multi-documento, HCL2 de Terraform para AWS/GCP/Azure, plantillas CloudFormation, charts de Helm, playbooks de Ansible, pipelines de GitHub Actions y GitLab CI, Dockerfiles multi-etapa y ficheros Compose.
- Generacion de definiciones y politicas: Proto3 con gRPC, reglas Rego v1 de OPA, expresiones CEL de Google, configuracion de NGINX y consultas PromQL.
- Generacion de codigo con verificacion por compilador: C++20, Go, Rust, TypeScript y Python FastAPI, orientada a codigo que debe compilar y pasar tests estrictos.
- Automatizacion de shell y datos: scripts de bash compatibles con ShellCheck, pipelines de jq y SQL analitico sobre DuckDB.
- Correccion y saneado de configuraciones existentes: identifica errores de esquema o de validacion y propone versiones corregidas que pasan el motor correspondiente.
- Salida mas compacta: el ajuste reduce la media de tokens de salida en un 19,1 % (de 823,5 a 666,6), lo que abarata y acelera la generacion.
- Soporte de tool calling, agentes multi-paso y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de infraestructura como codigo: el modelo puede generar y corregir manifiestos Kubernetes, charts de Helm o plantillas CloudFormation que se validan en CI antes del merge, aprovechando que se le ha entrenado contra los validadores reales (kubeconform/crossplane, helm lint, cfn-lint) y alcanza el 100 % de Pass@1 en Kubernetes, NGINX y CloudFormation en la evaluacion del autor.
- Revision automatizada de pull requests de configuracion: integrado como paso de pre-commit o de CI, puede reescribir Dockerfiles, pipelines de GitHub Actions o ficheros de Compose detectando errores de esquema antes de que lleguen a produccion.
- Generacion de pipelines de CI/CD: produce flujos de GitHub Actions y GitLab CI con sintaxis valida y DAG correctos; el 100 % de Pass@1 en GitLab CI y el 82 % en GitHub Actions lo hacen adecuado para plantillas y migraciones entre plataformas.
- Codificacion asistida con compilacion estricta: al estar afinado sobre GCC -Werror, Go vet con race detector, Rustc -D warnings y tsc --strict, sirve como generador de fragmentos que deben compilar en entornos con requisitos de calidad estrictos.
- Politicas de seguridad y gobierno de claves: genera reglas Rego v1 para OPA y expresiones CEL de Google que se validan con opa test y cel-go, util para equipos que gestionan admit control en Kubernetes o identidades en GCP.
- Operaciones SRE y observabilidad: puede escribir consultas PromQL y modificar configuraciones de NGINX para ingreso o balanceo, reduciendo el tiempo de iteracion en entornos donde las metricas son criticas.
- Analisis de datos ad-hoc en pipelines de CI: combinando jq y DuckDB, puede transformar artefactos JSON y ejecutar SQL analitico sobre datasets ligeros, con SQL verificado directamente sobre el motor (Pass@1 del 22 % en DuckDB, del 4 % en jq).
- Migraciones entre herramientas: el modelo puede traducir configuraciones entre sistemas (compose a Kubernetes, GitHub Actions a GitLab CI), lo que resulta util en proyectos que consolidan su stack DevOps.

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto held-out de 1.150 tareas, medido contra el mismo conjunto con el modelo base Qwen/Qwen3.5-4B:

| Metrica | Modelo base | PrismDev-v3-4B | Delta |
|---|---:|---:|---:|
| Macro Pass@1 (23 dominios) | 23,13 % | 67,57 % | +44,44 pts |
| Tokens medios de salida | 823,5 | 666,6 | -19,1 % |

Desglose por dominio, con el mejor referente de frontier reportado por el autor cuando existe (n=500):

| Dominio / motor de verificacion | Base | PrismDev-v3-4B | Delta | Mejor referente frontier |
|---|---:|---:|---:|---:|
| PrismGHA (GitHub Actions CI/CD) | 60,00 % | 82,00 % | +22,00 pts | no disponible |
| PrismK8s (Kubernetes multi-doc YAML) | 16,00 % | 100,00 % | +84,00 pts | no disponible |
| PrismDocker (Dockerfiles multi-etapa) | 84,00 % | 98,00 % | +14,00 pts | no disponible |
| PrismTerraform (HCL2 AWS/GCP/Azure) | 34,00 % | 68,00 % | +34,00 pts | GPT-OSS-120B 87,60 % |
| PrismProto (protoc Proto3 + gRPC) | 14,00 % | 82,00 % | +68,00 pts | DeepSeek-V3.2 86,60 % |
| PrismPostgres (libpg_query PG17 + RLS) | 66,00 % | 96,00 % | +30,00 pts | Gemma-4-31B-IT 99,80 % |
| PrismCEL (Google CEL) | 16,00 % | 70,00 % | +54,00 pts | Qwen3.8-27B 90,00 % |
| PrismPromQL (promql-parser + TSDB) | 18,00 % | 72,00 % | +54,00 pts | Gemma-4-31B-IT 68,00 % |
| PrismNginx (crossplane AST) | 52,00 % | 100,00 % | +48,00 pts | Qwen3.8-27B 89,20 % |
| PrismCFN (cfn-lint) | 0,00 % | 100,00 % | +100,00 pts | DeepSeek-V3.2 49,60 % |
| PrismCompose (Compose Spec) | 96,00 % | 98,00 % | +2,00 pts | DeepSeek-V3.2 100,00 % |
| PrismAnsible (ansible-core) | 6,00 % | 100,00 % | +94,00 pts | Gemma-4-31B-IT 77,60 % |
| PrismGitLabCI (schema + DAG) | 0,00 % | 100,00 % | +100,00 pts | DeepSeek-V3.2 88,20 % |
| PrismOPA (OPA v1.0.1 Rego) | 0,00 % | 64,00 % | +64,00 pts | Gemma-4-31B-IT 50,60 % |
| PrismHelm (Helm v3.16.4) | 0,00 % | 92,00 % | +92,00 pts | Qwen3.6-35B-A3B 57,80 % |
| PrismGo (Go vet + race) | 12,00 % | 60,00 % | +48,00 pts | GPT-OSS-120B 80,40 % |
| PrismRust (rustc -D warnings) | 4,00 % | 12,00 % | +8,00 pts | no disponible |
| PrismTS (tsc --strict) | 0,00 % | 26,00 % | +26,00 pts | Gemma-4-31B-IT 59,20 % |
| PrismFastAPI (TestClient + Pydantic v2) | 24,00 % | 50,00 % | +26,00 pts | Qwen3.8-27B 61,40 % |
| PrismCpp (GCC C++20 -Werror) | 0,00 % | 26,00 % | +26,00 pts | Gemma-4-31B-IT 61,40 % |
| PrismShell (ShellCheck + bash) | 12,00 % | 32,00 % | +20,00 pts | Qwen3.6-35B-A3B 35,20 % |
| PrismDuckDB (DuckDB 1.5.6) | 14,00 % | 22,00 % | +8,00 pts | Gemma-4-31B-IT 37,40 % |
| PrismJQ (jq-1.7.1) | 4,00 % | 4,00 % | 0,00 pts | Qwen3.8-27B 13,20 % |

## Requisitos de hardware

- VRAM para inferencia del adaptador: depende del modelo base Qwen3.5-4B. En FP16 se estiman en torno a 8-10 GB de VRAM; cargando el base en 4 bits se reduce a aproximadamente 3-4 GB.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegues con mucha concurrencia; una RTX 4090 (24 GB) puede manejar el modelo en FP16 sin problemas.
- GPU de consumo: el modelo en 4 bits cabe en tarjetas de 8 GB o incluso 6 GB. El autor publica una variante GGUF Q4_K_M de 2,55 GB, lo que facilita ejecucion en portatiles y estaciones de trabajo modestas.
- Opciones de despliegue: vLLM y TGI soportan modelos base con adaptadores LoRA PEFT cargados dinamicamente; llama.cpp, Ollama y LM Studio emplean la variante GGUF publicada aparte.
- Latencia y throughput: no disponible en la informacion proporcionada. A titulo orientativo, el modelo de 4B en 4 bits en una GPU de consumo suele generar decenas de tokens por segundo, pero no se han publicado mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Formato |
|---|---|---|---|---|---|
| PrismDev-v3-4B | 4B (LoRA) | no disponible | Macro Pass@1 67,57 % en 23 dominios | Apache-2.0 | PEFT safetensors, GGUF |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Macro Pass@1 23,13 % en el mismo banco | no disponible | safetensors |
| Gemma-4-31B-IT | 31B | no disponible | Mejor referente en Postgres (99,8 %), Ansible (77,6 %), Go (61,4 %) pero peor en PromQL (68 %) u OPA (50,6 %) | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | Mejor referente en Terraform (87,6 %), Proto (86,6 %) y Compose (100 %) | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | Mejor referente en CEL (90 %), NGINX (89,2 %) o FastAPI (61,4 %) | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura de idioma: el modelo solo esta entrenado en ingles; no se garantiza el comportamiento en castellano u otros idiomas.
- Datos sinteticos: los 23 corpus son generados de forma sintetica por el autor, por lo que puede existir una brecha respecto a configuraciones reales de produccion que presentan patrones o convenciones no vistas en el entrenamiento.
- Rendimiento desigual entre dominios: aunque la macro media es del 67,57 %, dominios como jq (4 %), Rust (12 %), DuckDB (22 %) o C++/TypeScript/FastAPI (26-50 %) siguen lejos de un uso sin supervision humana. En jq el adaptador no aporta mejora alguna sobre el modelo base.
- Riesgo de alucinacion: aunque las tareas estan verificadas con motores reales, el modelo puede producir configuraciones sintacticamente validas pero semanticamente incorrectas, especialmente en dominios con menor cobertura.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen/Qwen3.5-4B en la version correcta; su licencia Apache-2.0 no cubre necesariamente las condiciones del modelo base.
- Poca traccion publica: el repositorio no tiene descargas ni likes en el momento de la consulta, por lo que la comunidad no ha contrastado independientemente los resultados.
- Se desconoce la longitud de contexto y el comportamiento en conversaciones multi-turno o tareas fuera de los 23 dominios entrenados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDev-v3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante GGUF: https://huggingface.co/flintglass/PrismDev-v3-4B-GGUF
