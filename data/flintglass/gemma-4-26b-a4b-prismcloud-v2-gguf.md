# flintglass/Gemma-4-26B-A4B-PrismCloud-v2-GGUF

## Resumen

Gemma-4-26B-A4B-PrismCloud-v2-GGUF es una cuantización GGUF en formato Q4_K_M del modelo flintglass/Gemma-4-26B-A4B-PrismCloud-v2, un ajuste fino especializado en dominios de DevOps, cloud-native, infraestructura como código (IaC), configuración, políticas y SRE. Lo publica el usuario flintglass sobre la base de Gemma-4-26B-A4B-IT de Google, con 25.233.142.046 parámetros totales según los metadatos del Hub y una arquitectura MoE (denominación A4B, con 4B de parámetros activos según la nomenclatura del modelo base).

El modelo está diseñado para generar y validar artefactos verificables en 12 dominios concretos: GitHub Actions, Kubernetes, Docker, Terraform, Protobuf/gRPC, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Docker Compose y Ansible. Según la model card, cada dominio se evalúa con un compilador o validador en vivo (por ejemplo, `cfn-lint`, `ansible-core`, `promql-parser` o `libpg_query`), lo que permite medir si la salida es ejecutable y no solo sintácticamente plausible.

Su relevancia radica en que empaqueta en un único modelo local de ~16,8 GB en Q4_K_M capacidades que normalmente requieren varios modelos especializados o APIs externas, con una mejora declarada de +45,83 puntos en la media macro de 12 dominios frente al modelo base (45,42% a 91,25% sobre n=1.200 casos). Está pensado para ejecutarse con Ollama, llama.cpp o LM Studio en entornos donde no se puede depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (denominación A4B del modelo base; detalles internos no disponibles) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | 4B (según nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de la nomenclatura Gemma-4-26B-A4B, que indica una variante MoE con 26B de parámetros totales y 4B activos. El ajuste fino se realizó sobre `flintglass/Gemma-4-26B-A4B-PrismCloud-v2`, que a su vez parte de `google/gemma-4-26b-a4b-it`. La cuantización Q4_K_M se aplicó tras fusionar los pesos en BF16, según indica la propia model card.

El entrenamiento se apoyó en 12 corpus específicos de dominio publicados por el autor: PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus y PrismAnsible-Hard-Corpus. El número de tokens de entrenamiento, la composición exacta de los datasets y si hubo RLHF o DPO no están disponibles en la información proporcionada. La innovación destacable es el enfoque de verificación por ejecución: cada dominio se evalúa con un compilador o parser real, lo que reduce el riesgo de salidas plausibles pero inválidas.

## Capacidades

- Generación de manifiestos y ficheros de configuración para 12 dominios DevOps y cloud-native: GitHub Actions, Kubernetes, Dockerfiles multi-stage, Terraform (AWS/GCP/Azure HCL2), Protobuf/gRPC, PostgreSQL (consultas y RLS), CEL, PromQL, NGINX, CloudFormation, Docker Compose y Ansible.
- Generación de código y configuración verificable mediante compiladores en vivo (cfn-lint, ansible-core, promql-parser, libpg_query, protoc, entre otros).
- Razonamiento técnico sobre infraestructura, con énfasis en políticas, seguridad y SRE.
- Capacidad conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints y despliegue local vía Ollama, llama.cpp y LM Studio.
- Soporte multilingüe limitado al inglés (`en`).
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Generación de pipelines de CI/CD en GitHub Actions: el modelo produce workflows YAML completos y validables, y su rendimiento declarado en PrismGHA (88% All-Pass@1) lo hace adecuado para autocompletar o revisar pipelines en repositorios existentes.
- Provisión de infraestructura como código con Terraform: genera módulos HCL2 para AWS, GCP o Azure con un 70% de Pass@1 declarado, útil como asistente en revisiones de pull requests de infraestructura.
- Definición de recursos Kubernetes multi-documento: con un 100% de Pass@1 en PrismK8s, puede generar manifiestos (Deployments, Services, NetworkPolicies) que pasan validación sin intervención manual.
- Escribir y revisar playbooks de Ansible: el 87% en PrismAnsible permite asistir en la migración de scripts de configuración a playbooks idempotentes.
- Generación de plantillas de CloudFormation: con un 100% en PrismCFN y validación con cfn-lint, es útil para equipos que mantienen stacks legacy en AWS.
- Consultas y políticas en PromQL y CEL: con 84% y 90% respectivamente, sirve para construir alertas, dashboards y políticas de autorización en entornos SRE.
- Definición de contratos gRPC con Protobuf: el 92% en PrismProto lo hace apto para generar ficheros `.proto` y stubs coherentes con `protoc`.
- Revisión de configuraciones NGINX: el 100% en PrismNginx permite generar bloques `server`, `location` y reglas de proxy inverso con sintaxis validada por el parser oficial.

## Benchmarks y rendimiento

Resultados declarados en la model card (n=1.200, BF16 fusionado antes de Q4_K_M, evaluación con compiladores en vivo):

| Dominio | Base Gemma-4-26B-A4B-IT | PrismCloud-v2 | Ganancia | Mejor frontier zero-shot (n=500) |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 40,00% | 88,00% | +48,00 pts | no disponible |
| PrismK8s (Kubernetes) | 33,00% | 100,00% | +67,00 pts | no disponible |
| PrismDocker (Dockerfiles) | 93,00% | 94,00% | +1,00 pts | no disponible |
| PrismTerraform (HCL2) | 48,00% | 70,00% | +22,00 pts | GPT-OSS-120B (87,60%) |
| PrismProto (Proto3/gRPC) | 39,00% | 92,00% | +53,00 pts | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (PG17 + RLS) | 100,00% | 100,00% | +0,00 pts | Gemma-4-31B-IT (99,80%) |
| PrismCEL (Google CEL) | 48,00% | 90,00% | +42,00 pts | Qwen3.8-27B (90,00%) |
| PrismPromQL | 15,00% | 84,00% | +69,00 pts | Gemma-4-31B-IT (68,00%) |
| PrismNginx | 4,00% | 100,00% | +96,00 pts | Qwen3.8-27B (89,20%) |
| PrismCFN (CloudFormation) | 7,00% | 100,00% | +93,00 pts | DeepSeek-V3.2 (49,60%) |
| PrismCompose | 58,00% | 90,00% | +32,00 pts | DeepSeek-V3.2 (100,00%) |
| PrismAnsible | 60,00% | 87,00% | +27,00 pts | Gemma-4-31B-IT (77,60%) |
| Media macro 12 dominios | 45,42% | 91,25% | +45,83 pts | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 16,8 GB en Q4_K_M, por lo que se requiere al menos ~17-18 GB de VRAM para cargar los pesos completos en GPU, o menos si se descargan capas a RAM con llama.cpp.
- GPU recomendadas: A100 40GB, H100, RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080/5080 con 16 GB usando offload parcial.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB de VRAM (RTX 3090, RTX 4090) con margen para contexto; en 16 GB requiere descarga parcial a RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v2-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dominios DevOps | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismCloud-v2-GGUF | 25,2B totales / 4B activos | no disponible | 91,25% macro (12 dominios) | Apache-2.0 | Hugging Face (GGUF) |
| google/gemma-4-26b-a4b-it | 26B (A4B) | no disponible | 45,42% macro | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 87,60% en Terraform | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 86,60% Proto, 49,60% CFN, 100% Compose | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 90,00% CEL, 89,20% Nginx | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 99,80% Postgres, 68,00% PromQL, 77,60% Ansible | no disponible | no disponible |

La comparativa se limita a los datos de "Top Frontier Zero-Shot" publicados en la model card; no hay información sobre contexto, licencia ni disponibilidad de los modelos frontier citados.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés (`en`); las salidas en castellano u otros idiomas pueden degradarse.
- Los benchmarks publicados son autoinformados por el autor y se basan en compiladores específicos; no hay validación independiente ni resultados en benchmarks generales.
- El rendimiento en Terraform (70%) es notablemente inferior al de otros dominios, por lo que conviene revisar manualmente las salidas HCL2.
- La cuantización Q4_K_M introduce pérdida de precisión frente a BF16; los resultados declarados se midieron antes de cuantizar, por lo que el rendimiento real en GGUF puede ser algo inferior.
- No se documentan salvaguardas, sesgos conocidos ni evaluación de alucinación en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base `google/gemma-4-26b-a4b-it`, cuya licencia no se detalla en la información proporcionada.
- El modelo está especializado en 12 dominios DevOps; su utilidad fuera de ese ámbito no está evaluada.
- La longitud de contexto no está documentada, lo que dificulta planificar tareas con ficheros de configuración extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v2-GGUF
- Modelo base (BF16): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v2
- Búsqueda relacionada (modelos cuantizados de PrismOpenAPI): https://huggingface.co/models?other=base_model%3Aquantized%3Aflintglass%2FGemma-4-26B-A4B-PrismOpenAPI
- Repositorio de datasets del autor: https://huggingface.co/flintglass (perfil; los 12 corpus Prism-*-Hard-Corpus se listan en la model card sin URL directa)
