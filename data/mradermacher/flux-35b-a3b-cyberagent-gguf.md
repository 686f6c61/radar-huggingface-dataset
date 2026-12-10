# mradermacher/Flux-35B-A3B-CyberAgent-GGUF

## Resumen

Flux-35B-A3B-CyberAgent es un modelo de lenguaje de tipo Mixture of Experts (MoE) especializado en ciberseguridad, desarrollado por el usuario j4n4 y cuantizado en formato GGUF por mradermacher. Está construido sobre una arquitectura de la familia Qwen4 MoE (etiquetas qwen4 y qwen4_moe), con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, según indica el sufijo A3B de su nombre. El modelo ha sido afinado mediante LoRA sobre el modelo base j4n4/Flux-35B-A3B-CyberAgent, que a su vez incorpora tecnicas de abliteration (eliminacion de rechazos) y capacidades de razonamiento hibrido.

El modelo está orientado a tareas de red team, blue team, pentesting y auditoria de seguridad, e incorpora soporte nativo para tool calling y flujos agenticos. Su entrenamiento combina varios datasets especializados en ciberseguridad y trayectorias de agentes, lo que lo hace adecuado para escenarios de evaluacion de vulnerabilidades y automatizacion de tareas de seguridad. La licencia Apache 2.0 facilita su uso comercial.

Esta ficha corresponde especificamente a la version cuantizada en GGUF publicada por mradermacher, que ofrece un rango de cuantizaciones desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), además de un modulo multimodal (mmproj) que sugiere capacidades de vision. El repositorio completo ocupa 413 GB y acumula 3468 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4 MoE), con razonamiento hibrido y MTP |
| Parametros totales | 56.376.690.560 (dato real de safetensors); ~35B segun nomenclatura |
| Parametros activos | ~3B (indicado por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16; variantes i1 (imatrix) en repo separado |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo original en safetensors/transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts de la familia Qwen4 MoE, con 56.376 millones de parametros totales y aproximadamente 3.000 millones activos por token. Incorpora mecanismos de razonamiento hibrido (hybrid-thinking), soporte de MTP (Multi-Token Prediction) y ha sido afinado mediante LoRA sobre el modelo base j4n4/Flux-35B-A3B-CyberAgent. La etiqueta abliterated/uncensored indica que se han eliminado los mecanismos de rechazo del modelo original, lo que reduce las restricciones de contenido en las respuestas.

El entrenamiento se apoya en cinco datasets: oyildirim/cyberstrike-sft-120k (instrucciones de ciberseguridad), Vyber07/cyber-security, pyromind/agentic-tool-call-dataset-12k (tool calling agentico), NousResearch/hermes-function-calling-v1 (function calling) y cx-cmu/agent_trajectories (trayectorias de agentes). Esta combinacion sugiere un enfasis en tareas de seguridad, uso de herramientas y razonamiento multi-paso. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento especializado en ciberseguridad (red team, blue team, pentesting, auditoria).
- Soporte de tool calling y function calling, con datasets especificos de entrenamiento.
- Capacidades agenticas y razonamiento multi-paso (agentic, agent trajectories).
- Modo de razonamiento hibrido (hybrid-thinking) con etiquetas think.
- Capacidades multimodales: el repositorio incluye modulo mmproj, lo que sugiere soporte de vision (no confirmado en detalle).
- Modelo abliterated/uncensored: menor tasa de rechazos ante peticiones sensibles.
- Soporte de MTP (Multi-Token Prediction) para decodificacion acelerada.
- Multilingue limitado: solo se declara inglés.

## Casos de uso

- Auditoria de seguridad automatizada: el modelo puede analizar configuraciones, logs y politicas para detectar malas practicas, aprovechando su entrenamiento en datasets de security-auditing y su capacidad de razonamiento multi-paso.
- Pentesting asistido: generacion de hipotesis de ataque, comandos de reconocimiento y guiones de explotacion en entornos controlados, gracias al enfasis en red-team y su naturaleza uncensored.
- Analisis de vulnerabilidades: interpretacion de CVEs, advisories y trazas para priorizar riesgos y proponer mitigaciones, apoyandose en el contexto de tool calling para consultar bases de datos externas.
- Automatizacion de respuesta a incidentes (blue team): el modelo puede orquestar llamadas a herramientas (SIEM, EDR) mediante function calling para triage y contencion.
- Agente de operaciones de seguridad: integracion en pipelines agenticos donde el modelo decide que herramienta invocar en cada paso, gracias a su entrenamiento con trayectorias de agentes.
- Generacion de informes tecnicos de seguridad: redaccion de hallazgos, resumenes ejecutivos y recomendaciones a partir de datos estructurados, con soporte de contexto conversacional multi-turno.
- Formacion y simulacros: creacion de escenarios de entrenamiento para equipos de seguridad en entornos aislados, aprovechando la ausencia de rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q2_K ~25,7 GB; Q4_K_M ~36,7 GB; Q8_0 ~60,4 GB. Añadir overhead de contexto KV cache.
- La cuantizacion Q4_K_S o Q4_K_M (35-37 GB) requiere GPU con 48 GB o mas (A6000, A100 80GB, H100) o configuracion multi-GPU.
- En consumer GPU: Q2_K y Q3_K_S podrian caber en una RTX 4090 (24 GB) solo con offloading parcial a CPU; no cabe completo en 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI. El repo original en safetensors permite transformers.
- El modulo mmproj (0,7-1,0 GB) debe cargarse adicionalmente para funcionalidad multimodal.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, el throughput por token deberia ser relativamente alto en comparacion con un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Flux-35B-A3B-CyberAgent (este) | ~35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Ciberseguridad, agentico, uncensored |
| Qwen2.5-Coder-32B | 32B densos | 128K (tipico) | Apache 2.0 | Codigo general |
| DeepSeek-Coder-V2-Lite | 16B totales / 2,4B activos (MoE) | 128K | DeepSeek license | Codigo |
| WhiteRabbitNeo / modelos de seguridad | variable | variable | variable | Ciberseguridad ofensiva |

La comparativa directa es limitada porque no se dispone de contexto ni benchmarks publicados para este modelo. Los modelos especializados en ciberseguridad de tamano similar son escasos y con licencias mas restrictivas; la ventaja principal de este modelo es la combinacion de licencia Apache 2.0, arquitectura MoE eficiente y capacidades agenticas.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: puede generar contenido ofensivo o peligroso sin filtros; requiere supervision y uso etico.
- Riesgo de alucinacion: como todo LLM, puede inventar CVEs, comandos o referencias tecnicas; verificar siempre en produccion.
- Solo se declara soporte de inglés; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada; no asumir ventanas largas sin verificar.
- Uso en ciberseguridad ofensiva: el uso comercial esta permitido por la licencia Apache 2.0, pero el despliegue debe cumplir la legislacion aplicable (por ejemplo, directivas NIS2 o normativa de ciberdelincuencia).
- El repo es una cuantizacion de terceros (mradermacher); la calidad depende del modelo base j4n4/Flux-35B-A3B-CyberAgent original.
- Tamano del repo (413 GB) y numero elevado de cuantizaciones: seleccionar cuidadosamente la variante segun hardware.
- Sin resultados de benchmarks: no se puede validar el rendimiento real frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Flux-35B-A3B-CyberAgent-GGUF
- Modelo base: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Flux-35B-A3B-CyberAgent-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Flux-35B-A3B-CyberAgent-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de la cuantizacion: https://www.nethype.de/
