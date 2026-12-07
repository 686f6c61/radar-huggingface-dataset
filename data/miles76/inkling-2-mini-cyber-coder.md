# miles76/Inkling-2-Mini-Cyber-Coder

## Resumen

Inkling-2-Mini-Cyber-Coder es una versión cuantizada en GGUF del modelo multimodal Inkling-2-Mini de Thinking Machines, publicada por el usuario miles76. Sobre la base abliterada (sin mecanismos de rechazo) Inkling-2-Mini-Unbound v3.1 de nokeepai, el autor ha fusionado dos adaptadores LoRA orientados a generación de código y a conocimiento de ciberseguridad, y ha exportado el resultado en formato GGUF con cuantización asistida por imatrix para su uso en llama.cpp.

El modelo conserva la naturaleza multimodal del original (pipeline image-text-to-text, con soporte de visión mediante el proyector mmproj), pero su rasgo definitorio es la reducción deliberada de rechazos en peticiones técnicas y de seguridad, lo que lo hace apto para investigación autorizada y entornos de laboratorio controlados, no para despliegue abierto a usuarios no confiables. Cuenta con 26.070.385.152 parámetros reales según los pesos safetensors del modelo base, y el repositorio GGUF ocupa 258,6 GB, lo que refleja la presencia de múltiples niveles de cuantización.

La licencia es Apache 2.0 y el modelo está etiquetado como compatible con endpoints y con la etiqueta agentic-coding, lo que sugiere un enfoque hacia flujos de trabajo de agentes que escriben y ejecutan código. La información disponible no detalla la longitud de contexto nativa ni los idiomas soportados más allá de la configuración de ejemplo con 32.768 tokens en llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) heredada de Inkling-2-Mini; detalles no disponibles |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura 32.768 tokens (-c 32768) |
| Tipos de cuantizacion | GGUF con cuantizacion asistida por imatrix; niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión separado mmproj-Inkling-2-Mini-BF16.gguf |

## Arquitectura y entrenamiento

El modelo parte de Inkling-2-Mini de Thinking Machines, un transformer multimodal con capacidad de procesar imagen y texto, según el pipeline declarado. La cadena de derivación es la siguiente: primero se aplicó una abliteración sobre el modelo original (Inkling-2-Mini-Unbound v3.1 de nokeepai, con una corrección de bucles o loopfix), y después se fusionaron dos LoRA, una centrada en ciberseguridad y otra en generación de código, mediante la herramienta llama-export-lora de llama.cpp.

La fusión de los adaptadores se realizó a intensidad reducida para equilibrar rendimiento y estabilidad, según indica el autor. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo base. La innovación técnica destacable es la combinación de abliteración con adaptadores especializados y exportación GGUF con imatrix, que permite ejecutar un modelo de 26 mil millones de parámetros con visión en hardware de consumo mediante cuantización agresiva.

## Capacidades

- Generación de texto y razonamiento técnico, con especial énfasis en código y ciberseguridad por los LoRA fusionados.
- Procesamiento de imágenes junto a texto (image-text-to-text) mediante el proyector mmproj separado.
- Generación de código y resolución de problemas técnicos, según la orientación del adaptador de coding.
- Conocimiento y razonamiento en ciberseguridad, orientado a investigación autorizada y evaluaciones de laboratorio.
- Reducción de rechazos en peticiones técnicas y de seguridad (comportamiento abliterado).
- Etiquetado como agentic-coding, lo que indica uso previsto en flujos de agentes que escriben código.
- Compatibilidad con runtimes GGUF: llama.cpp, LM Studio, Ollama y otros.
- Soporte de conversación multi-turno (tag conversational).
- Tool calling y function calling: no confirmado en la información disponible.

## Casos de uso

- Auditoría de código en laboratorio: el modelo puede revisar fragmentos de código y señalar patrones inseguros, aprovechando el adaptador de ciberseguridad y la reducción de rechazos ante peticiones técnicas.
- Asistencia a desarrolladores en generación de código: integrado en llama.cpp o LM Studio, sirve para autocompletar y explicar código en un entorno local sin dependencia de la nube.
- Análisis de capturas de pantalla o diagramas: gracias al soporte de visión con mmproj, puede interpretar imágenes de interfaces, diagramas de red o mensajes de error y responder en texto.
- Formación y ejercicios de seguridad ofensiva autorizados: en entornos de laboratorio aislados, ayuda a redactar y explicar pruebas de concepto y vectores de ataque con fines educativos.
- Investigación de vulnerabilidades: apoya la redacción de informes técnicos y la clasificación de hallazgos en un pipeline de bug bounty interno.
- Pruebas de agentes de codificación: al estar etiquetado como agentic-coding, puede usarse para validar bucles de agente que editan y ejecutan código en un sandbox.
- Despliegue local en estaciones de trabajo con GPU: al ser GGUF, permite inferencia privada de un modelo de 26 mil millones de parámetros sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 26 mil millones de parámetros en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 15-18 GB de VRAM, y las de 8 bits en torno a 28-30 GB, aunque estos valores son estimaciones generales y no datos del autor.
- El repositorio ocupa 258,6 GB, lo que indica la presencia de múltiples cuantizaciones; conviene descargar solo el archivo GGUF del nivel deseado.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) podría ejecutar cuantizaciones de 4 bits con offload parcial; A100 y H100 son adecuadas para niveles superiores.
- Cabe en GPU de consumo con cuantizaciones de 4 bits y offload de capas a CPU vía llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama y otros runtimes GGUF. La model card muestra el comando con -ngl 99 para descargar todas las capas en GPU.
- Latencia y throughput: no disponibles.
- El proyector de visión debe cargarse aparte con --mmproj mmproj-Inkling-2-Mini-BF16.gguf.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber-Coder | 26,07 mil millones | no disponible (ejemplo 32.768) | Si (mmproj) | Apache 2.0 | Abliterado + LoRA de código y ciberseguridad, GGUF |
| Inkling-2-Mini-Super-Coder | no disponible | no disponible | no disponible | no disponible | Alternativa del mismo autor con más guardrails, según la model card |
| Inkling-2-Mini-Unbound v3.1 | no disponible | no disponible | no disponible | no disponible | Base abliterada con loopfix sobre la que se construye este modelo |
| Inkling-2-Mini (Thinking Machines) | 26,07 mil millones (según safetensors) | no disponible | Si | no disponible | Modelo original sin abliterar ni adaptadores |

## Limitaciones y advertencias

- Modelo abliterado: presenta rechazos reducidos ante peticiones técnicas y de seguridad, lo que implica riesgo de generar contenido dañino si se expone a usuarios no confiables.
- El autor recomienda explícitamente usarlo solo en entornos controlados y no desplegarlo sin filtro a usuarios externos.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimar su fiabilidad.
- La fusión de LoRA a intensidad reducida puede degradar capacidades del modelo base en tareas ajenas a código y ciberseguridad.
- No se especifican idiomas soportados; el rendimiento en castellano no está documentado.
- La longitud de contexto nativa no está confirmada; el valor de 32.768 tokens del ejemplo es una configuración de llama-server, no necesariamente el máximo del modelo.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterado con orientación a ciberseguridad exige revisión legal y de cumplimiento normativo propia.
- El modelo tiene solo 1 like y 9.375 descargas en el momento de la consulta, lo que indica escasa validación comunitaria.
- El repositorio de 258,6 GB exige espacio en disco considerable y descarga selectiva del archivo GGUF adecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miles76/Inkling-2-Mini-Cyber-Coder
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Base abliterada: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-v3.1
- Alternativa con guardrails: https://huggingface.co/miles76/Inkling-2-Mini-Super-Coder
- llama.cpp: https://github.com/ggml-org/llama.cpp
