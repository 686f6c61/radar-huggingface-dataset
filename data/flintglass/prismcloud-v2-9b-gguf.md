# flintglass/PrismCloud-v2-9B-GGUF

## Resumen

PrismCloud-v2-9B-GGUF es la cuantizacion GGUF en formato Q4_K_M del modelo flintglass/PrismCloud-v2-9B, un modelo de 9B parametros (8.953.803.264 pesos completos) especializado en dominios de DevOps, cloud-native e infraestructura como codigo. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0. El modelo base esta construido sobre Qwen/Qwen3.5-9B y ha sido ajustado con 12 corpus especificos de dominio (Kubernetes, Terraform, Docker, CloudFormation, Ansible, GitHub Actions, protobuf, PostgreSQL, CEL, PromQL, NGINX y Docker Compose), con verificacion ejecutable de las salidas.

Su relevancia radica en que concentra en un unico modelo local de 9B el rendimiento en 12 compiladores de configuracion y politica que normalmente requieren modelos frontera mucho mayores. Segun la model card, la macro media de acierto en los 12 dominios pasa del 54,67% del modelo base al 93,40% tras el ajuste, con mejoras especialmente pronunciadas en Ansible (+100 puntos), CloudFormation (+96 puntos) y protobuf (+82,4 puntos). El formato GGUF Q4_K_M permite ejecutarlo con Ollama, llama.cpp o LM Studio en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.5-9B mas alla de su naturaleza transformer, ni el numero de tokens de entrenamiento ni la composicion completa del dataset. Lo que si se documenta es el proceso de ajuste: el modelo parte de Qwen/Qwen3.5-9B y se entrena sobre 12 corpus especificos de dominio alojados en Hugging Face (PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus y PrismAnsible-Hard-Corpus).

La innovacion destacable es la verificacion ejecutable ("execution-verified"): las salidas se validan con compiladores reales por dominio, entre ellos protoc para Proto3/gRPC, libpg_query para PostgreSQL 17, el parser promql-parser en Rust, el AST crossplane de NGINX Inc., cfn-lint de AWS Labs, ansible-core de Red Hat, la especificacion Compose Draft 2020-12 y el compilador de Google CEL. La cuantizacion Q4_K_M se aplica sobre el modelo fusionado en BF16. No se menciona el uso de RLHF ni DPO en la informacion proporcionada.

## Capacidades

- Generacion de configuracion y codigo de infraestructura en 12 dominios: Kubernetes (YAML multi-documento), Terraform (HCL2 para AWS/GCP/Azure), Dockerfiles multi-stage, CloudFormation, Ansible, Docker Compose, GitHub Actions, protobuf Proto3/gRPC, PostgreSQL (incluido RLS), Google CEL, PromQL y NGINX.
- Salidas verificables mediante compiladores reales por dominio (validacion ejecutable).
- Generacion de texto conversacional en ingles.
- Capacidad de razonamiento y resolucion de tareas de configuracion complejas, con mejoras notables frente al modelo base en dominios con poca cobertura previa (Ansible, CloudFormation, protobuf).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun los metadatos del Hub.

## Casos de uso

- Generacion de manifiestos de Kubernetes: el modelo produce YAML multi-documento con un 98,40% de acierto verificado en el corpus PrismK8s, adecuado para pipelines que generan o revisan despliegues, servicios e ingress antes de aplicarlos en el cluster.
- Provision de infraestructura en Terraform: con un 85,60% de acierto en HCL2 para AWS/GCP/Azure, puede asistir en la escritura de modulos y recursos, reduciendo errores de sintaxis y de referencia entre proveedores.
- Automatizacion de playbooks de Ansible: el salto del 0% al 100% en el corpus PrismAnsible lo hace util para generar tareas y roles verificables con ansible-core antes de ejecutarlos en produccion.
- Definicion de pipelines de CI/CD en GitHub Actions: con un 88% de acierto en PrismGHA, puede redactar workflows con jobs, matrices y condiciones, integrandose en revisiones automatizadas de repositorios.
- Diseno de esquemas y politicas en PostgreSQL: con un 96% en PrismPostgres (libpg_query PG17 + RLS), resulta adecuado para generar DDL, consultas y politicas de seguridad a nivel de fila verificables.
- Politicas y consultas de observabilidad: con un 86,40% en CEL y un 78,40% en PromQL, puede asistir en la redaccion de reglas de alerta y consultas de metricas para sistemas de monitorizacion.
- Configuracion de proxies y balanceadores NGINX: con un 100% en el corpus PrismNginx (AST crossplane), puede generar bloques de servidor, upstreams y reglas de reescritura validables.
- Definicion de APIs con protobuf y gRPC: con un 89,60% en PrismProto, puede generar ficheros .proto y stubs verificables con protoc.

## Benchmarks y rendimiento

Resultados publicados en la model card (n = 1.500, modelo BF16 fusionado antes de la cuantizacion Q4_K_M):

| Dominio (n=125 cada uno) | Base Qwen/Qwen3.5-9B | PrismCloud-v2-9B | Ganancia | Mejor modelo frontera zero-shot (n=500) |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 68,00% | 88,00% | +20,00 pts | no disponible |
| PrismK8s (Kubernetes) | 84,80% | 98,40% | +13,60 pts | no disponible |
| PrismDocker (Dockerfiles) | 96,00% | 98,40% | +2,40 pts | no disponible |
| PrismTerraform (HCL2) | 63,20% | 85,60% | +22,40 pts | GPT-OSS-120B (87,60%) |
| PrismProto (Proto3 + gRPC) | 7,20% | 89,60% | +82,40 pts | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (PG17 + RLS) | 64,00% | 96,00% | +32,00 pts | Gemma-4-31B-IT (99,80%) |
| PrismCEL (Google CEL) | 58,40% | 86,40% | +28,00 pts | Qwen3.8-27B (90,00%) |
| PrismPromQL (promql-parser) | 26,40% | 78,40% | +52,00 pts | Gemma-4-31B-IT (68,00%) |
| PrismNginx (crossplane AST) | 97,60% | 100,00% | +2,40 pts | Qwen3.8-27B (89,20%) |
| PrismCFN (cfn-lint) | 4,00% | 100,00% | +96,00 pts | DeepSeek-V3.2 (49,60%) |
| PrismCompose (Compose Spec) | 86,40% | 100,00% | +13,60 pts | DeepSeek-V3.2 (100,00%) |
| PrismAnsible (ansible-core) | 0,00% | 100,00% | +100,00 pts | Gemma-4-31B-IT (77,60%) |
| Macro media 12 dominios | 54,67% | 93,40% | +38,73 pts | — |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa 5,7 GB, por lo que se necesita aproximadamente 6-7 GB de VRAM o memoria unificada para cargar los pesos, mas el espacio de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090; tambien A100, H100 o L40S para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama (comando `ollama run hf.co/flintglass/PrismCloud-v2-9B-GGUF:Q4_K_M`), llama.cpp (`llama-cli`), LM Studio. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en los 12 dominios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCloud-v2-9B-GGUF | 8,95B | no disponible | Macro 93,40% (verificado) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Macro 54,67% | no disponible | HF |
| GPT-OSS-120B | 120B (MoE) | no disponible | Mejor en Terraform (87,60%) | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | Mejor en Proto (86,60%), CFN (49,60%), Compose (100%) | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | Mejor en Postgres (99,80%), PromQL (68,00%), Ansible (77,60%) | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | Mejor en CEL (90,00%), Nginx (89,20%) | no disponible | no disponible |

Los modelos frontera comparados son de 27B a 120B parametros, por lo que PrismCloud-v2-9B ofrece un rendimiento competitivo o superior en varios dominios con una fraccion de los parametros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: aunque las salidas se verifican con compiladores por dominio, la verificacion no garantiza correccion semantica; en dominios con menor acierto (PromQL 78,40%, Terraform 85,60%, CEL 86,40%, GitHub Actions 88%) puede generar configuraciones sintacticamente validas pero funcionalmente incorrectas.
- Limitaciones de idioma: solo ingles segun los metadatos; no se garantiza calidad en castellano.
- Longitud de contexto: no disponible, lo que limita la planificacion de tareas con ficheros de configuracion extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-9B.
- Caveat para produccion: el modelo esta orientado exclusivamente a dominios DevOps/cloud; su rendimiento en tareas generales de conversacion o codigo fuera de esos 12 dominios no esta documentado y probablemente sea inferior al de modelos generalistas del mismo tamano.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al BF16; los benchmarks publicados son del modelo BF16 fusionado, no del GGUF cuantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismCloud-v2-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCloud-v2-9B
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCompose-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus
