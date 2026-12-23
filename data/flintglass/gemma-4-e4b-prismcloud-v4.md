# flintglass/Gemma-4-E4B-PrismCloud-v4

## Resumen

Gemma-4-E4B-PrismCloud-v4 es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base google/gemma-4-e4b-it. Su objetivo es especializar un modelo de tamano "Edge" (4.5B efectivos segun la model card) en 15 dominios de infraestructura cloud, DevOps, infraestructura como codigo (IaC), CI/CD y politicas: GitHub Actions, Kubernetes, Helm v3, Dockerfiles, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL, OPA Rego v1, PromQL, NGINX, AWS CloudFormation, Docker Compose v2, Ansible Playbooks y GitLab CI.

El entrenamiento se realizo sobre 22.500 tareas sinteticas verificadas por ejecucion, procedentes de 15 corpus publicados por el mismo autor bajo licencia Apache-2.0. La propuesta es disponer de un unico modelo local que cubra todo el stack de plataforma sin depender de APIs externas, con pesos derivados de un modelo base Gemma-4 y licencia Apache-2.0.

La relevancia actual radica en que la model card reporta una mejora de 43,46 puntos porcentuales en la macro media de 15 dominios (de 43,67% a 87,13% en All-Pass@1 sobre 1.500 tareas held-out), lo que situa a un modelo de 4,5B efectivos por encima de modelos frontera zero-shot en varios de los dominios evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-e4b-it) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (repo de 0,6 GB; el modelo base se describe como "E4B Edge (4.5B Effective)") |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo principal; existe una version GGUF publicada (flintglass/Gemma-4-E4B-PrismCloud-v4-GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repo derivado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (library_name: peft) montado sobre google/gemma-4-e4b-it. La model card no detalla la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones), por lo que no se dispone de informacion adicional sobre innovaciones como atencion lineal o decodificacion especulativa.

El entrenamiento se realizo exclusivamente sobre datos sinteticos generados por el autor, repartidos en 15 corpus independientes (PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus, PrismOPA-Hard-Corpus y PrismHelm-Hard-Corpus), con un total de 22.500 tareas verificadas por ejecucion (tag "execution-verified") y particiones train/validation/hard_test estrictamente disjuntas. La model card no indica si se aplico RLHF, DPO u otra fase de alineamiento posterior.

## Capacidades

- Generacion de configuracion de infraestructura como codigo en 15 lenguajes y formatos: GitHub Actions, Kubernetes (multi-documento YAML), Helm v3, Dockerfiles multi-stage, Terraform HCL2 (AWS/GCP/Azure), Proto3 + gRPC, PostgreSQL 16/17 con Row Level Security, Google CEL, OPA Rego v1, PromQL, NGINX, AWS CloudFormation, Docker Compose v2, Ansible Playbooks y GitLab CI.
- Generacion de manifiestos y plantillas con validacion por compilador o parser (cfn-lint, protoc, promql-parser, ansible-core, esquemas Draft-07/Draft 2020-12, AST de NGINX, OPA v1.0.1, Helm v3.16.4).
- Razonamiento multi-paso orientado a tareas de configuracion, segun los benchmarks publicados (tareas de 12 casos en CEL y OPA Rego).
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta modo de razonamiento explicito ni etiquetas think en la model card.
- No se documenta capacidad de vision ni audio en la model card.

## Casos de uso

- Generacion de pipelines de CI/CD: el modelo puede producir ficheros de GitHub Actions y GitLab CI completos, validados contra los esquemas correspondientes, para integrarlos en repositorios con revision humana previa a merge.
- Provision de infraestructura en cloud: generacion de plantillas Terraform HCL2 y AWS CloudFormation para entornos de staging, con la ventaja de que la model card reporta 100% de acierto en CloudFormation y 64% en Terraform sobre el conjunto hard_test.
- Despliegue de aplicaciones en Kubernetes: redaccion de manifiestos multi-documento YAML y charts de Helm v3 con multiples entornos, aprovechando el 100% reportado en Kubernetes y el 82% en Helm.
- Definicion de politicas de seguridad: generacion de reglas OPA Rego v1 y expresiones Google CEL para control de acceso y validacion de configuraciones, con validacion previa mediante opa test o compiladores de CEL.
- Observabilidad y SRE: redaccion de consultas PromQL y configuraciones de NGINX para alertas y enrutado, con la mejora reportada de +56 puntos en PromQL y +14 en NGINX respecto al modelo base.
- Gestion de bases de datos: generacion de esquemas PostgreSQL 16/17 con politicas de Row Level Security y consultas validadas con libpg_query, util para migraciones asistidas.
- Automatizacion de configuracion: creacion de playbooks de Ansible y ficheros docker-compose v2 para aprovisionamiento de entornos de desarrollo, con 100% reportado en ambos dominios.
- Definicion de APIs: generacion de ficheros Proto3 y stubs gRPC para servicios internos, con la mejora mas destacada del modelo (+77 puntos respecto al base).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.500 tareas held-out hard_test (100 por dominio):

| Dominio | Base gemma-4-e4b-it | PrismCloud-v4 | Ganancia | Mejor modelo frontera zero-shot (n=500) |
|---|---:|---:|---:|---|
| GitHub Actions | 57,00% | 84,00% | +27,00 pts | - |
| Kubernetes | 84,00% | 100,00% | +16,00 pts | - |
| Dockerfiles | 95,00% | 93,00% | -2,00 pts | - |
| Terraform HCL2 | 41,00% | 64,00% | +23,00 pts | GPT-OSS-120B (87,60%) |
| Proto3 + gRPC | 7,00% | 84,00% | +77,00 pts | DeepSeek-V3.2 (86,60%) |
| PostgreSQL + RLS | 100,00% | 94,00% | -6,00 pts | Gemma-4-31B-IT (99,80%) |
| Google CEL | 35,00% | 81,00% | +46,00 pts | Qwen3.8-27B (90,00%) |
| PromQL | 20,00% | 76,00% | +56,00 pts | Gemma-4-31B-IT (68,00%) |
| NGINX | 67,00% | 81,00% | +14,00 pts | Qwen3.8-27B (89,20%) |
| CloudFormation | 0,00% | 100,00% | +100,00 pts | DeepSeek-V3.2 (49,60%) |
| Docker Compose | 78,00% | 100,00% | +22,00 pts | DeepSeek-V3.2 (100,00%) |
| Ansible | 16,00% | 100,00% | +84,00 pts | Gemma-4-31B-IT (77,60%) |
| GitLab CI | 54,00% | 100,00% | +46,00 pts | DeepSeek-V3.2 (88,20%) |
| OPA Rego v1 | 0,00% | 68,00% | +68,00 pts | Gemma-4-31B-IT (50,60%) |
| Helm v3 | 1,00% | 82,00% | +81,00 pts | Qwen3.6-35B-A3B (57,80%) |
| Macro media 15 dominios | 43,67% | 87,13% | +43,46 pts | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base se describe como "4.5B Effective", lo que sugiere un consumo en el rango de 8-12 GB en cuantizacion de 16 bits y aproximadamente 4-6 GB en cuantizacion de 4 bits, aunque estas cifras no aparecen en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la model card; el tamano del repo (0,6 GB) corresponde unicamente al adaptador, por lo que es necesario descargar el modelo base para la inferencia.
- Opciones de despliegue: el autor publica una version GGUF en flintglass/Gemma-4-E4B-PrismCloud-v4-GGUF, orientada a Ollama, llama.cpp y LM Studio. El adaptador PEFT puede cargarse con bibliotecas compatibles con peft y transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominios cloud | Licencia |
|---|---|---|---|---|
| Gemma-4-E4B-PrismCloud-v4 | 4.5B efectivos (base) + LoRA | No disponible | 87,13% macro en 15 dominios | Apache-2.0 |
| google/gemma-4-e4b-it (base) | 4.5B efectivos | No disponible | 43,67% macro en los mismos 15 dominios | Gemma (no confirmado) |
| GPT-OSS-120B | 120B (no confirmado) | No disponible | 87,60% en Terraform (zero-shot) | No disponible |
| DeepSeek-V3.2 | No disponible | No disponible | 86,60% en Proto3; 49,60% en CloudFormation | No disponible |
| Qwen3.8-27B | 27B (no confirmado) | No disponible | 90,00% en CEL; 89,20% en NGINX | No disponible |
| Gemma-4-31B-IT | 31B (no confirmado) | No disponible | 99,80% en PostgreSQL; 50,60% en OPA | No disponible |

Los datos de modelos frontera proceden de la propia model card y corresponden a evaluaciones zero-shot sobre 500 tareas, no directamente comparables con las 1.500 tareas del conjunto hard_test.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: los datos proceden de 15 corpus generados por el autor, lo que puede introducir sesgos hacia patrones sinteticos y no cubrir configuraciones reales de produccion.
- Idioma: solo ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Dominios acotados: el adaptador esta especializado en 15 dominios concretos; fuera de ellos el comportamiento es el del modelo base sin especializar.
- Riesgo de alucinacion en configuraciones: la model card recomienda validar las salidas en staging/CI antes de desplegar en produccion, lo que implica que no se garantiza correccion en todos los casos.
- Regresiones documentadas: el modelo empeora respecto al base en Dockerfiles (-2 puntos) y PostgreSQL (-6 puntos), por lo que no es adecuado para esos dominios sin evaluacion adicional.
- Cobertura desigual: OPA Rego v1 (68%) y Terraform HCL2 (64%) son los dominios con menor rendimiento absoluto, por debajo de los modelos frontera comparados.
- Licencia: Apache-2.0 para el adaptador, pero el uso comercial del modelo base google/gemma-4-e4b-it depende de los terminos de Google, no verificados en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud-v4
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud-v4-GGUF
- Modelo base: google/gemma-4-e4b-it (no se ha proporcionado URL directa)
- Corpus de entrenamiento (referenciados en tags): flintglass/PrismGHA-Hard-Corpus, flintglass/PrismK8s-Hard-Corpus, flintglass/PrismDocker-Hard-Corpus, flintglass/PrismTerraform-Hard-Corpus, flintglass/PrismProto-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus, flintglass/PrismCEL-Hard-Corpus, flintglass/PrismPromQL-Hard-Corpus, flintglass/PrismNginx-Hard-Corpus, flintglass/PrismCFN-Hard-Corpus, flintglass/PrismCompose-Hard-Corpus, flintglass/PrismAnsible-Hard-Corpus, flintglass/PrismGitLabCI-Hard-Corpus, flintglass/PrismOPA-Hard-Corpus, flintglass/PrismHelm-Hard-Corpus (no se han proporcionado URLs directas)
