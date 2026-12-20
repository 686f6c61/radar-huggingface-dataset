# DogukanUrker/Nanbeige4.3-33B-GGUF

## Resumen

Nanbeige4.3-33B-GGUF es la cuantización en formato GGUF del modelo Nanbeige4.3-33B, un modelo denso de 33.118.977.024 parámetros desarrollado por Nanbeige y orientado a uso agéntico, tool calling y generación de código. La conversión la firma DogukanUrker y está pensada para ejecutar el modelo completo en GPU de consumo, concretamente en tarjetas de 12 GB de VRAM mediante una cuantización IQ2_XXS con precisión mixta.

El punto diferencial de esta ficha es la ingeniería de la cuantización: el autor identificó experimentalmente que el comportamiento de razonamiento del modelo (emitir las etiquetas think y cerrarlas antes de responder) depende de las capas 6 a 12, por lo que esas siete capas se mantienen en Q4_K/Q6_K mientras el resto baja a 2 bits. Con ello consigue 12 de 12 ejecuciones correctas en pruebas de razonamiento, frente a los fallos sistemáticos de un IQ2_XXS plano.

Es relevante ahora porque demuestra que un modelo denso de 33B puede caber íntegro en una RTX 3060 de 12 GB con 24K tokens de contexto, a cambio de una velocidad de decodificación de entre 13 y 21 tok/s según el contexto, y porque documenta un método reproducible de cuantización selectiva por capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según la model card del cuantizador; detalles de arquitectura no disponibles) |
| Parametros totales | 33.118.977.024 (33B) |
| Parametros activos | No aplica: modelo denso, todos los parámetros se usan en cada token |
| Longitud de contexto | Hasta 24.576 tokens en la configuración probada con 12 GB de VRAM (máximo nativo no disponible) |
| Tipos de cuantizacion | IQ2_XXS con precisión mixta (capas 6-12 en Q4_K/Q6_K, attn_k/attn_v en Q4_K, capas 39-51 en IQ3_XXS/IQ2_S, output.weight en IQ4_XS, token_embd en Q2_K); también existe Q4_K_M de referencia |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 33B parámetros, sin mezcla de expertos: cada token activa la totalidad de los pesos, lo que implica que para obtener velocidad utilizable la inferencia debe residir en VRAM. La model card del cuantizador no detalla el número de capas, cabezas de atención ni datos de entrenamiento del modelo original; sí menciona 8 cabezas KV, dato que explica que las tensiones attn_k y attn_v sean pequeñas y se mantengan en Q4_K en toda la red.

La innovación técnica destacable de esta publicación es la cuantización selectiva con imatrix. El autor partió de un IQ2_XXS con el patrón por tensor GSQ-RCO (más bits en capas tardías) y detectó que el modelo omitía con frecuencia la etiqueta de cierre think, dejando vacío el campo de contenido. Mediante experimentos de sustitución de bloques de capas por sus versiones Q4_K_M, localizó el comportamiento en las capas 6 a 12: con esas capas en Q4_K/Q6_K la tasa de fallo pasa de 4/10 a 0/10, mientras que reforzar las capas tardías 39-51 no lo corrige. La imatrix se calculó con 100 chunks de 512 tokens sobre Q4_K_M usando la calibración de bartowski más trazas reales de agentes con tool calls multi-turno renderizadas con la plantilla de chat del modelo. Además, se corrigió el tokenizador con `tokenizer.ggml.add_bos_token = false` para evitar un doble `<|im_start|>` en llama.cpp.

## Capacidades

- Generación de texto conversacional con soporte de modo de razonamiento activado por defecto (etiquetas think), desactivable mediante `enable_thinking: false`.
- Preservación del razonamiento entre turnos con `preserve_thinking: true`, recomendada para trabajo agéntico y de código multi-turno.
- Tool calling y function calling: las llamadas salen en el formato XML de Qwen3-Coder y `llama-server --jinja` las parsea a `tool_calls`.
- Uso agéntico y razonamiento multi-paso, con trazas de calibración específicas para ese escenario.
- Generación de código, incluyendo tareas de una línea y comprobaciones de razonamiento aritmético elemental (el autor reporta 3 r en "strawberry").
- Multilingüismo limitado a inglés y chino.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Agentes de código en local: el modelo puede gestionar bucles de tool calling multi-turno con la opción `preserve_thinking` activada, manteniendo el razonamiento previo entre llamadas; la ventana de 24K tokens permite incluir varios ficheros y el historial de herramientas.
- Asistente de programación en estaciones de trabajo sin GPU de datacenter: con una RTX 3060 de 12 GB se obtienen 20,8 tok/s en contexto vacío y 13,1 tok/s a 16K, suficiente para completado interactivo y edición guiada.
- Automatización de tareas de shell y scripting: el soporte de llamadas a herramientas con formato XML parseable permite integrar el modelo en orquestadores que expongan comandos como funciones.
- Atención al cliente bilingüe inglés/chino: el modelo cubre ambos idiomas y admite conversaciones multi-turno con hasta 24K tokens de contexto, aunque la latencia sube a medida que crece el prompt.
- Procesado de documentos largos en local: un prompt de 22.300 tokens se prefija a 410 tok/s y se decodifica a 11,4 tok/s en la RTX 3060, lo que hace viable resumir o extraer información de contratos o informes sin salida a la nube.
- Evaluación y prototipado de agentes antes de escalar a infraestructura mayor: la licencia Apache 2.0 y el formato GGUF permiten probar el comportamiento agéntico en hardware barato y luego migrar a pesos bf16 o a un despliegue con vLLM.
- Generación de código en pipelines de CI/CD: al ser un modelo denso de 33B con tool calling, puede invocarse desde scripts para generar parches o tests, siempre que el nodo de CI disponga de al menos 12 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son mediciones de inferencia del cuantizador en una RTX 3060 de 12 GB con todas las capas en GPU, KV en q4_0, flash attention y `-ub 512`:

| Medida | Contexto vacío | Contexto 16K |
|---|---:|---:|
| Prefill (pp512) | ~500 tok/s | ~340 tok/s |
| Decode (tg128) | 20,8 tok/s | 13,1 tok/s |

Con un prompt real de 22.300 tokens: 410 tok/s de prefill y 11,4 tok/s de decodificación. Con la mitad del modelo en CPU el rendimiento cae a ~4 tok/s.

## Requisitos de hardware

- VRAM estimada: 11,7 GB para el fichero IQ2_XXS (10,1 GiB / 10,8 GB) con 24K tokens de contexto y KV en q4_0; el repositorio completo ocupa 10,9 GB.
- GPU recomendadas: RTX 3060 12 GB (probada por el autor), cualquier GPU de 12 GB o más; para contexto largo con KV en q8_0 se necesita más de 12 GB, ya que 16K no cabe en esa configuración.
- Cabe en GPU de consumo de 12 GB; no cabe en tarjetas de 8 GB con este fichero.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -c 24576 -fa on --jinja --cache-type-k q4_0 --cache-type-v q4_0 -b 2048 -ub 512`); el autor recomienda `-ub 256` para alcanzar 26K de contexto a costa de un prefill más lento. No se documentan otras opciones como vLLM, Ollama o TGI para este fichero.
- Latencia y throughput: ver tabla de benchmarks; el muestreo oficial es temperatura 1.0 y top_p 0.95 para agentes y tool use, y temperatura 0.6 y top_p 0.95 para razonamiento y chat, con top_k y min_p desactivados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-GGUF (esta ficha) | 33B denso | 24K en 12 GB | Apache 2.0 | GGUF, 190 descargas, 10 likes | Cuantización IQ2_XXS con capas 6-12 en Q4_K/Q6_K |
| Nanbeige4.3-33B (base, bf16) | 33B denso | No disponible | Apache 2.0 | Pesos oficiales en HF | Requiere mucha más VRAM; es el origen de esta conversión |
| Qwen3.8-27B-GSQ-RCO-GGUF | 27B | No disponible | No disponible | GGUF en HF | Referencia del patrón GSQ-RCO que el autor probó y descartó para este modelo |
| Q4_K_M de Nanbeige4.3-33B | 33B denso | No disponible | Apache 2.0 | GGUF (mencionado en la ficha) | No falló en 0 de 6 pruebas de razonamiento, pero ocupa bastante más que 12 GB |

## Limitaciones y advertencias

- La cuantización a 2 bits degrada la calidad general; el propio autor documenta que un IQ2_XXS plano fallaba en 3-4 de cada 8 ejecuciones al omitir la etiqueta de cierre think, problema mitigado pero no necesariamente eliminado en todas las tareas.
- El modelo es denso: si no cabe entero en VRAM el rendimiento cae a ~4 tok/s, lo que lo hace inviable para uso interactivo con descarga a CPU.
- Con 12 GB de VRAM el contexto máximo práctico es de 24K tokens y obliga a KV en q4_0; usar q8_0 reduce el contexto por debajo de 16K.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- Riesgo de alucinación no cuantificado: no se publican benchmarks ni evaluaciones de fidelidad.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que los términos del modelo base coincidan, ya que la ficha solo cita la licencia del repositorio de cuantización.
- El formato de tool calling es el XML de Qwen3-Coder y requiere `llama-server --jinja` para parsearse; otros servidores pueden no interpretarlo.
- La corrección del token BOS es específica de este fichero: usar los pesos originales en llama.cpp sin ese ajuste produce un prompt con doble `<|im_start|>`.
- Solo hay un tamaño de cuantización publicado (IQ2_XXS); el autor indica que habrá más, pero no hay fecha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DogukanUrker/Nanbeige4.3-33B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Organización Nanbeige: https://huggingface.co/Nanbeige
- Perfil del cuantizador: https://huggingface.co/DogukanUrker
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Patrón GSQ-RCO de referencia: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Dataset de calibración de bartowski: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
