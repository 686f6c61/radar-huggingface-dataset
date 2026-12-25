# EmberSprix/SecOps-Agent-35B-A3B-GGUF

## Resumen

SecOps-Agent-35B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, publicado por el usuario EmberSprix en Hugging Face en formato GGUF. Está afinado específicamente para flujos de trabajo agénticos de ciberseguridad (SecOps): triaje autónomo de incidentes, análisis de logs, auditoría de vulnerabilidades y ejecución de herramientas en varios pasos.

El modelo está orientado a *tool calling* nativo mediante bloques `tool_call` parseados con plantillas Jinja, lo que permite integrarlo directamente en frameworks agénticos como OpenCode, Cline, LM Studio, vLLM o SGLang. Su licencia Apache 2.0 y su tamaño activo reducido (~3B) lo hacen atractivo para despliegues en GPU de gama consumer o entornos self-hosted donde se requiere privacidad de datos de seguridad.

La ficha se publicó el 25 de diciembre de 2026 con un tamaño de repositorio de 15,2 GB y sin datos de benchmarks ni de entrenamiento publicados por el autor, por lo que varias secciones de esta ficha indican "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | ~34,66 mil millones (34.660.610.688 según metadatos del Hub) |
| Parametros activos | ~3 mil millones (según nomenclatura 35B-A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se menciona Q3_K_S en el ejemplo de uso; otras cuantizaciones no detalladas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con aproximadamente 34,66 mil millones de parámetros totales y ~3 mil millones activos por token, según la nomenclatura "35B-A3B" y los metadatos del Hub. La model card no detalla la arquitectura interna (número de expertos, top-k de enrutamiento, tipo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa).

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineamiento (RLHF/DPO) ni las técnicas de ajuste fino empleadas para la especialización en ciberseguridad. Tampoco se especifica el modelo base sobre el que se realizó el ajuste. Toda esta información figura como "no disponible" en la documentación pública del repositorio.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento agéntico de múltiples pasos para tareas de SecOps.
- *Tool calling* nativo con bloques `tool_call` parseados mediante plantilla Jinja (`--jinja` en llama-server).
- Ejecución autónoma de herramientas en flujos agénticos (OpenCode, Cline, LM Studio, vLLM, SGLang).
- Triaje autónomo de incidentes de seguridad.
- Análisis de logs y auditoría de vulnerabilidades según la model card.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni generación de código fuera del contexto de herramientas.

## Casos de uso

- Triaje automático de alertas SIEM: el modelo puede recibir alertas estructuradas y ejecutar herramientas para enriquecerlas (consultas a bases de datos, WHOIS, reputación de IPs) y clasificar su severidad en varios pasos, aprovechando el soporte nativo de `tool_call`.
- Análisis de logs de seguridad: ingestión de logs de firewall, IDS/IPS o autenticación para detectar patrones anómalos y generar resúmenes accionables sin salir del entorno local.
- Auditoría de vulnerabilidades asistida: integración con escáneres (Nessus, OpenVAS) mediante llamadas a herramientas para priorizar CVE y proponer mitigaciones.
- Agente de respuesta a incidentes: orquestación de acciones de contención (bloqueo de IPs, aislamiento de hosts) mediante herramientas conectadas al SOAR o al EDR, con trazabilidad paso a paso.
- Asistente en IDE para tareas de seguridad (Cline, OpenCode): revisión de código en busca de patrones inseguros y generación de parches mediante *function calling*.
- Despliegue on-premise para SOC con requisitos de privacidad: al ser GGUF y Apache 2.0, puede ejecutarse en infraestructura propia sin enviar datos sensibles a APIs externas.
- Automatización de tickets de seguridad: clasificación y enrutamiento de tickets de helpdesk/SOC con contexto estructurado y llamadas a herramientas de ticketing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia orientativa, un modelo MoE de 35B con ~3B activos en GGUF Q4 suele requerir del orden de 18-22 GB de VRAM para pesos, más overhead de KV cache; en Q3_K_S (mencionada en el ejemplo) podría situarse alrededor de 15-17 GB, aunque estas cifras no están confirmadas por el autor.
- GPU recomendadas: no especificadas. El ejemplo de la model card usa `-ngl 99`, lo que sugiere cargar todas las capas en GPU (requiere VRAM suficiente para el conjunto de pesos, no solo para los parámetros activos).
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) con cuantizaciones Q3/Q4, y en GPU con 16-24 GB según cuantización, aunque no está confirmado oficialmente.
- Opciones de despliegue: llama.cpp / llama-server (con `--jinja`), LM Studio, vLLM, SGLang, OpenCode y Cline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SecOps-Agent-35B-A3B | ~34,7B totales / ~3B activos | no disponible | Apache 2.0 | GGUF en HF | Especializado en SecOps y agentic |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas comparables en la información proporcionada |

No se dispone de información suficiente para construir una comparativa con modelos equivalentes en la categoría de agentes de ciberseguridad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado solo en inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: inherente a los modelos de lenguaje; en contextos de ciberseguridad, una clasificación errónea de severidad o una recomendación incorrecta de mitigación puede tener consecuencias graves, por lo que se recomienda supervisión humana en acciones de contención.
- Limitaciones de contexto o idioma: el modelo declara exclusivamente inglés (`language: en`); no se publica la longitud de contexto, lo que dificulta planificar el análisis de logs extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se mantenga el aviso de copyright y la licencia; no se declara ninguna restricción adicional.
- Caveats para producción: no hay benchmarks públicos, no se documenta el modelo base ni los datos de entrenamiento, el repositorio tiene 0 descargas y 1 like en el momento de la ficha, lo que indica un proyecto muy reciente y sin validación comunitaria. Se recomienda evaluar exhaustivamente antes de uso en producción.
- El ejemplo de la model card emplea cuantización Q3_K_S, que puede degradar la calidad frente a Q4 o Q5; conviene validar el impacto en tareas de razonamiento agéntico.

## Enlaces

- Hugging Face: https://huggingface.co/EmberSprix/SecOps-Agent-35B-A3B-GGUF
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
