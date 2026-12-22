# blackboxai-org/BLACKBOX-LogGuard-Inkling-26B

## Resumen

BLACKBOX-LogGuard-Inkling-26B es un modelo de pesos abiertos especializado en ciberseguridad, desarrollado por blackboxai-org sobre el modelo base thinkingmachines/Inkling-2-Mini. Está diseñado como un agente autónomo de detección de amenazas para Centros de Operaciones de Seguridad (SOC), capaz de analizar logs, telemetría de red (NetFlow) y atribuir anomalías a nivel de flujo y de host mediante investigaciones multi-turno con uso de herramientas.

El modelo emplea una arquitectura Looped-MoE con 26,4B parámetros totales y aproximadamente 5,4B parámetros activos por token a lo largo de 48 capas recurrentes efectivas, con una ventana de contexto de 1M tokens. Se distribuye en safetensors con cuantización de 8 bits (modelopt) y está preparado para servirse con vLLM, incluyendo soporte nativo para NVFP4 en expertos MoE enrutados, MXFP8 en expertos compartidos y decodificación especulativa multi-token DSpark.

Su relevancia actual radica en que declara el primer puesto entre modelos de pesos abiertos en el benchmark SOCBench Detection Lane (80,63% F1 medio de veredicto en 4 personas) y la tasa de falsos positivos más baja (35,54%) entre todos los LLM evaluados, con un coste de inferencia autoalojado muy inferior al de modelos propietarios frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-MoE (transformer con mezcla de expertos y capas recurrentes) |
| Parametros totales | 26,4B (según model card; recuento no verificado) |
| Parametros activos | ~5,4B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 8 bits (modelopt); soporte nativo NVFP4 y MXFP8 en despliegue vLLM |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre thinkingmachines/Inkling-2-Mini, una arquitectura Looped-MoE con 48 capas recurrentes efectivas y aproximadamente 5,4B parámetros activos por token sobre un total de 26,4B. El ajuste está orientado a tareas de SOC: triaje de alertas, investigación de fan-out de egreso en hosts, caza de beacons de baja intensidad y atribución de anomalías a nivel de flujo y host sobre índices de telemetría de solo lectura. El modelo incorpora parsers nativos de Inkling para tool-call y razonamiento, además de decodificación especulativa multi-token DSpark.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO. La model card indica que la evaluación se realizó sin modificaciones sobre el harness oficial DeepTempo/socbench (benchmark-v0, hash de dataset 4bc5181b382427498acf86da3a1ad0f2, sample_seed 7), con prompts de sistema, playbooks y esquemas de herramientas oficiales sin alterar.

## Capacidades

- Generación de texto y razonamiento orientado a investigación de incidentes de seguridad.
- Detección de amenazas en logs y telemetría de red (SOC, log analysis, netflow).
- Soporte de tool calling / function calling con parsers nativos de Inkling.
- Investigaciones multi-turno con razonamiento multi-paso (agente autónomo de SOC).
- Atribución granular a nivel de flujo (Per-Flow F1) y de host (Per-Host F1).
- Respuesta a incidentes y triaje de alertas con veredictos estructurados.
- Capacidades multilingües limitadas al inglés.
- Modo de razonamiento con etiquetas think integrado en el parser de Inkling.
- Aceleración hardware nativa: NVFP4 en expertos MoE enrutados, MXFP8 en expertos compartidos y decodificación especulativa DSpark.

## Casos de uso

- Triaje automático de alertas SOC: el modelo puede clasificar y priorizar alertas entrantes en conversaciones multi-turno con contexto de hasta 1M tokens, reduciendo la carga de los analistas de nivel 1 gracias a su baja tasa de falsos positivos declarada (35,54%).
- Investigación de fan-out de egreso en hosts: a partir de índices de telemetría de solo lectura, el agente encadena consultas de herramientas para identificar hosts comprometidos y atribuir conexiones salientes anómalas, apoyándose en su Per-Host F1 de 60,61%.
- Caza de beacons de baja intensidad (low-and-slow): el modelo analiza patrones temporales de NetFlow en ventanas largas, aprovechando el contexto de 1M tokens para correlacionar eventos separados en el tiempo.
- Atribución de anomalías por flujo: con un Per-Flow F1 de 40,34%, el modelo puede señalar flujos concretos sospechosos dentro de investigaciones más amplias, útil en pipelines de detección con enriquecimiento posterior.
- Generación de veredictos estructurados en pipelines de respuesta a incidentes: la tasa de First-Pass Valid del 98,28% permite integrar el modelo en flujos automatizados donde la salida debe cumplir un esquema sin reintentos.
- Despliegue autoalojado de bajo coste en SOC: con vLLM y cuantización 8 bits (NVFP4/MXFP8), el modelo completa investigaciones a un coste declarado de 6,22 USD frente a 272,33 USD de GPT-5.4 o 724,82 USD de Claude Opus 4.7, adecuado para equipos con requisitos de soberanía de datos.
- Análisis de logs en entornos con restricciones de privacidad: al ser de pesos abiertos y Apache 2.0, puede ejecutarse on-premise sin enviar telemetría sensible a APIs externas.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index y en la model card; ninguno está verificado de forma independiente.

| Metrica | Valor | Verificado |
|---|---|---|
| 4-Persona Mean Verdict F1 | 80,63 | No |
| 4-Persona Mean Verdict Accuracy | 75,62 | No |
| 4-Persona Mean False Positive Rate (menor es mejor) | 35,54 | No |
| 4-Persona Mean First-Pass Valid Rate | 98,28 | No |
| 4-Persona Mean Per-Flow F1 | 40,34 | No |
| 4-Persona Mean Per-Host F1 | 60,61 | No |
| SOC Analyst Verdict F1 | 82,52 | No |

Dataset: SOCBench Detection Lane (DeepTempo/socbench, split benchmark-v0, 1.205 unidades compartidas / 6.000 renderizaciones completas).

La model card incluye además una comparativa en el leaderboard oficial (1.205 unidades compartidas, media de 4 personas) con los siguientes valores declarados:

| Modelo | Tipo | Verdict F1 (%) | Verdict Acc (%) | Per-Flow F1 (%) | FPR (%) | First-Pass Valid (%) | Coste (USD) |
|---|---|---|---|---|---|---|---|
| GLM-5.2 (27% cobertura) | Pesos abiertos | 48,55 | 59,76 | 55,09 | 47,92 | 36,62 | 1.065,22 |
| Seneca-QwQ-32B | Pesos abiertos | 70,36 | 70,05 | 45,51 | 38,18 | 66,78 | 110,44 |
| Cisco Foundation-Sec-8B | Pesos abiertos | 75,35 | 64,18 | 36,35 | 75,61 | 72,68 | 61,75 |
| OpenAI GPT-5.4 | Propietario | 80,25 | 72,73 | 31,71 | 51,68 | 98,78 | 272,33 |
| Google Gemini 2.5 Pro | Propietario | 84,29 | 78,16 | 40,61 | 49,28 | 93,86 | 296,52 |
| Anthropic Claude Opus 4.7 | Propietario | 88,12 | 84,26 | 53,60 | 36,97 | 89,66 | 724,82 |
| BLACKBOX-LogGuard-Inkling-26B | Pesos abiertos | 80,63 | 75,62 | 40,34 | 35,54 | 98,28 | 6,22 |

Según el autor, el modelo supera a Cisco Foundation-Sec-8B en 5,28 puntos de F1 y a GPT-5.4 en 0,38 puntos, y presenta el FPR más bajo de la comparativa (35,54% frente a 36,97% de Claude Opus 4.7). Estos datos proceden exclusivamente de la documentación del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,2 GB en safetensors con cuantización de 8 bits; se requiere al menos esa cantidad de VRAM más overhead de KV cache, que crece con la longitud de contexto (hasta 1M tokens). El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos a partir de él.
- GPU recomendadas: el despliegue nativo con NVFP4 y MXFP8 apunta a GPUs con soporte de formatos de baja precisión (gama Blackwell para NVFP4; H100/H200 y similares para MXFP8). No se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: no disponible. Con 20,2 GB de pesos en 8 bits, encajaría en GPUs de 24 GB o más solo si el overhead de contexto se mantiene bajo; no hay confirmación del autor.
- Opciones de despliegue: vLLM es la librería declarada (library_name: vllm), con parsers nativos de Inkling y decodificación especulativa DSpark. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card cita un coste total de 6,22 USD para 4.820 investigaciones de unidades compartidas en autoalojamiento, pero no ofrece tokens por segundo ni latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Verdict F1 SOCBench (%) | FPR (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BLACKBOX-LogGuard-Inkling-26B | 26,4B totales / ~5,4B activos | 1M | 80,63 | 35,54 | Apache 2.0 | Pesos abiertos (HF) |
| Cisco Foundation-Sec-8B | 8B (no confirmado) | No disponible | 75,35 | 75,61 | No disponible | Pesos abiertos |
| Seneca-QwQ-32B | 32B (según nombre) | No disponible | 70,36 | 38,18 | No disponible | Pesos abiertos |
| OpenAI GPT-5.4 | No disponible | No disponible | 80,25 | 51,68 | Propietaria | API |
| Anthropic Claude Opus 4.7 | No disponible | No disponible | 88,12 | 36,97 | Propietaria | API |

La comparativa se limita al benchmark SOCBench declarado por el autor; no hay datos disponibles de otros benchmarks (MMLU, HumanEval, GSM8K) para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Todos los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- El modelo solo soporta inglés; no hay capacidades multilingües declaradas.
- La tasa de falsos positivos del 35,54% sigue siendo alta en términos absolutos para producción: más de un tercio de las alertas serían falsos positivos en la métrica agregada.
- El Per-Flow F1 de 40,34% indica que la atribución a nivel de flujo es débil y no debería usarse como única señal en pipelines críticos.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo de razonamiento con tool calling, conviene validar las salidas estructuradas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (thinkingmachines/Inkling-2-Mini) también es Apache 2.0 según la model card; conviene verificar los términos del modelo base antes de producción.
- El recuento de parámetros no está verificado; no debe usarse para dimensionar infraestructura sin comprobación previa.
- El despliegue nativo con NVFP4/MXFP8 depende de hardware compatible; en GPUs sin soporte de estos formatos habría que recurrir a otras rutas de cuantización no documentadas.
- El modelo está especializado en ciberseguridad; su rendimiento en tareas generales de generación de texto no está documentado.
- La fecha de creación del repositorio (diciembre de 2026) y el bajo número de descargas (8) sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-LogGuard-Inkling-26B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Leaderboard SOCBench Detection: https://socbench.org/detection/
- Harness SOCBench (GitHub): https://github.com/DeepTempo/socbench
