# flintglass/Gemma-4-26B-A4B-PrismDev-v2-GGUF

## Resumen
Gemma-4-26B-A4B-PrismDev-v2-GGUF es la cuantizacion GGUF en formato Q4_K_M del ajuste fino flintglass/Gemma-4-26B-A4B-PrismDev-v2, publicado por el usuario flintglass y construido sobre el modelo base google/gemma-4-26b-a4b-it. Su proposito es especializar un modelo de arquitectura Mixture-of-Experts de aproximadamente 25.233 millones de parametros en generacion de codigo y configuracion para 19 dominios de DevOps, cloud-native y compiladores, que abarcan desde Kubernetes, Helm, Terraform o CloudFormation hasta Rego, PromQL, CEL, Go, Rust, TypeScript y FastAPI.

La relevancia de este artefacto es doble. Por un lado, agrupa en un unico modelo local capacidades que normalmente se dispersan entre varios modelos especializados; por otro, ofrece pesos GGUF cuantizados a 4 bits para ejecucion en Ollama, llama.cpp y LM Studio. La model card reporta una mejora de 38,60 puntos en la media macro de 19 dominios verificada contra ejecucion (44,47 % en el base frente a 83,07 % del ajustado, n=1.140), lo que incluye aumentos muy pronunciados en dominios como CloudFormation, Nginx, Helm o PromQL, aunque tambien regresiones en Docker, Go y sobre todo Rust.

El modelo es monoingles (language: en), con licencia Apache-2.0 y publicado el 24 de diciembre de 2026.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre A4B sugiere Mixture-of-Experts con 4B activos, no confirmado en la model card) |
| Parametros totales | 25.233.142.046 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna ni la composicion del preentrenamiento del modelo base. Por el identificador `26B-A4B` y por la referencia a `google/gemma-4-26b-a4b-it`, cabe esperar un modelo de tipo Mixture-of-Experts con unos 26B parametros totales y ~4B activos por token, pero la informacion proporcionada no lo confirma explicitamente. El tamaño del repositorio es de 16,8 GB, coherente con una cuantizacion Q4_K_M de un modelo de 25,2B parametros.

El ajuste fino de PrismDev-v2 se apoya en 19 corpus propios (`PrismGHA-Hard-Corpus`, `PrismK8s-Hard-Corpus`, `PrismDocker-Hard-Corpus`, `PrismTerraform-Hard-Corpus`, `PrismProto-Hard-Corpus`, `PrismPostgres-Hard-Corpus`, `PrismCEL-Hard-Corpus`, `PrismPromQL-Hard-Corpus`, `PrismNginx-Hard-Corpus`, `PrismCFN-Hard-Corpus`, `PrismCompose-Hard-Corpus`, `PrismAnsible-Hard-Corpus`, `PrismGitLabCI-Hard-Corpus`, `PrismOPA-Hard-Corpus`, `PrismHelm-Hard-Corpus`, `PrismGo-Hard-Corpus`, `PrismRust-Hard-Corpus`, `PrismTS-Hard-Corpus`, `PrismFastAPI-Hard-Corpus`) y sigue un esquema de validacion por ejecucion con compiladores reales: `go vet` y `go test -race`, `rustc -D warnings` con `forbid(unsafe)`, `tsc --strict` con Node 22, `protoc`, `cfn-lint`, `promql-parser`, el parser de NGINX, OPA Rego v1, Helm 3.16.4, FastAPI TestClient, libpg_query PG17, esquema GitLab Draft-07, Compose Spec Draft 2020-12, etc. No hay datos publicados sobre numero de tokens de entrenamiento, uso de RLHF o DPO ni sobre tecnicas de decodificacion especulativa.

## Capacidades
- Generacion de manifiestos y ficheros de infraestructura como codigo para 19 dominios: GitHub Actions, GitLab CI, Kubernetes, Helm, Docker/Compose, Terraform, CloudFormation, Ansible y NGINX.
- Generacion de politicas: Rego (OPA v1.0.1), CEL (Google Common Expression Language) y reglas de seguridad de Postgres (RLS).
- Definiciones de interfaz y contratos: Proto3/gRPC y FastAPI con Pydantic v2.
- Codigo en Go 1.23.4, Rust 1.84.0 y TypeScript 5.7.2, con validacion de ejecucion mediante `go vet`, `rustc -D warnings` y `tsc --strict`.
- Consultas y expresiones PromQL sobre modelos tipo TSDB.
- Capacidad conversacional declarada en los tags (`conversational`), con etiqueta `endpoints_compatible`.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte multimodal (vision, audio): no disponible; el modelo parece ser solo de texto.
- Capacidades multilingues: no disponibles; declarado solo `en`.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso
- Revision de pipelines de CI/CD: usar el modelo para reescribir o auditar workflows de GitHub Actions y `.gitlab-ci.yml` con validacion contra esquema Draft-07 y DAG, el punto donde la model card reporta 100 % All-Pass@1 en ambas categorias.
- Generacion de manifiestos de Kubernetes y Helm charts multi-entorno: el modelo puede producir YAML multi-documento y charts de Helm v3.16.4 con tres entornos, dominios donde parte de 8,33 % en Helm y 28,33 % en K8s y llega a 85 % y 100 % respectivamente.
- Definicion de infraestructura en Terraform o CloudFormation: util para equipos que quieren borradores razonables de HCL2 y plantillas cfn-lint validas antes de pasar a revision humana; en CloudFormation pasa de 6,67 % a 100 %.
- Generacion de politicas de autorizacion: crear expresiones Rego, CEL o reglas RLS de Postgres en flujos de policy-as-code, aprovechando que OPA pasa de 15 % a 75 % y CEL de 50 % a 91,67 %.
- Redaccion de Dockerfiles multi-stage y ficheros de docker-compose: aunque la model card reporta una regresion (`-11,67` puntos), sigue obteniendo 83,33 % en Dockerfile y 98,33 % en Compose, por lo que puede asistir en la generacion inicial de plantillas.
- Implementacion de handlers FastAPI con Pydantic v2: con 91,67 % All-Pass@1 frente a 61,67 % del base, es util para generar endpoints, modelos y tests basicos con `TestClient`.
- Consultas PromQL para dashboards y alerts: pasar de 11,67 % a 81,67 % permite generar expresiones PromQL sin salir del modelo local, algo util en entornos con datos sensibles de metricas.
- Prototipado de servicios gRPC: el modelo produce definiciones Proto3 y stubs de servicio, con 93,33 % All-Pass@1 frente a 33,33 % del base.
- Despliegue en estaciones de desarrollo o CI sin acceso a la nube: el formato GGUF permite tiradas en llama.cpp o Ollama, adecuado para pipelines que no pueden enviar codigo a APIs externas.

## Benchmarks y rendimiento
Los resultados publicados corresponden a la verificacion `n=1.140` (60 por dominio) mediante compiladores reales sobre el BF16 fusionado antes de cuantizar a Q4_K_M. La columna "top frontier zero-shot" proviene de un conjunto separado (`n=500`) para modelos de terceros.

| Dominio (compilador de verificacion) | Base (gemma-4-26b-a4b-it) | PrismDev-v2 | Mejora | Mejor zero-shot reportado |
|---|---:|---:|---:|---:|
| PrismGHA (GitHub Actions CI/CD) | 45,00 % | 90,00 % | +45,00 pts | - |
| PrismK8s (Kubernetes multi-doc YAML) | 28,33 % | 100,00 % | +71,67 pts | - |
| PrismDocker (Dockerfiles multi-stage) | 95,00 % | 83,33 % | -11,67 pts | - |
| PrismTerraform (HCL2 AWS/GCP/Azure) | 51,67 % | 70,00 % | +18,33 pts | GPT-OSS-120B 87,60 % |
| PrismProto (protoc Proto3 + gRPC) | 33,33 % | 93,33 % | +60,00 pts | DeepSeek-V3.2 86,60 % |
| PrismPostgres (libpg_query PG17 + RLS) | 100,00 % | 100,00 % | +0,00 pts | Gemma-4-31B-IT 99,80 % |
| PrismCEL (Google CEL, 12 casos) | 50,00 % | 91,67 % | +41,67 pts | Qwen3.8-27B 90,00 % |
| PrismPromQL (promql-parser + TSDB) | 11,67 % | 81,67 % | +70,00 pts | Gemma-4-31B-IT 68,00 % |
| PrismNginx (crossplane AST) | 5,00 % | 93,33 % | +88,33 pts | Qwen3.8-27B 89,20 % |
| PrismCFN (cfn-lint) | 6,67 % | 100,00 % | +93,33 pts | DeepSeek-V3.2 49,60 % |
| PrismCompose (Compose Spec Draft 2020-12) | 58,33 % | 98,33 % | +40,00 pts | DeepSeek-V3.2 100,00 % |
| PrismAnsible (ansible-core) | 63,33 % | 90,00 % | +26,67 pts | Gemma-4-31B-IT 77,60 % |
| PrismGitLabCI (Draft-07 + DAG) | 60,00 % | 100,00 % | +40,00 pts | DeepSeek-V3.2 88,20 % |
| PrismOPA (OPA v1.0.1, Rego v1) | 15,00 % | 75,00 % | +60,00 pts | Gemma-4-31B-IT 50,60 % |
| PrismHelm (Helm v3.16.4, 3 entornos) | 8,33 % | 85,00 % | +76,67 pts | Qwen3.6-35B-A3B 57,80 % |
| PrismGo (go vet + go test -race) | 80,00 % | 73,33 % | -6,67 pts | GPT-OSS-120B 80,40 % |
| PrismRust (rustc -D warnings + forbid(unsafe)) | 40,00 % | 3,33 % | -36,67 pts | - |
| PrismTS (tsc --strict + Node 22) | 31,67 % | 58,33 % | +26,66 pts | Gemma-4-31B-IT 59,20 % |
| PrismFastAPI (TestClient + Pydantic v2) | 61,67 % | 91,67 % | +30,00 pts | Qwen3.8-27B 61,40 % |
| **Media macro 19 dominios** | **44,47 %** | **83,07 %** | **+38,60 pts** | - |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware
- Tamaño del repo: 16,8 GB (Q4_K_M de 25,2B parametros). Como estimacion orientativa (no publicada por el autor), los pesos Q4_K_M ocupan aproximadamente 14–16 GB en disco y requieren alrededor de 15–18 GB de VRAM si se carga completa en GPU con overhead de contexto, o ~10–12 GB en GPU con offload parcial a CPU en llama.cpp.
- GPU recomendadas: no disponibles en la informacion. Por tamaño, cabria en A100 40/80 GB, H100, L40S, RTX A6000 (48 GB) y RTX 3090/4090 (24 GB) con la carga completa; en GPUs de 16 GB (RTX 4080, A4000) solo con offload parcial.
- Cabe en consumer GPU: si, en RTX 4090/3090 (24 GB) con la cuantizacion Q4_K_M y en GPUs de 16 GB con "partial offload" a CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismDev-v2-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ... -hff Gemma-4-26B-A4B-PrismDev-v2-Q4_K_M.gguf`), LM Studio. No hay soporte declarado para vLLM ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
La informacion proporcionada incluye cifras zero-shot de modelos de terceros sobre un subconjunto (`n=500`) de dominios, que se pueden comparar parcialmente con PrismDev-v2:

| Modelo | Parametros | Licencia | Categoria | Rendimiento en dominios clave |
|---|---|---|---|---|
| PrismDev-v2 (este modelo) | 25,2B (activos no disponibles) | Apache-2.0 | AE especializado DevOps/IaC | GHA 90 %, K8s 100 %, Helm 85 %, CFN 100 %, OPA 75 %, Rust 3,33 % |
| google/gemma-4-26b-a4b-it | 25,2B (activos no disponibles) | no disponible | Base general | GHA 45 %, K8s 28,33 %, Helm 8,33 %, CFN 6,67 %, OPA 15 %, Rust 40 % |
| Gemma-4-31B-IT | 31B | no disponible | Generalista | Terraform 87,6 %? no; datos reportados: Postgres 99,8 %, PromQL 68 %, Ansible 77,6 %, OPA 50,6 %, TS 59,2 % |
| GPT-OSS-120B | 120B | no disponible | Generalista grande | Terraform 87,6 %, Go 80,4 % |
| DeepSeek-V3.2 | no disponible | no disponible | Generalista | Proto 86,6 %, CFN 49,6 %, Compose 100 %, GitLab 88,2 % |
| Qwen3.8-27B | 27B | no disponible | Generalista | CEL 90 %, Nginx 89,2 %, FastAPI 61,4 % |

Nota: las cifras zero-shot de los modelos de terceros provienen del conjunto `n=500`, no del test de los 19 dominios con compilador propio; la comparacion directa es, por tanto, aproximada.

## Limitaciones y advertencias
- Regresion en Rust muy pronunciada: `-36,67` puntos frente al base (de 40 % a 3,33 %); no usar PrismDev-v2 para codigo Rust en produccion sin revision manual exhaustiva.
- Regresiones pequenas en Docker (`-11,67`) y Go (`-6,67`): validar siempre la salida contra los compiladores correspondientes.
- Dominio muy estrecho: el modelo solo se ha ajustado en ingles y en 19 categorias de DevOps/IaC/compiladores; rendimiento en tareas generales (matematicas, redaccion, razonamiento abierto) no esta evaluado.
- Cuantizacion Q4_K_M: la model card reporta los resultados sobre el BF16 fusionado antes de cuantizar; no se publican metricas del GGUF Q4_K_M real tras la cuantizacion, por lo que puede haber una caida adicional en la calidad.
- Riesgo de alucinacion en configuraciones: aunque los dominios se validan con compiladores, la salida puede ser sintacticamente valida pero semanticamente incorrecta (por ejemplo, politicas permisivas o configuraciones de red abiertas); se requiere revision humana.
- Restricciones de licencia: Apache-2.0 en el ajuste; no hay advertencias adicionales en la informacion, aunque el modelo base google/gemma-4-26b-a4b-it tiene su propia licencia que no se describe en la model card.
- Contexto e idiomas: longitud de contexto no disponible; no hay soporte declarado para castellano ni otros idiomas.
- Modelo sin senales de adopcion: 0 descargas y 0 likes en el momento de la consulta; no existe evidencia comunitaria de calidad en produccion.
- Tags `endpoints_compatible` y `conversational`: no se detalla formato de prompt ni plantilla de chat; hay que verificarla en los archivos del repo antes de integrarla.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDev-v2-GGUF
- Modelo base (ajustado): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDev-v2
- Corpus de entrenamiento (19 datasets `flintglass/Prism*-Hard-Corpus`), accesibles desde el perfil del autor: https://huggingface.co/flintglass
- Modelo base original citado en la model card: google/gemma-4-26b-a4b-it (referencia textual, sin URL en la informacion disponible)
- No hay papers, blogs, repos adicionales ni demos en la informacion proporcionada.
