# JuneoAI/Laplace-1-Vector

## Resumen

Laplace-1-Vector es un modelo de lenguaje de 4.112 millones de parámetros (aproximadamente 4,1B) desarrollado por JuneoAI, diseñado específicamente como modelo de decisión causal-intervencional para agentes. Forma parte de la familia Laplace-1, junto al modelo insignia Laplace-1-Atlas de 27,4B, y se posiciona como la variante "edge" orientada a ejecutarse en hardware propio de la organización o en dispositivo, de modo que los datos no abandonan la infraestructura local. Está afinado a partir del modelo base XHToken/Spark-X2.6-4B.

El modelo aborda un problema concreto: los agentes conectados a herramientas mediante A2A y MCP carecen de un mecanismo que prediga las consecuencias de una acción antes de ejecutarla. Laplace-1-Vector aprende la distribución interventional p(s' | do(a), s, C), es decir, el siguiente estado de una organización tras una acción candidata bajo una cadena de autoridad dada, y lo aplica a cuatro tipos de decisión: asignación de trabajo, compartición de información, ejecución de acciones y evaluación de resultados.

Su relevancia actual reside en que ofrece juicio sobre decisiones en un solo forward pass: se lee una distribución sobre los candidatos a partir de los logits del siguiente token, sin muestreo ni parseo. Con licencia Apache-2.0, pesos completos en BF16 (8,2 GB) y sin acceso restringido, está pensado para colocarse delante de cada acción de un agente. El autor declara que lidera 7 de 8 benchmarks de decisión frente a modelos de Perplexity, IBM, Liquid AI, Together AI, TokenRhythm y Shanghai AI Lab.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (fine-tune de XHToken/Spark-X2.6-4B); etiqueta custom_code |
| Parámetros totales | 4.112.079.360 (≈4,1B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 8,2 GB de repositorio) |

## Arquitectura y entrenamiento

Laplace-1-Vector es un transformer causal afinado sobre XHToken/Spark-X2.6-4B, con pesos completos en BF16 y tokenizador incluido; no se distribuye como adaptador. El modelo está etiquetado con `custom_code`, lo que implica que su uso requiere cargar código personalizado del repositorio a través de la librería transformers. La información disponible no detalla el número de capas, dimensiones ocultas ni la longitud de contexto.

El entrenamiento se realizó íntegramente sobre datos de Decision Forge, un corpus compilado a partir de política organizativa en el que cada etiqueta se reproduce desde una regla y se traza hasta su fuente. El objetivo de aprendizaje es la distribución interventional p(s' | do(a), s, C): el siguiente estado organizativo tras una acción candidata bajo una cadena de autoridad. La innovación técnica destacable es que la decisión se resuelve en un único forward pass leyendo una distribución sobre los candidatos desde los logits del siguiente token, sin muestreo ni parseo, lo que abarata su ejecución hasta hacerla viable delante de cada acción. No se especifican en la información disponible detalles sobre RLHF, DPO ni composición exacta del dataset.

## Capacidades

- Predicción de consecuencias de acciones: estima el estado resultante de una organización tras una acción candidata, condicionado a la cadena de autoridad.
- Toma de decisiones sobre cuatro ejes: asignación de trabajo (quién debe poseer una tarea), compartición de información (quién puede ver qué y cuánto), ejecución (ejecutar, ajustar o preguntar primero) y evaluación de resultados (si el resultado cumple el estándar).
- Salida estructurada como distribución: la decisión se obtiene de los logits del siguiente token sobre los candidatos, con dirección (opción favorecida) y magnitud (fuerza de la evidencia).
- Razonamiento causal-intervencional: modela intervenciones `do(a)` en lugar de correlaciones observacionales.
- Soporte para agentes y safety de agentes: etiquetas `agents`, `agent-safety`, `decision-making` y `consequence-prediction`.
- Ejecución on-device y on-premises: orientado a hardware propio, sin salida de datos.
- Generación de texto conversacional: pipeline `text-generation` y etiqueta `conversational`.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible explícitamente en la información.
- Visión o audio: no disponible.

## Casos de uso

- Puerta de seguridad previa a acciones de agente: colocado delante de cada llamada de un agente a una herramienta vía MCP o A2A, el modelo predice la consecuencia de la acción y permite ejecutar, ajustar o escalar a un humano. Es adecuado porque la decisión se resuelve en un solo forward pass y cabe en hardware local.
- Asignación de leads y tareas: dado un nuevo lead o una tarea entrante, el modelo puntúa a los candidatos y recomienda las personas mejor situadas para asumirla, usando el estado organizativo y la cadena de autoridad como contexto.
- Control de acceso a información sensible: antes de mostrar datos de un cliente, el modelo decide qué roles deben verlos y en qué grado, evitando filtraciones en flujos automatizados.
- Aprobación de contratos y operaciones con límite: el modelo distingue entre despachar una orden de reparación de forma autónoma y enviar un contrato por encima del umbral a su responsable, reduciendo la carga de revisión manual.
- Verificación de entregables contra criterios de aceptación: antes de la firma de un entregable, el modelo evalúa si el resultado cumple el estándar definido y marca desviaciones.
- Orquestación de agentes en organizaciones mixtas persona-agente: cuando los agentes superan en número a las personas, el modelo aporta el juicio de delegación necesario para repartir trabajo y responsabilidad con trazabilidad.
- Despliegue en entornos con requisitos de soberanía del dato: al ejecutarse on-premises o en dispositivo con pesos Apache-2.0, encaja en organizaciones que no pueden enviar información a APIs externas.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en la model card. No se aportan las puntuaciones completas de todos los benchmarks ni las de los modelos comparados, por lo que solo se recogen los datos explícitamente publicados.

| Benchmark | Resultado declarado | Referencia de comparación |
|---|---|---|
| AgentDecisionBench L2 common | 89,6% | Primer puesto del conjunto comparado |
| AgentDecisionBench L2 shift | 88,1% | Primer puesto del conjunto comparado |
| COMPASS (decisiones organizativas) | A menos de 0,5 puntos de Laplace-1-Atlas 27B | Laplace-1-Atlas (27,4B) |
| OrgAccess (decisiones organizativas) | A menos de 0,5 puntos de Laplace-1-Atlas 27B | Laplace-1-Atlas (27,4B) |
| Coherence | A menos de 0,5 puntos de Laplace-1-Atlas 27B | Laplace-1-Atlas (27,4B) |
| Conjunto de 8 benchmarks de decisión | Primero en 7 de 8 (empates contabilizados) | Perplexity, IBM, Liquid AI, Together AI, TokenRhythm, Shanghai AI Lab |
| Conjunto de 8 benchmarks de decisión | Ventaja de 2,3 a 26,1 puntos sobre Granite Switch 4.1 8B | IBM Granite Switch 4.1 8B |

No se han publicado en la información disponible los valores numéricos completos de MMLU, HumanEval, GSM8K ni de benchmarks de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 (8,2 GB de repositorio) se requiere aproximadamente 8-10 GB de VRAM para el modelo, más overhead de contexto y activaciones. En cuantización de 8 bits cabría en torno a 4-5 GB y en 4 bits en torno a 2,5-3 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: no disponible de forma explícita. Por tamaño, encaja en GPUs de consumo con 12-16 GB o más; para servidor, A100 y H100 son sobredimensionadas pero válidas para despliegues de alta concurrencia.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y en tarjetas de 12-16 GB en BF16; en 8 bits o 4 bits cabría en gamas inferiores, si bien no hay cuantizaciones publicadas.
- Opciones de despliegue: transformers (librería declarada, con `custom_code`); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles. El autor destaca que una decisión es un solo forward pass sin muestreo, lo que reduce el coste frente a esquemas de generación con parseo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laplace-1-Vector | 4,1B | No disponible | Decisión causal-intervencional, edge | Apache-2.0 | Pesos abiertos, sin gating |
| Laplace-1-Atlas | 27,4B | No disponible | Decisión causal-intervencional, insignia | No disponible | Pesos abiertos (familia Laplace-1) |
| IBM Granite Switch 4.1 8B | 8B | No disponible | Decisión / enrutamiento | No disponible | No disponible |
| Modelos comparados de Perplexity, Liquid AI, Together AI, TokenRhythm, Shanghai AI Lab | No disponible | No disponible | Decisión | No disponible | No disponible |

El autor sitúa a Vector por delante de Granite Switch 4.1 8B en los 8 benchmarks, con una ventaja de 2,3 a 26,1 puntos pese a tener la mitad de parámetros, y a menos de 0,5 puntos de Laplace-1-Atlas 27B en COMPASS, OrgAccess y Coherence. No se dispone de los datos de contexto ni de licencia de los modelos de la comparación.

## Limitaciones y advertencias

- El modelo está especializado en decisiones organizativas y predicción de consecuencias; no es un modelo de propósito general y su rendimiento en tareas generales de texto, código o matemáticas no está documentado.
- Riesgo de alucinación en la predicción de consecuencias: al tratarse de una estimación de distribución, las decisiones pueden ser incorrectas si el estado organizativo o la cadena de autoridad introducidos no reflejan la realidad.
- Dependencia de la calidad de los datos de Decision Forge: las etiquetas se derivan de reglas y política organizativa, por lo que sesgos en esas políticas se trasladan al modelo.
- Longitud de contexto no disponible: no se puede garantizar el manejo de estados organizativos extensos ni conversaciones multi-turno largas.
- Idiomas soportados no disponibles: no hay confirmación de capacidades multilingües.
- Requiere `custom_code` y `trust_remote_code` en transformers, lo que implica revisar el código del repositorio antes de ejecutarlo en producción.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base XHToken/Spark-X2.6-4B.
- No se publican cuantizaciones oficiales ni datos de latencia/throughput, lo que dificulta planificar despliegues a escala.
- Los resultados de benchmarks son declaraciones del autor en la model card; no se aportan las puntuaciones completas ni la metodología de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuneoAI/Laplace-1-Vector
- Demo (Space): https://huggingface.co/spaces/JuneoAI/Laplace-1-Vector
- Modelo insignia Laplace-1-Atlas: https://huggingface.co/JuneoAI/Laplace-1-Atlas
- Dataset Decision Forge: https://github.com/Juneo-Lab/decision-forge
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Contacto comercial: business@juneo.ai
