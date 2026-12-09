# mradermacher/Styx-12B-CyberAgent-i1-GGUF

## Resumen

Styx-12B-CyberAgent-i1-GGUF es la distribucion en formato GGUF del modelo Styx-12B-CyberAgent, un ajuste fino orientado a ciberseguridad (red team, blue team, pentesting y auditoria de seguridad) desarrollado por j4n4 y cuantizado por mradermacher. El modelo parte de una base Gemma 4 de aproximadamente 11.900 millones de parametros, afinada mediante LoRA con Unsloth sobre datasets de seguridad y trayectorias de agentes, e incluye una variante "abliterated/uncensored" que elimina los rechazos del modelo base en dominios sensibles.

El repositorio recoge cuantizaciones tanto estaticas como ponderadas con imatrix, con un rango que va desde IQ1_S (3,1 GB) hasta Q6_K (9,9 GB), lo que permite ejecutar el modelo en hardware de consumo. El interes practico reside en disponer de un modelo de ~12B especializado en tareas de seguridad y con soporte de tool calling, algo poco frecuente en esta franja de tamano, y en que las cuantizaciones i1 facilitan el despliegue local con llama.cpp u Ollama.

La ficha se centra en el artefacto GGUF publicado por mradermacher; los detalles de entrenamiento del modelo original no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4, ajuste fino LoRA) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 ponderadas con imatrix; repositorio estatico separado) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4, un transformer denso de ~11,9B parametros. Sobre esa base se aplico un ajuste fino con LoRA usando Unsloth, segun los tags del repositorio. Los datasets declarados en la model card son Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1, lo que sugiere un entrenamiento orientado a conocimiento de seguridad, trayectorias de agentes y llamadas a funciones.

El modelo se presenta como "abliterated" y "uncensored", lo que implica la eliminacion de direcciones de rechazo en el espacio de activaciones. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. Las cuantizaciones publicadas son de tipo i1 (ponderadas con imatrix) y estaticas; la model card indica que el modelo es multimodal (vision) y que los ficheros mmproj, si existen, se alojan en el repositorio estatico.

## Capacidades

- Generacion de texto y razonamiento en el dominio de ciberseguridad (analisis de vulnerabilidades, redaccion de informes de auditoria, explicacion de tecnicas de ataque y defensa).
- Soporte de tool calling / function calling, entrenado explicitamente con hermes-function-calling-v1.
- Capacidades agenticas y razonamiento multi-paso, reforzadas con cx-cmu/agent_trajectories.
- Perfil red team y blue team: generacion de hipotesis de ataque, deteccion y respuesta.
- Capacidad multimodal (vision) segun la model card; los ficheros mmproj se distribuyen en el repositorio estatico.
- Comportamiento sin rechazos (abliterated/uncensored) en consultas de seguridad ofensiva.
- Multilingue limitado: la model card declara unicamente ingles.

## Casos de uso

- Auditoria de codigo con enfoque de seguridad: el modelo puede revisar fragmentos de codigo y senalar patrones de inyeccion, desbordamientos o malas practicas, integrándose en pipelines de CI/CD como paso de revision automatica.
- Pentesting asistido: generacion de listas de comprobacion, payloads de prueba y explicaciones de tecnicas MITRE ATT&CK para equipos de red team, aprovechando el ajuste sobre datos de seguridad.
- Analisis de alertas SOC: resumir y clasificar eventos de un SIEM, proponiendo pasos de triaje; el soporte de tool calling permite consultar APIs de enriquecimiento de indicadores.
- Agente de respuesta a incidentes: orquestar llamadas a herramientas (consulta de logs, escaneo, aislamiento de hosts) mediante function calling en flujos multi-paso.
- Formacion y concienciacion: generar escenarios de phishing simulados y material didactico sobre defensa, con la ventaja de no rechazar contenido ofensivo controlado.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (7,5 GB) permiten ejecutar el modelo en una GPU de consumo para tareas de analisis sin enviar datos sensibles a la nube.
- Generacion de informes de cumplimiento: redactar hallazgos y recomendaciones a partir de resultados de escaneo, con contexto suficiente para documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: IQ2_M ~4,5 GB; Q4_K_M ~7,5 GB; Q5_K_M ~8,6 GB; Q6_K ~9,9 GB (mas overhead de contexto y cache KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para cuantizaciones altas; A100/H100 solo si se necesita servir en paralelo.
- Cabe en GPU de consumo: si, desde IQ2 hasta Q6_K en tarjetas de 10-12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el repositorio incluye el fichero imatrix para generar cuantizaciones propias.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Styx-12B-CyberAgent-i1-GGUF | ~11,9B | no disponible | Ciberseguridad, agentes | apache-2.0 | GGUF |
| Modelo base Gemma 4 (12B) | ~12B | no disponible | Generalista | Gemma license (segun version) | safetensors/GGUF |
| Styx-12B-CyberAgent (original) | ~11,9B | no disponible | Ciberseguridad | apache-2.0 | safetensors |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": puede generar contenido ofensivo o peligroso sin filtros; requiere supervision y politicas de uso en produccion.
- Riesgo de alucinacion en detalles tecnicos de vulnerabilidades y CVEs; verificar siempre contra fuentes oficiales.
- Idioma limitado al ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada; no asumir ventanas largas sin validacion.
- Licencia apache-2.0 declarada, pero conviene revisar las condiciones del modelo base Gemma 4 antes de uso comercial.
- Es una cuantizacion; las versiones de baja calidad (IQ1, Q2) degradan notablemente la coherencia.
- No se documentan sesgos especificos ni evaluaciones de seguridad del ajuste.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Styx-12B-CyberAgent-i1-GGUF
- Repositorio estatico: https://huggingface.co/mradermacher/Styx-12B-CyberAgent-GGUF
- Modelo original: https://huggingface.co/j4n4/Styx-12B-CyberAgent
- Pagina de descargas: https://hf.tst.eu/model#Styx-12B-CyberAgent-i1-GGUF
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
