# FahadAlAlawi/Inkling-2-Mini-Basalt

## Resumen

Inkling-2-Mini-Basalt es un paquete de pesos cuantizado y reempaquetado del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Thinking Machines Lab y adaptado por FahadAlAlawi para su uso con Basalt-RTX40, un motor de inferencia compatible con las GPU NVIDIA RTX 40-Series (sm_89). El paquete integra en un unico archivo los pesos, el codificador de vision, el tokenizador, la plantilla de chat y el drafter DSpark, lo que simplifica el despliegue en entornos de consumo.

El modelo es un transformer de arquitectura MoE (Mixture of Experts) con enrutamiento top-8 sobre 128 expertos por capa en las capas 0-19, y capacidad de vision integrada. Su principal relevancia radica en que permite ejecutar un modelo MoE de gran tamano en GPU de consumo mediante cuantizacion NVFP4/MXFP8 y una colocacion flexible de expertos que puede derivar los menos utilizados a memoria del sistema cuando la VRAM es insuficiente, manteniendo contextos de hasta 1.048.576 tokens.

La licencia Apache-2.0 del modelo base y la naturaleza modificada de este paquete (cuantizado y reempaquetado, no oficial de Thinking Machines) lo hacen adecuado para experimentacion y despliegue en produccion con las debidas verificaciones de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), con vision encoder integrado y drafter DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible (enrutamiento top-8 sobre 128 expertos por capa en capas 0-19) |
| Longitud de contexto | Hasta 1.048.576 tokens (configurable con --max-context, sujeto a memoria disponible) |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23), Q8_0 (proyecciones de atencion, gate y salida), BF16 (embedding, vision encoder, drafter), F32 (norms, router, biases) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base); MIT (motor Basalt-RTX40) |
| Formato de pesos | .basalt (archivo autocontenido, 19.6 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con capas MoE en las que cada capa de las 0-19 contiene 128 expertos enrutados con seleccion top-8. Las capas 20-23 tambien emplean expertos enrutados, pero en formato MXFP8 en lugar de NVFP4. Incluye convoluciones cortas para k y v, un router con tensores en F32, y un modulo de vision que codifica imagenes a un token por celda de 40x40 pixeles. El drafter DSpark permite decodificacion especulativa con hasta siete tokens por pasada, verificados contra el modelo principal para garantizar que la salida sea la del modelo.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La cuantizacion de los expertos enrutados en capas 0-19 se realiza en NVFP4 con codigos y escalas tomados bit a bit del release oficial de Thinking Machines; el resto de tensores se redondea una sola vez a Q8_0 o se mantiene en BF16/F32 segun el componente. La calidad medida frente al release oficial (con expertos dequantizados a BF16) muestra una KLD media de 0.00305 y un 97.76% de coincidencia en top-1 sobre Wikitext-2 con chunks de 512 tokens.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables mediante la plantilla de chat (reasoning effort levels).
- Soporte de tool calling / function calling a traves del servidor con APIs compatibles con OpenAI y Anthropic.
- Capacidad de vision: procesamiento de imagenes con codificacion dinamica (un token por celda de 40x40 pixeles, leidas a su tamano original).
- Razonamiento multi-paso y uso de agentes, con etiquetas think gestionadas por la plantilla de chat.
- Contexto largo de hasta 1.048.576 tokens, con gestion de memoria mediante derivacion de expertos a RAM.
- Decodificacion especulativa con DSpark (hasta 7 tokens por pasada, verificados).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M de tokens, manteniendo historial extenso y llamando a herramientas (tool calling) para consultar sistemas internos, con APIs compatibles con OpenAI y Anthropic que facilitan la integracion en backends existentes.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o documentacion tecnica, con la ventaja de ejecutarse en GPU RTX 40-Series de consumo.
- Analisis de documentos largos con vision: la capacidad de vision integrada permite procesar imagenes (capturas, diagramas, documentos escaneados) junto con texto en un mismo contexto, util para extraccion de informacion de informes extensos.
- Asistentes de investigacion con contexto masivo: con 1M de tokens de contexto y busqueda de agujas (needles) verificada a 131K y 400K, es adecuado para resumir y responder preguntas sobre corpus tecnicos completos.
- Despliegue en estaciones de trabajo con GPU de consumo: el motor Basalt-RTX40 y la colocacion flexible de expertos permiten ejecutar un MoE grande en una RTX 4090 o RTX 5090, derivando expertos a RAM cuando la VRAM se agota, lo que reduce costes frente a soluciones en la nube.
- Prototipado de agentes con razonamiento y herramientas: los niveles de esfuerzo de razonamiento y el soporte de tool calling permiten construir agentes multi-paso para automatizacion de tareas administrativas o tecnicas en entornos controlados.
- Evaluacion comparativa de cuantizaciones: el paquete incluye metricas de KLD y coincidencia top-1 frente al release oficial, util para equipos que necesitan validar la fidelidad de una cuantizacion antes de adoptarla en produccion.

## Benchmarks y rendimiento

Rendimiento de velocidad medido con basalt-bench (single stream, una RTX 5090 a 400 W, todos los expertos en la tarjeta, dos ejecuciones con semilla, tokens/s):

| Escenario | Tokens/s |
|---|---|
| Conversacion | 338 |
| Estructurado | 613 |
| Prosa | 287 |
| Prefill, prompt de 16K | 12.240 |

Prompts de 2K, 32K y 128K tokens se leen a aproximadamente 14.100, 12.200 y 8.900 tok/s respectivamente. Con --max-context 1048576 --kv fp8 (expertos derivados a RAM segun necesidad): 264 tok/s en chat corto, 173 tok/s a 131K y 108 tok/s a 400K (decodificacion plana); un prompt de 400K se lee en unos 97 s. Se encuentran agujas (needles) a 131K y 400K.

Calidad medida con basalt-bench --quality frente al release oficial con expertos dequantizados a BF16 (Wikitext-2, chunks de 512 tokens):

| Chunks | PPL | PPL referencia | KLD media | Coincidencia top-1 |
|---|---|---|---|---|
| 100 | 7.0695 | 7.0633 | 0.00305 | 97.76% |
| 20 | 7.6642 | 7.6534 | 0.00264 | 97.80% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 19.6 GB; con todos los expertos en GPU se requiere al menos ~20 GB de VRAM mas el espacio para cache KV (el flag --kv fp8 reduce a la mitad el cache). Con derivacion de expertos a RAM, la VRAM necesaria se reduce a costa de rendimiento y depende de la cantidad de expertos que permanezcan en la tarjeta.
- GPU recomendadas: NVIDIA RTX 40-Series (sm_89) por diseno del motor Basalt-RTX40; los benchmarks de velocidad se realizaron en una RTX 5090 a 400 W.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB) con configuracion adecuada; en tarjetas con menos VRAM se depende de la derivacion de expertos a RAM del sistema.
- Opciones de despliegue: Basalt-RTX40 (binario serve con APIs compatibles con OpenAI y Anthropic), con soporte de Windows y Linux mediante releases del repositorio.
- Latencia y throughput estimados: 338 tok/s en conversacion, 613 tok/s en estructurado, 287 tok/s en prosa; prefill de 16K a 12.240 tok/s; con contexto de 1M y expertos en RAM, 264 tok/s en chat corto y 108 tok/s a 400K. El rendimiento real en RTX 40-Series variara segun GPU, VRAM disponible, memoria del sistema y configuracion.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos de la misma categoria (mismo tamano o misma tarea). Los datos de parametros totales y activos no estan disponibles, y no se han publicado benchmarks estandar que permitan una comparacion rigurosa con otros modelos MoE de contexto largo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion; como todo modelo generativo, existe riesgo inherente, especialmente en contextos largos.
- Limitaciones de contexto o idioma: el contexto maximo de 1.048.576 tokens esta sujeto a la memoria disponible y a la colocacion de expertos; los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: el modelo base es Apache-2.0, lo que permite uso comercial; el motor Basalt-RTX40 es MIT. Este paquete es una modificacion no oficial de Thinking Machines Lab (cuantizado y reempaquetado), por lo que no debe presentarse como release oficial.
- Caveat importante para produccion: el paquete requiere una version compatible de Basalt-RTX40; los benchmarks de velocidad se midieron en RTX 5090 y el rendimiento en RTX 40-Series puede diferir. La referencia de calidad usa expertos dequantizados a BF16, no un modelo BF16 real, por lo que su KLD no es comparable con la de otros modelos. El archivo se descarga desde el repositorio jesdga/Inkling-2-Mini-Basalt segun las instrucciones de la model card, distinto del ID de este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/FahadAlAlawi/Inkling-2-Mini-Basalt
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40
- Releases de Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40/releases
- Repositorio de descarga del archivo: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
