# flintglass/PrismCloud-4B-GGUF

## Resumen

PrismCloud-4B-GGUF es la cuantizacion Q4_K_M en formato GGUF de PrismCloud-4B, un modelo de lenguaje de 4.205.751.296 parametros desarrollado por flintglass. El modelo esta especializado en tareas de cloud-native, DevOps e infraestructura como codigo: GitHub Actions, Kubernetes, Dockerfiles multi-etapa, Terraform HCL2, Proto3 + gRPC, PostgreSQL con RLS, Google CEL y Prometheus PromQL. Su modelo base declarado es Qwen/Qwen3.5-4B, del que hereda la arquitectura transformer y sobre el que se ha realizado un ajuste especifico en esos ocho dominios.

La relevancia de esta ficha reside en que el autor publica resultados de verificacion "execution-verified" sobre 1.600 pruebas reales de compilacion y ejecucion (n=200 por dominio), reportando una mejora de la media macro de 38,25% a 88,31% (+50,06 puntos) respecto al modelo base. El modelo se distribuye bajo licencia Apache-2.0 y esta orientado a ejecucion local mediante llama.cpp u Ollama, lo que permite desplegarlo en entornos sin salida a la nube.

El repositorio ocupa 2,7 GB e incluye un unico archivo GGUF Q4_K_M. El idioma declarado es exclusivamente ingles (en) y la model card no documenta capacidades multimodales ni de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, segun la model card) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion Q4_K_M de PrismCloud-4B, que a su vez se presenta como un ajuste del modelo base Qwen/Qwen3.5-4B. La model card indica que el proceso de cuantizacion se aplico tras fusionar los pesos en BF16 ("BF16 merged before Q4_K_M"), es decir, el autor fusiono los adaptadores o pesos ajustados en precision BF16 y despues genero el GGUF cuantizado a Q4_K_M. No se documentan en la informacion disponible la arquitectura interna detallada (numero de capas, dimensiones de atencion, tipo de atencion), el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF, DPO u otras.

El entrenamiento o ajuste se realizo sobre ocho corpus propios del autor, uno por dominio: PrismGHA-Hard-Corpus (GitHub Actions), PrismK8s-Hard-Corpus (Kubernetes), PrismDocker-Hard-Corpus (Docker), PrismTerraform-Hard-Corpus (Terraform), PrismProto-Hard-Corpus (protobuf/gRPC), PrismPostgres-Hard-Corpus (PostgreSQL), PrismCEL-Hard-Corpus (Google CEL) y PrismPromQL-Hard-Corpus (Prometheus). La model card destaca el uso de verificacion por ejecucion ("execution-verified") con oraculos reales: compilador de protoc, parser de promql en Rust, libpg_query para PostgreSQL 17, etc. No se especifica en la informacion disponible el volumen de tokens, la composicion exacta de los datasets ni el metodo de optimizacion.

## Capacidades

- Generacion de configuracion de GitHub Actions (workflows CI/CD) con verificacion de sintaxis.
- Generacion de manifiestos YAML de Kubernetes multi-documento.
- Generacion de Dockerfiles multi-etapa, con enfasis en practicas de endurecimiento ("hardened").
- Generacion de Terraform HCL2 para AWS, GCP y Azure.
- Generacion de definiciones Proto3 y servicios gRPC.
- Generacion de consultas y esquemas PostgreSQL 16/17, incluyendo Row-Level Security (RLS).
- Generacion de politicas en Google CEL (Common Expression Language).
- Generacion de consultas PromQL para Prometheus.
- Capacidad conversacional (tag `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido ("thinking mode") en la informacion disponible.

## Casos de uso

- Generacion de pipelines de CI/CD en GitHub Actions: el modelo produce workflows YAML verificados contra el oraculo de PrismGHA (90,00% de acierto reportado en ese dominio), util para autocompletar o revisar ficheros `.github/workflows` en repositorios con muchos jobs.
- Revision y generacion de manifiestos de Kubernetes: con un 100,00% reportado en PrismK8s sobre 200 pruebas, el modelo es adecuado para generar Deployments, Services, ConfigMaps e Ingress multi-documento en entornos GitOps.
- Construccion de Dockerfiles multi-etapa: el 97,50% en PrismDocker lo hace util para generar imagenes endurecidas en pipelines de build, reduciendo el tiempo de escritura manual de Dockerfiles.
- Generacion de infraestructura como codigo en Terraform: con un 69,00% en PrismTerraform (frente al 33,50% del base), sirve como asistente para esqueletos de modulos HCL2 en AWS/GCP/Azure, aunque con supervision humana dado el margen de error.
- Definicion de APIs gRPC y mensajes Proto3: el 91,00% en PrismProto (frente al 10,00% del base) lo hace adecuado para generar ficheros `.proto` y stubs de servicio en proyectos con muchas RPC.
- Politicas de autorizacion en Google CEL: con un 81,50% en PrismCEL, puede asistir en la redaccion de expresiones de politica para sistemas tipo IAM o gateways que evaluan CEL.
- Consultas y alertas de Prometheus: el 79,00% en PrismPromQL lo hace util para generar reglas de alerta y consultas PromQL en paneles de observabilidad.
- Esquemas y consultas PostgreSQL con RLS: el 98,50% en PrismPostgres lo hace apto para generar migraciones y politicas de seguridad a nivel de fila en bases de datos PostgreSQL 16/17.
- Despliegue local en estaciones de trabajo o entornos aislados: al ser un GGUF Q4_K_M de 2,7 GB, puede ejecutarse con llama.cpp u Ollama sin conexion a la nube, lo que encaja en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card reporta resultados de verificacion por ejecucion sobre 1.600 pruebas (n=200 por dominio), comparando el modelo ajustado con el base Qwen/Qwen3.5-4B y, en algunos dominios, con modelos frontera en modo zero-shot (n=500).

| Dominio (oraculo de verificacion) | Base Qwen/Qwen3.5-4B | PrismCloud-4B | Ganancia | Frontera zero-shot |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions CI/CD) | 63,00% | 90,00% | +27,00 pts | no disponible |
| PrismK8s (Kubernetes multi-doc YAML) | 15,00% | 100,00% | +85,00 pts | no disponible |
| PrismDocker (Dockerfiles multi-etapa) | 87,50% | 97,50% | +10,00 pts | no disponible |
| PrismTerraform (AWS/GCP/Azure HCL2) | 33,50% | 69,00% | +35,50 pts | GPT-OSS-120B (87,60%) |
| PrismProto (protoc Proto3 + gRPC) | 10,00% | 91,00% | +81,00 pts | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (libpg_query PG17 + RLS) | 64,00% | 98,50% | +34,50 pts | Gemma-4-31B-IT (99,80%) |
| PrismCEL (Google CEL Policy 12-Case) | 13,50% | 81,50% | +68,00 pts | Qwen3.8-27B (90,00%) |
| PrismPromQL (Rust promql-parser + TSDB) | 19,50% | 79,00% | +59,50 pts | Gemma-4-31B-IT (68,00%) |
| Media macro 8 dominios (n=1.600) | 38,25% | 88,31% | +50,06 pts | no disponible |

Notas sobre la tabla: los resultados corresponden a la version BF16 fusionada antes de la cuantizacion Q4_K_M, segun indica la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 2,7 GB en disco; la VRAM necesaria para cargarlo completo en GPU es del orden de 3 a 4 GB, mas el espacio de la ventana de contexto (no documentada).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070, RTX 4090) deberia poder cargar el modelo; en GPUs de datacenter (A100, H100) el modelo ocupa una fraccion minima de la memoria.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 6 GB o mas de VRAM; no se dispone de mediciones oficiales de consumo.
- Opciones de despliegue: llama.cpp (via `llama-cli -hf flintglass/PrismCloud-4B-GGUF -hff PrismCloud-4B-Q4_K_M.gguf`) y Ollama (`ollama run hf.co/flintglass/PrismCloud-4B-GGUF:Q4_K_M`). No se documentan otras opciones (vLLM, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en los dominios evaluados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCloud-4B-GGUF | 4.205.751.296 | no disponible | Media macro 88,31% en 8 dominios (n=1.600) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | Media macro 38,25% en los mismos 8 dominios | no disponible en la informacion | Hugging Face |
| GPT-OSS-120B | no disponible | no disponible | 87,60% en PrismTerraform (zero-shot, n=500) | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 86,60% en PrismProto (zero-shot, n=500) | no disponible | no disponible |
| Gemma-4-31B-IT | no disponible | no disponible | 99,80% en PrismPostgres y 68,00% en PrismPromQL (zero-shot, n=500) | no disponible | no disponible |
| Qwen3.8-27B | no disponible | no disponible | 90,00% en PrismCEL (zero-shot, n=500) | no disponible | no disponible |

La comparativa con modelos frontera solo cubre los dominios concretos que el autor incluyo en su evaluacion zero-shot (n=500), no una comparativa global. No se dispone de datos de parametros, contexto ni licencia de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara ingles (`en`); no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Alcance: el ajuste esta orientado a ocho dominios DevOps/cloud concretos; fuera de ellos el rendimiento puede degradarse respecto al modelo base.
- Alucinacion: no se documentan tasas de alucinacion; en generacion de configuracion de infraestructura, un error sintactico o semantico puede tener impacto en produccion, por lo que se recomienda validacion con los oraculos correspondientes (protoc, terraform validate, kubectl apply --dry-run, etc.).
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar tareas que requieran ventanas largas.
- Cuantizacion: los benchmarks reportados corresponden a la version BF16 fusionada antes de la cuantizacion Q4_K_M; el rendimiento real del GGUF cuantizado puede diferir y no se publican mediciones especificas para Q4_K_M.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B puede tener condiciones adicionales no reflejadas en esta ficha; conviene verificar la licencia del base antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente de los resultados.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido, lo que limita su uso en pipelines agenticos sin trabajo adicional.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismCloud-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCloud-4B
- Modelo base de referencia declarado: https://huggingface.co/Qwen/Qwen3.5-4B
- Datasets del autor (referenciados en la model card): flintglass/PrismGHA-Hard-Corpus, flintglass/PrismK8s-Hard-Corpus, flintglass/PrismDocker-Hard-Corpus, flintglass/PrismTerraform-Hard-Corpus, flintglass/PrismProto-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus, flintglass/PrismCEL-Hard-Corpus, flintglass/PrismPromQL-Hard-Corpus (todos en Hugging Face bajo el usuario flintglass)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
