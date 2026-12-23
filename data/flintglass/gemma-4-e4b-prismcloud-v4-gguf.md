# flintglass/Gemma-4-E4B-PrismCloud-v4-GGUF

## Resumen

Gemma-4-E4B-PrismCloud-v4-GGUF es la cuantización Q4_K_M en formato GGUF del modelo Gemma-4-E4B-PrismCloud-v4, un ajuste fino de Gemma-4-E4B orientado específicamente a dominios de DevOps, cloud-native, infraestructura como código (IaC), políticas y SRE. Lo publica el usuario flintglass sobre el modelo base google/gemma-4-e4b-it y está pensado para ejecutarse en local con Ollama, llama.cpp o LM Studio.

El modelo cubre 15 dominios técnicos concretos: GitHub Actions, Kubernetes, Docker, Terraform, Protobuf/gRPC, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Docker Compose, Ansible, GitLab CI, OPA/Rego y Helm. Según la model card, el ajuste se realizó sobre corpus "hard" específicos por dominio y con verificación de ejecución ("execution-verified"), lo que eleva el macro promedio de acierto en los 15 dominios del 43,67 % al 87,13 % (n=1.500) respecto al modelo base.

Su relevancia práctica reside en que un modelo de ~7,46 mil millones de parámetros cuantizado a Q4_K_M (repo de 5,3 GB) puede superar en tareas de validación de configuración a modelos frontera mucho más grandes en varios de estos dominios, y hacerlo en local sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma-4-E4B; detalles de capas y atención no disponibles) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repo incluye el archivo Gemma-4-E4B-PrismCloud-v4-Q4_K_M.gguf |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama / LM Studio) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base flintglass/Gemma-4-E4B-PrismCloud-v4, que a su vez parte de google/gemma-4-e4b-it. La model card describe el proceso como un ajuste sobre 15 corpus "hard" específicos por dominio (PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus, PrismOPA-Hard-Corpus y PrismHelm-Hard-Corpus), con validación mediante compiladores o linters reales por dominio (por ejemplo, protoc para Proto3, cfn-lint para CloudFormation, ansible-core para Ansible, OPA v1.0.1 para Rego, Helm v3.16.4 para charts, promql-parser para PromQL, libpg_query PG17 para PostgreSQL).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones de arquitectura propias del ajuste. La cuantización Q4_K_M se aplicó tras fusionar los pesos en BF16, según indica la model card ("BF16 merged before Q4_K_M"). El etiquetado "execution-verified" hace referencia a que las salidas se evalúan ejecutando herramientas de validación reales sobre los artefactos generados, no solo mediante comparación textual.

## Capacidades

- Generación de configuración y código para 15 dominios de infraestructura: GitHub Actions, Kubernetes (YAML multi-documento), Dockerfiles multi-stage, Terraform HCL2 (AWS/GCP/Azure), Protobuf Proto3 y gRPC, SQL de PostgreSQL con RLS, políticas CEL, consultas PromQL, configuración de NGINX, CloudFormation, Docker Compose, playbooks de Ansible, pipelines de GitLab CI, políticas OPA Rego v1 y charts de Helm v3.
- Generación de artefactos que pasan validación con compiladores y linters reales (protoc, cfn-lint, ansible-core, OPA, Helm, promql-parser, crossplane AST de NGINX, libpg_query).
- Conversacional: el tag "conversational" indica soporte de diálogo multi-turno.
- Compatible con endpoints (tag "endpoints_compatible").
- Capacidades de razonamiento, código general, matemáticas, visión, tool calling, agentes o modo "thinking": no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas.

## Casos de uso

- Generación de pipelines de CI/CD: el modelo puede producir workflows de GitHub Actions y definiciones de GitLab CI que superan la validación con esquemas oficiales (84 % y 100 % de acierto respectivamente en la evaluación de la model card), útil para equipos que quieren plantillas de pipeline validadas antes de subirlas al repositorio.
- Infraestructura como código con Terraform: generación de módulos HCL2 para AWS, GCP y Azure con una tasa de acierto del 64 % en el benchmark del autor, adecuado como asistente de escritura de recursos y variables en un flujo de revisión humana.
- Definición de APIs con Protobuf y gRPC: el modelo produce archivos .proto validables con protoc (84 % de acierto frente al 7 % del base), útil para generar contratos de servicio a partir de descripciones en lenguaje natural.
- Autoría de charts de Helm y manifiestos de Kubernetes: generación de charts multi-entorno y bundles YAML multi-documento que pasan validación de Helm v3.16.4 y del esquema de Kubernetes (82 % y 100 % de acierto), aplicable a la estandarización de despliegues entre entornos.
- Políticas de seguridad y cumplimiento: redacción de políticas OPA Rego v1 y reglas CEL que se validan con OPA v1.0.1 y el evaluador de CEL (68 % y 81 % de acierto), útil para equipos de plataforma que necesitan políticas de admisión o control de acceso.
- Observabilidad y SRE: generación de consultas PromQL que pasan el parser de promql-parser contra un TSDB (76 % de acierto frente al 20 % del base), aplicable a la creación de alertas y dashboards.
- Automatización de configuración con Ansible: producción de playbooks validados con ansible-core (100 % de acierto), útil para equipos que migran scripts ad-hoc a playbooks idempotentes.
- Configuración de servidores web y proxy: generación de bloques de NGINX validados con el AST de crossplane (81 % de acierto), aplicable a la creación de configuraciones de reverse proxy y balanceo.
- Administración de bases de datos PostgreSQL: generación de DDL y consultas con row-level security validadas con libpg_query PG17 (94 % de acierto), útil como asistente en revisiones de migraciones.
- Despliegue local en estaciones de trabajo: al ser un GGUF Q4_K_M de 5,3 GB, puede ejecutarse con Ollama o llama.cpp en un portátil o estación sin GPU dedicada de gama alta, lo que permite usarlo en entornos con restricciones de confidencialidad donde no se puede enviar configuración a APIs externas.

## Benchmarks y rendimiento

La model card publica resultados de evaluación por dominio (n=100 por dominio, n=1.500 en total) comparando el modelo base google/gemma-4-e4b-it con Gemma-4-E4B-PrismCloud-v4 (BF16 fusionado antes de Q4_K_M). También incluye, para algunos dominios, la referencia del mejor modelo frontera zero-shot (n=500).

| Dominio (verificador) | Base gemma-4-e4b-it | PrismCloud-v4 | Ganancia | Mejor frontera zero-shot |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 57,00 % | 84,00 % | +27,00 pts | no disponible |
| PrismK8s (Kubernetes) | 84,00 % | 100,00 % | +16,00 pts | no disponible |
| PrismDocker (Dockerfiles) | 95,00 % | 93,00 % | -2,00 pts | no disponible |
| PrismTerraform (HCL2) | 41,00 % | 64,00 % | +23,00 pts | GPT-OSS-120B (87,60 %) |
| PrismProto (Proto3 + gRPC) | 7,00 % | 84,00 % | +77,00 pts | DeepSeek-V3.2 (86,60 %) |
| PrismPostgres (PG17 + RLS) | 100,00 % | 94,00 % | -6,00 pts | Gemma-4-31B-IT (99,80 %) |
| PrismCEL (CEL Policy) | 35,00 % | 81,00 % | +46,00 pts | Qwen3.8-27B (90,00 %) |
| PrismPromQL (promql-parser) | 20,00 % | 76,00 % | +56,00 pts | Gemma-4-31B-IT (68,00 %) |
| PrismNginx (crossplane AST) | 67,00 % | 81,00 % | +14,00 pts | Qwen3.8-27B (89,20 %) |
| PrismCFN (cfn-lint) | 0,00 % | 100,00 % | +100,00 pts | DeepSeek-V3.2 (49,60 %) |
| PrismCompose (Compose Spec) | 78,00 % | 100,00 % | +22,00 pts | DeepSeek-V3.2 (100,00 %) |
| PrismAnsible (ansible-core) | 16,00 % | 100,00 % | +84,00 pts | Gemma-4-31B-IT (77,60 %) |
| PrismGitLabCI (Draft-07 + DAG) | 54,00 % | 100,00 % | +46,00 pts | DeepSeek-V3.2 (88,20 %) |
| PrismOPA (Rego v1) | 0,00 % | 68,00 % | +68,00 pts | Gemma-4-31B-IT (50,60 %) |
| PrismHelm (Helm v3.16.4) | 1,00 % | 82,00 % | +81,00 pts | Qwen3.6-35B-A3B (57,80 %) |
| Macro 15 dominios (n=1.500) | 43,67 % | 87,13 % | +43,46 pts | — |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores proceden únicamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 5,3 GB y el archivo principal es Q4_K_M, por lo que se necesita aproximadamente 5,5-6 GB de memoria (VRAM o RAM) para cargar los pesos, más overhead de contexto KV. Con contextos largos la demanda de memoria crece de forma proporcional.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría en GPUs consumer con 8 GB o más de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 8 GB, RTX 4070, RTX 4080, RTX 4090) y en GPUs de datacenter (A10, L4, A100, H100) sin problema de capacidad.
- Cabe en GPU consumer: sí, con 8 GB de VRAM o más; con menos VRAM puede ejecutarse parcialmente en CPU mediante offloading de capas en llama.cpp.
- Opciones de despliegue: Ollama (ollama run hf.co/flintglass/Gemma-4-E4B-PrismCloud-v4-GGUF:Q4_K_M), llama.cpp (llama-cli con -hf y -hff), LM Studio. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo API, aunque no se detalla el servidor concreto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card incluye referencias a modelos frontera zero-shot en algunos dominios, pero no una comparativa completa de parámetros, contexto y licencia. A continuación se compara con el modelo base y con las referencias frontera que aparecen en la propia model card, indicando los datos disponibles.

| Modelo | Parámetros | Contexto | Rendimiento en los dominios evaluados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismCloud-v4-GGUF (Q4_K_M) | 7,46 B | no disponible | Macro 87,13 % (n=1.500) | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-e4b-it (base) | no disponible | no disponible | Macro 43,67 % (n=1.500) | no disponible en esta ficha | Hugging Face |
| GPT-OSS-120B (zero-shot) | 120 B | no disponible | Terraform 87,60 % | no disponible en esta ficha | no disponible en esta ficha |
| DeepSeek-V3.2 (zero-shot) | no disponible | no disponible | Proto 86,60 %, CFN 49,60 %, Compose 100 %, GitLab CI 88,20 % | no disponible en esta ficha | no disponible en esta ficha |
| Gemma-4-31B-IT (zero-shot) | 31 B | no disponible | Postgres 99,80 %, PromQL 68,00 %, Ansible 77,60 %, OPA 50,60 % | no disponible en esta ficha | no disponible en esta ficha |
| Qwen3.8-27B (zero-shot) | 27 B | no disponible | CEL 90,00 %, NGINX 89,20 % | no disponible en esta ficha | no disponible en esta ficha |
| Qwen3.6-35B-A3B (zero-shot) | 35 B (A3B MoE) | no disponible | Helm 57,80 % | no disponible en esta ficha | no disponible en esta ficha |

Conviene señalar que las cifras de los modelos frontera proceden de la model card del autor y corresponden a evaluación zero-shot (n=500), no necesariamente al mismo protocolo que la evaluación del modelo ajustado (n=100 por dominio). En varios dominios (CFN, Helm, OPA, PromQL, Ansible) el modelo ajustado de 7,46 B supera a los modelos frontera citados; en otros (Terraform, CEL, NGINX, Postgres) queda por debajo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. Al estar ajustado exclusivamente sobre corpus de DevOps/cloud-native en inglés, es previsible un sesgo fuerte hacia ese vocabulario y estilo de salida.
- Riesgo de alucinación: los benchmarks se basan en validación ejecutable con compiladores y linters reales, lo que reduce pero no elimina el riesgo de generar configuraciones sintácticamente válidas pero semánticamente incorrectas o inseguras. Las tasas de acierto por dominio oscilan entre el 64 % (Terraform) y el 100 % (Kubernetes, CloudFormation, Compose, Ansible, GitLab CI), por lo que en Terraform, OPA, PromQL, CEL, NGINX, Proto, Helm y GitHub Actions sigue habiendo un porcentaje significativo de fallos.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de inglés ("en"), por lo que no debe esperarse buen rendimiento en castellano ni en otros idiomas. La longitud de contexto no está documentada, lo que impide planificar tareas que requieran ventanas largas.
- Restricciones de licencia: la licencia declarada es Apache-2.0, que permite uso comercial con atribución y sin restricciones copyleft. No obstante, conviene revisar la licencia del modelo base google/gemma-4-e4b-it, que no se detalla en la información proporcionada y podría imponer condiciones adicionales.
- Caveats para producción: las cifras de rendimiento proceden exclusivamente de la model card del autor, sin verificación independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad. El modelo está orientado a generación de artefactos de infraestructura, por lo que cualquier salida debe pasar por revisión humana y por los validadores correspondientes antes de aplicarse en entornos reales. La cuantización Q4_K_M introduce pérdida de precisión respecto al BF16 original, aunque la model card no publica la degradación exacta por dominio tras cuantizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud-v4-GGUF
- Modelo base (ajuste fino): https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud-v4
- Corpus de entrenamiento (enlaces derivados de los tags de la model card):
  - https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismCompose-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismGitLabCI-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
  - https://huggingface.co/datasets/flintglass/PrismHelm-Hard-Corpus
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales asociados a este modelo.
