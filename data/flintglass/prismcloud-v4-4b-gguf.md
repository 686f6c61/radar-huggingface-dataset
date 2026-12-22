# flintglass/PrismCloud-v4-4B-GGUF

## Resumen

PrismCloud-v4-4B-GGUF es la cuantizacion Q4_K_M en formato GGUF de PrismCloud-v4-4B, un modelo de lenguaje de 4.205.751.296 parametros desarrollado por flintglass y especializado en generacion y validacion de artefactos de infraestructura cloud-native. El modelo se presenta como un compilador unificado para 15 dominios DevOps (Kubernetes, Helm, Terraform, CloudFormation, Docker, Docker Compose, Ansible, GitHub Actions, GitLab CI, OPA/Rego, protobuf, PostgreSQL, CEL, PromQL y NGINX) y esta pensado para ejecutarse en local con Ollama, llama.cpp o LM Studio.

La propuesta diferencial es el entrenamiento "execution-verified": cada salida se valida contra el compilador o parser real del dominio (por ejemplo, `protoc` para Proto3, `cfn-lint` para CloudFormation, `ansible-core` para playbooks o el parser de PromQL en Rust), lo que segun el autor eleva la tasa de acierto agregada del 30,07 % al 89,07 % en una evaluacion de 1.500 casos. El modelo base es Qwen/Qwen3.5-4B y la cuantizacion se realizo sobre el merge en BF16, con licencia Apache-2.0 y soporte unicamente de ingles.

Su relevancia actual reside en la combinacion de tamano reducido (4,2 mil millones de parametros), licencia permisiva y verificacion automatizada contra herramientas reales, lo que lo hace apto para pipelines de CI/CD y entornos air-gapped donde no se puede depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B; detalles de capas y atencion no disponibles) |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama / LM Studio) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3.5-4B, un transformer decoder-only de 4,2 mil millones de parametros. La model card no detalla el numero de capas, dimensiones ocultas ni mecanismos de atencion especificos, por lo que esos datos figuran como no disponibles. La cuantizacion Q4_K_M se aplico sobre el modelo mergeado en BF16, lo que segun el autor preserva el comportamiento del modelo original antes de comprimir los pesos.

El entrenamiento se realizo sobre 15 corpus propios etiquetados como "Hard-Corpus": PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI, PrismOPA y PrismHelm. La innovacion tecnica destacada es la verificacion por ejecucion ("execution-verified"): cada ejemplo se valida contra el compilador, linter o parser real del dominio antes de aceptarse, lo que reduce el ruido de etiquetas en tareas donde la correccion sintactica y semantica es binaria. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de manifiestos de Kubernetes multi-documento en YAML, con validacion estructural.
- Generacion de charts de Helm v3 (multi-entorno) y politicas OPA Rego v1.
- Generacion de infraestructura como codigo en Terraform HCL2 (AWS, GCP, Azure) y CloudFormation.
- Generacion de Dockerfiles multi-stage y ficheros docker-compose.
- Generacion de playbooks de Ansible (ansible-core) y pipelines de GitHub Actions y GitLab CI.
- Generacion de esquemas protobuf Proto3 y definiciones gRPC.
- Generacion de consultas SQL para PostgreSQL 17 con row-level security (RLS).
- Generacion de expresiones CEL (Google Common Expression Language) y consultas PromQL.
- Generacion de configuraciones de NGINX.
- Verificacion implicita de sintaxis y semantica de los artefactos generados, alineada con los compiladores de cada dominio.
- Soporte conversacional (tag `conversational`) y compatibilidad con endpoints.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Generacion de manifiestos de Kubernetes en pipelines de despliegue: el modelo puede producir bundles YAML multi-documento que se validan con `kubectl apply --dry-run=server` antes de llegar al cluster, reduciendo errores de sintaxis y de referencias entre recursos.
- Revision de charts de Helm en pull requests: se integra como paso de CI que regenera o corrige `values.yaml` y plantillas para tres entornos, aprovechando la validacion contra Helm v3.16.4.
- Auditoria de politicas OPA/Rego: el modelo genera y corrige politicas Rego v1 que se evaluan contra el motor de OPA antes de fusionarse, util en equipos de plataforma con requisitos de cumplimiento.
- Migracion de infraestructura a Terraform: a partir de descripciones en lenguaje natural o de plantillas CloudFormation existentes, el modelo propone HCL2 equivalente para AWS, GCP o Azure, que se valida con `terraform validate`.
- Generacion de Dockerfiles multi-stage optimizados: en repositorios con imagenes base desactualizadas, el modelo reescribe el Dockerfile y el pipeline verifica que la build sea reproducible.
- Definicion de APIs gRPC: el modelo redacta ficheros `.proto` Proto3 que se compilan con `protoc` en el pipeline, evitando errores de numeracion de campos o de tipos.
- Redaccion de consultas PromQL para alertas SRE: el modelo produce expresiones que se validan contra `promql-parser` y se prueban contra un TSDB de staging.
- Generacion de migraciones y politicas RLS en PostgreSQL: el modelo escribe DDL y politicas de seguridad a nivel de fila que se verifican con `libpg_query` antes de aplicarse.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (n = 1.500, BF16 mergeado antes de Q4_K_M). La columna "Top frontier zero-shot" recoge el mejor resultado de modelos frontera en modo zero-shot sobre 500 casos, segun el autor.

| Dominio (n = 100 cada uno) | Base Qwen3.5-4B | PrismCloud-v4-4B | Ganancia | Mejor frontier zero-shot |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 64,00 % | 90,00 % | +26,00 pts | no disponible |
| PrismK8s (Kubernetes multi-doc YAML) | 16,00 % | 99,00 % | +83,00 pts | no disponible |
| PrismDocker (Dockerfiles multi-stage) | 84,00 % | 96,00 % | +12,00 pts | no disponible |
| PrismTerraform (HCL2 AWS/GCP/Azure) | 32,00 % | 72,00 % | +40,00 pts | GPT-OSS-120B (87,60 %) |
| PrismProto (protoc Proto3 + gRPC) | 10,00 % | 87,00 % | +77,00 pts | DeepSeek-V3.2 (86,60 %) |
| PrismPostgres (libpg_query PG17 + RLS) | 61,00 % | 92,00 % | +31,00 pts | Gemma-4-31B-IT (99,80 %) |
| PrismCEL (Google CEL, 12 casos) | 15,00 % | 88,00 % | +73,00 pts | Qwen3.8-27B (90,00 %) |
| PrismPromQL (promql-parser Rust + TSDB) | 20,00 % | 70,00 % | +50,00 pts | Gemma-4-31B-IT (68,00 %) |
| PrismNginx (crossplane AST) | 49,00 % | 100,00 % | +51,00 pts | Qwen3.8-27B (89,20 %) |
| PrismCFN (cfn-lint CloudFormation) | 0,00 % | 100,00 % | +100,00 pts | DeepSeek-V3.2 (49,60 %) |
| PrismCompose (Compose Spec Draft 2020-12) | 94,00 % | 84,00 % | -10,00 pts | DeepSeek-V3.2 (100,00 %) |
| PrismAnsible (ansible-core) | 6,00 % | 100,00 % | +94,00 pts | Gemma-4-31B-IT (77,60 %) |
| PrismGitLabCI (Draft-07 + DAG) | 0,00 % | 100,00 % | +100,00 pts | DeepSeek-V3.2 (88,20 %) |
| PrismOPA (OPA v1.0.1 Rego v1, 12 casos) | 0,00 % | 71,00 % | +71,00 pts | Gemma-4-31B-IT (50,60 %) |
| PrismHelm (Helm v3.16.4, 3 entornos) | 0,00 % | 87,00 % | +87,00 pts | Qwen3.6-35B-A3B (57,80 %) |
| **Macro promedio 15 dominios** | **30,07 %** | **89,07 %** | **+59,00 pts** | — |

Observacion: en PrismCompose el modelo pierde 10 puntos respecto a la base (94 % frente a 84 %), unico dominio con regresion. En PrismPromQL supera al mejor modelo frontera reportado (70 % frente a 68 %), y en PrismOPA tambien (71 % frente a 50,6 %).

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 2,7 GB de pesos, mas overhead de contexto y cache KV; con contexto moderado cabe en torno a 3,5-4,5 GB de VRAM.
- Cabe en GPUs de consumo: si, en tarjetas con 6-8 GB de VRAM o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). Tambien es viable en CPU con llama.cpp, aunque con mayor latencia.
- GPUs de datacenter recomendadas: A100, H100, L40S o L4 para servir en produccion con throughput alto; para una carga ligera, una T4 o una L4 son suficientes.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismCloud-v4-4B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI para esta cuantizacion.
- Latencia y throughput estimados: no disponibles. La model card no publica mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| PrismCloud-v4-4B-GGUF | 4,2 B | no disponible | 15 dominios DevOps/IaC/SRE | Apache-2.0 | Hugging Face, Ollama, llama.cpp |
| Qwen/Qwen3.5-4B (base) | 4 B | no disponible | Proposito general | Apache-2.0 (segun el autor) | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | Proposito general, fuerte en codigo | no disponible | no disponible |
| Gemma-4-31B-IT | 31 B | no disponible | Proposito general | no disponible | no disponible |
| Qwen3.8-27B | 27 B | no disponible | Proposito general | no disponible | no disponible |

La comparativa se limita a los modelos frontera que el autor emplea como referencia zero-shot en la model card. No se dispone de datos de contexto ni de licencias de esos modelos en la informacion proporcionada, y no se han identificado en la informacion disponible otros modelos de 4 B especificamente entrenados y verificados por ejecucion para el mismo conjunto de 15 dominios.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado unicamente en ingles, el modelo puede degradarse en otros idiomas.
- Riesgo de alucinacion: aunque el entrenamiento se verifica contra compiladores, el modelo puede generar artefactos sintacticamente validos pero semanticamente incorrectos (por ejemplo, politicas de seguridad permisivas o configuraciones de red abiertas). Se recomienda revision humana y validacion adicional en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada; el soporte multilingue es inexistente (solo `en`).
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; conviene revisar las obligaciones de la licencia del modelo base Qwen/Qwen3.5-4B.
- Caveats de produccion: el modelo no documenta soporte de tool calling ni de modo de razonamiento, lo que limita su uso en agentes que requieran function calling. La cuantizacion Q4_K_M introduce perdida de precision respecto al BF16 original, no cuantificada en la informacion disponible.
- La model card solo publica resultados de evaluacion del propio autor, sin replicacion independiente; la comparativa con modelos frontera usa un subconjunto de 500 casos y no detalla metodologia completa.
- El modelo se publico en diciembre de 2026 con 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismCloud-v4-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCloud-v4-4B
- Modelo base original declarado: https://huggingface.co/Qwen/Qwen3.5-4B
- Datasets de entrenamiento: https://huggingface.co/flintglass/PrismGHA-Hard-Corpus, https://huggingface.co/flintglass/PrismK8s-Hard-Corpus, https://huggingface.co/flintglass/PrismDocker-Hard-Corpus, https://huggingface.co/flintglass/PrismTerraform-Hard-Corpus, https://huggingface.co/flintglass/PrismProto-Hard-Corpus, https://huggingface.co/flintglass/PrismPostgres-Hard-Corpus, https://huggingface.co/flintglass/PrismCEL-Hard-Corpus, https://huggingface.co/flintglass/PrismPromQL-Hard-Corpus, https://huggingface.co/flintglass/PrismNginx-Hard-Corpus, https://huggingface.co/flintglass/PrismCFN-Hard-Corpus, https://huggingface.co/flintglass/PrismCompose-Hard-Corpus, https://huggingface.co/flintglass/PrismAnsible-Hard-Corpus, https://huggingface.co/flintglass/PrismGitLabCI-Hard-Corpus, https://huggingface.co/flintglass/PrismOPA-Hard-Corpus, https://huggingface.co/flintglass/PrismHelm-Hard-Corpus
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
