# flintglass/PrismDev-v4-27B

## Resumen

PrismDev-v4-27B es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parametros. El adaptador se ha entrenado para convertir el modelo base en un especialista de pila completa en DevOps, infraestructura como codigo (IaC), compiladores de sistemas, ML cientifico, bases de datos y herramientas de linea de comandos. La model card describe un entrenamiento sobre 30 motores de verificacion reales (compiladores, validadores y runtimes) con 16.500 tareas verificadas por ejecucion.

El modelo resulta relevante porque aplica un ciclo de verificacion por ejecucion real (GCC, javac, go vet, rustc, tsc, shellcheck, cfn-lint, ansible-core, entre otros) en lugar de evaluar solo por coincidencia textual. La model card reporta una mejora de 16,50 puntos en Pass@1 macro sobre 30 dominios (de 57,33 % a 73,83 %) con una reduccion del 15,1 % en tokens de salida, manteniendo la licencia Apache-2.0 del modelo base.

El repositorio contiene unicamente los pesos del adaptador (1,3 GB en safetensors), no el modelo completo. Para inferencia local se requiere cargar el adaptador sobre Qwen/Qwen3.8-27B o usar la version GGUF publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B) con adaptador LoRA (PEFT) |
| Parametros totales | 27B (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el autor publica una version GGUF Q4_K_M de 15,59 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF en el repo PrismDev-v4-27B-GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parametros. El entrenamiento LoRA cubre 30 dominios con 16.500 tareas verificadas por ejecucion contra motores reales: 15 motores de cloud, DevOps, politicas e IaC (GitHub Actions, Kubernetes YAML, Dockerfiles, Terraform HCL2, protoc Proto3/gRPC, libpg_query de PostgreSQL 17, Google CEL, promql-parser, crossplane de NGINX, cfn-lint de AWS, Compose Spec, ansible-core, GitLab CI, OPA v1.0.1 Rego y Helm v3.16.4); 8 compiladores de sistemas, JVM y backend asincrono (GCC C17, GCC C++20, OpenJDK 21, Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2, FastAPI con Pydantic v2 y asyncio); 2 motores de ML cientifico (NumPy/SciPy y PyTorch 2.x con autograd); y 5 motores de SRE, bases de datos y CLI (shellcheck v0.10.0 con bash, DuckDB 1.5.6, SQLite 3.40+, jq-1.7.1 y git).

La model card indica seleccion de checkpoint solo con el conjunto de validacion (best_epoch=1) y documenta regresiones en 4 de los 30 dominios: postgres, jq, numpy y git. No se detalla en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion y correccion de manifiestos de infraestructura: Kubernetes multi-documento, Dockerfiles multi-etapa, Terraform HCL2, CloudFormation, Compose, Helm y Ansible.
- Generacion de pipelines de CI/CD: GitHub Actions y GitLab CI con validacion de esquema y DAG.
- Politicas y consultas: Rego (OPA v1.0.1), Google CEL, PromQL y SQL analitico en DuckDB y SQLite.
- Codigo de sistemas y backend verificado por compilador: C17, C++20, Java 21, Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2, FastAPI y asyncio.
- ML cientifico: NumPy/SciPy vectorizado y PyTorch 2.x con verificacion de forward y autograd.
- Operaciones de CLI y repositorio: scripts de shell validados con shellcheck, procesamiento con jq y operaciones de git.
- Capacidad especial declarada: "compiler-verified", es decir, salidas disenadas para pasar compiladores y validadores reales.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Revision de manifiestos de Kubernetes en un pipeline de CI: el modelo genera y corrige YAML multi-documento; la model card reporta un 100 % de Pass@1 en validacion con motores reales, lo que permite usarlo como paso de generacion previo a `kubectl apply --dry-run`.
- Migracion de CloudFormation a Terraform: con un 100 % en CloudFormation y un 82,5 % en Terraform HCL2, el modelo puede traducir plantillas y validar la sintaxis generada con cfn-lint y `terraform validate`.
- Generacion de Dockerfiles multi-etapa en repositorios con requisitos de seguridad: el 97,5 % de Pass@1 en Dockerfiles sugiere utilidad para producir imagenes minimas y corregir capas mal ordenadas.
- Automatizacion de playbooks de Ansible y pipelines de GitLab CI: ambos dominios alcanzan el 100 % de Pass@1, por lo que encaja en tareas de generacion de automatizacion repetitiva con validacion de esquema.
- Politicas de seguridad y admision en OPA/Rego: el modelo pasa del 37,5 % al 77,5 % en Rego v1, adecuado para redactar politicas de admision y validarlas contra OPA antes de desplegarlas.
- Correccion de codigo Rust y C++ en revisiones de PR: el 55 % en Rust con `rustc -D warnings` y `forbid(unsafe_code)` y el 62,5 % en C++20 con `-Werror -fsanitize=undefined` lo hacen util como asistente de primera pasada, no como sustituto de revision humana.
- Consultas analiticas sobre DuckDB y SQLite: el modelo puede generar SQL con CTEs, vistas y funciones de ventana, validado contra motores reales.
- Scraping y transformacion de JSON en scripts de shell: combinacion de shellcheck, jq y bash con verificacion de ejecucion.

## Benchmarks y rendimiento

Resultados de la model card sobre un conjunto held-out de n=1.200, con el mismo protocolo para base y modelo entrenado. Pass@1 por dominio con verificacion real:

| Dominio | Base Pass@1 | PrismDev-v4-27B | Delta |
|---|---:|---:|---:|
| GitHub Actions | 82,50 % | 85,00 % | +2,50 |
| Kubernetes YAML | 95,00 % | 100,00 % | +5,00 |
| Dockerfiles | 85,00 % | 97,50 % | +12,50 |
| Terraform HCL2 | 70,00 % | 82,50 % | +12,50 |
| Proto3 + gRPC | 55,00 % | 90,00 % | +35,00 |
| PostgreSQL 17 (libpg_query) | 100,00 % | 97,50 % | -2,50 |
| Google CEL | 77,50 % | 90,00 % | +12,50 |
| PromQL | 62,50 % | 70,00 % | +7,50 |
| NGINX crossplane | 90,00 % | 100,00 % | +10,00 |
| CloudFormation (cfn-lint) | 35,00 % | 100,00 % | +65,00 |
| Compose Spec | 97,50 % | 100,00 % | +2,50 |
| Ansible Playbooks | 65,00 % | 100,00 % | +35,00 |
| GitLab CI | 85,00 % | 100,00 % | +15,00 |
| OPA Rego v1 | 37,50 % | 77,50 % | +40,00 |
| Helm v3.16.4 | 27,50 % | 85,00 % | +57,50 |
| Go 1.23.4 | 72,50 % | 87,50 % | +15,00 |
| Rust 1.84.0 | 27,50 % | 55,00 % | +27,50 |
| TypeScript 5.7.2 | 55,00 % | 67,50 % | +12,50 |
| FastAPI + Pydantic v2 | 72,50 % | 87,50 % | +15,00 |
| C++20 (GCC, sanitizers) | 37,50 % | 62,50 % | +25,00 |

Metricas agregadas:

| Metrica | Base | PrismDev-v4-27B | Cambio |
|---|---:|---:|---:|
| Macro Pass@1 (30 dominios) | 57,33 % | 73,83 % | +16,50 pts |
| Tokens de salida medios | 790,4 | 671,3 | -15,1 % |

La model card tambien cita referencias frontier por dominio (por ejemplo, DeepSeek-V3.2 con 86,60 % en Proto y 49,60 % en CloudFormation; Gemma-4-31B-IT con 99,80 % en Postgres). Esos datos provienen del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM para el adaptador LoRA en bf16: aproximadamente 0,6 GB de pesos adicionales sobre el modelo base; el modelo base en bf16 ocupa unos 54 GB, por lo que requiere multiples GPU o cuantizacion.
- VRAM del modelo base en cuantizacion Q4_K_M (version GGUF del autor, 15,59 GB): cabe en GPUs de 24 GB como RTX 3090, RTX 4090, L4 o A10G, con margen para contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB o dos RTX 4090 para inferencia del base en bf16; una RTX 4090 o L4 son suficientes con la version GGUF Q4_K_M.
- Opciones de despliegue: `llama.cpp`, Ollama y LM Studio usando la version GGUF publicada por el autor; para el adaptador PEFT, Hugging Face Transformers con PEFT; vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| PrismDev-v4-27B (adaptador) | 27B (base) | No disponible | 73,83 % macro Pass@1 en 30 dominios (autor) | Apache-2.0 | HF, safetensors PEFT y GGUF |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | 57,33 % macro Pass@1 en la misma evaluacion | Apache-2.0 | HF |
| DeepSeek-V3.2 (referencia frontier citada) | No disponible | No disponible | 86,60 % en Proto, 49,60 % en CloudFormation (cita del autor) | No disponible | No disponible |
| Gemma-4-31B-IT (referencia frontier citada) | 31B | No disponible | 99,80 % en Postgres, 77,60 % en Ansible (cita del autor) | No disponible | No disponible |

Las cifras de modelos frontier son citas de la model card del autor, no medidas por el editor.

## Limitaciones y advertencias

- El adaptador es solo en ingles; la model card no reporta ninguna evaluacion en castellano.
- No hay informacion sobre sesgos del modelo base ni del adaptador; el modelo hereda los sesgos de Qwen/Qwen3.8-27B.
- Riesgo de alucinacion: los benchmarks miden Pass@1 con verificacion real, lo que implica una tasa de fallo de aproximadamente el 26 % en el macro global; las salidas siempre deben validarse con el compilador o el validador correspondiente.
- Regresiones documentadas en 4 dominios tras el ajuste: PostgreSQL (100 % -> 97,5 %), jq, NumPy y git.
- Dominios con rendimiento mas bajo: Rust (55 %), C++20 (62,5 %), TypeScript (67,5 %) y PromQL (70 %); no son aptos para generacion sin revision.
- El repositorio contiene solo el adaptador LoRA: no es un modelo autonomo y requiere el base Qwen/Qwen3.8-27B.
- Las cifras de benchmarks proceden exclusivamente de la model card del autor y no se han reproducido de forma independiente.
- No se declara soporte de tool calling, agentes ni etiquetas think del modelo base; conviene verificar su compatibilidad con la plantilla de chat antes de integrarlo en produccion.
- Secciones de la model card truncadas: falta la lista completa de resultados de los ultimos dominios (a partir de PrismShell), por lo que no se ofrece la tabla completa de 30 dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDev-v4-27B
- Version GGUF: https://huggingface.co/flintglass/PrismDev-v4-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Datasets citados (repositorio del autor): https://huggingface.co/flintglass (coleccion de corpus PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, entre otros)
- Papers, blogs o demos adicionales: no disponible en la informacion proporcionada.
