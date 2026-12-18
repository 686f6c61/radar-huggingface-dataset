# flintglass/PrismCloud-4B

## Resumen

PrismCloud-4B es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-4B. Su objetivo es especializar un modelo de 4.000 millones de parametros en ocho dominios de infraestructura y DevOps: GitHub Actions, Kubernetes YAML, Dockerfiles multi-etapa, Terraform HCL2, Proto3 con gRPC, PostgreSQL 16/17 con RLS, Google CEL y Prometheus PromQL.

El adaptador se entreno sobre 12.000 tareas sinteticas verificadas por ejecucion real con compiladores y motores independientes (pyyaml, python-hcl2, protoc, libpg_query, celpy, promql-parser), lo que permite medir la correccion sintactica y semantica de las salidas generadas. Segun la model card, la macro media de acierto en los ocho dominios pasa del 38,25 % del modelo base al 88,31 % con el adaptador, una mejora de 50,06 puntos porcentuales en un conjunto de prueba de 1.600 tareas.

Es relevante porque ofrece una alternativa local y con licencia Apache-2.0 para generar configuracion de infraestructura y politicas, un nicho donde los modelos generalistas suelen fallar en sintaxis estricta y donde desplegar modelos frontera de cientos de miles de millones de parametros no siempre es viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; tamano del adaptador no disponible (repo de 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible para este repo; existe una version GGUF en flintglass/PrismCloud-4B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado al transformer decoder-only Qwen/Qwen3.5-4B. No se introduce una arquitectura nueva: se congela el modelo base y se entrenan matrices de bajo rango sobre el, de modo que la inferencia requiere cargar primero el base y despues el adaptador con `PeftModel.from_pretrained`. El repositorio ocupa 0,3 GB, coherente con un adaptador y no con pesos completos.

El entrenamiento se realizo sobre 12.000 tareas sinteticas repartidas en ocho corpus propios de flintglass (PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL y PrismPromQL), con particiones de train, validation y hard_test estrictamente disjuntas. La caracteristica diferencial es la verificacion por ejecucion: cada salida se valida con un compilador o motor real del dominio correspondiente (pyyaml y validadores de K8s/GHA, AST de Dockerfile, python-hcl2, protoc, libpg_query/pglast, celpy y promql-parser con TSDB de cuatro instantaneas). No se menciona en la informacion disponible el uso de RLHF, DPO ni datos de entrenamiento adicionales fuera de los corpus citados.

## Capacidades

- Generacion de YAML de Kubernetes multi-documento y manifiestos de GitHub Actions.
- Generacion de Dockerfiles multi-etapa.
- Generacion de HCL2 para Terraform en entornos AWS, GCP y Azure.
- Generacion de definiciones Proto3 y servicios gRPC.
- Generacion de SQL para PostgreSQL 16/17, incluido row-level security (RLS).
- Generacion de politicas en Google CEL.
- Generacion de consultas PromQL para Prometheus.
- Salidas verificadas sintacticamente contra compiladores y motores reales en los ocho dominios.
- Modelo unicamente en ingles; no se documentan capacidades multilingues.
- No se mencionan tool calling, function calling, modo agente ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Generacion de manifiestos de Kubernetes en pipelines de plataforma: el modelo produce YAML multi-documento validado contra validadores de K8s, util para plantillas de despliegue y revision automatizada de pull requests.
- Redaccion de workflows de GitHub Actions: permite crear y corregir ficheros de CI/CD con una tasa de acierto del 90 % en el benchmark PrismGHA, reduciendo iteraciones manuales en pipelines complejos.
- Construccion de Dockerfiles multi-etapa: con un 97,5 % de acierto en PrismDocker, es adecuado para estandarizar imagenes de produccion y migrar Dockerfiles heredados.
- Provision de infraestructura con Terraform: genera HCL2 para AWS, GCP y Azure, util como asistente en revisiones de modulos y en la creacion de recursos repetitivos.
- Definicion de APIs gRPC con Proto3: el 91 % de acierto en PrismProto lo hace apto para generar contratos de servicio y mensajes a partir de especificaciones en lenguaje natural.
- Politicas de autorizacion y seguridad en CEL: puede redactar reglas de control de acceso y politicas de admision que se validan con celpy antes de aplicarse.
- Consultas SQL con RLS en PostgreSQL: util para generar migraciones, vistas y politicas de seguridad a nivel de fila verificadas con libpg_query.
- Alertas y dashboards de observabilidad en PromQL: con un 79 % de acierto en PrismPromQL, sirve para traducir intenciones operativas en consultas de Prometheus validadas sintacticamente.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.600 tareas held-out de hard_test (200 por dominio), evaluados con compiladores y motores reales a temperatura 0,0:

| Dominio (oraculo de verificacion) | Qwen/Qwen3.5-4B base | PrismCloud-4B | Ganancia | Referencia frontera zero-shot |
|---|---:|---:|---:|---|
| GitHub Actions (pyyaml + K8s/GHA) | 63,00 % | 90,00 % | +27,00 pts | no disponible |
| Kubernetes YAML multi-documento | 15,00 % | 100,00 % | +85,00 pts | no disponible |
| Dockerfiles multi-etapa (AST) | 87,50 % | 97,50 % | +10,00 pts | no disponible |
| Terraform HCL2 (python-hcl2) | 33,50 % | 69,00 % | +35,50 pts | GPT-OSS-120B: 87,60 % |
| Proto3 + gRPC (protoc) | 10,00 % | 91,00 % | +81,00 pts | DeepSeek-V3.2: 86,60 % |
| PostgreSQL 17 + RLS (libpg_query) | 64,00 % | 98,50 % | +34,50 pts | Gemma-4-31B-IT: 99,80 % |
| Google CEL (celpy, 12 casos) | 13,50 % | 81,50 % | +68,00 pts | Qwen3.8-27B: 90,00 % |
| PromQL (promql-parser + TSDB) | 19,50 % | 79,00 % | +59,50 pts | Gemma-4-31B-IT: 68,00 % |
| Macro media 8 dominios | 38,25 % | 88,31 % | +50,06 pts | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un modelo de 4B, los requisitos son los del base Qwen/Qwen3.5-4B. En bfloat16 se estiman aproximadamente 8-9 GB de VRAM; en cuantizacion de 4 bits, alrededor de 3-4 GB (estimacion orientativa, no publicada en la model card).
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090 o RTX 3090 para inferencia local sin cuantizar.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas de 4-6 GB con cuantizacion, siempre que se use la version GGUF publicada.
- Opciones de despliegue: transformers + peft para el adaptador original; llama.cpp, Ollama o LM Studio mediante el repositorio flintglass/PrismCloud-4B-GGUF; vLLM y TGI no se mencionan en la informacion disponible para el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en los dominios evaluados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCloud-4B | 4B base + LoRA | No disponible | Macro 88,31 % en 8 dominios | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Macro 38,25 % en los mismos 8 dominios | Apache-2.0 | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 86,60 % en PrismProto | No disponible | No disponible |
| Gemma-4-31B-IT | 31B | No disponible | 99,80 % en PrismPostgres, 68,00 % en PrismPromQL | No disponible | No disponible |
| GPT-OSS-120B | 120B | No disponible | 87,60 % en PrismTerraform | No disponible | No disponible |

La comparativa muestra que PrismCloud-4B iguala o supera en PrismProto y PrismPromQL a modelos frontera mucho mas grandes, aunque queda por detras en Terraform, PostgreSQL y CEL frente a esos modelos.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos generados por el propio autor; el rendimiento en infraestructura real puede diferir del benchmark.
- Solo soporta ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- El entrenamiento se limita a ocho dominios concretos; fuera de ellos el comportamiento es el del modelo base Qwen/Qwen3.5-4B sin especializar.
- Riesgo de alucinacion en nombres de recursos, versiones de API y campos de configuracion no cubiertos por los corpus de entrenamiento.
- La model card recomienda validar toda salida de IaC, SQL, politicas y observabilidad en staging o CI antes de llevarla a produccion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B impone sus propias condiciones que deben revisarse.
- No se documentan resultados de benchmarks en tareas generales (razonamiento, matematicas, codigo fuera de DevOps), por lo que no se puede asumir buen rendimiento fuera del nicho.
- No se dispone de informacion sobre sesgos, contexto maximo efectivo ni comportamiento con prompts largos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismCloud-4B
- Version GGUF: https://huggingface.co/flintglass/PrismCloud-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus de entrenamiento citados: flintglass/PrismGHA-Hard-Corpus, flintglass/PrismK8s-Hard-Corpus, flintglass/PrismDocker-Hard-Corpus, flintglass/PrismTerraform-Hard-Corpus, flintglass/PrismProto-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus, flintglass/PrismCEL-Hard-Corpus, flintglass/PrismPromQL-Hard-Corpus (todos en Hugging Face bajo el usuario flintglass)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
