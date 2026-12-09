# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-FP8 es una cuantización en FP8 de un modelo multimodal de tipo image-text-to-text derivado de la familia Qwen. Lo publica el usuario master-is-six y se distribuye bajo licencia Apache 2.0. El modelo base es master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored, que según la model card ha sido sometido a un proceso de "abliteration" de baja distorsión seguido de un post-entrenamiento multi-etapa completo. La variante FP8 no modifica el comportamiento respecto al modelo base, sino que reduce el peso en disco y en memoria para facilitar su despliegue en hardware de gama alta de consumo.

El interés de esta build radica en su formato de cuantización: usa el esquema oficial Block-128×128 con `float8_e4m3fn` para las proyecciones densas del decodificador, manteniendo en BF16 sin pérdida la torre de visión, `embed_tokens`, `lm_head`, las normas y el módulo MTP (multi-token prediction). Según el autor, el resultado ocupa 29,12 GiB y cabe en una única GPU de 32 GB como la RTX 5090 o la RTX PRO 6000, con una similitud coseno mínima de 0,999649 y cero valores NaN/Inf en 400 proyecciones cuantizadas.

El modelo tiene 27.781.427.952 parámetros totales según los safetensors del repositorio, lo que lo sitúa en la franja de 27B. Está pensado para servir con vLLM y SGLang y declara capacidades de conversación, código y procesamiento conjunto de imagen y texto. La información disponible sobre contexto, idiomas y benchmarks es escasa: la model card se limita a la ficha de cuantización y no detalla el entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (image-text-to-text), derivada de Qwen3.8; incluye torre de visión y módulo MTP |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (`float8_e4m3fn`) con bloques 128×128 en proyecciones densas del decodificador; BF16 sin pérdida en torre de visión, `embed_tokens`, `lm_head`, normas y MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 + BF16 mixto), compatible con transformers, vLLM y SGLang |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only multimodal de la familia Qwen3.8, con una torre de visión para entrada de imágenes y un módulo MTP (multi-token prediction) que se conserva en BF16 en esta build. El pipeline declarado es image-text-to-text, de modo que el modelo acepta entradas conjuntas de imagen y texto y genera texto. El repositorio no documenta la longitud de contexto ni la composición del dataset de preentrenamiento del modelo base.

El modelo base, Jumping-Omni-Qwen3.8-27B-Uncensored, ha pasado por un proceso que el autor describe como "abliteration de baja distorsión" más un post-entrenamiento multi-etapa completo, orientado a eliminar rechazos y a reforzar capacidades de código y conversación. Esta variante FP8 es únicamente una cuantización del base: aplica el esquema Block-128×128 con `float8_e4m3fn` a 400 proyecciones densas del decodificador y mantiene en BF16 las partes sensibles (visión, embeddings, head, normas y MTP). El autor reporta `min_cos=0.999649` y ausencia de NaN/Inf, métricas de fidelidad de la cuantización, no de calidad del modelo.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto de forma conjunta (image-text-to-text): descripción de imágenes, respuesta a preguntas sobre contenido visual.
- Generación de código, según los tags del repositorio (`coding`).
- Comportamiento "uncensored": el post-entrenamiento del base busca reducir rechazos ante peticiones que otros modelos alineados bloquearían.
- Decodificación con multi-token prediction (MTP) incluida en el grafo.
- Compatibilidad con tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede desplegarse con vLLM en una sola GPU de 32 GB y servir conversaciones multi-turno a través de una API compatible con OpenAI, lo que encaja en entornos donde no se quiere depender de un proveedor externo.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, sirve para extraer información de capturas, diagramas o documentos escaneados combinando la torre de visión con la generación de texto.
- Generación de código en pipelines internos: los tags declaran capacidad de coding y el formato FP8 permite servirlo en una RTX 5090, de modo que puede integrarse en flujos de autocompletado o revisión de código dentro de una infraestructura propia.
- Investigación sobre alineación y abliteration: al ser una build "uncensored", es útil para estudiar el efecto de eliminar rechazos en las respuestas, comparando su comportamiento con el de modelos alineados de tamaño similar.
- Prototipado multimodal en estación de trabajo: con 29,12 GiB de pesos en FP8, cabe en una RTX PRO 6000 o RTX 5090, lo que permite experimentar con visión y lenguaje sin clúster.
- Evaluación de cuantización FP8: la build documenta métricas de fidelidad (`min_cos`, NaN/Inf) y sirve como referencia para medir la degradación de un modelo de 27B cuantizado con bloques 128×128 frente a su versión BF16.
- Despliegue con SGLang o vLLM en producción: el autor declara compatibilidad con ambos motores, lo que facilita su integración en infraestructuras de serving ya existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad de la cuantización (`min_cos=0.999649`, 0 NaN/Inf en 400 proyecciones), no resultados de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 29,12 GiB solo para los pesos en FP8; hay que añadir KV cache y overhead del motor, por lo que el autor apunta a GPUs de 32 GB.
- GPU recomendadas: RTX 5090 (32 GB) y RTX PRO 6000 (32 GB) según el autor; GPUs de 40 u 80 GB (A100, H100) dejan margen para contextos largos y mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB; en GPUs de 24 GB (RTX 4090) no cabe con los pesos completos sin cuantización adicional.
- Opciones de despliegue: vLLM (`vllm serve ... --tensor-parallel-size 1 --trust-remote-code`) y SGLang, ambos declarados por el autor; transformers como librería base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-FP8 | 27,78B | no disponible | Apache 2.0 | safetensors FP8/BF16, vLLM, SGLang |
| Jumping-Omni-Qwen3.8-27B-Uncensored (base) | 27,78B | no disponible | Apache 2.0 | BF16, transformers |
| Qwen3-VL de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo ni de comparativas verificadas con alternativas de la misma categoría en la información proporcionada. La comparación con otros modelos multimodales de ~27B (por ejemplo, variantes de Qwen-VL o Gemma) no puede cuantificarse sin benchmarks publicados.

## Limitaciones y advertencias

- El modelo es "uncensored": el post-entrenamiento del base reduce los rechazos, lo que aumenta el riesgo de generar contenido dañino, sesgado o inexacto sin las salvaguardas habituales de un modelo alineado.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación publicada que lo cuantifique.
- La cuantización FP8 introduce una degradación mínima pero no nula respecto al base BF16; el autor reporta `min_cos=0.999649`, que conviene validar en la tarea concreta.
- No se documentan idiomas soportados ni longitud de contexto; no debe asumirse un contexto largo sin verificarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un particular: no hay garantía de mantenimiento ni de soporte.
- La licencia Apache 2.0 permite uso comercial, pero el carácter "uncensored" traslada al desplegador la responsabilidad sobre el contenido generado y su cumplimiento normativo.
- La fecha de creación del repositorio (diciembre de 2026) y la denominación "Qwen3.8" no permiten verificar la procedencia exacta del modelo base a partir de la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
