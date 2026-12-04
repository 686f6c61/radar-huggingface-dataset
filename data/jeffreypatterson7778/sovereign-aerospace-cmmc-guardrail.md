# JeffreyPatterson7778/sovereign-aerospace-cmmc-guardrail

## Resumen

`sovereign-aerospace-cmmc-guardrail` es un repositorio publicado en Hugging Face por el usuario JeffreyPatterson7778 bajo el paraguas de lo que el autor denomina "Portfolio 4: Defense, Aerospace & Critical Infrastructure". No se trata de un modelo de lenguaje con pesos entrenados, sino de un paquete de artefactos de gobernanza, cumplimiento normativo y seguridad operativa orientado a despliegues de LLM en entornos air-gapped de defensa y aeroespacial.

El repositorio agrupa configuraciones de contenedores endurecidos, un validador criptografico de modelos, documentacion de arquitectura de defensa adversarial basada en MITRE ATLAS y una matriz de controles CMMC 2.0 / FedRAMP High. El objetivo declarado es servir de capa de guardrail y cumplimiento para contratistas que ejecutan modelos locales sobre datos CUI (Controlled Unclassified Information) sin salida a Internet.

La relevancia del artefacto es documental y de procesos: no aporta capacidades de inferencia propias ni pesos, y su utilidad depende de integrarse con un LLM real desplegado en la infraestructura del adoptante. Tanto el numero de descargas como el de likes es cero en el momento de la consulta, y la model card no declara parametros, contexto ni arquitectura de red neuronal alguna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo neuronal; es un paquete de artefactos de gobernanza y seguridad) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio incluye `docker-compose.yml`, `cmmc_crypto_validator.py`, documentacion Markdown, PDF y CSV) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado. El repositorio se compone de artefactos de infraestructura y cumplimiento: una topologia Docker endurecida (`read_only: true`, `cap_drop: [ALL]`, red `internal: true` para garantizar cero egreso), un validador criptografico SHA-256 de pesos de modelo, un escaner de opcodes maliciosos en ficheros pickle, y un generador de scorecard de cumplimiento CMMC 2.0 que produce `cmmc_compliance_scorecard.json`.

El componente de defensa adversarial se describe en `MITRE_ATLAS_Adversarial_Defense.md` como una arquitectura de vetting dual-LLM en ingreso y egreso, disenada para mitigar prompt injection (AML.T0051), exfiltracion de CUI (AML.T0024) y manipulacion de cadena de suministro (AML.T0010). El playbook `CMMC_FedRAMP_Sovereign_Playbook.pdf` y la matriz `cmmc_2_0_control_matrix.csv` definen fronteras de datos FedRAMP High, controles CMMC 2.0 Level 2 y un protocolo de kill-switch de 60 segundos alineado con DFARS 72 horas. No se documenta ningun dataset, numero de tokens, RLHF ni innovacion de decodificacion.

## Capacidades

- Validacion criptografica de integridad de pesos de modelo mediante SHA-256 antes del despliegue.
- Deteccion de opcodes maliciosos en artefactos pickle, relevante para modelos distribuidos en formato Python serializado.
- Generacion automatica de scorecard de cumplimiento CMMC 2.0 Level 2 en JSON.
- Topologia de contenedores de cero egreso con red interna y capacidades eliminadas.
- Arquitectura de vetting dual-LLM para filtrar entradas y salidas frente a prompt injection y exfiltracion.
- Mapeo de controles a NIST SP 800-171/172, FedRAMP High, MITRE ATLAS y DoD RAI Toolkit.
- Protocolo de respuesta a incidentes con kill-switch de 60 segundos y notificacion DFARS en 72 horas.
- No proporciona generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues propias.

## Casos de uso

- Despliegue de LLM en red air-gapped de contratista de defensa: el paquete aporta la topologia Docker sin egreso y el validador SHA-256 para verificar que los pesos desplegados son los auditados, requisito habitual en entornos CMMC 2.0 Level 2.
- Auditoria de cadena de suministro de modelos: el escaner de opcodes pickle permite revisar artefactos descargados antes de cargarlos en produccion, cubriendo la mitigacion AML.T0010 de MITRE ATLAS.
- Preparacion de evaluacion CMMC 2.0: la matriz `cmmc_2_0_control_matrix.csv` y el scorecard JSON sirven como evidencia documental para revisores de acreditacion.
- Diseno de defensa contra prompt injection en pipelines RAG: el documento de defensa adversarial describe el patron dual-LLM de ingreso/egreso aplicable a asistentes internos que procesan telemetria o logs de mantenimiento.
- Respuesta a incidentes en infraestructura critica: el protocolo de kill-switch de 60 segundos y notificacion DFARS en 72 horas se integra en runbooks de operaciones de seguridad.
- Gobierno de IA alineado con ISO 42001: los tags del repositorio y el playbook permiten mapear controles a un sistema de gestion de IA certificable.
- Formacion y concienciacion interna: el material PDF y Markdown sirve para briefings a comites de direccion sobre fronteras de datos FedRAMP High.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM para el repositorio en si: no contiene pesos ni motor de inferencia.
- El despliegue de referencia es Docker Compose sobre host Linux; el consumo depende del LLM que el adoptante integre.
- El validador SHA-256 y el escaner de pickle son procesos ligeros de CPU, sin requisito de GPU.
- Para el LLM subyacente, el hardware debe dimensionarse segun el modelo elegido por el contratista; no se especifica en la model card.
- Opciones de despliegue: Docker / Docker Compose; compatible con cualquier runtime de inferencia (vLLM, llama.cpp, TGI) que el adoptante instale dentro de la topologia de cero egreso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| sovereign-aerospace-cmmc-guardrail | Paquete de gobernanza y seguridad | no disponible | no disponible | MIT | Artefactos Docker, validador criptografico, playbook CMMC/FedRAMP |
| Modelos open source tipo Llama, Mistral o Qwen | LLM con pesos | 7B-70B+ | 8k-128k+ | licencias variables | Aportan inferencia; no incluyen controles CMMC ni validador de integridad |
| Frameworks de guardrails (por ejemplo, NeMo Guardrails, Guardrails AI) | Libreria de filtrado | no aplica | no aplica | Apache 2.0 / MIT | Se centran en filtrado de E/S; no cubren cumplimiento CMMC ni cadena de suministro |

La comparativa directa no es posible en terminos de calidad de modelo porque este repositorio no compite en la categoria de LLM. Su comparable natural son suites de cumplimiento y seguridad para despliegues de IA, no modelos generativos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede evaluarse con MMLU, HumanEval o GSM8K.
- Cero descargas y cero likes en el momento de la consulta; sin evidencia de adopcion ni validacion externa.
- Autor individual sin reputacion verificable en el ecosistema; conviene auditar cada script antes de usarlo en produccion.
- La model card es fundamentalmente material de marketing de portfolio; no incluye pruebas, resultados de auditoria ni referencias a certificaciones reales.
- El mapeo a CMMC 2.0, FedRAMP High y NIST SP 800-171 es declarativo; no sustituye una evaluacion formal por un C3PAO acreditado.
- Los scripts Python (`cmmc_crypto_validator.py`) no se han revisado en esta ficha; podrian contener dependencias o comportamientos no documentados.
- Licencia MIT permite uso comercial, pero la responsabilidad de cumplimiento normativo recae integramente en el adoptante.
- No se declaran idiomas soportados ni sesgos porque no hay modelo; cualquier sesgo o alucinacion proviene del LLM que se integre con estos guardrails.
- Riesgo de falsa sensacion de seguridad: disponer de un scorecard JSON no equivale a estar en conformidad CMMC.

## Enlaces

- Hugging Face: https://huggingface.co/JeffreyPatterson7778/sovereign-aerospace-cmmc-guardrail
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
