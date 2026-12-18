# flintglass/Gemma-4-E4B-PrismCloud-v2-GGUF

## Resumen

Gemma-4-E4B-PrismCloud-v2-GGUF es la cuantizacion en formato GGUF (Q4_K_M) del modelo ajustado `flintglass/Gemma-4-E4B-PrismCloud-v2`, un derivado de `google/gemma-4-e4b-it` especializado en generacion y verificacion de configuracion de infraestructura cloud-native, DevOps, IaC, politicas y SRE. Lo publica el usuario `flintglass` en Hugging Face y esta pensado para ejecutarse en local con Ollama, llama.cpp o LM Studio.

El modelo cubre 12 dominios concretos: GitHub Actions, Kubernetes, Dockerfiles multi-stage, Terraform (HCL2 para AWS/GCP/Azure), protobuf/gRPC, PostgreSQL (libpg_query PG17 y RLS), Google CEL, PromQL, NGINX, AWS CloudFormation, Docker Compose y Ansible. El ajuste se realizo sobre corpus propios etiquetados como "execution-verified", es decir, validados mediante compiladores o linters reales (cfn-lint, ansible-core, promql-parser, crossplane AST de NGINX, etc.).

La relevancia practica del modelo radica en que un modelo pequeno (los metadatos del Hub indican 7.463.013.674 parametros en los pesos completos) alcanza un 88,20 % de macro All-Pass@1 en los 12 dominios, frente al 48,80 % del modelo base `google/gemma-4-e4b-it`, una mejora de +39,40 puntos. La cuantizacion Q4_K_M reduce el repo a 5,3 GB, lo que permite despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de `google/gemma-4-e4b-it`) |
| Parametros totales | 7.463.013.674 (metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la model card; el modelo es un ajuste fino de `google/gemma-4-e4b-it`, por lo que hereda la arquitectura transformer de la familia Gemma 4. El ajuste se realizo con 12 corpus propios del autor, uno por dominio: PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus y PrismAnsible-Hard-Corpus.

La innovacion tecnica destacable es el uso de verificacion por ejecucion ("execution-verified"): las salidas se validan con compiladores, linters o parsers reales de cada dominio (por ejemplo, cfn-lint para CloudFormation, ansible-core para playbooks, promql-parser para PromQL, crossplane AST de NGINX para configuracion de NGINX, libpg_query PG17 para PostgreSQL). No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. La cuantizacion Q4_K_M se genero a partir de los pesos fusionados en BF16.

## Capacidades

- Generacion de configuracion y codigo de infraestructura en 12 dominios especializados: GitHub Actions, Kubernetes, Dockerfiles, Terraform, protobuf/gRPC, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Docker Compose y Ansible.
- Razonamiento tecnico orientado a validacion sintactica y semantica de configuraciones.
- Generacion de manifiestos multi-documento (por ejemplo, bundles de Kubernetes YAML).
- Generacion de playbooks de Ansible, stacks de CloudFormation, ficheros HCL2 de Terraform y pipelines de CI/CD.
- Generacion de consultas PromQL y politicas CEL.
- Capacidad conversacional (tag `conversational` en el Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (`language: en`).
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de manifiestos de Kubernetes: el modelo produce bundles YAML multi-documento con un 100,00 % de All-Pass@1 en la evaluacion PrismK8s, adecuado para scaffolding de despliegues y revisiones de configuracion en local.
- Pipelines de CI/CD con GitHub Actions: genera workflows validos con un 84,00 % de All-Pass@1 en PrismGHA, util para crear plantillas de pipelines a partir de requisitos en lenguaje natural.
- Infraestructura como codigo en Terraform: produce HCL2 para AWS, GCP y Azure con un 63,20 % de All-Pass@1, util como asistente de scaffolding antes de pasar por `terraform validate` y `terraform plan`.
- Definiciones de API con protobuf y gRPC: con un 88,80 % de All-Pass@1 en PrismProto (frente al 5,60 % del base), sirve para generar ficheros `.proto` y stubs gRPC en local sin salida a servicios externos.
- Politicas y consultas de observabilidad: genera consultas PromQL (76,80 % All-Pass@1) y politicas CEL (82,40 %), aplicable a paneles de monitorizacion y reglas de autorizacion.
- Playbooks de Ansible y stacks de CloudFormation: con 92,00 % y 100,00 % de All-Pass@1 respectivamente, adecuado para automatizacion de aprovisionamiento y configuracion en entornos donde los datos no pueden salir a la nube.
- Configuracion de proxy y balanceo con NGINX: 91,20 % de All-Pass@1 en PrismNginx, util para generar bloques `server`, `upstream` y reglas de reescritura.
- Revision de seguridad y politicas en PostgreSQL: 92,00 % de All-Pass@1 en PrismPostgres, aplicable a la generacion de politicas RLS y consultas validadas con libpg_query.
- Despliegue de asistente DevOps local: al ser un GGUF Q4_K_M de 5,3 GB, se puede ejecutar con Ollama o llama.cpp en estaciones de trabajo y portatiles con GPU de consumo, sin enviar configuracion sensible a APIs externas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (n = 1.500, BF16 fusionado antes de Q4_K_M; n = 125 por dominio):

| Dominio y compilador de verificacion | Base `google/gemma-4-e4b-it` | Gemma-4-E4B-PrismCloud-v2 | Ganancia | Top frontier zero-shot (n=500) |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions CI/CD) | 54,40 % | 84,00 % | +29,60 pts | - |
| PrismK8s (Kubernetes multi-doc YAML) | 80,80 % | 100,00 % | +19,20 pts | - |
| PrismDocker (Dockerfiles multi-stage) | 94,40 % | 89,60 % | -4,80 pts | - |
| PrismTerraform (HCL2 AWS/GCP/Azure) | 39,20 % | 63,20 % | +24,00 pts | GPT-OSS-120B (87,60 %) |
| PrismProto (protoc Proto3 + gRPC) | 5,60 % | 88,80 % | +83,20 pts | DeepSeek-V3.2 (86,60 %) |
| PrismPostgres (libpg_query PG17 + RLS) | 100,00 % | 92,00 % | -8,00 pts | Gemma-4-31B-IT (99,80 %) |
| PrismCEL (Google CEL Policy 12-case) | 35,20 % | 82,40 % | +47,20 pts | Qwen3.8-27B (90,00 %) |
| PrismPromQL (promql-parser Rust + TSDB) | 17,60 % | 76,80 % | +59,20 pts | Gemma-4-31B-IT (68,00 %) |
| PrismNginx (NGINX crossplane AST) | 64,80 % | 91,20 % | +26,40 pts | Qwen3.8-27B (89,20 %) |
| PrismCFN (cfn-lint CloudFormation) | 0,00 % | 100,00 % | +100,00 pts | DeepSeek-V3.2 (49,60 %) |
| PrismCompose (Compose Spec Draft 2020-12) | 79,20 % | 98,40 % | +19,20 pts | DeepSeek-V3.2 (100,00 %) |
| PrismAnsible (ansible-core playbooks) | 14,40 % | 92,00 % | +77,60 pts | Gemma-4-31B-IT (77,60 %) |
| Macro promedio 12 dominios (n=1.500) | 48,80 % | 88,20 % | +39,40 pts | - |

Notas: en PrismDocker (-4,80 pts) y PrismPostgres (-8,00 pts) el ajuste empeora ligeramente respecto al base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en Q4_K_M (el repo GGUF ocupa 5,3 GB), mas overhead de contexto KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, A10, L4, A100, H100. En cualquier GPU con >= 8 GB de VRAM deberia caber comodamente; con 6-8 GB puede requerir offload parcial de capas a CPU.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismCloud-v2-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf flintglass/Gemma-4-E4B-PrismCloud-v2-GGUF -hff Gemma-4-E4B-PrismCloud-v2-Q4_K_M.gguf`), LM Studio. vLLM y TGI no estan mencionados en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Comparativa con modelos de referencia citados por el autor en la tabla de benchmarks (resultados zero-shot, n=500, del propio autor; no son resultados reproducidos de forma independiente):

| Modelo | Parametros | Contexto | PrismProto | PrismCFN | PrismAnsible | Licencia |
|---|---|---|---|---|---|---|
| Gemma-4-E4B-PrismCloud-v2 | 7,46 B (pesos completos) | no disponible | 88,80 % | 100,00 % | 92,00 % | Apache-2.0 |
| DeepSeek-V3.2 | no disponible | no disponible | 86,60 % | 49,60 % | no disponible | no disponible |
| Gemma-4-31B-IT | no disponible | no disponible | no disponible | no disponible | 77,60 % | no disponible |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| GPT-OSS-120B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

En PrismTerraform el mejor zero-shot frontier es GPT-OSS-120B con 87,60 % frente al 63,20 % de este modelo; en PrismCompose DeepSeek-V3.2 alcanza 100,00 % frente al 98,40 %; en PrismPostgres Gemma-4-31B-IT logra 99,80 % frente al 92,00 %. En PrismCFN, PrismProto, PrismCEL, PrismPromQL, PrismNginx y PrismAnsible el modelo ajustado supera o iguala a los modelos frontier citados. No se dispone de datos comparativos de parametros, contexto ni licencia de los modelos de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: el propio autor evalua mediante compiladores y linters reales, lo que implica que las salidas deben validarse siempre con las herramientas del dominio antes de aplicarlas en produccion.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles (`language: en`); no se especifica la longitud de contexto.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion y avisos de licencia. El modelo base es `google/gemma-4-e4b-it`, por lo que conviene revisar tambien los terminos del modelo original.
- Regresiones respecto al base: el ajuste empeora en PrismDocker (-4,80 pts) y PrismPostgres (-8,00 pts); en esos dominios puede ser preferible el modelo base o validacion adicional.
- Cobertura restringida a 12 dominios concretos: fuera de ellos el comportamiento puede degradarse respecto a un modelo generalista.
- La cuantizacion Q4_K_M introduce perdida de precision frente a BF16; los resultados reportados se midieron sobre BF16 fusionado antes de cuantizar, no sobre el GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no dispone de evaluacion independiente publica.
- La model card no documenta tool calling, agentes, vision ni thinking mode; no asumir estas capacidades sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud-v2-GGUF
- Modelo base (BF16): https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud-v2
- Modelo original: `google/gemma-4-e4b-it` (referenciado en la model card; no se proporciona URL directa)
- Corpus de entrenamiento citados: `flintglass/PrismGHA-Hard-Corpus`, `flintglass/PrismK8s-Hard-Corpus`, `flintglass/PrismDocker-Hard-Corpus`, `flintglass/PrismTerraform-Hard-Corpus`, `flintglass/PrismProto-Hard-Corpus`, `flintglass/PrismPostgres-Hard-Corpus`, `flintglass/PrismCEL-Hard-Corpus`, `flintglass/PrismPromQL-Hard-Corpus`, `flintglass/PrismNginx-Hard-Corpus`, `flintglass/PrismCFN-Hard-Corpus`, `flintglass/PrismCompose-Hard-Corpus`, `flintglass/PrismAnsible-Hard-Corpus` (todos en Hugging Face bajo el usuario `flintglass`)
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
