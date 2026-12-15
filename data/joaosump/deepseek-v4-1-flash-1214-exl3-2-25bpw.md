# joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw es una cuantización calibrada en formato EXL3 (codebook `mul1`) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario joaosump. Se trata de un modelo de arquitectura MoE (mixture of experts) multimodal de tipo image-text-to-text, con 79.372.521.840 parámetros totales según los metadatos del Hub, cuantizado con ExLlamaV3 v1.7.4 para reducir drásticamente el peso de los expertos enrutados manteniendo atención, expertos compartidos y LM head a 6.0 bpw.

La motivación principal de esta ficha es que el checkpoint completo ocupa 158.9 GB en el repositorio, pero el diseño de la cuantización permite que el modelo quede residente en 56 GB de VRAM más 110 GB de RAM, sin lecturas NVMe incluso a 1M de contexto. Es relevante ahora porque demuestra que un MoE de gran escala con visión, tool calling y modo de razonamiento puede ejecutarse en hardware de consumo mixto (dos GPU consumer con DDR5) con una degradación de calidad medida y documentada frente al modelo sin pérdidas.

El contexto máximo no está declarado explícitamente en la model card; las mediciones de rendimiento se realizan a 1M de contexto, lo que sugiere soporte de al menos esa longitud, pero el valor oficial no está disponible en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, tipo deepseek_v41 |
| Parametros totales | 79.372.521.840 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas se realizan a 1M de contexto) |
| Tipos de cuantizacion | EXL3 `mul1` (0x83DCD12D): expertos enrutados a 2.5 bpw (capas 0-7 y 32-39) y 2.0 bpw (capas 8-31); atención, expertos compartidos y LM head a 6.0 bpw; torre de visión en BF16 sin modificar |
| Idiomas soportados | no disponible (el conjunto de calibración incluye prosa multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es un MoE multimodal de la familia DeepSeek V4.1, con expertos enrutados, expertos compartidos, capa de atención densa y una torre de visión (componentes `vision`, `aligner` e `image_*`). También dispone de tablas Engram externas: el autor señala que para evitar duplicar aproximadamente 189 GiB de tablas Engram FP8 sin modificar, es necesario descargar los shards `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors` del repositorio original. El número de parámetros activos, el número de capas y la composición del dataset de entrenamiento original no están disponibles.

El proceso de cuantización sí está documentado con detalle: se realizó con ExLlamaV3 v1.7.4 usando Hessianos por experto ponderados por afinidad (`--moe_affinity_eps 0.01`) sobre 262.144 tokens de calibración con mezcla de prosa, código, contenido multilingüe, técnico y agéntico, con el Engram oficial activo durante toda la calibración. Los expertos enrutados suman 150.16 GB y no hay ningún experto a 1.5 bpw. La atención, los expertos compartidos y el LM head se mantienen a 6.0 bpw (SQNR del head de 42.39 dB, coseno 0.000039). Los expertos de las capas exteriores (0-7 y 32-39) están a 2.5 bpw con SQNR entre 32.6 y 57.3 dB, y los de las capas centrales (8-31) a 2.0 bpw con SQNR entre 31.2 y 51.1 dB.

## Capacidades

- Generación de texto y conversación multi-turno en pipeline image-text-to-text.
- Procesamiento de imágenes mediante torre de visión en BF16.
- Razonamiento con modo de pensamiento (thinking) y etiquetas think, según la model card del autor.
- Tool calling y function calling: las pruebas E2E de visión, tool calls, thinking y caché de prompt reportan 15/15 PASS.
- Flujos agénticos y razonamiento multi-paso, evaluados con suites de agentic/coding.
- Generación de código y tareas técnicas, con conjunto de calibración que incluye código y mezcla agéntica.
- Capacidad multilingüe, al menos en la calibración, aunque la lista oficial de idiomas no está disponible.
- Caché de prompt compatible con el runtime de inferencia empleado (Luma).

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en un entorno de desarrollo para autocompletar y revisar código con tool calling, aprovechando que los expertos de capas centrales a 2.0 bpw caben en RAM y los expertos activos se mantienen en GPU, con throughput medido de 90.9 tok/s en decodificación agéntica en caliente.
- Atención al cliente multimodal: al aceptar image-text-to-text, puede gestionar conversaciones con capturas o documentos adjuntos y contexto largo, con prefill medido de 1.610 tok/s a 1M de contexto.
- Agentes autónomos con herramientas: la combinación de tool calling, modo thinking y contexto de hasta 1M lo hace adecuado para agentes que encadenan búsquedas, ejecución de código y lectura de ficheros.
- Procesamiento de documentación técnica: el contexto de 1M permite pasar manuales o repositorios completos y hacer preguntas sobre ellos sin trocear, con la caché de prompt ya validada.
- Análisis de imágenes con texto: la torre de visión BF16 permite tareas de descripción, extracción de información de capturas o diagramas y respuestas sobre imágenes dentro de una conversación.
- Despliegue en estación de trabajo con dos GPU consumer: el diseño de 56 GB de VRAM más 110 GB de RAM está pensado para configuraciones como RTX 5090 más RTX 3090 con DDR5, útil para prototipado e investigación sin clúster.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de KL y acuerdo top-1 frente al modelo sin pérdidas, lo que permite usar este checkpoint como referencia reproducible en estudios de cuantización.

## Benchmarks y rendimiento

El autor publica métricas de calidad de la cuantización frente al profesor sin pérdidas (DeepSeek-V4.1-Flash-1214 MXFP4 con capa densa Q8_0, top-256 KL, Engram activo):

| Suite | Mitad densa | PPL profesor | PPL cuantizado | KL (top-256) | Acuerdo top-1 |
|---|---|---:|---:|---:|---:|
| Agentic / Coding (16 × 1024, 16.368 tok) | Q8_0 | 5.1705 | 5.2758 | 0.1140 | 89,36 % |
| Agentic / Coding (16 × 1024, 16.368 tok) | 6.0 bpw EXL3 | 5.1705 | 5.2691 | 0.1154 | 88,94 % |
| Lucebox Prose (8 × 1024, 8.184 tok) | Q8_0 | 8.7570 | 9.3157 | 0.1305 | 84,13 % |
| Lucebox Prose (8 × 1024, 8.184 tok) | 6.0 bpw EXL3 | 8.7570 | 9.3969 | 0.1316 | 83,99 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Rendimiento medido en RTX 5090 32 GB más RTX 3090 24 GB más 128 GB DDR5, a 1M de contexto, con Luma:

- Colocación: 4.376 expertos estáticos en GPU (más 547 cedidos a la 5090, total 4.923 expertos en GPU) y 10.984 expertos en arena de RAM (107.2 GB), con 0 expertos en NVMe.
- Decodificación agéntica en caliente (8 × 1024, `eval-agentic64`): 90.9 tok/s (8.184 tokens en 90 s).
- Prompt en frío (2.785 de prefill más 64 de decodificación, contexto de 1M): 1.610 tok/s de prefill (1,73 s) y 60,8 tok/s de decodificación.

## Requisitos de hardware

- VRAM estimada: 56 GB de VRAM más 110 GB de RAM para el diseño completo residente; el repositorio ocupa 158.9 GB en disco, más los dos shards Engram externos del modelo base.
- GPU recomendadas: la configuración medida es RTX 5090 32 GB más RTX 3090 24 GB con 128 GB DDR5; no hay datos para A100 ni H100 en la información disponible.
- GPU consumer: sí cabe en consumer GPU, concretamente en la combinación de dos GPU de 32 GB y 24 GB descrita; no se indica si cabe en una sola GPU consumer.
- Opciones de despliegue: ExLlamaV3, TabbyAPI y Luma (codebook `mul1` compatible con los tres). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 90.9 tok/s en decodificación agéntica en caliente, 1.610 tok/s de prefill y 60,8 tok/s de decodificación en frío a 1M de contexto, con 0 lecturas NVMe.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw (este) | 79.372.521.840 | no disponible (probado a 1M) | EXL3 safetensors | MIT | Hugging Face, 0 descargas, 1 like |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MXFP4 y FP8 (Engram) | no disponible | Hugging Face, referencia del autor |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | EXL3 safetensors | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada; la comparativa se limita al modelo base y a la propia cuantización.

## Limitaciones y advertencias

- La cuantización introduce pérdida medible: el PPL en prosa sube de 8.7570 a 9.3969 y el acuerdo top-1 baja al 83,99 % frente al profesor sin pérdidas.
- Los expertos enrutados están a 2.0 y 2.5 bpw, lo que puede degradar tareas sensibles a precisión numérica; el autor no publica benchmarks estándar que lo confirmen.
- Requiere descargar dos shards Engram externos del modelo base; sin ellos el modelo no funciona correctamente.
- La lista de idiomas soportados no está disponible; la capacidad multilingüe solo se infiere del conjunto de calibración.
- El número de parámetros activos y la longitud de contexto oficial no están disponibles, lo que complica planificar recursos con precisión.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia comunitaria de estabilidad en producción.
- La licencia MIT se declara en el repositorio, pero la licencia del modelo base no está disponible en la información proporcionada; conviene verificarla antes de uso comercial.
- El despliegue está atado al ecosistema ExLlamaV3 (TabbyAPI, Luma) y al codebook `mul1`; no se documenta compatibilidad con otros runtimes.
- Riesgo de alucinación y sesgos: no hay información específica publicada para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revisión del modelo base citada: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Shards Engram externos: `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors` en el repositorio del modelo base
