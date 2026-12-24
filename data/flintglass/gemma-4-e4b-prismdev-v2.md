# flintglass/Gemma-4-E4B-PrismDev-v2

## Resumen

Gemma-4-E4B-PrismDev-v2 es un ajuste fino mediante LoRA (PEFT) sobre el modelo base `google/gemma-4-e4b-it`, desarrollado por el usuario flintglass y publicado en Hugging Face. Su objetivo es especializar un modelo de aproximadamente 4,5B de parámetros efectivos en 19 dominios independientes de DevOps, cloud-native e infraestructura como código, además de cuatro lenguajes de programación con compilación verificable en vivo: Go 1.23, Rust 1.84, TypeScript 5.7 y Python con FastAPI y Pydantic v2. Los dominios cubiertos incluyen GitHub Actions, Kubernetes, Helm v3, Dockerfiles, Terraform HCL2, Proto3 con gRPC, PostgreSQL 16/17 con RLS, Google CEL, OPA Rego v1, PromQL, NGINX, AWS CloudFormation, Docker Compose v2, Ansible y GitLab CI.

El modelo se entrena con 28.500 tareas sintéticas verificadas por ejecución de compiladores y esquemas reales, con licencia Apache-2.0 y sólo idioma inglés. Su relevancia radica en que ofrece una alternativa local de pequeño tamaño que alcanza el 79,30 % de Macro All-Pass@1 sobre 1.140 tareas difíciles de retención, frente al 37,90 % del modelo base, superando en varios dominios a modelos frontera de mucho mayor tamaño en modo zero-shot.

La versión v2 se distribuye como adaptador LoRA en formato safetensors (0,6 GB) y existe una variante GGUF separada para despliegue con Ollama, llama.cpp y LM Studio. Es una pieza útil para equipos que quieran validar configuraciones de infraestructura y código generado en pipelines locales sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (modelo base Gemma-4-E4B-IT) con ajuste fino LoRA/PEFT |
| Parametros totales | Aproximadamente 4,5B efectivos (según model card); número exacto de parámetros del adaptador no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio PEFT; existe variante GGUF con cuantizaciones no especificadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); variante GGUF aparte |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it`, un transformer decodificador de la familia Gemma 4. El ajuste se realiza como adaptador LoRA de bajo rango sobre el modelo base, lo que explica que el repositorio ocupe sólo 0,6 GB y que la librería declarada sea `peft`. No se detalla en la model card información sobre la dimensión del rango LoRA, las capas objetivo ni el número de épocas.

El entrenamiento se realizó sobre 28.500 tareas sintéticas verificadas por ejecución, procedentes de 19 corpus Apache-2.0 del propio autor: PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI, PrismOPA, PrismHelm, PrismGo, PrismRust, PrismTS y PrismFastAPI. Las particiones `train`, `validation` y `hard_test` son estrictamente disjuntas. La verificación se apoya en herramientas reales como `go vet`, `go test -race`, `rustc -D warnings` con `forbid(unsafe)`, `tsc --strict` sobre Node 22, `TestClient` de FastAPI con Pydantic v2, `libpg_query`, `protoc`, `cfn-lint`, `ansible-core`, `opa`, `helm` y `nginx`. El autor etiqueta el resultado como "execution-verified" y no menciona técnicas de RLHF ni DPO.

## Capacidades

- Generación de manifiestos y configuraciones de infraestructura: Kubernetes multi-documento, Helm charts, Terraform HCL2, CloudFormation, Dockerfiles multi-etapa, Docker Compose v2, NGINX, Ansible playbooks y despliegues de GitLab CI.
- Generación de pipelines de CI/CD: GitHub Actions y GitLab CI con grafos de dependencias (DAG).
- Generación de código en Go 1.23, Rust 1.84, TypeScript 5.7 y Python con FastAPI y Pydantic v2, con requisitos de compilador estricto (`-race`, `-D warnings`, `--strict`).
- Generación de políticas y consultas declarativas: OPA Rego v1, Google CEL y Prometheus PromQL.
- Generación de esquemas y SQL para PostgreSQL 16/17 con Row Level Security y Proto3 con gRPC.
- Hereda del modelo base capacidades de conversación instruccional al ser un ajuste sobre la variante `-it`.
- Idioma inglés exclusivamente.
- No se documenta soporte de visión, audio, tool calling explícito ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Generación de manifiestos de Kubernetes y charts de Helm: con un 100 % de Pass@1 en Kubernetes y un 85 % en Helm sobre tareas verificadas con compiladores reales, el modelo puede proponer despliegues multi-entorno (desarrollo, staging, producción) que luego se validan con `helm lint` y `kubectl --dry-run` antes de aplicar.
- Revisión y generación de pipelines de CI/CD: útil para producir workflows de GitHub Actions y GitLab CI con grafos de dependencias, reduciendo el tiempo de redacción manual y ofreciendo borradores que pasan el esquema oficial correspondiente.
- Infraestructura como código en Terraform sobre AWS, GCP y Azure: el modelo pasa del 36,67 % al 70 % en HCL2 verificado, lo que lo hace adecuado como asistente de primer borrador antes de `terraform validate` y `terraform plan`.
- Generación de Dockerfiles multi-etapa: con 93,33 % de Pass@1, encaja en tareas de modernización de imágenes, optimización de capas y separación de etapas de compilación y ejecución.
- Generación de definiciones Proto3 y stubs gRPC: el salto de 11,67 % a 81,67 % permite usar el modelo para redactar contratos de servicio y validarlos con `protoc`.
- Redacción de políticas OPA Rego y consultas PromQL o CEL: útil en equipos de SRE para escribir reglas de admisión, alertas y políticas de acceso, con posterior validación con `opa test` y `promtool`.
- Generación de SQL para PostgreSQL con RLS: aplicable a la creación de políticas de seguridad a nivel de fila y consultas complejas, validadas con `libpg_query`.
- Ajuste y generación de código backend en FastAPI y Pydantic v2, Go, Rust y TypeScript: utilizable en tareas de bootstrap de microservicios y refactorización con verificación mediante los compiladores y linters correspondientes.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.140 tareas `hard_test` de retención (n = 60 por dominio), comparando el modelo base con el ajuste:

| Dominio | Base Gemma-4-E4B-IT | PrismDev-v2 | Ganancia | Referencia zero-shot más alta |
|---|---:|---:|---:|---|
| GitHub Actions | 53,33 % | 86,67 % | +33,34 pts | no disponible |
| Kubernetes | 85,00 % | 100,00 % | +15,00 pts | no disponible |
| Dockerfiles | 93,33 % | 93,33 % | 0,00 pts | no disponible |
| Terraform HCL2 | 36,67 % | 70,00 % | +33,33 pts | GPT-OSS-120B (87,60 %) |
| Proto3 + gRPC | 11,67 % | 81,67 % | +70,00 pts | DeepSeek-V3.2 (86,60 %) |
| PostgreSQL 17 + RLS | 100,00 % | 93,33 % | -6,67 pts | Gemma-4-31B-IT (99,80 %) |
| Google CEL | 36,67 % | 80,00 % | +43,33 pts | Qwen3.8-27B (90,00 %) |
| PromQL | 16,67 % | 75,00 % | +58,33 pts | Gemma-4-31B-IT (68,00 %) |
| NGINX | 65,00 % | 98,33 % | +33,33 pts | Qwen3.8-27B (89,20 %) |
| CloudFormation | 0,00 % | 100,00 % | +100,00 pts | DeepSeek-V3.2 (49,60 %) |
| Docker Compose | 71,67 % | 90,00 % | +18,33 pts | DeepSeek-V3.2 (100,00 %) |
| Ansible | 18,33 % | 90,00 % | +71,67 pts | Gemma-4-31B-IT (77,60 %) |
| GitLab CI | 56,67 % | 100,00 % | +43,33 pts | DeepSeek-V3.2 (88,20 %) |
| OPA Rego v1 | 0,00 % | 61,67 % | +61,67 pts | Gemma-4-31B-IT (50,60 %) |
| Helm v3 | 1,67 % | 85,00 % | +83,33 pts | Qwen3.6-35B-A3B (57,80 %) |
| Go 1.23 | 41,67 % | 71,67 % | +30,00 pts | GPT-OSS-120B (80,40 %) |
| Rust 1.84 | 1,67 % | 31,67 % | +30,00 pts | no disponible |
| TypeScript 5.7 | 3,33 % | 28,33 % | +25,00 pts | Gemma-4-31B-IT (59,20 %) |
| FastAPI + Pydantic v2 | 26,67 % | 70,00 % | +43,33 pts | Qwen3.8-27B (61,40 %) |
| **Macro All-Pass@1 (19 dominios)** | **37,90 %** | **79,30 %** | **+41,40 pts** | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los porcentajes anteriores provienen de un protocolo propio de ejecución verificada con compiladores reales, con 60 muestras por dominio, y no son directamente comparables con benchmarks generalistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia para un modelo de aproximadamente 4,5B en pesos completos, la inferencia en FP16 requiere del orden de 9-10 GB y en cuantizaciones de 4 bits alrededor de 3-4 GB, aunque el autor no publica estas cifras.
- GPU recomendadas: no disponibles; por tamaño, cabría en GPU de consumo con al menos 8 GB de VRAM en cuantizon 4 bits, como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4080/4090, y en GPUs de centro de datos A100, H100, L40S o L4 con holgura.
- Uso del adaptador LoRA: cargar el adaptador PEFT sobre el modelo base Gemma-4-E4B-IT, por lo que se necesita el modelo base descargado íntegramente además de los 0,6 GB del adaptador.
- Opciones de despliegue: vLLM o TGI con soporte PEFT para GPUs; llama.cpp, Ollama y LM Studio a través de la variante GGUF publicada aparte (`flintglass/Gemma-4-E4B-PrismDev-v2-GGUF`).
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tareas verificadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismDev-v2 | ~4,5B efectivos (LoRA sobre Gemma-4-E4B-IT) | no disponible | Macro 79,30 % en 19 dominios (n=1.140) | Apache-2.0 | Hugging Face (PEFT + GGUF) |
| google/gemma-4-e4b-it (base) | ~4,5B efectivos | no disponible | Macro 37,90 % en la misma suite | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B (según referencia) | no disponible | Referencia zero-shot más alta en PostgreSQL (99,80 %), PromQL (68,00 %), Ansible (77,60 %), OPA (50,60 %), TypeScript (59,20 %) | no disponible en la información | no disponible en la información |
| Qwen3.8-27B | 27B | no disponible | Referencia zero-shot en CEL (90,00 %), NGINX (89,20 %), FastAPI (61,40 %) | no disponible | no disponible en la información |

La comparación refleja únicamente las cifras zero-shot publicadas por el autor para modelos frontera evaluados sobre subconjuntos de 500 tareas. PrismDev-v2 gana en varios dominios de infraestructura (Helm, CloudFormation, GitLab CI, Ansible, OPA) a esos modelos de mayor tamaño, pese a su reducido número de parámetros.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético: el autor advierte de que las tareas provienen de 19 corpus generados y verificados mediante ejecución. No hay evidencia de cobertura de casos del mundo real fuera de la distribución sintética, por lo que conviene validar las salidas en staging o CI antes de llevarlas a producción.
- Sesgo de dominio: el ajuste especializa el modelo; puede degradar capacidades generales del base Gemma-4-E4B-IT como conversación abierta, conocimiento general o redacción libre.
- Idioma: sólo inglés. No se garantiza un comportamiento fiable en castellano ni en otros idiomas.
- Dominios con menor rendimiento absoluto: Rust (31,67 %) y TypeScript (28,33 %) siguen siendo bajos en términos absolutos; conviene supervisar con compiladores y linters antes de aceptar código generado.
- Regresión en PostgreSQL: el ajuste cae 6,67 puntos en PostgreSQL con RLS respecto al base (100 % a 93,33 %), por lo que en este dominio el modelo base puede ser preferible.
- Riesgo de alucinación: como cualquier LLM, puede generar configuraciones plausibles pero erróneas (nombres de recursos inexistentes, versiones de API inválidas) que pasan la sintaxis sin cumplir requisitos de negocio.
- Licencia Apache-2.0: permisiva para uso comercial, pero el modelo base Gemma-4-E4B-IT tiene sus propias condiciones de uso que deben cumplirse en despliegue.
- Número de descargas y likes cero en el momento de la ficha (23 de diciembre de 2026), creado el mismo día: ecosistema de usuarios muy reducido y ausencia de validación comunitaria independiente.
- No se documentan evaluaciones de seguridad, análisis de sesgos ni pruebas de robustez fuera de la suite de ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDev-v2
- Variante GGUF para Ollama, llama.cpp y LM Studio: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDev-v2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Corpus de entrenamiento (selección): https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismHelm-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
