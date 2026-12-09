# mradermacher/Styx-12B-CyberAgent-GGUF

## Resumen

Styx-12B-CyberAgent es un modelo de lenguaje de aproximadamente 11.900 millones de parametros especializado en ciberseguridad, derivado del modelo base j4n4/Styx-12B-CyberAgent. La version aqui descrita es la cuantizacion estatica en formato GGUF publicada por mradermacher, un conocido distribuidor de cuantizaciones para la comunidad de inferencia local. El modelo se presenta como un ajuste orientado a tareas de red team, blue team, pentesting y auditoria de seguridad, con capacidades de tool calling y comportamiento agentico.

El modelo parte de una arquitectura de tipo transformer (la model card referencia las etiquetas gemma4 y gemma4_unified, lo que sugiere una base derivada de la familia Gemma), afinada mediante LoRA con las herramientas de Unsloth. Entre sus caracteristicas destacadas figura el uso de tecnicas de abliteration y un ajuste "uncensored", que eliminan parte de las restricciones de rechazo del modelo original, algo relevante en contextos de seguridad ofensiva donde las respuestas evasivas resultan contraproducentes.

La relevancia actual del modelo radica en su combinacion de tamano contenido (apto para GPU de consumo), licencia Apache 2.0 y especializacion en dominios de seguridad, lo que lo hace atractivo para equipos que necesitan desplegar asistentes de seguridad en infraestructura propia. Esta ficha cubre exclusivamente la version GGUF cuantizada; los detalles de la arquitectura interna del modelo original no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base derivada de la familia Gemma, segun etiquetas gemma4 / gemma4_unified; no confirmado en detalle) |
| Parametros totales | 11.907.350.576 (aprox. 11,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (mmproj), Q8_0 (mmproj), Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de las etiquetas de la model card, que apuntan a una base de la familia Gemma (gemma4, gemma4_unified) afinada con LoRA mediante Unsloth. El ajuste se realizo sobre el modelo j4n4/Styx-12B-CyberAgent, que a su vez constituye la fuente de esta cuantizacion. No se especifican el numero de tokens de entrenamiento ni la composicion exacta del dataset.

Los datasets referenciados en la model card son Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1. Estos sugieren un entrenamiento orientado a tres ejes: conocimiento de ciberseguridad, trayectorias agenticas multi-paso y formato de function calling. La model card menciona tecnicas de abliteration y un ajuste "uncensored", que tipicamente implican la modificacion de direcciones de activacion asociadas al rechazo para reducir las negativas del modelo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento especializado en dominios de ciberseguridad (red team, blue team, pentesting, auditoria de seguridad).
- Soporte de tool calling / function calling, entrenado explicitamente con el dataset hermes-function-calling-v1.
- Comportamiento agentico y razonamiento multi-paso, respaldado por el dataset cx-cmu/agent_trajectories.
- Capacidades multimodales: la presencia de ficheros mmproj (multi-modal supplement) en el repositorio sugiere soporte de entrada visual, aunque no se detalla su alcance.
- Modelo "uncensored"/abliterated: menor tendencia a rechazar peticiones relacionadas con seguridad ofensiva.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de audio ni un modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente de pentesting: el modelo puede generar y explicar tecnicas de explotacion, comandos y procedimientos en entornos de prueba autorizados, aprovechando su ajuste en ciberseguridad y su caracter "uncensored" para evitar rechazos innecesarios.
- Analisis de vulnerabilidades y triaje de alertas: puede procesar descripciones de CVEs y trazas para clasificar severidad y proponer mitigaciones, integrandose en flujos de blue team.
- Automatizacion de auditorias de seguridad: con soporte de tool calling, puede invocar herramientas de escaneo y consolidar resultados en informes estructurados dentro de un pipeline agentico.
- Generacion de reglas y firmas de deteccion: util para redactar reglas SIEM, YARA o Sigma a partir de descripciones de comportamiento malicioso.
- Formacion y concienciacion: puede generar escenarios de phishing simulado y material didactico para ejercicios de seguridad, con la ventaja de ejecutarse en local sin enviar datos a terceros.
- Despliegue en infraestructura aislada: al distribuirse en GGUF y con licencia Apache 2.0, es adecuado para entornos air-gapped donde no se permite el acceso a APIs externas, ejecutandose con llama.cpp u Ollama.
- Agente de respuesta a incidentes: su entrenamiento en trayectorias agenticas permite orquestar pasos de investigacion (recoleccion de evidencia, correlacion de logs) en un flujo multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,9 GB; Q3_K_M ~6,2 GB; Q4_K_M ~7,5 GB; Q5_K_M ~8,6 GB; Q6_K ~9,9 GB; Q8_0 ~12,8 GB (tamanos de fichero; la VRAM real requiere margen adicional para el contexto KV).
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones Q4 a Q8 con contexto amplio; A100/H100 para despliegues concurrentes o F16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones Q4_K_M y superiores; las cuantizaciones Q2/Q3 caben en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Styx-12B-CyberAgent (este) | ~11,9 B | no disponible | Apache 2.0 | GGUF |
| Modelo base j4n4/Styx-12B-CyberAgent | ~11,9 B | no disponible | Apache 2.0 | safetensors |
| Alternativas de ciberseguridad de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: la reduccion de rechazos implica un mayor riesgo de generar contenido danino si se usa sin salvaguardas; requiere supervision humana y politicas de uso estrictas.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar CVEs, comandos o referencias; toda salida tecnica debe verificarse.
- Idiomas: soporte limitado al ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Licencia Apache 2.0: permite uso comercial, pero el caracter "uncensored" traslada al desplegador la responsabilidad legal y etica del contenido generado.
- El modelo es una cuantizacion de terceros (mradermacher); la calidad final depende del proceso de cuantizacion y puede diferir del modelo original en safetensors.
- No se documentan sesgos especificos, pero el entrenamiento centrado en seguridad ofensiva puede introducir sesgos hacia respuestas agresivas o tecnicas.
- Uso responsable: debe emplearse exclusivamente en entornos autorizados (pentesting con permiso, laboratorios, formacion).

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Styx-12B-CyberAgent-GGUF
- Modelo base: https://huggingface.co/j4n4/Styx-12B-CyberAgent
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Styx-12B-CyberAgent-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Styx-12B-CyberAgent-GGUF
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
