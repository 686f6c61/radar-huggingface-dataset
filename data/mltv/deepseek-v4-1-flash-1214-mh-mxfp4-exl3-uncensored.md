# mltv/DeepSeek-V4.1-Flash-1214-MH-MXFP4-EXL3-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-MH-MXFP4-EXL3-Uncensored es una cuantización mixta de precisión del modelo DeepSeek-V4.1-Flash-1214 (arquitectura MoE), publicada por el usuario mltv sobre la edición sin censura de OpenUncensored. El autor denomina a esta variante MH y la ha diseñado específicamente para ejecutarse en ocho Tesla V100-SXM2 de 32 GB (arquitectura Volta, sm70) con paralelismo PP2 x TP4, algo poco habitual porque las V100 no soportan los formatos de precisión reducida estándar de las GPU modernas.

La relevancia de esta ficha radica en que no se trata de una cuantización genérica: el autor ha medido la deriva de salida de cada experto enrutado bajo EXL3 y ha restaurado a MXFP4 nativo (el formato original de DeepSeek) los expertos cuyo presupuesto de memoria lo permitía. El resultado son 2.631 expertos en MXFP4 nativo y 12.729 en EXL3, con una tasa de acuerdo de siguiente token del 95,03 % frente a la referencia MXFP4, del 98,41 % en Python y del 97,89 % en tokens de llamada a herramientas, calibrada con 3 millones de tokens.

Se publica bajo licencia MIT, con un conjunto de descarga de 231,83 GB que requiere, además, 110,65 GB adicionales de componentes compartidos de PLI Labs. Su uso no es autónomo: depende de un fork específico de Megaspeed Honeypot V-8 con soporte compacto de MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con cabezal denso, Engram y drafter de decodificación especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (2.631 expertos enrutados) + EXL3 (12.729 expertos enrutados), densidad efectiva de 3,185 bits por peso en los bancos de expertos |
| Idiomas soportados | no disponible en la model card; la evaluación funcional cubre inglés, ruso y chino |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF; bancos de expertos EXL3 divididos en `parts/` y `experts/`, registros nativos MXFP4 en `packed576/`, `dense.gguf` como componente no autónomo |

## Arquitectura y entrenamiento

El modelo base es un transformer disperso de tipo MoE. Esta publicación no reentrena el modelo: genera una cuantización mixta de precisión en la que cada banco de expertos se almacena o bien en MXFP4 original de DeepSeek, o bien en EXL3. El procedimiento de selección consistió en medir cuánto cambiaba la salida de cada experto al cuantizarlo en EXL3 y restaurar a precisión nativa los expertos con mayor impacto dentro del presupuesto de memoria de cada tarjeta. Los bancos de expertos, incluidos escalas y empaquetado, ocupan 216,40 GB.

La calibración empleó 3 millones de tokens con la siguiente composición: 25 % código fuente, 12 % sesiones de agente, 30 % matemáticas y ciencias, 20 % documentación y diálogo, y 13 % prosa y traducción. La model card cita como conjuntos de datos asociados nvidia/Nemotron-Terminal-Corpus, NousResearch/hermes-function-calling-v1, mizinovmv/ru_glaive-function-calling-v2 y llamafactory/glaive_toolcall_zh, orientados a terminal, código y llamada a funciones. La cuantización mantiene componentes auxiliares como Engram y un cabezal grueso opcional, obtenidos de PLI Labs V-8 y descargados por separado. No se indica en la información disponible si el modelo base recibió RLHF, DPO u otro ajuste por preferencias.

## Capacidades

- Generación de texto orientada a código, matemáticas y razonamiento, con énfasis declarado del autor en sesiones de agente sobre bases de código.
- Llamada a herramientas y funciones: los conjuntos de datos de calibración incluyen hermes-function-calling-v1, glaive-function-calling-v2 y glaive_toolcall_zh, y el acuerdo medido en tokens de llamada a herramientas es del 97,89 %.
- Razonamiento multi-paso y uso de agentes: lectura de una base de código, trazado de un comando fallido, invocación de una herramienta y verificación de la corrección.
- Decodificación especulativa mediante un componente `drafter/` incluido en el paquete.
- Multilingüismo parcial verificado en evaluación funcional: inglés, ruso y chino, con 24 de 24 tareas superadas, incluidas seis pruebas de uso de herramientas.
- Variante sin censura: la model card advierte explícitamente de que puede responder a peticiones dañinas que el modelo original rechazaría.
- Capacidad de memoria externa mediante Engram, compartida con PLI V-8.

## Casos de uso

- Asistencia de programación sobre bases de código grandes: el modelo está calibrado con un 25 % de código fuente y mantiene el 98,41 % de acuerdo en Python, lo que lo hace apto como backend de un asistente que lee archivos, tracea errores y propone parches.
- Agentes de terminal y DevOps: el corpus Nemotron-Terminal y el soporte de llamada a herramientas permiten orquestar comandos, diagnosticar fallos y comprobar la corrección en un bucle cerrado.
- Servicio de inferencia sobre hardware legacy: es una de las pocas opciones que permite servir un MoE de gran tamaño en ocho V100 de 32 GB a 186,37 tok/s en decodificación por HTTP, según la medición del autor con el lector de SSD prototipo.
- Automatización de llamada a funciones en varios idiomas: la calibración incluye datos de tool calling en inglés, ruso y chino, con 24 de 24 tareas superadas en la comprobación funcional, útil para asistentes de back office en esos idiomas.
- Procesamiento de razonamiento matemático y científico: un 30 % del panel de selección proviene de matemáticas y ciencias, escenario adecuado para pipelines de resolución de problemas con verificación posterior.
- Documentación y diálogo técnico: el 20 % del panel cubre documentación y conversación, por lo que es usable en sistemas de preguntas y respuestas sobre documentación interna.
- Traducción y prosa: el 13 % del panel son prosa y traducción, lo que permite tareas auxiliares de redacción y traducción sin cambiar de modelo.
- Investigación en cuantización de modelos: el repositorio documenta el método de selección de expertos por deriva de salida, sirviendo como caso de estudio reproducible para investigadores que optimicen el despliegue de MoE en GPU antiguas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo de siguiente token con la referencia MXFP4, global | 95,03 % |
| Acuerdo en Python | 98,41 % |
| Acuerdo en tokens de llamada a herramientas | 97,89 % |
| KL media sobre 299.186 posiciones del panel de selección | 0,0485 nats |
| Pruebas funcionales superadas (inglés, ruso, chino, 6 de tool use) | 24 / 24 |
| Decodificación HTTP con un cliente y lector de SSD | 186,37 tok/s, 353 ms hasta el primer token |

| Configuración sobre las mismas 8 V100 | PLI V-8 | MH |
|---|---|---|
| Bancos de expertos | 225,33 GB | 216,40 GB |
| Primera pasada | 175,06 tok/s | 183,49 tok/s |
| Repetición exacta | 191,00 tok/s | 189,33 tok/s |
| Mismos prompts con nuevas semillas | 171,06 tok/s | 175,74 tok/s |

Las pruebas comparativas usaron ocho prompts por pasada (dos de código, razonamiento, prosa y derecho), 1.024 tokens de entrada, 500 de salida, temperatura 1, `top_k=0` y un límite de memoria host de 34 GiB. El resultado de 186,37 tok/s corresponde a una ejecución separada con lector de SSD y 42 GiB. La model card precisa que el acuerdo mide la primera elección de la referencia sobre los mismos prefijos y no el éxito en tarea. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM: 216,40 GB de bancos de expertos en memoria de GPU, más 49,46 GB de registros nativos y 15,43 GB de cabezal denso, drafter y base; el conjunto completo en GPU requiere el reparto PP2 x TP4 sobre ocho tarjetas.
- Configuración probada: 8 x Tesla V100-SXM2 32 GB, Volta (sm70), reparto PP2 x TP4, con límite de memoria host de 34 GiB en la comparativa y 42 GiB en la medición con lector de SSD.
- Componentes compartidos: 110,65 GB adicionales de Engram y cabezal grueso opcional procedentes de PLI Labs V-8.
- Consumer GPU: no cabe en una GPU de consumo; el propio autor indica que ni siquiera la configuración de ocho V100 de 32 GB se completa sin el reparto por pipeline y tensor, y el paquete de pesos exige 231,83 GB de descarga.
- Despliegue: Megaspeed Honeypot V-8 (fork independiente con soporte compacto de MXFP4 y perfil de instalación propio). El instalador estándar descarga los pesos de PLI, no los de MH, y cambiar `MODEL_DIR` no es suficiente. `dense.gguf` no funciona como checkpoint autónomo.
- Rendimiento: 186,37 tok/s de decodificación por HTTP con un solo cliente y 353 ms hasta el primer token con el lector de SSD; entre 171 y 191 tok/s en las pasadas comparativas según se detalla en la tabla anterior.
- Otros backends como vLLM, llama.cpp, Ollama o TGI: no disponibles para este formato mixto según la información proporcionada; el modelo depende del fork citado.

## Comparativa con modelos similares

| Modelo | Bancos de expertos | Acuerdo con referencia MXFP4 | Licencia | Hardware objetivo |
|---|---|---|---|---|
| MH (esta ficha) | 216,40 GB | 95,03 % global, 98,41 % Python | MIT | 8 x V100 32 GB |
| PLI V-8 | 225,33 GB | no disponible (textos de calibración distintos) | no disponible | 8 x V100 32 GB |
| DeepSeek-V4.1-Flash-1214 (base) | pesos originales | referencia | no disponible | no disponible |
| OpenUncensored DeepSeek-V4.1-Flash-1214-Uncensored | pesos sin cuantizar | no disponible | no disponible | no disponible |

La comparativa directa solo es posible frente a PLI V-8, ya que el resto son los modelos fuente. En la pasada comparativa sobre las mismas ocho V100, MH es ligeramente más pequeño (216,40 GB frente a 225,33 GB) y rinde más en primera pasada y con semillas nuevas, mientras que PLI V-8 lo supera ligeramente en repetición exacta.

## Limitaciones y advertencias

- La versión sin censura puede generar respuestas dañinas o inapropiadas que el modelo original rechazaría; la model card lo advierte de forma explícita.
- Es una cuantización: el acuerdo del 95,03 % implica que alrededor de 1 de cada 20 tokens de siguiente posición difiere de la referencia, con margen de deriva mayor en prosa que en Python.
- El acuerdo de siguiente token no equivale a éxito en tarea; la model card insiste en esta distinción y las pruebas funcionales son solo 24 tareas.
- Dependencia fuerte de un fork de terceros (Megaspeed Honeypot V-8), con perfil de instalación separado y componentes adicionales de 110,65 GB: no es un despliegue estándar ni portable a otros backends.
- No hay datos de benchmarks convencionales (MMLU, HumanEval, GSM8K) ni de longitud de contexto en la información disponible.
- Los idiomas soportados no están declarados; solo se verificaron inglés, ruso y chino en la evaluación funcional, por lo que el comportamiento en castellano no está documentado.
- El repositorio registra 0 descargas y 0 likes en el momento de la ficha, lo que reduce la evidencia comunitaria disponible.
- Licencia MIT declarada para la cuantización, pero no se aclaran las condiciones de los pesos base ni de los componentes compartidos de PLI Labs para uso comercial.
- El conjunto de ejemplos de agente proviene de conjuntos públicos, no de conversaciones privadas, según el autor; no se detalla el filtrado aplicado.
- `dense.gguf` no es un checkpoint autónomo; intentar usarlo aislado no funcionará.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mltv/DeepSeek-V4.1-Flash-1214-MH-MXFP4-EXL3-Uncensored
- Modelo base sin censura: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Repositorio de despliegue PLI Labs V-8: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4
- Documentación de cuantización de PLI Labs: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4/blob/6fdbe730069abe5df310b0d3a24a258ef2acc869/docs/quantization.md
- Pull request de soporte compacto MXFP4: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4/pull/2
- Pesos compartidos PLI V-8 (Engram y cabezal grueso): https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4/tree/99ff0c16fd1ebbaec24f2c8d074374859e4f0a07
- Receta P4 de referencia: https://github.com/sudoingX/dgx-spark-deepseek-v41/tree/f8f20b370e41a3a220bc7d1ab96a61e4daa84964
- Licencia MIT: https://huggingface.co/mltv/DeepSeek-V4.1-Flash-1214-MH-MXFP4-EXL3-Uncensored/blob/main/LICENSE
- Fuentes y créditos: https://huggingface.co/mltv/DeepSeek-V4.1-Flash-1214-MH-MXFP4-EXL3-Uncensored/blob/main/NOTICE
- Documento de calibración (CALIBRATION.md, no disponible como enlace directo verificado)
- Documento de evaluación (EVALUATION.md, no disponible como enlace directo verificado)
