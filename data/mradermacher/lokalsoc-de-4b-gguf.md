# mradermacher/LokalSOC-DE-4B-GGUF

## Resumen

LokalSOC-DE-4B-GGUF es la version cuantizada en formato GGUF del modelo LokalSOC-DE-4B, desarrollado originalmente por jonprompter y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 4.022 millones de parametros (aproximadamente 4B) especializado en ciberseguridad y operaciones de centro de seguridad (SOC), con enfasis en el idioma aleman y el ecosistema de herramientas de seguridad habituales en el mercado germano: Wazuh, Sysmon, Suricata, nginx, MITRE ATT&CK, NIS2 y las directrices de la BSI (Oficina Federal alemana de seguridad de la informacion).

El modelo resuelve el problema de analizar y correlacionar eventos de seguridad en entornos donde la soberania del dato y el cumplimiento normativo (NIS2, BSI) exigen procesamiento local, sin enviar telemetria a servicios en la nube. Al estar disponible en GGUF con cuantizaciones desde Q2_K hasta f16, puede ejecutarse en hardware de consumo, lo que facilita su despliegue en infraestructuras on-premise de pequenas y medianas organizaciones.

La relevancia actual radica en la combinacion de tres factores: un tamano contenido (4B) que permite inferencia local, una especializacion vertical en dominios SOC que reduce las alucinaciones frente a modelos generalistas, y una licencia Apache 2.0 que habilita uso comercial sin restricciones. El modelo base fue ajustado mediante QLoRA, segun indican las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base; detalles no disponibles) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base LokalSOC-DE-4B es un transformer de aproximadamente 4.022 millones de parametros. Segun las etiquetas del repositorio, fue ajustado mediante QLoRA (quantized low-rank adaptation), una tecnica de fine-tuning eficiente en parametros que permite adaptar un modelo preentrenado con recursos limitados. Los datos de entrenamiento no estan detallados en la informacion disponible, aunque las etiquetas del dominio (cybersecurity, soc, siem, wazuh, sysmon, suricata, nginx, mitre-attack, nis2, bsi) sugieren que el corpus de ajuste incluye documentacion tecnica de estas herramientas, marcos de referencia de amenazas y normativa de seguridad alemana y europea.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectonicas especificas (atencion lineal, decodificacion especulativa, etc.) mas alla de las propias del modelo base. La version GGUF es una conversion estatica realizada por mradermacher; no se han publicado cuantizaciones ponderadas o con imatrix para este modelo.

## Capacidades

- Generacion de texto en aleman e ingles, con especializacion en terminologia de ciberseguridad y operaciones SOC.
- Analisis de eventos y logs de seguridad provenientes de Wazuh, Sysmon, Suricata y nginx.
- Mapeo de observaciones a tecnicas del marco MITRE ATT&CK.
- Soporte de razonamiento multi-paso para triaje de alertas e investigacion de incidentes.
- Interpretacion de requisitos normativos NIS2 y directrices de la BSI.
- Capacidad conversacional multi-turno (etiqueta conversational en el repositorio).
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Triaje de alertas en un SOC: el modelo puede recibir el texto de una alerta de Wazuh o Suricata y clasificar su severidad, resumir el evento y proponer los primeros pasos de investigacion, todo ello en local sin exponer telemetria a terceros.
- Analisis de logs de Sysmon en endpoints: interpretacion de eventos de creacion de procesos, conexiones de red y modificaciones de registro para detectar patrones de ejecucion sospechosos alineados con MITRE ATT&CK.
- Correlacion de trafico web en nginx: revision de lineas de acceso y error para identificar intentos de explotacion, escaneos o exfiltracion, generando resumenes legibles para analistas junior.
- Asistencia en cumplimiento NIS2: el modelo puede ayudar a redactar y revisar documentacion de medidas de seguridad, mapear controles internos a los requisitos del reglamento y preparar respuestas a auditorias.
- Soporte a analistas en turnos 24/7: al ejecutarse en hardware de consumo, permite desplegar un asistente local en cada puesto de analista sin depender de conectividad ni de cuotas de API.
- Generacion de resumenes de incidentes post-mortem: a partir de la cronologia de eventos recopilada durante una investigacion, el modelo puede redactar el informe estructurado en aleman para cumplir con los requisitos de notificacion de la BSI.
- Formacion y simulacion: uso del modelo para generar escenarios de entrenamiento y preguntas de evaluacion para equipos SOC, aprovechando su conocimiento del dominio y de las herramientas habituales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M (recomendado), 4,4 GB con Q8_0, 8,2 GB con f16. La cuantizacion Q2_K ocupa 1,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090 o superiores para cuantizaciones altas. Para Q8_0 o f16 se recomienda al menos 8-10 GB de VRAM.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 4 GB o mas puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta ollama presente en el repositorio), MLX (etiqueta mlx), y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers y vLLM si se usa en formato safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Para un modelo de 4B en Q4_K_M, en una GPU de consumo se espera una generacion de decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| LokalSOC-DE-4B-GGUF | 4B | no disponible | Apache 2.0 | SOC y ciberseguridad (DE/EN) | GGUF, safetensors |
| Modelos generalistas de 4B (p. ej. familia Llama 3.2 3B, Qwen2.5 3B) | 3-4B | 8K-128K segun modelo | licencias variables | generalista | GGUF, safetensors |
| Modelos de seguridad especializados de mayor tamano | 7B-70B | variable | variable | ciberseguridad | variable |

No se dispone de datos de rendimiento comparativo publicados en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad; los modelos generalistas de 3-4B ofrecen mayor cobertura idiomatica y de tareas, mientras que LokalSOC-DE-4B prioriza el dominio SOC y el aleman.

## Limitaciones y advertencias

- El modelo esta especializado en ciberseguridad y aleman; su rendimiento en tareas generales o en otros idiomas puede ser inferior al de modelos generalistas del mismo tamano.
- Riesgo de alucinacion en la identificacion de tecnicas MITRE ATT&CK o en la interpretacion de normativa: las respuestas deben validarse por un analista humano antes de tomar decisiones operativas.
- No se documenta la longitud de contexto, lo que impide garantizar el manejo de logs o documentos extensos; conviene verificar experimentalmente el limite antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden estar sujetos a condiciones adicionales no documentadas en la informacion disponible.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable; para uso en produccion se recomienda Q4_K_M o superior.
- No se documentan sesgos especificos; al estar entrenado con documentacion tecnica y normativa, puede reflejar sesgos presentes en esas fuentes.
- No se garantiza soporte de tool calling ni de function calling, lo que limita su integracion en pipelines agenticos sin capas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LokalSOC-DE-4B-GGUF
- Modelo base: https://huggingface.co/jonprompter/LokalSOC-DE-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#LokalSOC-DE-4B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
