# jesdga/Inkling-2-Mini-Basalt

## Resumen

Inkling-2-Mini-Basalt es un empaquetado cuantizado y unificado del modelo Inkling-2-Mini de Thinking Machines Lab, preparado por el desarrollador jesdga para su uso con Basalt, un motor de inferencia local orientado a GPUs NVIDIA Blackwell (sm_120). El paquete incluye en un único fichero los pesos del modelo, el codificador de visión, el tokenizador, la plantilla de chat y el drafter especulativo DSpark, lo que simplifica el despliegue en una sola tarjeta Blackwell.

El modelo subyacente es de arquitectura MoE (Mixture of Experts), según las etiquetas del repositorio, y el pack aplica cuantización NVFP4 a los expertos enrutados de las capas 0-19 y MXFP8 a los de las capas 20-23, manteniendo atención y proyecciones en Q8_0. El resultado es un fichero de 19,6 GB que cabe en una RTX 5090 con todos los expertos en la tarjeta, y que admite contexto de hasta 1.048.576 tokens con desalojo selectivo de expertos a RAM.

Su relevancia actual radica en que ofrece inferencia local de un modelo multimodal con ventana de contexto de un millón de tokens, visión dinámica y decodificación especulativa, con una pérdida de calidad mínima respecto a la referencia (KLD media de 0,00305 y 97,76% de coincidencia en top-1 sobre Wikitext-2). La licencia Apache-2.0 del modelo original facilita su uso comercial, aunque este pack concreto no es una release oficial de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), vision encoder y drafter especulativo DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, top-8 de 128 expertos por capa en capas 0-19) |
| Longitud de contexto | hasta 1.048.576 tokens (`--max-context`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados capas 0-19), MXFP8 (expertos capas 20-23), Q8_0 (atención, gate, proyecciones de salida), BF16 (cabeza de salida, embeddings, encoder de visión, drafter), F32 (norms, router, biases) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo original de Thinking Machines Lab; este pack es una forma modificada) |
| Formato de pesos | `.basalt` (fichero único autocontenido para el motor Basalt) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: las capas 0-19 contienen 128 expertos enrutados por capa con activación top-8, y las capas 20-23 usan un esquema de expertos con cuantización MXFP8. Incluye además un codificador de visión con proyector, un drafter especulativo DSpark y una plantilla de chat con niveles de esfuerzo de razonamiento y soporte de llamadas a herramientas. El pack conserva los bits de cuantización de los expertos enrutados tal como los publicó Thinking Machines, sin redondear de nuevo, y aplica un único redondeo al resto de componentes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable del empaquetado es la decodificación especulativa con DSpark (hasta siete tokens por pasada, verificados, por lo que la salida es la del propio modelo) y la gestión de memoria que mueve los expertos menos enrutados a RAM cuando el contexto solicitado no cabe junto a todos ellos en la tarjeta, devolviéndolos a la GPU según se libera caché.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables a través de la plantilla de chat.
- Procesamiento de imágenes con visión dinámica: cada imagen se lee a su tamaño propio, con un token por celda de 40 x 40 píxeles.
- Llamadas a herramientas (tool calling) expuestas a través del servidor compatible con las APIs de OpenAI y Anthropic.
- Razonamiento multi-paso y uso como agente, apoyado por la ventana de contexto de hasta 1.048.576 tokens.
- Decodificación especulativa integrada (DSpark) activada por defecto, desactivable con `--spec 1`.
- Recuperación de información en contextos largos: se han verificado needles a 131K y 400K tokens.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con hasta 1.048.576 tokens de contexto, el modelo puede ingerir varios ficheros de código y documentación en una sola pasada para tareas de revisión, refactorización o explicación de arquitectura.
- Asistentes de documentación técnica con imágenes: la visión dinámica permite procesar diagramas, capturas de pantalla y figuras a su resolución nativa, útil para generar documentación a partir de material visual.
- Agentes con tool calling en producción: el servidor expone APIs compatibles con OpenAI y Anthropic, lo que permite integrar el modelo en pipelines existentes que ya usan esas interfaces sin reescribir el cliente.
- Procesamiento de expedientes largos: contratos, informes o transcripciones de cientos de miles de tokens pueden analizarse en una sola ventana, con recuperación de needles verificada a 400K.
- Inferencia local en estación de trabajo: al caber en una RTX 5090 con todos los expertos en la tarjeta, es adecuado para entornos con requisitos de privacidad donde los datos no pueden salir a la nube.
- Generación de código asistida de baja latencia: con 613 tok/s en modo estructurado y 338 tok/s en conversación, resulta viable para autocompletado y generación en el editor.
- Búsqueda y resumen sobre corpus extensos: el prefill de 12.240 tok/s con prompts de 16K permite indexar y resumir grandes volúmenes de texto con latencias manejables.

## Benchmarks y rendimiento

Rendimiento de velocidad según `basalt-bench` (una RTX 5090 a 400 W, todos los expertos en la tarjeta, dos ejecuciones con semilla, DSpark activado):

| Escenario | Tokens/s |
|---|---:|
| Conversación | 338 |
| Salida estructurada | 613 |
| Prosa | 287 |
| Prefill, prompt de 16K | 12.240 |

Lectura de prompts: aproximadamente 14.100 tok/s a 2K, 12.200 tok/s a 32K y 8.900 tok/s a 128K. Con `--max-context 1048576 --kv fp8` y expertos desalojados a RAM: 264 tok/s en chat corto, 173 tok/s a 131K y 108 tok/s a 400K en decodificación simple; un prompt de 400K se lee en unos 97 s.

Calidad medida con `basalt-bench --quality` frente a la release oficial con expertos dequantizados a BF16 (referencia no equivalente a un BF16 real, según el autor), sobre Wikitext-2 en fragmentos de 512 tokens:

| Fragmentos | PPL | PPL referencia | KLD media | Coincidencia top-1 |
|---:|---:|---:|---:|---:|
| 100 | 7,0695 | 7,0633 | 0,00305 | 97,76% |
| 20 | 7,6642 | 7,6534 | 0,00264 | 97,80% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 19,6 GB; con caché KV en FP8 y contexto largo, el consumo crece y puede requerir desalojo de expertos a RAM.
- GPU recomendadas: NVIDIA Blackwell sm_120, en particular una RTX 5090 para mantener todos los expertos en la tarjeta; el motor está diseñado para una sola tarjeta Blackwell.
- Cabe en GPU de consumo: sí, en RTX 5090 según las mediciones del autor a 400 W.
- Opciones de despliegue: exclusivamente el motor Basalt (`bin/basalt serve`), con API compatible con OpenAI y Anthropic; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 338 tok/s en conversación, 613 tok/s en salida estructurada, 287 tok/s en prosa y 12.240 tok/s de prefill a 16K; con contexto de 1M y desalojo a RAM, 108 tok/s a 400K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Basalt | no disponible (MoE) | 1.048.576 | Apache-2.0 | Hugging Face, motor Basalt |
| thinkingmachines/Inkling-2-Mini | no disponible (MoE) | no disponible | Apache-2.0 | Hugging Face (release oficial) |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Este pack no es una release oficial de Thinking Machines Lab; es una forma modificada (cuantizada y reempaquetada) de los pesos originales.
- La referencia de calidad usada por el autor no es un modelo BF16 real, por lo que su KLD no es comparable con la de otros modelos.
- La cuantización NVFP4/MXFP8 introduce una pérdida medible: alrededor del 2,2% de discrepancias en top-1 frente a la referencia.
- El motor Basalt está limitado a GPUs NVIDIA Blackwell (sm_120); no hay soporte documentado para otras arquitecturas.
- El desalojo de expertos a RAM reduce el throughput de forma notable (de 338 a 264 tok/s en chat corto y a 108 tok/s a 400K).
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribución a Thinking Machines Lab y tenerse en cuenta que el empaquetado es de un tercero.
- La librería y el formato `.basalt` son específicos del motor Basalt, lo que limita la portabilidad a otros stacks de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- Modelo base oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Documentación de Inkling 2 Mini en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/inkling2.md
- Documentación de modelos y router: https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md
- Web del proyecto Basalt: https://basalt.jgulfo.com
- Strata (fork base del motor, MIT): https://github.com/Niko1221/Strata
