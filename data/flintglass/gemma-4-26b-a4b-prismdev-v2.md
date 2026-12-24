# flintglass/Gemma-4-26B-A4B-PrismDev-v2

## Resumen

Gemma-4-26B-A4B-PrismDev-v2 es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it, un transformer disperso (MoE) de 26.000 millones de parametros totales y 4.000 millones activos. El adaptador especializa el modelo en 19 dominios independientes de DevOps, cloud-native e infraestructura como codigo, ademas de cuatro lenguajes de programacion con verificacion por compilador en vivo: Go 1.23, Rust 1.84, TypeScript 5.7 y Python con FastAPI y Pydantic v2.

El entrenamiento se ha realizado sobre 28.500 tareas sinteticas con licencia Apache-2.0 y verificacion de ejecucion, extraidas de 19 corpus propios del autor (denominados Prism*-Hard-Corpus). El resultado declarado es una tasa de exito agregada de 83,07 % en una macro media de 19 dominios, frente al 44,47 % del modelo base, medido sobre 1.140 tareas retenidas (60 por dominio). La ficha resulta relevante para equipos de plataforma y SRE que necesitan un modelo local con licencia permisiva capaz de generar YAML, HCL, Rego, SQL, Dockerfiles y codigo de aplicacion en un unico punto de despliegue.

El repositorio solo contiene los pesos del adaptador (0,3 GB), no el modelo completo, por lo que su uso requiere cargar la base google/gemma-4-26b-a4b-it y aplicar el LoRA, o bien descargar la version preconvertida en GGUF publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) en el modelo base; adaptador LoRA (PEFT) sobre el |
| Parametros totales | 26.000 millones en el modelo base; el adaptador LoRA almacena un subconjunto de pesos, tamano no disponible |
| Parametros activos | 4.000 millones (modelo base, indicado como 26B / A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este repositorio; existe una publicacion GGUF aparte del autor |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base google/gemma-4-26b-a4b-it: un transformer con mezcla de expertos de 26.000 millones de parametros totales de los que 4.000 millones se activan por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Sobre esa base, flintglass ha entrenado un adaptador LoRA en 19 dominios: GitHub Actions, Kubernetes, Helm v3, Dockerfiles, Terraform HCL2, Proto3 con gRPC, PostgreSQL 16/17 con Row Level Security, Google CEL, OPA Rego v1, Prometheus PromQL, NGINX, AWS CloudFormation, Docker Compose v2, Ansible, GitLab CI, Go 1.23, Rust 1.84, TypeScript 5.7 y Python con FastAPI y Pydantic v2.

Los datos de entrenamiento proceden de 19 corpus sinteticos propios con licencia Apache-2.0, separados de forma estricta entre train y validacion/hard_test, y etiquetados con verificacion de ejecucion mediante compiladores reales (go vet y go test -race, rustc -D warnings, tsc --strict, protoc, cfn-lint, promql-parser, ast de NGINX, testclient de FastAPI, entre otros). El total asciende a 28.500 tareas. La model card no detalla numero de tokens, composicion exacta del dataset ni si se aplico RLHF o DPO adicional sobre el adaptador.

## Capacidades

- Generacion de configuracion de CI/CD: workflows de GitHub Actions y pipelines DAG de GitLab CI, validados contra esquemas oficiales.
- Infraestructura como codigo: Terraform HCL2 multi-cloud, CloudFormation con cfn-lint, Ansible Playbooks y Helm charts v3 multi-entorno.
- Orquestacion de contenedores: manifiestos multi-documento de Kubernetes, Dockerfiles multi-stage y ficheros Docker Compose v2.
- Politicas y consultas: Rego v1 de OPA, Google CEL y PromQL para consultas sobre el TSDB de Prometheus.
- Datos y APIs: SQL para PostgreSQL 16/17 con RLS y servicios FastAPI con modelos Pydantic v2.
- Redes y esquemas: configuracion de NGINX y definiciones Proto3 con gRPC.
- Generacion de codigo en Go 1.23, Rust 1.84 y TypeScript 5.7, con la meta declarada de pasar el compilador y las comprobaciones estaticas en modo estricto.
- Herencia del modelo base: soporte de etiquetas think, tool calling y comportamiento conversacional del modelo instructivo google/gemma-4-26b-a4b-it, aunque la model card del adaptador no los detalla ni mide.

## Casos de uso

- Generacion de pipelines de CI/CD: escribir workflows de GitHub Actions o GitLab CI con jobs, matrices y dependencias DAG validables con las herramientas schema del propio proveedor; el adaptador obtiene 90,00 % en GitHub Actions y 100,00 % en GitLab CI sobre las pruebas retenidas.
- IaC revisable en pull requests: proponer o corregir plantillas de Terraform HCL2, CloudFormation y Ansible en un pipeline de revision donde un validador (cfn-lint, terraform validate, ansible-lint) filtra antes del merge. El mayor salto del adaptador en IaC es CloudFormation (100,00 % frente a 6,67 % del base).
- Politicas de seguridad y cumplimiento como codigo: redactar politicas Rego v1 para OPA y expresiones CEL para control de admision, con 75,00 % y 91,67 % respectivamente, evitando la necesidad de consultar documentacion exhaustiva del lenguaje.
- Observabilidad y SRE: construir consultas PromQL para alertas y dashboards sobre el TSDB (81,67 % frente a 11,67 % del base) y configuraciones de NGINX como proxy inverso con su AST.
- Migracion y definicion de contratos de API: redactar Proto3 y servicios gRPC (93,33 %) y servicios FastAPI con Pydantic v2 (91,67 %), integrables en el ciclo de compilacion para detectar errores antes de produccion.
- Gestion de plataformas Kubernetes: generar manifiestos multi-documento y charts de Helm multi-entorno (100,00 % y 85,00 %), tarea con alto coste humano cuando el cluster tiene muchos recursos y politicas de RBAC.
- Asistente local en un repositorio monorepo: con 4.000 millones de parametros activos, alojar un unico modelo en hardware propio que cubra configuracion de infraestructura y codigo de aplicacion sin enviar ficheros sensibles a un tercero.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.140 tareas de hard_test (60 por dominio), comparando el modelo base google/gemma-4-26b-a4b-it con el adaptador y, cuando existe, con la referencia zero-shot de modelos frontier:

| Dominio y compilador de verificacion | Base | PrismDev-v2 | Diferencia | Referencia frontier zero-shot |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions CI/CD) | 45,00 % | 90,00 % | +45,00 pts | no disponible |
| PrismK8s (Kubernetes multi-documento YAML) | 28,33 % | 100,00 % | +71,67 pts | no disponible |
| PrismDocker (Dockerfiles multi-stage) | 95,00 % | 83,33 % | -11,67 pts | no disponible |
| PrismTerraform (AWS/GCP/Azure HCL2) | 51,67 % | 70,00 % | +18,33 pts | GPT-OSS-120B: 87,60 % |
| PrismProto (protoc Proto3 + gRPC) | 33,33 % | 93,33 % | +60,00 pts | DeepSeek-V3.2: 86,60 % |
| PrismPostgres (libpg_query PG17 + RLS) | 100,00 % | 100,00 % | +0,00 pts | Gemma-4-31B-IT: 99,80 % |
| PrismCEL (Google CEL, 12 casos) | 50,00 % | 91,67 % | +41,67 pts | Qwen3.8-27B: 90,00 % |
| PrismPromQL (promql-parser + TSDB) | 11,67 % | 81,67 % | +70,00 pts | Gemma-4-31B-IT: 68,00 % |
| PrismNginx (AST de NGINX Inc.) | 5,00 % | 93,33 % | +88,33 pts | Qwen3.8-27B: 89,20 % |
| PrismCFN (cfn-lint CloudFormation) | 6,67 % | 100,00 % | +93,33 pts | DeepSeek-V3.2: 49,60 % |
| PrismCompose (Compose Spec 2020-12) | 58,33 % | 98,33 % | +40,00 pts | DeepSeek-V3.2: 100,00 % |
| PrismAnsible (ansible-core Playbooks) | 63,33 % | 90,00 % | +26,67 pts | Gemma-4-31B-IT: 77,60 % |
| PrismGitLabCI (schema Draft-07 + DAG) | 60,00 % | 100,00 % | +40,00 pts | DeepSeek-V3.2: 88,20 % |
| PrismOPA (OPA v1.0.1 Rego v1, 12 casos) | 15,00 % | 75,00 % | +60,00 pts | Gemma-4-31B-IT: 50,60 % |
| PrismHelm (Helm v3.16.4, charts 3 entornos) | 8,33 % | 85,00 % | +76,67 pts | Qwen3.6-35B-A3B: 57,80 % |
| PrismGo (go vet + go test -race) | 80,00 % | 73,33 % | -6,67 pts | GPT-OSS-120B: 80,40 % |
| PrismRust (rustc -D warnings + forbid(unsafe)) | 40,00 % | 3,33 % | -36,67 pts | no disponible |
| PrismTS (tsc --strict + Node 22) | 31,67 % | 58,33 % | +26,66 pts | Gemma-4-31B-IT: 59,20 % |
| PrismFastAPI (TestClient + Pydantic v2) | 61,67 % | 91,67 % | +30,00 pts | Qwen3.8-27B: 61,40 % |
| Macro media 19 dominios (n = 1.140) | 44,47 % | 83,07 % | +38,60 pts | no disponible |

Nota: las columnas de referencia frontier corresponden a evaluaciones zero-shot del autor con n = 500 y no son directamente comparables con el hard_test de 60 tareas por dominio. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card no publica estimaciones. Con 26.000 millones de parametros totales en el base y 4.000 millones activos, el peso del modelo en bf16 ronda los 52 GB, por lo que la inferencia completa en precision nativa exige al menos 60-70 GB de VRAM. En cuantizaciones de 8 bits y 4 bits el peso baja aproximadamente a 26 GB y 13-15 GB respectivamente; los valores concretos dependen de la receta de cuantizacion, que el autor no detalla en esta ficha.
- GPU recomendadas: para bf16, A100 80GB, H100 80GB o dos GPUs de 48GB. Para cuantizaciones de 4 bits, RTX 4090 (24 GB) o RTX 5090 (32 GB) pueden ser suficientes, sujeto a la receta de cuantizacion del repositorio GGUF.
- Opciones de despliegue: el repositorio contiene un adaptador PEFT, de modo que requiere transformers con peft o vLLM con soporte LoRA. El autor publica ademas una version GGUF para Ollama, llama.cpp y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el adaptador ocupa 0,3 GB; el repositorio GGUF del autor y el base completo requieren espacio adicional no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en los 19 dominios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismDev-v2 | 26B totales, 4B activos + LoRA | no disponible | 83,07 % macro (hard_test, 1.140 tareas) | Apache-2.0 | Hugging Face, adaptador PEFT y version GGUF |
| google/gemma-4-26b-a4b-it (base) | 26B totales, 4B activos | no disponible | 44,47 % macro (mismo hard_test) | Gemma / Apache-2.0 segun la ficha; la ficha declara Apache-2.0 como licencia del adaptador, la del base no se detalla aqui | Hugging Face |
| Gemma-4-31B-IT (referencia zero-shot) | 31B | no disponible | Sin dato agregado; gana o empata en Postgres (99,80 %), PromQL (68,00 %), Ansible (77,60 %), OPA (50,60 %) y TS (59,20 %) | no disponible en esta ficha | referencia citada por el autor |
| DeepSeek-V3.2 (referencia zero-shot) | no disponible | no disponible | Gana en Compose (100 %) y Terraform (87,60 %); pierde en Proto, CFN y GitLab CI | no disponible en esta ficha | referencia citada por el autor |
| Qwen3.8-27B (referencia zero-shot) | 27B | no disponible | CEL 90,00 %, NGINX 89,20 %, FastAPI 61,40 % | no disponible en esta ficha | referencia citada por el autor |

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: los 19 corpus son 100 % sinteticos y generados por el autor, con lo que la generalizacion a configuraciones reales de produccion no esta medida.
- Regresiones claras en dos dominios: Rust cae del 40,00 % al 3,33 % y Go del 80,00 % al 73,33 %, y Dockerfiles baja del 95,00 % al 83,33 %. No debe asumirse mejora global fuera de los dominios mas beneficiados.
- Idioma: solo ingles. La ficha del adaptador no declara capacidades multilingues, aunque el base pueda tenerlas.
- Evaluacion de 60 tareas por dominio (1.140 en total) y sin intervalos de confianza ni comparacion apples-to-apples con las referencias frontier (n = 500). Los resultados deben tratarse como orientativos.
- Need de validacion obligatoria: el propio autor recomienda validar toda la IaC, charts, SQL, politicas y configuraciones en staging o CI antes de llevar a produccion.
- Licencia: el adaptador se publica bajo Apache-2.0, pero el uso esta sujeto tambien a las condiciones del modelo base google/gemma-4-26b-a4b-it, cuya licencia y terminos no se detallan en la informacion proporcionada.
- Sesgos y alucinacion: no se documentan evaluaciones de sesgo ni tasas de alucinacion; en generacion de configuraciones los errores semanticos pueden compilar sin fallar el validador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia: no hay evidencia de uso en produccion por terceros.
- Longitud de contexto no disponible en la ficha; tareas que excedan la ventana del base se truncaran sin aviso documentado.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDev-v2
- Version GGUF para Ollama, llama.cpp y LM Studio: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDev-v2-GGUF
- Modelo base: google/gemma-4-26b-a4b-it (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Corpus de entrenamiento (19 repositorios de datasets flintglass, prefijo Prism*-Hard-Corpus): no se proporcionan URLs directas en la informacion disponible
