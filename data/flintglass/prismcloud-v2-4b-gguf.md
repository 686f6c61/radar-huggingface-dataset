# flintglass/PrismCloud-v2-4B-GGUF

## Resumen

PrismCloud-v2-4B-GGUF es la cuantización GGUF en formato Q4_K_M de PrismCloud-v2-4B, un modelo de lenguaje de 4.205.751.296 parámetros (~4,2 mil millones) desarrollado por flintglass y especializado en generación de artefactos de infraestructura cloud, DevOps, IaC y configuración. El modelo cubre doce dominios concretos: GitHub Actions, Kubernetes, Docker, Terraform, protobuf/gRPC, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Docker Compose y Ansible.

La propuesta de valor es la verificación de ejecución (execution-verified): cada salida se valida con compiladores o linters reales (protoc, cfn-lint, ansible-core, libpg_query, promql-parser, crossplane AST de NGINX, etc.) en lugar de evaluarse con métricas de similitud textual. Según la model card, el modelo base parte de Qwen/Qwen3.5-4B y mejora la tasa de aprobación agregada en los doce dominios del 37,67 % al 90,00 % (+52,33 puntos) sobre n=1.500 casos.

Su relevancia práctica radica en que ofrece un modelo local de 4B ejecutable en hardware de consumo (formato GGUF Q4_K_M, repo de 2,7 GB) con licencia Apache-2.0, pensado para flujos de trabajo con Ollama, llama.cpp o LM Studio donde la privacidad y la latencia importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante; modelo base Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras variantes en la información disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama / LM Studio) |

## Arquitectura y entrenamiento

La información disponible indica que PrismCloud-v2-4B es un fine-tuning sobre el modelo base Qwen/Qwen3.5-4B (transformers, ~4,2B parámetros) y que la versión publicada aquí es una cuantización Q4_K_M en GGUF, generada a partir del modelo fusionado en BF16. No se especifican en la model card detalles de la arquitectura interna (número de capas, dimensiones de atención, tipo de atención o si emplea alguna técnica híbrida), ni el número total de tokens de entrenamiento.

El entrenamiento se realizó sobre doce corpus propios de tipo "Hard-Corpus", uno por dominio: PrismGHA, PrismK8s, PrismDocker, PrismTerraform, PrismProto, PrismPostgres, PrismCEL, PrismPromQL, PrismNginx, PrismCFN, PrismCompose y PrismAnsible. La innovación técnica destacada es el enfoque execution-verified: las respuestas se validan con compiladores y linters reales de cada dominio (por ejemplo, protoc para Proto3, cfn-lint para CloudFormation, ansible-core para playbooks, libpg_query para PostgreSQL 17, promql-parser para PromQL, crossplane AST de NGINX, Compose Spec Draft 2020-12). No se mencionan en la información disponible detalles sobre RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de manifiestos y configuración de infraestructura en doce dominios específicos: GitHub Actions, Kubernetes (multi-documento YAML), Dockerfiles multi-stage, Terraform HCL2 (AWS/GCP/Azure), Proto3/gRPC, PostgreSQL (consultas y RLS), CEL, PromQL, NGINX, CloudFormation, Docker Compose y Ansible.
- Generación de código y configuración verificable: las salidas están pensadas para pasar validadores reales de cada dominio.
- Conversacional: el modelo está etiquetado como `conversational` en metadatos del Hub.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible`.
- Capacidades de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: únicamente inglés según el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Generación de playbooks de Ansible: el modelo alcanza un 100 % de aprobación en el dominio PrismAnsible (n=125) frente al 5,60 % del base Qwen3.5-4B, lo que lo hace adecuado para generar playbooks validados con ansible-core en flujos de automatización de configuración.
- Plantillas de CloudFormation: con un 100 % de aprobación en PrismCFN (frente al 0 % del base y al 49,60 % del mejor modelo frontier zero-shot), encaja en pipelines que requieren stacks válidos según cfn-lint antes de desplegar en AWS.
- Configuración de NGINX: 100 % de aprobación en PrismNginx según crossplane AST; útil para generar bloques de servidor, upstreams y reglas de proxy reverso en entornos gestionados.
- Manifiestos de Kubernetes multi-documento: 99,20 % de aprobación en PrismK8s (frente al 16 % del base), aplicable a la generación de Deployments, Services y demás objetos YAML para clusters de producción.
- Consultas y políticas de PostgreSQL: 96,80 % en PrismPostgres (validado con libpg_query PG17 y RLS), útil para generar consultas complejas y políticas de seguridad a nivel de fila.
- Definiciones de API gRPC/Proto3: 86,40 % en PrismProto (frente al 9,60 % del base), adecuado para generar ficheros .proto y stubs gRPC en procesos de diseño de APIs.
- Pipelines de CI/CD con GitHub Actions: 85,60 % en PrismGHA (+23,20 puntos sobre el base), útil para generar workflows de build, test y despliegue.
- Políticas con Google CEL: 85,60 % en PrismCEL, aplicable a la generación de reglas de autorización y validación en sistemas que usan CEL.
- Consultas de monitorización PromQL: 78,40 % en PrismPromQL (frente al 20 % del base), útil para generar alertas y paneles en sistemas de observabilidad.
- Dockerfiles multi-stage: 96,80 % en PrismDocker, aplicable a la generación de imágenes optimizadas en pipelines de contenedores.
- Terraform HCL2 multi-cloud: 61,60 % en PrismTerraform (frente al 32 % del base), aunque por debajo de modelos frontier zero-shot como GPT-OSS-120B (87,60 %), sigue siendo útil en entornos locales con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (n=125 por dominio, n=1.500 en total, medidos sobre el modelo fusionado en BF16 antes de la cuantización Q4_K_M):

| Dominio (compilador de verificación) | Base Qwen3.5-4B | PrismCloud-v2-4B | Ganancia | Mejor frontier zero-shot (n=500) |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions CI/CD) | 62,40 % | 85,60 % | +23,20 pts | - |
| PrismK8s (Kubernetes multi-doc YAML) | 16,00 % | 99,20 % | +83,20 pts | - |
| PrismDocker (Dockerfiles multi-stage) | 86,40 % | 96,80 % | +10,40 pts | - |
| PrismTerraform (AWS/GCP/Azure HCL2) | 32,00 % | 61,60 % | +29,60 pts | GPT-OSS-120B (87,60 %) |
| PrismProto (protoc Proto3 + gRPC) | 9,60 % | 86,40 % | +76,80 pts | DeepSeek-V3.2 (86,60 %) |
| PrismPostgres (libpg_query PG17 + RLS) | 62,40 % | 96,80 % | +34,40 pts | Gemma-4-31B-IT (99,80 %) |
| PrismCEL (Google CEL, 12 casos) | 14,40 % | 85,60 % | +71,20 pts | Qwen3.8-27B (90,00 %) |
| PrismPromQL (promql-parser Rust + TSDB) | 20,00 % | 78,40 % | +58,40 pts | Gemma-4-31B-IT (68,00 %) |
| PrismNginx (NGINX crossplane AST) | 50,40 % | 100,00 % | +49,60 pts | Qwen3.8-27B (89,20 %) |
| PrismCFN (cfn-lint CloudFormation) | 0,00 % | 100,00 % | +100,00 pts | DeepSeek-V3.2 (49,60 %) |
| PrismCompose (Compose Spec 2020-12) | 92,80 % | 89,60 % | -3,20 pts | DeepSeek-V3.2 (100,00 %) |
| PrismAnsible (ansible-core) | 5,60 % | 100,00 % | +94,40 pts | Gemma-4-31B-IT (77,60 %) |
| **Media macro 12 dominios** | **37,67 %** | **90,00 %** | **+52,33 pts** | — |

Nota: estos resultados corresponden al modelo fusionado en BF16, no a la cuantización Q4_K_M publicada en este repositorio. No hay benchmarks de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF Q4_K_M pesa 2,7 GB, por lo que la inferencia cabe holgadamente en GPUs con 4-6 GB de VRAM; con overhead de contexto, se recomienda al menos 6-8 GB para ventanas amplias.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090) es suficiente; también puede ejecutarse en CPU con llama.cpp. No se requieren A100/H100.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con 6 GB o más de VRAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismCloud-v2-4B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf flintglass/PrismCloud-v2-4B-GGUF -hff PrismCloud-v2-4B-Q4_K_M.gguf`), LM Studio. No se menciona soporte para vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en los 12 dominios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **PrismCloud-v2-4B-GGUF** | ~4,2B | No disponible | 90,00 % macro (n=1.500) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | 37,67 % macro | No disponible en la información | HF |
| GPT-OSS-120B (frontier zero-shot) | 120B | No disponible | Mejor en Terraform (87,60 %) | No disponible en la información | No disponible |
| DeepSeek-V3.2 (frontier zero-shot) | No disponible | No disponible | Mejor en Proto (86,60 %), Compose (100 %) | No disponible en la información | No disponible |
| Gemma-4-31B-IT (frontier zero-shot) | 31B | No disponible | Mejor en Postgres (99,80 %), PromQL (68,00 %), Ansible (77,60 %) | No disponible en la información | No disponible |

La comparativa muestra que, en su rango de tamaño (4B), PrismCloud-v2-4B supera ampliamente a su base y compite o supera a modelos frontier mucho mayores en dominios específicos como NGINX, CloudFormation y Ansible, aunque queda por detrás en Terraform, Compose y Postgres frente a modelos de 31B-120B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado únicamente en inglés y en dominios técnicos concretos, el rendimiento fuera de esos dominios puede degradarse.
- Riesgo de alucinación: como todo modelo de 4B, puede generar configuraciones sintácticamente plausibles pero semánticamente incorrectas; la verificación con los compiladores/linters del dominio es imprescindible en producción.
- Limitaciones de contexto o idioma: solo inglés; no se especifica la longitud de contexto soportada. El modelo está especializado en doce dominios concretos y no se ha evaluado en tareas generales (matemáticas, razonamiento, código fuera de DevOps).
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: los benchmarks publicados se midieron sobre el modelo fusionado en BF16, no sobre la cuantización Q4_K_M; el rendimiento real de la versión cuantizada puede diferir. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria independiente. No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agénticos sin capas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismCloud-v2-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCloud-v2-4B
- Corpus de entrenamiento (referenciados en la model card):
  - flintglass/PrismGHA-Hard-Corpus
  - flintglass/PrismK8s-Hard-Corpus
  - flintglass/PrismDocker-Hard-Corpus
  - flintglass/PrismTerraform-Hard-Corpus
  - flintglass/PrismProto-Hard-Corpus
  - flintglass/PrismPostgres-Hard-Corpus
  - flintglass/PrismCEL-Hard-Corpus
  - flintglass/PrismPromQL-Hard-Corpus
  - flintglass/PrismNginx-Hard-Corpus
  - flintglass/PrismCFN-Hard-Corpus
  - flintglass/PrismCompose-Hard-Corpus
  - flintglass/PrismAnsible-Hard-Corpus
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
