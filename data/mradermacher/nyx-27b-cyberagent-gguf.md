# mradermacher/Nyx-27B-CyberAgent-GGUF

## Resumen

Nyx-27B-CyberAgent-GGUF es la distribucion en formato GGUF del modelo Nyx-27B-CyberAgent, un modelo de lenguaje especializado en ciberseguridad desarrollado por el usuario j4n4 y cuantizado por mradermacher. Se trata de un ajuste fino (QLoRA via Unsloth) sobre una base de la familia Qwen 3.5/3.8, con 27.320.697.856 parametros totales, orientado a tareas de red team, blue team, pentesting, auditoria de seguridad y uso como agente con tool calling.

El modelo ha sido sometido a un proceso de abliteration (eliminacion de direcciones de rechazo), lo que lo convierte en una variante "uncensored" pensada para escenarios de seguridad ofensiva y defensiva donde las negativas del modelo base resultarian un obstaculo. Se distribuye bajo licencia Apache 2.0 y esta disenado principalmente para ingles.

La relevancia de esta ficha radica en que el repositorio original (j4n4/Nyx-27B-CyberAgent) no ofrece pesos GGUF; esta version de mradermacher proporciona 12 cuantizaciones estaticas (desde Q2_K de 11,3 GB hasta Q8_0 de 29,1 GB) mas dos ficheros mmproj multimodales, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base familia Qwen 3.5/3.8, tags qwen3_5 y qwen3.8) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, ademas de mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio original en safetensors/transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags del repositorio, que apuntan a una base de la familia Qwen 3.5/3.8 (tags qwen3_5 y qwen3.8). El modelo original fue ajustado mediante QLoRA con la libreria Unsloth, segun los tags del repositorio. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

Los datasets declarados en la model card son Vyber07/cyber-security (datos de dominio de ciberseguridad), cx-cmu/agent_trajectories (trayectorias de agente para razonamiento multi-paso con herramientas) y NousResearch/hermes-function-calling-v1 (datos de function calling). Adicionalmente, el modelo ha pasado por un proceso de abliteration, una tecnica que elimina las direcciones de activacion asociadas al rechazo de peticiones, lo que explica el tag "uncensored". No se dispone de informacion sobre si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento especializado en dominio de ciberseguridad (red team, blue team, pentesting, auditoria).
- Tool calling / function calling, entrenado explicitamente con el dataset hermes-function-calling-v1.
- Uso como agente con razonamiento multi-paso, gracias al dataset de trayectorias cx-cmu/agent_trajectories.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que sugiere soporte de entrada de imagenes en el modelo original.
- Comportamiento "uncensored" por abliteration: menor tasa de rechazos en consultas de seguridad ofensiva.
- Soporte multilingue limitado al ingles segun la model card.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema transformers.

## Casos de uso

- Pentesting asistido: el modelo puede generar y explicar tecnicas de explotacion, payloads y reconocimiento en entornos de prueba autorizados, aprovechando su ajuste especifico en red team y su naturaleza abliterated para no rechazar consultas legitimas de seguridad ofensiva.
- Auditoria de seguridad de codigo: analisis de fragmentos de codigo en busca de vulnerabilidades (inyeccion SQL, XSS, desbordamientos) y propuesta de remediaciones, apoyandose en su entrenamiento en datos de ciberseguridad.
- Analisis de alertas SOC (blue team): triaje y enriquecimiento de alertas de SIEM, correlacion de indicadores y redaccion de informes de incidentes, con soporte de tool calling para consultar APIs de threat intelligence.
- Agente autonomo de reconocimiento: integrado en pipelines de agentes que ejecutan herramientas (escaneo de puertos, enumeracion de servicios) y razonan sobre los resultados en varios pasos, gracias al entrenamiento con trayectorias de agente.
- Formacion y concienciacion: generacion de escenarios de phishing simulados, ejercicios de mesa y material didactico de seguridad, con la ventaja de un modelo que no bloquea contenido sensible de caracter educativo.
- Asistente de respuesta a incidentes: redaccion de runbooks, playbooks y guias de contencion para equipos de seguridad, ejecutable localmente en GGUF para mantener la confidencialidad de los datos.
- Analisis de documentos tecnicos con imagenes: uso de los ficheros mmproj para procesar capturas de pantalla de herramientas de seguridad, diagramas de red o paneles de alertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~11,3 GB; Q3_K_M ~13,8 GB; IQ4_XS ~15,8 GB; Q4_K_M ~17,1 GB; Q5_K_M ~19,7 GB; Q6_K ~22,5 GB; Q8_0 ~29,1 GB. Anadir ~0,7-1,0 GB si se usa el mmproj multimodal.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 y despliegues de alta concurrencia; RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; RTX 3090/4080 (16-24 GB) para IQ4_XS y Q4_K_S.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizaciones Q4 o inferiores; en 12 GB solo con Q2_K/Q3_K_S y posible offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo original (safetensors) admite vLLM y TGI.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Nyx-27B-CyberAgent-GGUF | ~27,3 B | no disponible | Ciberseguridad, agente, uncensored | apache-2.0 | GGUF |
| Modelo base Qwen 3.5/3.8 (referencia) | no disponible | no disponible | Generalista | no disponible | safetensors/GGUF |
| Nyx-27B-CyberAgent (original) | ~27,3 B | no disponible | Ciberseguridad, agente, uncensored | apache-2.0 | safetensors |

No se dispone de datos de rendimiento comparativo ni de otras alternativas especializadas en ciberseguridad con las que contrastar en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado principalmente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La abliteration reduce los rechazos pero puede degradar la coherencia y aumentar el riesgo de respuestas inseguras o incorrectas en dominios ajenos a la seguridad.
- Riesgo de alucinacion en detalles tecnicos (CVE, comandos, rutas, APIs) que deben verificarse siempre antes de su uso en produccion.
- Uso ofensivo: aunque la licencia Apache 2.0 permite uso comercial, el despliegue de un modelo uncensored para pentesting exige controles de acceso y marcos de autorizacion legal.
- El repositorio no documenta la longitud de contexto soportada, lo que dificulta planificar cargas con ventanas largas.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente la fidelidad; para tareas de seguridad se recomienda Q4_K_M o superior.
- El repositorio GGUF solo incluye cuantizaciones estaticas; no hay versiones weighted/imatrix disponibles segun la model card.
- Descargas y likes a cero en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nyx-27B-CyberAgent-GGUF
- Modelo original: https://huggingface.co/j4n4/Nyx-27B-CyberAgent
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Nyx-27B-CyberAgent-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
