# mradermacher/Nyx-27B-CyberAgent-i1-GGUF

## Resumen

Nyx-27B-CyberAgent-i1-GGUF es la distribucion en formato GGUF del modelo Nyx-27B-CyberAgent, un modelo de lenguaje de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) especializado en ciberseguridad. El modelo original fue desarrollado por el usuario j4n4 y esta construido sobre una base de la familia Qwen (las etiquetas de la model card mencionan qwen3_5 y qwen3.8), afinada mediante QLoRA con Unsloth. Esta version concreta la publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face, que genera cuantizaciones con imatrix (importance matrix) para reducir el tamano manteniendo la mayor calidad posible.

El modelo cubre tareas de red-team, blue-team, pentesting y auditoria de seguridad, e incluye capacidad de tool calling y comportamiento orientado a agentes. La model card lo etiqueta como "abliterated" y "uncensored", lo que indica que se han eliminado o reducido los mecanismos de rechazo del modelo base, un detalle critico para evaluar su uso en produccion.

La relevancia de esta ficha radica en que ofrece un abanico amplio de cuantizaciones (desde i1-Q2_K de 11,3 GB hasta i1-Q6_K de 22,5 GB) que permiten ejecutar un modelo de 27B en hardware de consumo, algo imposible con los pesos completos en precision nativa. La licencia es Apache 2.0 y el modelo esta pensado principalmente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base familia Qwen, segun etiquetas qwen3_5 / qwen3.8); detalles exactos no disponibles |
| Parametros totales | 27.320.697.856 (aprox. 27,3 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (el modelo base en safetensors) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un transformer denso de aproximadamente 27,3 mil millones de parametros, derivado de la familia Qwen (las etiquetas citan qwen3_5 y qwen3.8). El afinamiento se realizo con QLoRA usando la libreria Unsloth, una tecnica de ajuste eficiente en memoria que permite adaptar modelos grandes con recursos limitados. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

Los datasets declarados en la model card son Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1. El primero aporta contenido de dominio de ciberseguridad; el segundo, trayectorias de agentes; el tercero, ejemplos de function calling, lo que explica las capacidades de tool calling y de comportamiento agentico del modelo. La model card tambien lo etiqueta como "abliterated" y "uncensored", lo que implica una modificacion de los pesos orientada a eliminar los rechazos del modelo base. Esta version GGUF aplica cuantizacion con imatrix, una matriz de importancia que guia la asignacion de bits por tensor para preservar mejor la calidad en cada nivel de compresion.

## Capacidades

- Generacion de texto y razonamiento en el dominio de ciberseguridad (red-team, blue-team, pentesting, auditoria).
- Tool calling y function calling, gracias al dataset hermes-function-calling-v1.
- Comportamiento agentico y razonamiento multi-paso, apoyado en el dataset cx-cmu/agent_trajectories.
- Capacidad de vision segun la model card del cuantizador, que indica que es un modelo de vision; los ficheros mmproj, si existen, estarian en el repositorio estatico, no disponible en la informacion proporcionada.
- Multilingue limitado: la model card declara unicamente ingles (en).
- Comportamiento "uncensored"/"abliterated": no aplica los rechazos tipicos del modelo base.
- No se dispone de informacion sobre un modo de razonamiento explicito ni sobre etiquetas think en la informacion proporcionada.

## Casos de uso

- Auditoria de seguridad defensiva: el modelo puede analizar configuraciones, politicas y hallazgos de escaneo para redactar informes de remediacion, aprovechando su ajuste sobre Vyber07/cyber-security.
- Asistente de pentesting en laboratorio: puede generar hipotesis de ataque, comandos y checklists de pruebas en entornos controlados, con la salvedad de su naturaleza sin censura.
- Automatizacion de triaje de alertas SOC: su soporte de tool calling permite integrarlo con APIs de SIEM o ticketing para clasificar alertas y proponer acciones.
- Agente multi-paso para respuesta a incidentes: con trayectorias de agentes en su entrenamiento, puede encadenar pasos de investigacion, correlacion de logs y documentacion.
- Generacion de scripts de seguridad: puede producir scripts de automatizacion (Python, Bash) para tareas de hardening o recoleccion de evidencias, integrable en pipelines.
- Formacion y concienciacion: puede redactar escenarios de phishing simulado y material didactico de seguridad en ingles.
- Despliegue local en estaciones de trabajo: las cuantizaciones i1-Q4_K_M (17,1 GB) o i1-IQ4_XS (15,6 GB) permiten ejecutarlo en GPUs de consumo con suficiente VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11-13 GB con i1-Q2_K o i1-IQ3_S; 15-17 GB con i1-Q4_K_S o i1-Q4_K_M; 19-23 GB con i1-Q5_K_M o i1-Q6_K. Hay que anadir margen para el contexto KV cache.
- GPU recomendadas: para cuantizaciones Q4 en adelante, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es adecuada; para Q6_K conviene una GPU de 24 GB o superior. Para despliegues de mayor concurrencia, A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: si, en modelos con 16-24 GB de VRAM usando cuantizaciones Q4 o inferiores; las cuantizaciones Q2/Q3 pueden caber en GPUs de 12-16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, llama-cpp-python); tambien vLLM y TGI si se dispone de los pesos en formato compatible, aunque el repositorio es GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nyx-27B-CyberAgent-i1-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF | Especializado en ciberseguridad, sin censura, tool calling |
| Modelo base Qwen de referencia (segun etiquetas qwen3_5/qwen3.8) | no disponible | no disponible | no disponible | safetensors/GGUF | Base generalista; el afinamiento aporta el dominio de seguridad |
| Nyx-27B-CyberAgent (original, j4n4) | 27,3B | no disponible | Apache 2.0 | safetensors | Pesos completos; el GGUF es su version cuantizada |

No se dispone de datos suficientes para comparar rendimiento con alternativas especializadas en ciberseguridad; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo "abliterated"/"uncensored": no aplica rechazos de seguridad, lo que supone un riesgo elevado de generar contenido ofensivo o peligroso; debe usarse en entornos controlados y con supervision.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar comandos, vulnerabilidades o referencias; requiere verificacion humana en contextos de seguridad.
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificar el limite real.
- Licencia Apache 2.0: permite uso comercial, pero el caracter sin censura traslada al desplegador la responsabilidad legal y etica del contenido generado.
- El repositorio GGUF no incluye necesariamente los ficheros mmproj de vision; habria que consultar el repositorio estatico.
- Las cuantizaciones de baja calidad (Q2_K, Q4_0) degradan notablemente el rendimiento; se recomienda i1-Q4_K_M o superior para uso serio.
- No hay benchmarks publicados en la informacion disponible, por lo que no se puede avalar su calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nyx-27B-CyberAgent-i1-GGUF
- Modelo base original: https://huggingface.co/j4n4/Nyx-27B-CyberAgent
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Nyx-27B-CyberAgent-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Nyx-27B-CyberAgent-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
