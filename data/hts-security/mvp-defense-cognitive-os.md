# hts-security/mvp-defense-cognitive-os

## Resumen

MVP Defense Cognitive OS es un repositorio de infraestructura y plataforma publicado por el usuario `hts-security` en Hugging Face bajo el identificador `hts-security/mvp-defense-cognitive-os`. No obstante, pese a estar alojado en un espacio destinado a modelos, su contenido no describe un modelo de lenguajes entrenado, sino un stack de despliegue de IA soberana endurecida: un paquete de infraestructura como codigo (Terraform, OpenStack, Ansible, Kubernetes) que orquesta modelos de terceros (Mistral, Llama, Qwen y Gemma) mediante vLLM y TGI sobre infraestructura SecNumCloud 3.2, con capas de RAG cifrado, guardrails en tiempo de ejecucion, agentes en sandbox, observabilidad completa y red team continuo.

El objetivo declarado del autor es desplegar en menos de 30 dias una plataforma de IA soberana conforme a ANSSI PA-102, ISO 42001, DORA Art. 28, NIS2, AI Act y SecNumCloud 3.2, orientada a administraciones publicas, banca y operadores de importancia vital (OIV). El repositorio se presenta con clasificacion "DIFFUSION RESTREINTE", version 1.0.0 y fecha 2026-12-26.

Para evaluadores tecnicos, la relevancia de esta ficha radica precisamente en su naturaleza hibrida: no existe un fichero de pesos, arquitectura de transformer ni datos de entrenamiento propios. Es un artefacto de despliegue y conformidad, no un modelo. Toda vez que las fichas de esta serie analizan modelos, las especificaciones de arquitectura, parametros, contexto, cuantizacion, idiomas y licencia se marcan como no disponibles, procediendo en su lugar a documentar la arquitectura de sistema, los componentes orquestados y las implicaciones de hardware y licencia de los modelos subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de infraestructura y plataforma, no de un modelo. Orquesta modelos de terceros (Mistral, Llama, Qwen, Gemma) mediante vLLM y TGI |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene codigo de infraestructura, configuraciones y documentacion, no pesos) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado ni documenta proceso de entrenamiento, dataset, tokenizacion, RLHF, DPO o decodificacion especulativa. Su contenido es una arquitectura de sistema compuesta por los siguientes planos: ingreso y control de perimetro (ingress con WAF y TLS, API gateway con Kong o Traefik, autenticacion OIDC y mTLS), enrutado multi-LLM por criterios de coste, rendimiento y soberania, planos de inferencia con vLLM (con PagedAttention y continuous batching) y TGI, un subsistema de RAG seguro basado en Qdrant con integracion de KMS/HSM y ACL mediante OPA, un plano de agentes aislados con gVisor o Kata Containers y politicas Rego (LangGraph como framework de orquestacion), y un plano de guardrails con NeMo Guardrails, Granite Guardian y deteccion de anomalias por deriva de embeddings.

El repositorio se organiza en directorios de infraestructura (aprovisionamiento de bare-metal SecNumCloud en OVHcloud, bundles Mistral LLMaaS en Outscale, cluster Kubernetes con RKE2 o K3s, CNI, CSI, VLAN, balanceadores, DNS, mTLS, NetworkPolicies y gestion de claves en KMS/HSM), plataforma (vLLM, TGI, router, RAG, agentes, guardrails), seguridad (configuraciones NeMo con reglas de PII y deteccion de jailbreak, politicas OPA en Rego, deteccion de anomalias, SBOM con firma y verificacion, red team con Garak, PromptFoo y AutoGen), observabilidad (Grafana, Loki, Tempo, Prometheus y Langfuse), CI/CD (GitLab CI, GitHub Actions, ArgoCD y puertas de seguridad SAST, DAST, SCA y Garak en pipeline) y cumplimiento (plantillas EBIOS RM, documentacion y analisis de brechas ISO 42001, registro del Art. 28 de DORA y pruebas de resiliencia, reporte de incidentes NIS2 y evaluacion de conformidad con el AI Act).

## Capacidades

- Enrutado multi-LLM hacia Mistral, Llama, Qwen y Gemma, con seleccion por coste, rendimiento y soberania.
- RAG cifrado con integracion KMS/HSM, control de acceso mediante ACL de OPA y pseudonimizacion de datos.
- Guardrails en tiempo de ejecucion con NeMo Guardrails, Granite Guardian y deteccion de anomalias por deriva de embeddings.
- Aislamiento de agentes con gVisor o Kata Containers y politicas de codigo (Policy-as-code) en Rego.
- Deteccion y filtrado de PII y deteccion de jailbreak, segun la configuracion de guardrails incluida.
- Observabilidad de extremo a extremo con OpenTelemetry y exportacion a Grafana, Loki, Tempo, Prometheus y Langfuse.
- Red team automatizado y continuo con Garak, PromptFoo y AutoGen integrado en el pipeline de CI/CD.
- Generacion y firma de SBOM, con verificacion en cadena de suministro.
- Despliegue GitOps con ArgoCD y plantillas de CI para GitLab y GitHub Actions.
- Artefactos de conformidad para ANSSI PA-102, ISO 42001, DORA Art. 28, NIS2, AI Act y SecNumCloud 3.2.

## Casos de uso

- Despliegue de plataforma de IA generativa en administraciones publicas: el repositorio proporciona plantillas de aprovisionamiento sobre infraestructura SecNumCloud 3.2 con segmentacion de red, mTLS y politicas de red, lo que permite servicios de asistencia al ciudadano con control de perimetro y sin salida de datos a terceros no autorizados.
- Banca y entidades reguladas bajo DORA: el directorio de cumplimiento incluye el registro del Art. 28 y plantillas de pruebas de resiliencia operativa digital, que se pueden usar como evidencia documental para auditorias regulatorias.
- Operadores de importancia vital (OIV) sujetos a NIS2: las plantillas de reporte de incidentes y medidas de seguridad del directorio `compliance/nis2/` sirven de base para los procesos de notificacion obligatoria.
- Copiloto interno sobre documentacion sensible: el subsistema de RAG con Qdrant, cifrado mediante KMS/HSM, pseudonimizacion y ACL en OPA permite consultar repositorios documentales internos con control de acceso por identidad.
- Automatizacion de procesos con agentes: el plano de agentes con sandbox gVisor/Kata y politicas Rego restringe las acciones permitidas (tool calling, acceso a datos, llamadas a APIs) y reduce el radio de Impacto en caso de comportamiento anomalo.
- Evaluacion de robustez y red team continuo: Garak, PromptFoo y AutoGen integrados en las puertas de seguridad del pipeline permiten ejecutar campanas de pruebas adversarias en cada fusion de codigo.
- Observabilidad de coste y calidad de inferencia: el conjunto Grafana, Loki, Tempo, Prometheus y Langfuse permite correlacionar trazas, metricas y consumo por peticion, atribuyendo costes por equipo o aplicacion.
- Auditoria de cadena de suministro: la generacion y firma de SBOM en el pipeline se utilizaria como evidencia de trazabilidad de dependencias ante evaluaciones ISO 42001 o AI Act.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Como el repositorio no incluye un modelo propio, no es posible estimar VRAM de inferencia para un artefacto especifico. Los requisitos dependen de los modelos que se desplieguen con vLLM y TGI, que el autor cita como Mistral, Llama, Qwen y Gemma sin concretar versiones ni tamanos.
- El aprovisionamiento declarado es sobre bare-metal de OVHcloud (pods SecNumCloud 3.2) y bundles LLMaaS de Outscale, lo que implica GPUs de centro de datos; el autor no especifica modelos de GPU.
- No se indica si alguno de los modelos orquestados cabe en GPU de consumo; el repositorio esta orientado a despliegue en infraestructura de nube soberana.
- Opciones de despliegue: vLLM (con PagedAttention y continuous batching), TGI, Kubernetes con RKE2 o K3s, enrutado con Kong o Traefik y despliegue GitOps con ArgoCD.
- Latencia y throughput no disponibles: no se publican mediciones de tokens por segundo ni percentiles de latencia.
- Ademas de GPU, el stack requiere servicios de KMS/HSM para claves, almacenamiento persistente para Qdrant, y un plano de observabilidad con almacenamiento para Loki, Tempo y Prometheus.

## Comparativa con modelos similares

No procede una comparativa con modelos de lenguajes, ya que el artefacto no es un modelo. Se ofrece una comparativa de naturaleza equivalente, frente a otras vias de despliegue de IA soberana:

| Criterio | MVP Defense Cognitive OS | Despliegue auto-gestionado estandar | Servicios LLMaaS soberanos |
|---|---|---|---|
| Naturaleza | Paquete de infraestructura y conformidad | Infraestructura construida a medida | Servicio gestionado por proveedor |
| Modelos incluidos | No incluye pesos; orquesta Mistral, Llama, Qwen y Gemma | A eleccion del operador | Catalogo del proveedor (p. ej. bundles Mistral en Outscale) |
| Guardrails | NeMo Guardrails, Granite Guardian, deteccion de anomalias | No incluidos por defecto | Segun proveedor, no disponible |
| Cumplimiento | Plantillas para ANSSI PA-102, ISO 42001, DORA, NIS2, AI Act, SecNumCloud 3.2 | Responsabilidad del operador | Gestionado por el proveedor con alcance variable |
| Observabilidad | OpenTelemetry con Grafana, Loki, Tempo, Prometheus y Langfuse | Se construye aparte | Instrumentacion del proveedor |
| Licencia del artefacto | no disponible | No aplica | Comercial o de servicio |

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguajes: cualquier uso que requiera evaluar pesos, cuantizaciones, arquitectura de transformer o capacidades linguisticas carece de informacion en esta fuente.
- La licencia no esta declarada en la model card ni en los metadatos de Hugging Face; sin licencia explicita no puede asumirse permiso de uso comercial, redistribucion ni modificacion.
- La model card indica clasificacion DIFFUSION RESTREINTE y uso orientado a administraciones, banca y OIV, lo que implica requisitos regulatorios adicionales que el evaluador debe verificar antes de reutilizar el codigo.
- Los metadatos de Hugging Face indican cero descargas y cero likes, y el pipeline no esta definido: no existe evidencia publica de validacion, pruebas o uso real.
- Las mencionas a conformidad (ANSSI PA-102, ISO 42001, DORA Art. 28, NIS2, AI Act, SecNumCloud 3.2) proceden unicamente de la declaracion del autor; no se aporta certificacion, auditoria externa ni informe que las respalde.
- No se documentan sesgos, tasas de alucinacion, limitaciones de idioma ni comportamiento del router multi-LLM, dado que esas propiedades pertenecen a los modelos orquestados y no son evaluadas en este repositorio.
- La informacion sobre componentes figura mayoritariamente en descripciones y diagramas de la model card; la model card queda truncada en la seccion de documentacion (`docs/`), por lo que el contenido completo del repositorio no es verificable desde la informacion disponible.
- El parrafo en castellano de esta ficha se redacta a partir de una model card escrita en frances; conviene revisar traducciones de terminos tecnicos antes de citarla en documentacion propia.

## Enlaces

- [Repositorio en Hugging Face: hts-security/mvp-defense-cognitive-os](https://huggingface.co/hts-security/mvp-defense-cognitive-os)
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, demos o repositorios asociados.
