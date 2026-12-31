# flintglass/PrismDev-v4-4B

## Resumen
PrismDev-v4-4B es un adaptador LoRA PEFT desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B, orientado a tareas de ingenieria DevOps, cloud-native, infraestructura como codigo, compiladores de sistemas, ML cientifico y herramientas de linea de comandos. Su propuesta es especializar un modelo denso de 4.000 millones de parametros mediante 30 corpus propios de validacion real (GitHub Actions, Kubernetes, Terraform, Dockerfiles, Proto3, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Compose, Ansible, GitLab CI, OPA/Rego, Helm, Go, Rust, TypeScript, FastAPI, C++, Bash, DuckDB, jq, C, Java, NumPy, PyTorch, SQLite, asyncio y Git), con un total declarado de 9.990 tareas verificadas por compiladores o validadores reales.

El modelo se distribuye como adaptador LoRA en formato safetensors sobre el backbone de Qwen, con licencia Apache 2.0 y un tamano de repositorio de 0,4 GB. El autor publica tambien una variante GGUF cuantizada en Q4_K_M de 2,55 GB para ejecucion local con llama.cpp, Ollama o LM Studio. Resulta relevante porque muestra un enfoque de especializacion vertical en dominios de infraestructura con verificacion por ejecucion, reportando una mejora macro de 37,92 puntos de Pass@1 sobre el modelo base en su evaluacion interna de 1.200 tareas.

Las cifras reportadas proceden de la evaluacion del propio autor sobre datos held-out y no han sido verificadas de forma independiente. El modelo esta etiquetado unicamente en ingles y su fecha de creacion es el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen/Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (modelo base de 4B segun nombre y descripcion; numero exacto del adaptador no disponible) |
| Parametros activos | No aplicable (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; se ofrece variante GGUF Q4_K_M (2,55 GB) en flintglass/PrismDev-v4-4B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF Q4_K_M disponible en repositorio separado |

## Arquitectura y entrenamiento
El modelo es un ajuste fino por LoRA sobre Qwen/Qwen3.5-4B, un transformer denso. La model card no detalla la configuracion interna del adaptador (rango, modulo objetivo, capas afectadas) ni la longitud de contexto del backbone. El entrenamiento se realizo sobre 30 corpus propios con prefijo Prism-*-Hard-Corpus, sumando 9.990 tareas verificadas contra motores reales: compiladores GCC con -Werror y sanitizers, OpenJDK 21 con -Xlint:all, Go vet y race detector, Rust con -D warnings y forbid(unsafe_code), TypeScript en modo strict, TestClient de FastAPI con Pydantic v2, ejecucion de NGINX crossplane, libpg_query, promql-parser, cfn-lint, ansible-core, OPA v1.0.1, Helm v3.16.4, ShellCheck v0.10.0, DuckDB 1.5.6, SQLite 3.40+, jq 1.7.1, Git CLI, NumPy/SciPy y PyTorch 2.x con autograd.

La seleccion de checkpoint fue estrictamente sobre validacion (best_epoch=1) y el autor reporta cero regresiones en los 30 motores. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion del mix de datos, ni si hubo etapas adicionales de RLHF, DPO o destilacion. La innovacion principal es el uso de validadores y ejecutores reales (compilers, linters, sandboxes) como filtro de calidad de las tareas supervisadas, en lugar de datos sinteticos sin verificacion.

## Capacidades
- Generacion de manifiestos y configuraciones de infraestructura: GitHub Actions, Kubernetes multi-documento, Dockerfiles multi-stage, Terraform HCL2, CloudFormation, Compose Spec, Ansible, GitLab CI, Helm y NGINX.
- Generacion y correccion de codigo de sistemas y backend: C17, C++20, Java 21, Go 1.23, Rust 1.84, TypeScript 5.7 y Python con FastAPI.
- Politicas y lenguajes de consulta: Rego (OPA v1), CEL, PromQL y SQL analitico en DuckDB y SQLite.
- Operacion de linea de comandos: scripts Bash validados con ShellCheck, procesamiento con jq y operaciones de repositorio con Git.
- Codigo cientifico y tensor: NumPy/SciPy vectorizado y PyTorch 2.x con autograd.
- Concurrencia asincrona en Python 3.10 con asyncio.
- Salida orientada a formato exacto y a cumplimiento de esquemas (schemas Draft-07, Draft 2020-12 y validadores oficiales).
- Soporte de tool calling, function calling, modo de razonamiento y despliegue como agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun la etiqueta de idioma declarada.

## Casos de uso
- Generacion de pipelines de CI/CD: el modelo produce definiciones de GitHub Actions y GitLab CI conformes a sus esquemas, con puntuaciones reportadas de 90% y 100% Pass@1 respectivamente, por lo que puede generar ficheros de pipeline directamente en plantillas de repositorio.
- Infraestructura como codigo en revision de cambios: puede generar y corregir modulos HCL2 de Terraform y plantillas CloudFormation antes de que pasen por terraform validate o cfn-lint, reduciendo ciclos de ajuste manual.
- Manifiestos de Kubernetes y Helm charts: la model card reporta 100% Pass@1 en YAML multi-documento y 85% en charts Helm, util para generar despliegues multi-entorno mantenibles.
- Automatizacion de configuracion con Ansible: la puntuacion reportada de 100% Pass@1 frente al 7,5% del modelo base indica utilidad en generacion de playbooks que deben pasar ansible-core en modo estricto.
- Politicas y observabilidad: generacion de reglas Rego (puntuacion 70%) y expresiones PromQL (55%) en flujos de admission control o alertas, donde el modelo puede proponer politicas iniciales revisables.
- Codigo de backend y sistemas: generacion de servicios FastAPI con Pydantic v2 (52,5% Pass@1), util para scaffolding de endpoints y modelos de datos; y generacion de codigo C++20 y Go con compilacion verificada como primera barrera de calidad.
- Scripts de operacion y administracion de datos: creacion de scripts Bash compatibles con ShellCheck y consultas SQL analiticas sobre DuckDB o SQLite, adecuado para tareas de automatizacion interna de equipos de SRE.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre un conjunto held-out de 1.200 tareas (n=1.200), comparando el modelo base con el adaptador entrenado:

| Metrica | Base | PrismDev-v4-4B | Delta |
|---|---:|---:|---:|
| Macro Pass@1 (30 dominios) | 20,00% | 57,92% | +37,92 pts |
| Tokens de salida medios | 843,4 | 688,2 | -18,4% |

Detalle por dominio (Pass@1, valores del autor):

| Dominio | Base | PrismDev-v4-4B | Referencia frontier citada |
|---|---:|---:|---|
| GitHub Actions | 57,50% | 90,00% | - |
| Kubernetes YAML | 17,50% | 100,00% | - |
| Dockerfiles multi-stage | 87,50% | 92,50% | - |
| Terraform HCL2 | 35,00% | 77,50% | GPT-OSS-120B: 87,60% |
| Proto3 + gRPC | 15,00% | 82,50% | DeepSeek-V3.2: 86,60% |
| PostgreSQL 17 + RLS | 70,00% | 90,00% | Gemma-4-31B-IT: 99,80% |
| Google CEL | 17,50% | 77,50% | Qwen3.8-27B: 90,00% |
| PromQL + TSDB | 17,50% | 55,00% | Gemma-4-31B-IT: 68,00% |
| NGINX crossplane | 50,00% | 100,00% | Qwen3.8-27B: 89,20% |
| CloudFormation (cfn-lint) | 0,00% | 100,00% | DeepSeek-V3.2: 49,60% |
| Compose Spec | 95,00% | 97,50% | DeepSeek-V3.2: 100,00% |
| Ansible | 7,50% | 100,00% | Gemma-4-31B-IT: 77,60% |
| GitLab CI | 0,00% | 100,00% | DeepSeek-V3.2: 88,20% |
| OPA Rego v1 | 0,00% | 70,00% | Gemma-4-31B-IT: 50,60% |
| Helm | 0,00% | 85,00% | Qwen3.6-35B-A3B: 57,80% |
| Go 1.23 | 17,50% | 57,50% | GPT-OSS-120B: 80,40% |
| Rust 1.84 | 5,00% | 15,00% | - |
| TypeScript 5.7 | 0,00% | 17,50% | Gemma-4-31B-IT: 59,20% |
| FastAPI + Pydantic v2 | 22,50% | 52,50% | Qwen3.8-27B: 61,40% |
| C++20 | 0,00% | 40,00% | Gemma-4-31B-IT: 61,40% |
| Bash / ShellCheck | no disponible | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks academicos estandar en la informacion disponible. Las referencias frontier proceden de una comparacion del autor con n=500 tareas y no detallan el metodo de evaluacion.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Por el tamano del backbone (4B) y el formato del adaptador (LoRA safetensors de 0,4 GB), la inferencia requiere cargar el modelo base Qwen/Qwen3.5-4B mas el adaptador; la variante GGUF Q4_K_M de 2,55 GB esta pensada para ejecucion local.
- GPU recomendadas: no disponibles en la informacion proporcionada. Dado el tamano del modelo base, cabe en GPU de consumo como RTX 4090 o similares, aunque el autor no publica recomendaciones oficiales.
- Despliegue: llama.cpp, Ollama y LM Studio mediante la variante GGUF; vLLM, TGI y otros servidores de inferencia: no disponibles en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDev-v4-4B | 4B (base) | no disponible | Macro 57,92% Pass@1 en 30 dominios (autor) | Apache 2.0 | HF (adaptador LoRA y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Macro 20,00% en la misma evaluacion (autor) | no disponible | HF |
| Qwen3.6-35B-A3B | 35B MoE (3B activos segun nombre) | no disponible | Referencia citada en Helm: 57,80% | no disponible | HF |
| Gemma-4-31B-IT | 31B | no disponible | Referencias citadas en varios dominios; maxima 99,80% en PostgreSQL | no disponible | HF |
| DeepSeek-V3.2 | no disponible | no disponible | Referencias citadas; maxima 100% en Compose | no disponible | HF |

La comparativa con modelos frontier procede unicamente de las cifras publicadas por el autor; los detalles de parametros, contexto y licencia de los modelos de referencia no estaban disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Idiomas: solo ingles, sin soporte multilingue declarado; el uso en castellano no esta evaluado.
- Sesgos: no hay informacion sobre sesgos conocidos; cabe esperar sesgos de los datos del backbone Qwen y de los corpus de infraestructura del autor.
- Alucinacion: los dominios con puntuaciones bajas (Rust 15%, TypeScript 17,5%, C++20 40%) indican alta tasa de error en generacion de codigo de sistemas y frontend; no debe usarse sin validadores automaticos en produccion.
- Validacion: todos los resultados son autoevaluaciones del autor sobre 1.200 tareas, sin verificacion independiente ni metodologia detallada publicada.
- Licencia: Apache 2.0 permite uso comercial y modificaciones, pero el modelo base Qwen tiene su propia licencia que debe verificarse antes de redistribuir.
- Contexto: la longitud de contexto no se detalla; el uso en tareas de repositorios largos o conversaciones extensas no esta garantizado.
- Despliegue: al ser un adaptador PEFT, requiere cargar el modelo base; la variante GGUF esta en cuantizacion Q4_K_M, lo que puede degradar la precision en dominios de baja puntuacion (Rust, TypeScript).

## Enlaces
- Hugging Face (adaptador LoRA): https://huggingface.co/flintglass/PrismDev-v4-4B
- Variante GGUF: https://huggingface.co/flintglass/PrismDev-v4-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus de entrenamiento: flintglass/Prism*-Hard-Corpus (30 repositorios, en Hugging Face, nombres listados en los tags y la model card)
- Articulos, papers, repositorios de codigo y demos adicionales: no disponibles en la informacion proporcionada.
