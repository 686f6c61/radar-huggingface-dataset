# free4848/qwen3.5-4b-aiops-mcp-triage

## Resumen

`free4848/qwen3.5-4b-aiops-mcp-triage` es un adaptador LoRA sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por el usuario free4848 y entrenado con Adaption Labs AutoScientist para la Adaptive Intelligence Challenge. Su proposito es especializar un modelo de 4.000 millones de parametros en triaje de incidentes de AIOps e ITSM: recibe alertas de produccion ruidosas, tickets, avisos CVE o peticiones de cambio (CRQ) y devuelve un unico objeto JSON estricto conforme al esquema Pydantic `IncidentTriageOutput`.

El modelo cubre clasificacion de categoria (infraestructura, base de datos, red, aplicacion, CVE de seguridad o peticion de cambio), severidad P1-P4, resumen de causa raiz, invocacion estructurada de herramientas FastMCP entre 8 herramientas de diagnostico y remediacion, y una compuerta de seguridad booleana (`requires_human_approval`) que se activa obligatoriamente en acciones destructivas o que cambian estado.

Es relevante porque demuestra un patron muy concreto de especializacion vertical de un modelo pequeno mediante LoRA: el adaptador pesa practicamente nada (el repositorio ocupa 0,0 GB) y se apoya en el base de 4B, de modo que puede desplegarse en GPU de consumo. El autor publica resultados de evaluacion sobre 200 casos con entidades disjuntas, con mejoras medidas en seleccion de herramienta MCP (92,5 % a 95,0 %) y coincidencia exacta de argumentos (66,5 % a 71,5 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-4B (PEFT) |
| Parametros totales | 4B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion, pero no se documenta) |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | peft (Transformers) |
| Pipeline | text-generation |
| Tamano del repositorio | 0,0 GB |
| Descargas / likes | 44 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer de 4.000 millones de parametros. No se documentan detalles internos de la arquitectura del base en la informacion disponible (ni atencion, ni ventana de contexto, ni tipo de tokenizador). El adaptador es un LoRA entrenado con el metodo `instruction` y formato de datos `chat` de Adaption Labs AutoScientist.

El conjunto de entrenamiento tiene 1.200 filas curadas, separadas de un split de evaluacion de 200 filas con entidades disjuntas (nombres de servicio, namespaces de Kubernetes, clusters de base de datos, identificadores CVE y CRQ no vistos). Se completaron 3 iteraciones de AutoScientist, con una tasa de victoria best de 0,5377. La mejor iteracion registro una progresion de perdida de entrenamiento de 0,8098 a 0,5859 y de evaluacion de 0,6686 a 0,5725. El autor indica que el mejor run LoRA se entreno durante 1 epoca (24 pasos), lo que explica en parte la calibracion limitada de severidad.

## Capacidades

- Generacion de texto con salida JSON estricta conforme al esquema `IncidentTriageOutput`.
- Clasificacion de incidentes en seis categorias: `infrastructure`, `database`, `network`, `application`, `security_cve` y `change_request`.
- Asignacion de severidad en cuatro niveles: P1, P2, P3 y P4.
- Resumen de causa raiz en una frase tecnica concisa.
- Invocacion de herramientas mediante FastMCP: seleccion de `tool_name` y generacion de `arguments` tipados entre 8 herramientas de diagnostico y remediacion.
- Compuerta de seguridad (`requires_human_approval`) que se fuerza a `true` en acciones destructivas o que cambian estado, como reinicios de pods, playbooks Ansible de CVE o failovers de replicas de base de datos.
- Generacion de una nota de siguiente accion operativa.
- Soporte de tool calling estructurado y salida estructurada.
- Capacidades multilingues: no disponibles (no declaradas).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Triaje automatico de alertas de produccion: el modelo recibe alertas ruidosas de monitorizacion y devuelve categoria, severidad y causa raiz en un JSON consumible por el sistema de guardias, reduciendo el tiempo de primera respuesta en centros de operaciones.
- Clasificacion de tickets ITSM: integrado en una cola de ServiceNow o Jira Service Management, asigna categoria y severidad P1-P4 y enruta el ticket al equipo adecuado sin intervencion humana en la primera pasada.
- Seleccion de herramienta MCP en agentes de operaciones: el campo `mcp_tool_call` permite que un orquestador ejecute directamente la herramienta diagnostica elegida (por ejemplo, consulta de metricas o de logs) con argumentos tipados, evitando prompts libres.
- Compuerta de seguridad en remediacion automatizada: antes de ejecutar reinicios de pods, playbooks Ansible de CVE o failovers de replicas, el campo `requires_human_approval` bloquea la accion y la escala a un operador, lo que encaja en flujos con aprobacion obligatoria.
- Gestion de avisos de seguridad CVE: el modelo clasifica avisos como `security_cve`, propone la herramienta de remediacion y marca la necesidad de aprobacion humana, util en equipos de seguridad que procesan boletines de forma masiva.
- Procesamiento de peticiones de cambio (CRQ): clasifica CRQ como `change_request`, resume el impacto tecnico y sugiere la siguiente accion operativa para el comite de cambios.
- Enrutamiento de incidentes en entornos Kubernetes multi-namespace: al haberse entrenado con entidades disjuntas, el adaptador generaliza a nombres de servicio y namespaces no vistos, lo que permite desplegarlo en clusters nuevos sin reentrenar.
- Evaluacion de calidad de triaje en pipelines CI/CD de operaciones: el arnes de evaluacion publicado (notebook de Kaggle y repositorio de GitHub) permite medir tasa de JSON valido, F1 de categoria y severidad, y exactitud de argumentos antes de promover una version del adaptador.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 200 casos de test con entidades disjuntas, evaluados en Kaggle T4 GPU:

| Metrica | Base Qwen3.5-4B (zero-shot) | Fine-tuned (LoRA) | Delta |
|---|---|---|---|
| Tasa de JSON crudo estricto | 1,0 | 1,0 | 0,0000 |
| Tasa de validez de esquema | 0,985 | 0,98 | -0,0050 |
| F1 macro de categoria | 0,8518 | 0,8277 | -0,0241 |
| F1 macro de severidad | 0,302 | 0,3166 | +0,0146 |
| Exactitud de seleccion de herramienta MCP | 0,925 | 0,95 | +0,0250 |
| Coincidencia exacta de argumentos de herramienta | 0,665 | 0,715 | +0,0500 |
| Exactitud de compuerta de seguridad | 0,97 | 0,975 | +0,0050 |
| Tasa de exito de triaje extremo a extremo | 0,33 | 0,335 | +0,0050 |

El autor senala que el cuello de botella principal es la calibracion de severidad P1-P4 (F1 macro en torno a 0,32), porque el prompt de sistema no fija umbrales SLA especificos de organizacion y el run ganador se entreno solo 1 epoca (24 pasos). La mejora mas clara del adaptador esta en la precision de tool calling, con +2,5 puntos en seleccion de herramienta y +5,0 puntos en coincidencia exacta de argumentos.

## Requisitos de hardware

- El adaptador LoRA es minimo (repositorio de 0,0 GB); el requisito real lo marca el modelo base Qwen3.5-4B.
- VRAM estimada para inferencia en bfloat16: en torno a 8-9 GB para el base de 4B mas overhead de activaciones; en cuantizacion 4 bits, aproximadamente 3-4 GB. Estas cifras son estimaciones basadas en el tamano del base, no datos publicados en la model card.
- GPU recomendadas: el autor evaluo en Kaggle T4 (16 GB), que es suficiente en bfloat16. Para produccion con mayor throughput se usarian A100, H100 o L40S.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bfloat16 (RTX 3060 12 GB, RTX 4070, RTX 4090) y en tarjetas de 6-8 GB con cuantizacion 4 bits.
- Opciones de despliegue: Transformers + PEFT (patron documentado en la model card con `AutoModelForImageTextToText` y `PeftModel.from_pretrained`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA, vLLM soporta adaptadores dinamicos, pero no hay confirmacion en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| free4848/qwen3.5-4b-aiops-mcp-triage | 4B (base) + LoRA | No disponible | Triaje AIOps/ITSM y tool calling MCP | Apache-2.0 | Hugging Face (44 descargas) |
| Qwen/Qwen3.5-4B | 4B | No disponible | Proposito general | No disponible en la informacion | Hugging Face (base) |
| Adaptadores LoRA de dominio publico (genericos) | Variable | Variable | Variable | Variable | No disponible como comparativa concreta |

No se dispone de datos de benchmarks de terceros para comparar con modelos equivalentes de triaje ITSM; la unica comparativa publicada es la del propio adaptador frente a su base zero-shot, incluida en la seccion de benchmarks.

## Limitaciones y advertencias

- Calibracion de severidad debil: F1 macro de severidad en torno a 0,3166 y tasa de exito extremo a extremo del 33,5 %, segun el propio autor. No usar la severidad como unica senal de escalado sin validacion humana.
- El adaptador se entreno 1 epoca (24 pasos) en el mejor run; el autor recomienda rubrica SLA explicita en el prompt y alineamiento DPO o multi-epoca.
- La tasa de validez de esquema baja ligeramente respecto al base (0,985 a 0,98) y el F1 de categoria tambien (0,8518 a 0,8277), por lo que el adaptador no mejora en todas las dimensiones.
- Riesgo de alucinacion en causa raiz y argumentos de herramienta: la coincidencia exacta de argumentos es del 71,5 %, lo que implica casi un 30 % de argumentos incorrectos en entidades no vistas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado; la model card no detalla la licencia del base.
- Idiomas no declarados; no hay garantia de comportamiento fuera del ingles tecnico usado en el dataset.
- El conjunto de entrenamiento es pequeno (1.200 filas) y proviene de un unico autor; el sesgo hacia sus esquemas de entidades y herramientas MCP es probable.
- La compuerta de seguridad tiene una exactitud del 97,5 %, lo que deja un 2,5 % de casos mal clasificados en acciones potencialmente destructivas; debe combinarse con controles deterministas en produccion.
- El repositorio no incluye pesos del base ni recetas de cuantizacion; el despliegue depende de descargar Qwen3.5-4B por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/free4848/qwen3.5-4b-aiops-mcp-triage
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/free4848/aiops-itsm-mcp-triage-dataset
- Repositorio de codigo y arnes de evaluacion: https://github.com/mayurmohite4848/aiops-mcp-triage-4b
- Notebook reproducible de evaluacion: https://www.kaggle.com/code/mayurdmohite/aiops-mcp-triage-eval
