# flintglass/Gemma-4-26B-A4B-PrismCloud-v4

## Resumen

Gemma-4-26B-A4B-PrismCloud-v4 es un ajuste fino mediante PEFT LoRA del modelo base `google/gemma-4-26b-a4b-it`, desarrollado por el usuario flintglass. Se trata de un especialista vertical en infraestructura cloud, IaC, CI/CD, Helm y politicas, entrenado sobre 22.500 tareas sinteticas verificadas por ejecucion procedentes de 15 corpus independientes (GitHub Actions, Kubernetes, Helm v3, Dockerfiles, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17, CEL, OPA Rego v1, PromQL, NGINX, CloudFormation, Docker Compose v2, Ansible y GitLab CI).

El modelo hereda la arquitectura MoE del base, con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. El ajuste se distribuye como adaptadores LoRA (repositorio de 0,1 GB en safetensors), por lo que requiere cargar el modelo base y aplicar los adaptadores. La relevancia practica reside en que, segun la model card, mejora la tasa de exito en tareas de configuracion e infraestructura de un 41,60 % a un 90,47 % de media macro en 15 dominios, con verificacion mediante compiladores reales.

La licencia declarada es Apache-2.0 y el unico idioma soportado explicitamente es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de google/gemma-4-26b-a4b-it) |
| Parametros totales | 26B |
| Parametros activos | 4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe variante GGUF publicada por el autor) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre `google/gemma-4-26b-a4b-it`, un modelo MoE con 26B de parametros totales y 4B activos. El repositorio contiene unicamente los adaptadores (0,1 GB), por lo que la inferencia exige cargar el modelo base completo y aplicar los pesos PEFT. No se detalla en la informacion disponible la configuracion exacta de LoRA (rango, alpha, modulos objetivo) ni hiperparametros de entrenamiento.

El entrenamiento se realizo sobre 22.500 tareas sinteticas con verificacion de ejecucion, procedentes de 15 corpus Apache-2.0 del autor (PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose, PrismAnsible, PrismGitLabCI, PrismOPA y PrismHelm). Los splits de entrenamiento y de evaluacion (`validation`/`hard_test`) son estrictamente disjuntos. La verificacion se realiza con compiladores y validadores reales: `protoc`, `libpg_query` (PG17), `cfn-lint`, el parser Rust de PromQL, crossplane de NGINX, `ansible-core`, OPA v1.0.1, Helm v3.16.4, esquemas Draft-07/Draft 2020-12, entre otros. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de configuracion e infraestructura como codigo en 15 dominios: GitHub Actions, Kubernetes, Helm v3, Dockerfiles, Terraform HCL2, Proto3/gRPC, PostgreSQL 16/17 con RLS, Google CEL, OPA Rego v1, PromQL, NGINX, CloudFormation, Docker Compose v2, Ansible Playbooks y GitLab CI.
- Generacion de manifiestos multi-documento YAML, charts de Helm multi-entorno, playbooks y pipelines DAG.
- Generacion de consultas y politicas (SQL con RLS, PromQL, CEL, Rego) verificables por parser.
- Razonamiento sobre configuracion y depuracion de errores de validacion en los dominios entrenados.
- Capacidades heredadas del modelo base (generacion de texto, codigo general, matematicas, multilingue) no documentadas de forma explicita en esta ficha.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de pipelines de CI/CD en GitHub Actions y GitLab CI: el modelo produce ficheros YAML validos por esquema y DAG en mas del 90 % de los casos evaluados, util para autocompletar o migrar pipelines existentes.
- Autoría de manifiestos de Kubernetes: genera YAML multi-documento que pasa validacion en el 100 % de las pruebas del corpus PrismK8s, apto para plantillas base en plataformas internas.
- Charts de Helm multi-entorno: construye charts v3 con valores por entorno (dev/staging/prod) con un 84 % de exito verificado, adecuado para scaffolding de servicios nuevos.
- Infraestructura como codigo en Terraform y CloudFormation: completa modulos HCL2 (75 % de exito) y plantillas CFN (100 %), util en revisiones asistidas y generacion de esqueletos.
- Politicas y consultas de observabilidad: redacta reglas Rego v1 (74 %), expresiones CEL (91 %) y consultas PromQL (82 %), aplicable a plataformas de policy-as-code y alertado.
- Configuracion de red y contenedores: genera ficheros NGINX (96 %) y Dockerfiles multi-stage (88 %), util para estandarizar configuraciones en repositorios.
- Administracion de bases de datos: produce SQL para PostgreSQL 17 con politicas RLS (100 % en el corpus), util en revisiones de migraciones.
- Automatizacion de configuracion con Ansible: redacta playbooks validos por `ansible-core` (97 %), aplicable a roles de aprovisionamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en 1.500 tareas `hard_test` (100 por dominio):

| Dominio | Base google/gemma-4-26b-a4b-it | PrismCloud-v4 | Ganancia | Mejor referencia zero-shot citada |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 40,00 % | 90,00 % | +50,00 pts | - |
| PrismK8s (Kubernetes YAML) | 33,00 % | 100,00 % | +67,00 pts | - |
| PrismDocker (Dockerfiles) | 93,00 % | 88,00 % | -5,00 pts | - |
| PrismTerraform (HCL2) | 48,00 % | 75,00 % | +27,00 pts | GPT-OSS-120B (87,60 %) |
| PrismProto (Proto3 + gRPC) | 39,00 % | 94,00 % | +55,00 pts | DeepSeek-V3.2 (86,60 %) |
| PrismPostgres (PG17 + RLS) | 100,00 % | 100,00 % | +0,00 pts | Gemma-4-31B-IT (99,80 %) |
| PrismCEL (Google CEL) | 48,00 % | 91,00 % | +43,00 pts | Qwen3.8-27B (90,00 %) |
| PrismPromQL (PromQL) | 15,00 % | 82,00 % | +67,00 pts | Gemma-4-31B-IT (68,00 %) |
| PrismNginx (NGINX) | 4,00 % | 96,00 % | +92,00 pts | Qwen3.8-27B (89,20 %) |
| PrismCFN (CloudFormation) | 7,00 % | 100,00 % | +93,00 pts | DeepSeek-V3.2 (49,60 %) |
| PrismCompose (Compose v2) | 58,00 % | 86,00 % | +28,00 pts | DeepSeek-V3.2 (100,00 %) |
| PrismAnsible (ansible-core) | 60,00 % | 97,00 % | +37,00 pts | Gemma-4-31B-IT (77,60 %) |
| PrismGitLabCI (GitLab CI) | 58,00 % | 100,00 % | +42,00 pts | DeepSeek-V3.2 (88,20 %) |
| PrismOPA (Rego v1) | 14,00 % | 74,00 % | +60,00 pts | Gemma-4-31B-IT (50,60 %) |
| PrismHelm (Helm v3) | 7,00 % | 84,00 % | +77,00 pts | Qwen3.6-35B-A3B (57,80 %) |
| **Media macro 15 dominios** | **41,60 %** | **90,47 %** | **+48,87 pts** | - |

Nota: la metrica es All-Pass@1 con verificacion por compilador real. En PrismDocker el ajuste empeora ligeramente respecto al base (-5 pts), y en PrismCompose el mejor modelo de frontera citado (DeepSeek-V3.2, 100 %) supera al ajuste (86 %).

## Requisitos de hardware

- Modelo base de 26B parametros totales con 4B activos: la inferencia requiere cargar el modelo completo mas los adaptadores LoRA.
- VRAM estimada (no publicada por el autor): aproximadamente 52-56 GB en BF16/FP16; en cuantizacion 8 bits, ~28-30 GB; en 4 bits, ~15-17 GB. Estimaciones orientativas, no confirmadas en la informacion disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16; A100 40 GB o 2x RTX 4090 en configuraciones cuantizadas para precision reducida.
- GPU de consumo: cabe en una RTX 4090 (24 GB) solo en cuantizacion 4 bits y con margen limitado; en 8 bits no cabe en una unica GPU de 24 GB.
- Opciones de despliegue: el autor publica una variante GGUF (`flintglass/Gemma-4-26B-A4B-PrismCloud-v4-GGUF`) para Ollama, llama.cpp y LM Studio. Para servidor, vLLM o TGI con soporte de adaptadores PEFT/LoRA sobre el modelo base.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominios cloud (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismCloud-v4 | 26B totales / 4B activos | no disponible | Media macro 90,47 % (15 dominios, verificado) | Apache-2.0 | HF (adaptadores LoRA + GGUF) |
| google/gemma-4-26b-a4b-it (base) | 26B / 4B activos | no disponible | Media macro 41,60 % en el mismo test | Apache-2.0 (modelo base Gemma) | HF |
| DeepSeek-V3.2 | no disponible | no disponible | Mejor referencia zero-shot en varios dominios: 100 % Compose, 88,2 % GitLabCI, 86,6 % Proto3, 49,6 % CFN | no disponible en esta ficha | no disponible |
| Gemma-4-31B-IT | 31B (denso) | no disponible | 99,8 % Postgres, 77,6 % Ansible, 68 % PromQL, 50,6 % OPA | no disponible en esta ficha | no disponible |
| Qwen3.8-27B | 27B | no disponible | 90 % CEL, 89,2 % NGINX | no disponible en esta ficha | no disponible |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | 57,8 % Helm | no disponible en esta ficha | no disponible |

La comparativa se basa en los datos de referencia zero-shot citados por el autor en la model card; no se dispone de contexto, licencia ni disponibilidad detallados de los modelos de frontera.

## Limitaciones y advertencias

- Entrenamiento 100 % sintetico: los 15 corpus son generados sinteticamente y verificados por ejecucion; el rendimiento en configuraciones reales de produccion puede diferir del reportado en `hard_test`.
- Validar antes de desplegar: el propio autor recomienda validar IaC, charts de Helm, SQL, politicas y playbooks en staging/CI antes de llevarlos a produccion.
- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta documentado.
- Regresion en Dockerfiles: el ajuste pierde 5 puntos porcentuales respecto al base en el dominio PrismDocker (93 % a 88 %).
- Dominios fuera de cobertura: no se documentan capacidades generales de codigo, matematicas, vision ni tool calling; el ajuste puede degradar capacidades generales del modelo base por sobreespecializacion.
- Riesgo de alucinacion en configuraciones: aunque el entrenamiento usa verificacion por ejecucion, no se garantiza correccion sintactica ni semantica fuera de los validadores entrenados; se recomienda validacion automatizada.
- Adaptadores LoRA: el repositorio no contiene pesos completos; requiere cargar `google/gemma-4-26b-a4b-it` y aplicar los adaptadores, con la infraestructura y licencia del base.
- Sin metricas de despliegue: no se publican latencias, throughput ni requisitos de VRAM medidos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en comunidad ni validacion independiente.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v4
- Variante GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCloud-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCompose-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismGitLabCI-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismHelm-Hard-Corpus
