# flintglass/Gemma-4-26B-A4B-PrismCloud-v4-GGUF

## Resumen

Gemma-4-26B-A4B-PrismCloud-v4-GGUF es la cuantización en formato GGUF (`Q4_K_M`) del modelo flintglass/Gemma-4-26B-A4B-PrismCloud-v4, un fine-tuning especializado del modelo base google/gemma-4-26b-a4b-it orientado a la generación y verificación de artefactos de infraestructura cloud-native, DevOps e IaC. Lo publica el usuario flintglass y está pensado para su ejecución local con Ollama, llama.cpp y LM Studio.

El modelo cubre 15 dominios técnicos concretos: GitHub Actions, Kubernetes, Docker, Terraform, Protobuf/gRPC, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Docker Compose, Ansible, GitLab CI, OPA/Rego y Helm. Su propuesta de valor es que cada dominio se evalúa contra un "compilador de verificación en vivo" (por ejemplo, `protoc`, `cfn-lint`, `promql-parser`, `ansible-core`, `helm`), de modo que el rendimiento reportado mide si la salida es sintácticamente válida y ejecutable, no solo plausible.

Con 25.233.142.046 parámetros totales y una arquitectura MoE con 4B parámetros activos (según el nombre "26B-A4B"), el modelo busca ofrecer capacidades de nivel frontera en tareas DevOps especializadas en un tamaño desplegable localmente en una sola GPU de consumo o estación de trabajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de google/gemma-4-26b-a4b-it) |
| Parámetros totales | 25.233.142.046 (~25,2B) |
| Parámetros activos | ~4B (según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF); el modelo base en BF16 está disponible por separado |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama / LM Studio) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF `Q4_K_M` (Wave 48) del checkpoint flintglass/Gemma-4-26B-A4B-PrismCloud-v4, que a su vez parte de google/gemma-4-26b-a4b-it. La arquitectura subyacente es de tipo transformer con mezcla de expertos (MoE), con ~25,2B parámetros totales y ~4B activos por token, lo que permite un coste de inferencia mucho menor que un modelo denso del mismo tamaño.

El fine-tuning se realizó sobre 15 corpus propios publicados en el Hub (PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus, PrismOPA-Hard-Corpus y PrismHelm-Hard-Corpus). La model card no detalla el número de tokens de entrenamiento, la composición exacta de los datasets, ni si hubo etapas de RLHF o DPO. La cuantización Q4_K_M se aplicó sobre el modelo fusionado en BF16, según indica la propia model card.

La innovación metodológica destacable es la evaluación "execution-verified": cada dominio se valida ejecutando un compilador o linter real (por ejemplo, `libpg_query` para PostgreSQL, `cfn-lint` para CloudFormation, `ansible-core` para Ansible, `helm` para charts de Kubernetes), lo que reduce la brecha entre "parece correcto" y "es desplegable".

## Capacidades

- Generación de código y configuración para 15 dominios DevOps/IaC: GitHub Actions, Kubernetes, Docker, Terraform (AWS/GCP/Azure HCL2), Protobuf/gRPC, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Docker Compose, Ansible, GitLab CI, OPA/Rego y Helm.
- Generación de manifiestos y políticas multi-documento (por ejemplo, bundles de Kubernetes multi-doc YAML, políticas Rego v1, charts de Helm con múltiples entornos).
- Razonamiento técnico sobre sintaxis y semántica de lenguajes de configuración y DSLs de infraestructura.
- Capacidad conversacional (tag `conversational`), compatible con endpoints de inferencia estándar.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: solo inglés (`en`).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- **Generación de pipelines de CI/CD**: el modelo puede producir workflows de GitHub Actions y GitLab CI con sintaxis válida (90% y 100% de All-Pass@1 respectivamente en la evaluación del autor), lo que reduce iteraciones de depuración en repositorios con pipelines complejos.
- **Autoría de manifiestos de Kubernetes y Helm**: con 100% en Kubernetes multi-doc YAML y 84% en charts Helm v3.16.4 de tres entornos, es adecuado para generar bundles de despliegue y values.yaml por entorno en flujos GitOps.
- **Infraestructura como código en Terraform**: con 75% en HCL2 para AWS/GCP/Azure, sirve como asistente para escribir módulos y recursos, siempre con revisión humana y `terraform plan` antes de aplicar.
- **Plantillas de CloudFormation**: alcanza 100% en `cfn-lint` sobre CloudFormation, lo que lo hace útil para migrar stacks existentes o generar plantillas nuevas con validación sintáctica garantizada.
- **Políticas de autorización OPA/Rego**: con 74% en Rego v1 (CNCF OPA v1.0.1), puede asistir en la redacción de políticas de admisión y control de acceso, un dominio donde los modelos generales rinden mucho peor (14% en el base).
- **Configuración de servidores y proxies NGINX**: con 96% en validación con el parser AST de NGINX Inc., es útil para generar bloques `server`, `location` y configuraciones de reverse proxy.
- **Playbooks de Ansible**: con 97% en `ansible-core`, puede generar playbooks de aprovisionamiento y tareas idempotentes.
- **Consultas PromQL y reglas de alerta**: con 82% en `promql-parser`, es adecuado para redactar queries y reglas de alerta para sistemas de monitorización TSDB.
- **Esquemas Protobuf y definiciones gRPC**: con 94% validado por `protoc`, sirve para generar `.proto` consistentes en proyectos de microservicios.
- **Migraciones y consultas PostgreSQL**: con 100% en `libpg_query` PG17 y RLS, puede asistir en la redacción de DDL, consultas y políticas de row-level security.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluación `n = 1.500`, 100 casos por dominio, verificados con compiladores en vivo; el modelo cuantizado Q4_K_M se evalúa tras fusión BF16):

| Dominio (verificador) | Base google/gemma-4-26b-a4b-it | PrismCloud-v4 | Ganancia | Mejor frontera zero-shot |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 40,00% | 90,00% | +50,00 pts | no disponible |
| PrismK8s (Kubernetes YAML) | 33,00% | 100,00% | +67,00 pts | no disponible |
| PrismDocker (Dockerfiles) | 93,00% | 88,00% | -5,00 pts | no disponible |
| PrismTerraform (HCL2) | 48,00% | 75,00% | +27,00 pts | GPT-OSS-120B (87,60%) |
| PrismProto (Proto3 + gRPC) | 39,00% | 94,00% | +55,00 pts | DeepSeek-V3.2 (86,60%) |
| PrismPostgres (PG17 + RLS) | 100,00% | 100,00% | +0,00 pts | Gemma-4-31B-IT (99,80%) |
| PrismCEL (CEL Policy) | 48,00% | 91,00% | +43,00 pts | Qwen3.8-27B (90,00%) |
| PrismPromQL (promql-parser) | 15,00% | 82,00% | +67,00 pts | Gemma-4-31B-IT (68,00%) |
| PrismNginx (crossplane AST) | 4,00% | 96,00% | +92,00 pts | Qwen3.8-27B (89,20%) |
| PrismCFN (cfn-lint) | 7,00% | 100,00% | +93,00 pts | DeepSeek-V3.2 (49,60%) |
| PrismCompose (Compose Spec) | 58,00% | 86,00% | +28,00 pts | DeepSeek-V3.2 (100,00%) |
| PrismAnsible (ansible-core) | 60,00% | 97,00% | +37,00 pts | Gemma-4-31B-IT (77,60%) |
| PrismGitLabCI (Draft-07 + DAG) | 58,00% | 100,00% | +42,00 pts | DeepSeek-V3.2 (88,20%) |
| PrismOPA (Rego v1) | 14,00% | 74,00% | +60,00 pts | Gemma-4-31B-IT (50,60%) |
| PrismHelm (Helm v3.16.4) | 7,00% | 84,00% | +77,00 pts | Qwen3.6-35B-A3B (57,80%) |
| **Macro 15 dominios** | **41,60%** | **90,47%** | **+48,87 pts** | — |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 16,8 GB, correspondiente a la cuantización Q4_K_M del modelo de ~25,2B parámetros totales.
- VRAM estimada para inferencia: ~16-18 GB con Q4_K_M y contexto moderado; el tamaño exacto depende de la longitud de contexto configurada y del backend.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para ejecución completa en una sola tarjeta; A100 40/80 GB, H100 o L40S para mayor contexto y throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090, RTX 5090). En GPUs de 16 GB puede requerir offload parcial a CPU o contexto reducido.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v4-GGUF:Q4_K_M`), llama.cpp (`llama-cli`), LM Studio, y cualquier runtime compatible con GGUF (vLLM con soporte GGUF, TGI con backend llama.cpp, aunque el formato nativo recomendado es llama.cpp/Ollama).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tareas DevOps | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismCloud-v4-GGUF (este) | ~25,2B totales / ~4B activos | no disponible | Macro 90,47% en 15 dominios (evaluación del autor) | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26b-a4b-it (base) | ~25,2B totales / ~4B activos | no disponible | Macro 41,60% en el mismo benchmark | Apache-2.0 | Hugging Face |
| DeepSeek-V3.2 (referencia zero-shot) | no disponible | no disponible | Mejor en Compose (100%) y GitLabCI (88,2%); inferior en CFN (49,6%) y Proto (86,6%) | no disponible | no disponible |
| Gemma-4-31B-IT (referencia zero-shot) | ~31B | no disponible | Mejor en Postgres (99,8%), Ansible (77,6%), PromQL (68%) y OPA (50,6%) | no disponible | no disponible |
| Qwen3.8-27B (referencia zero-shot) | ~27B | no disponible | Mejor en CEL (90%) y NGINX (89,2%) | no disponible | no disponible |

La comparativa se basa únicamente en los datos publicados en la model card; no se dispone de información sobre contexto, licencias ni disponibilidad de los modelos de referencia más allá de lo indicado.

## Limitaciones y advertencias

- **Idioma**: el modelo está entrenado y evaluado solo en inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado.
- **Alcance de dominio**: la especialización es muy estrecha (15 dominios DevOps/IaC). Fuera de esos dominios, el comportamiento puede degradarse respecto al modelo base.
- **Regresión en Docker**: el modelo pierde 5 puntos frente al base en generación de Dockerfiles (93% → 88%), por lo que conviene revisar ese caso concreto.
- **Riesgo de alucinación**: aunque las salidas se validan con compiladores, la validez sintáctica no garantiza corrección semántica ni seguridad de la configuración generada; se requiere revisión humana y pruebas reales (`terraform plan`, `kubectl apply --dry-run`, etc.).
- **Evaluación del autor**: los benchmarks provienen del propio autor del modelo, con corpus propios y sin revisión independiente; deben interpretarse con cautela.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base google/gemma-4-26b-a4b-it.
- **Cuantización Q4_K_M**: introduce pérdida de precisión respecto al BF16; para tareas sensibles puede ser preferible usar el checkpoint base en BF16.
- **Contexto**: no se ha publicado la longitud de contexto soportada, lo que dificulta planificar despliegues con documentos largos.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v4-GGUF
- Modelo base (BF16): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v4
- Modelo original google/gemma-4-26b-a4b-it: no disponible como enlace directo en la información proporcionada
- Corpus de entrenamiento (15 datasets Prism*-Hard-Corpus): disponibles bajo el perfil https://huggingface.co/flintglass
- Paper, blog o demo adicionales: no disponible
