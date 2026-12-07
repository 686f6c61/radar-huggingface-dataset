# mradermacher/Lynx-E4B-CyberAgent-i1-GGUF

## Resumen

Lynx-E4B-CyberAgent-i1-GGUF es una recopilación de cuantizaciones GGUF generadas por mradermacher a partir del modelo j4n4/Lynx-E4B-CyberAgent, un ajuste fino especializado en ciberseguridad (red-team, blue-team, pentesting y auditoría de seguridad) construido sobre una base de la familia Gemma 4 con etiqueta `gemma4` y entrenado con Unsloth y LoRA. El modelo base incorpora además la etiqueta `abliterated`/`uncensored`, lo que indica que se ha eliminado el mecanismo de rechazo de la alineación original, un detalle crítico para uso ofensivo legítimo pero también para el riesgo de mal uso.

El repositorio que nos ocupa no es el modelo original en pesos completos, sino un conjunto de unas 26 cuantizaciones en formato GGUF (desde IQ1_S de 3,4 GB hasta Q6_K de 6,3 GB) generadas con imatrix, pensadas para ejecución local en llama.cpp y herramientas compatibles. El modelo subyacente declara 7.518.069.290 parámetros totales según los safetensors del autor original, lo que lo sitúa en la franja de modelos de aproximadamente 7,5B.

Su relevancia actual radica en la combinación de tres factores poco habituales: especialización vertical en seguridad, capacidades de tool calling y razonamiento agéntico (entrenado con `cx-cmu/agent_trajectories` y `NousResearch/hermes-function-calling-v1`), y disponibilidad en cuantizaciones que caben en GPU de consumo. La licencia Apache 2.0 facilita su integración en productos comerciales, aunque las implicaciones de un modelo abliterated deben evaluarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, segun tag `gemma4`); detalles de capas y atencion no disponibles |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino LoRA (entrenado con Unsloth) sobre una base de la familia Gemma 4, según el tag `gemma4` de la model card. No se proporcionan detalles sobre el número de capas, dimensión de embeddings, mecanismo de atención ni longitud de contexto nativa; estos datos figuran como no disponibles en la información consultada. El modelo se ha sometido a un proceso de abliteration que elimina las direcciones de rechazo del espacio de activaciones, lo que explica las etiquetas `abliterated` y `uncensored`.

El entrenamiento combina tres datasets: `Vyber07/cyber-security` (dominio de seguridad), `cx-cmu/agent_trajectories` (trayectorias agénticas multi-paso) y `NousResearch/hermes-function-calling-v1` (tool calling). Esta mezcla sugiere un ajuste orientado no solo al conocimiento de seguridad, sino también a la ejecución de flujos con herramientas y razonamiento secuencial. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. La model card del repositorio GGUF únicamente documenta el proceso de cuantización con imatrix y los parámetros de conversión (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`).

## Capacidades

- Generación de texto especializada en ciberseguridad: análisis de vulnerabilidades, redacción de informes de pentesting, explicación de técnicas de ataque y defensa.
- Soporte de tool calling y function calling, entrenado explícitamente con `hermes-function-calling-v1`.
- Razonamiento agéntico multi-paso, derivado del entrenamiento con trayectorias de agentes (`cx-cmu/agent_trajectories`).
- Capacidades de red-team: generación de payloads, análisis de superficie de ataque y planificación de pruebas de intrusión.
- Capacidades de blue-team: auditoría de configuración, revisión de políticas de seguridad y respuesta a incidentes.
- Modo sin censura (abliterated): no aplica rechazos de alineación, lo que permite tratar temas de seguridad ofensiva sin filtros.
- Capacidad multimodal declarada por el autor de las cuantizaciones ("This is a vision model"), con ficheros mmproj en el repositorio estático; no se confirma en la model card del modelo base.
- Idiomas: únicamente inglés según el campo `language` de la model card.

## Casos de uso

- Auditoría de seguridad automatizada: el modelo puede revisar configuraciones, políticas y fragmentos de código en busca de malas prácticas, apoyándose en su entrenamiento específico con `Vyber07/cyber-security` y en la ausencia de rechazos para tratar hallazgos sensibles.
- Asistente de pentesting en local: desplegado con llama.cpp u Ollama sobre una estación de trabajo, permite generar hipótesis de ataque, comandos y checklists sin enviar datos del cliente a servicios en la nube, algo crítico en engagements con cláusulas de confidencialidad.
- Automatización de respuesta a incidentes: gracias al entrenamiento agéntico con trayectorias, puede encadenar pasos (consultar logs, correlacionar indicadores, proponer contención) mediante tool calling contra APIs internas de SIEM o EDR.
- Generación de informes técnicos de seguridad: redacción de hallazgos, clasificación por severidad y recomendaciones de remediación a partir de notas de escaneo, en inglés.
- Formación y concienciación: simulación de escenarios de ataque y explicación de técnicas (phishing, escalada de privilegios, movimiento lateral) en entornos de laboratorio controlados, sin los bloqueos típicos de modelos alineados.
- Integración en pipelines de CI/CD de seguridad: uso como componente de análisis estático asistido o de revisión de IaC (Terraform, Kubernetes) mediante function calling para invocar linters y correlacionar resultados.
- Investigación en seguridad ofensiva: análisis de malware o de técnicas de evasión en entornos aislados, donde la ausencia de censura es un requisito funcional y no un riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~4 GB con IQ1_S (3,4 GB de pesos) hasta ~8 GB con Q6_K (6,3 GB), añadiendo overhead de contexto KV.
- Cuantizaciones recomendadas: i1-Q4_K_M (5,4 GB) como equilibrio velocidad/calidad; i1-Q4_K_S (5,3 GB) para máxima velocidad con calidad similar; i1-Q5_K_M (5,9 GB) o i1-Q6_K (6,3 GB) si hay VRAM holgada.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090; también en GPUs de 8 GB con cuantizaciones IQ3 o Q4.
- GPU profesionales: A100, H100 y L40S sin problema; útiles para servir múltiples instancias o contextos largos.
- Despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los quants i1 requieren versiones recientes de llama.cpp que soporten imatrix. Para vLLM o TGI habría que usar el modelo base en safetensors, no estos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.
- Ficheros mmproj: si se requiere la parte visión, deben descargarse del repositorio estático `mradermacher/Lynx-E4B-CyberAgent-GGUF`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Lynx-E4B-CyberAgent (este) | ~7,5B | no disponible | Ciberseguridad, agéntico, sin censura | Apache 2.0 | GGUF, safetensors |
| WhiteRabbitNeo (serie) | ~7B-33B segun version | no disponible | Ciberseguridad ofensiva/defensiva | varía por version | GGUF, safetensors |
| Dolphin (variantes Gemma/Llama) | ~7B-8B | no disponible | Generalista sin censura | varía | GGUF, safetensors |
| Foundation-Sec / SecurityLLM | ~8B | no disponible | Ciberseguridad defensiva | varía | safetensors |

La comparación cuantitativa de rendimiento no está disponible al no haberse publicado benchmarks del modelo. Frente a WhiteRabbitNeo, Lynx-E4B-CyberAgent añade entrenamiento explícito en trayectorias agénticas y tool calling, lo que lo hace más adecuado para flujos automatizados; frente a Dolphin, su especialización vertical en seguridad es mucho mayor. La licencia Apache 2.0 es más permisiva que la de varias alternativas del ecosistema de seguridad.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: no aplica rechazos de alineación, por lo que puede generar contenido ofensivo, instrucciones peligrosas o material ilegal si se le induce. Requiere controles de uso y supervisión humana obligatoria en producción.
- Riesgo elevado de alucinación en dominios técnicos: como todo modelo de ~7,5B, puede inventar CVEs, comandos o APIs. Verificar siempre los outputs contra fuentes autoritativas.
- Solo inglés: la model card declara únicamente `en`; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Longitud de contexto no documentada: no se puede planificar su uso en escenarios de contexto largo sin validación empírica.
- Las cuantizaciones de baja calidad (IQ1, IQ2, Q2_K) degradan notablemente la coherencia; no se recomiendan para producción.
- Repositorio de cuantizaciones, no modelo original: para reproducibilidad, auditoría de seguridad o uso con vLLM/TGI, debe acudirse a `j4n4/Lynx-E4B-CyberAgent` en safetensors.
- Uso dual: aunque la licencia Apache 2.0 permite uso comercial, la aplicación en ciberseguridad ofensiva debe cumplir la legislación aplicable (por ejemplo, en España, el Código Penal y la normativa de ciberseguridad); el autor no ofrece garantías ni asume responsabilidad por mal uso.
- Sin garantías de calidad: el repositorio tiene 1 like y la model card del cuantizador no documenta evaluaciones; el modelo base tampoco publica benchmarks.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/mradermacher/Lynx-E4B-CyberAgent-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Lynx-E4B-CyberAgent-GGUF
- Modelo base: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent
- Página de descargas del cuantizador: https://hf.tst.eu/model#Lynx-E4B-CyberAgent-i1-GGUF
- Dataset de seguridad: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset de trayectorias agénticas: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_r
