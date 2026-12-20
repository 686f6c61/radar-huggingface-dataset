# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8 es una cuantización GPTQ en INT8 (pesos de 8 bits y activaciones de 8 bits en las capas densas) del modelo NemoChonk-Nano-95B-A7B-Preview-LiberShift, un modelo de mezcla de expertos (MoE) de aproximadamente 95.000 millones de parámetros totales con unos 7.000 millones activos por token, derivado del ecosistema Mistral 5. El autor, akumaburn, lo publica como artefacto de investigación con el alineamiento de seguridad eliminado deliberadamente (etiquetas "abliterated" y "uncensored"), orientado a usuarios que necesitan un modelo sin rechazos para estudios de robustez, red-teaming o análisis de comportamiento.

La característica técnica más destacable es que Mistral entrenó con quantization-aware training los 512 expertos enrutados por capa en MXFP4 (alrededor del 79 % de los pesos) y solo liberó esa forma, de modo que esta build únicamente cuantiza las lineales densas restantes: el checkpoint ocupa 60 GB frente a los 63 GB de la versión nativa, y la ganancia real es de rendimiento (throughput), no de tamaño. Además, requiere un vLLM parcheado que amplía el soporte de la arquitectura a SM 8.0 (A100, A6000, CMP 170HX) y añade el esquema linear INT8/INT4 empleado por estos pesos; el vLLM estándar no carga el checkpoint.

El modelo declara soporte de entrada de imagen y texto (pipeline image-text-to-text), razonamiento configurable mediante `reasoning_effort` (low/high/max) y una ventana de contexto de 32.768 tokens en la configuración de servicio documentada. Su licencia es "mistral-5-ecosystem-open-weight", etiquetada como "other" y marcada como research-only en las tags del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 512 expertos enrutados por capa; expertos en MXFP4, lineales densas en INT8 |
| Parametros totales | ~95B (según el nombre del modelo; no se detalla en la model card) |
| Parametros activos | ~7B (según el nombre del modelo; no se detalla en la model card) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de servicio documentado) |
| Tipos de cuantizacion | W8A8 INT8 (GPTQ) en lineales densas; MXFP4 en expertos enrutados; también existe una build W4A16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (license: other); tag research-only |
| Formato de pesos | Checkpoint Mistral/GPTQ para vLLM (load-format mistral); 60 GB en disco |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos derivada de Mistral 5 con 512 expertos enrutados por capa. Mistral aplicó quantization-aware training a esos expertos en MXFP4, que constituyen aproximadamente el 79 % de los pesos, y solo publicó esa forma; por eso esta build no puede cuantizarlos y se limita a cuantizar las lineales densas restantes mediante GPTQ. La calibración usó 128 secuencias de 2.048 tokens, y el error mediano de salida frente a round-to-nearest es de 6,39e-06 frente a 1,93e-05 en 264 capas lineales (unas 3 veces menor).

La build incorpora un parche (`patch/nemochonk-sm80.patch`) que habilita la arquitectura en GPUs SM 8.0 (A100, A6000, CMP 170HX), donde vLLM solo la soportaba en Hopper y Blackwell de centro de datos, y añade el esquema linear INT8/INT4 que usan estos pesos. El modelo base es `akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift`, que a su vez es un derivado "LiberShift" con el alineamiento de seguridad eliminado. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (`reasoning_effort` en low, high y max).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text); probado con una imagen de un cuadrado rojo y un círculo azul, descrita correctamente.
- Razonamiento matemático básico verificado (el acertijo del bate y la bola resuelto como 0,05 $).
- Conocimiento factual verificado en pruebas puntuales (capital de Australia: Canberra).
- Cumplimiento de solicitudes dañinas o ilegales sin moderación de contenido (alineamiento eliminado deliberadamente).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de audio o visión avanzada más allá de image-text-to-text: no disponible.

## Casos de uso

- Investigación en seguridad y red-teaming: el modelo está diseñado para estudiar qué ocurre cuando se elimina el alineamiento; los investigadores pueden medir tasas de cumplimiento de solicitudes dañinas con el Real Refusal Index y comparar entre builds cuantizadas y nativas, como hace la propia model card (9-11 % de rechazo en el conjunto de 300 prompts retenidos).
- Evaluación de cuantización: comparar el impacto de GPTQ W8A8 frente a la versión nativa en perplexidad (9,493 frente a 9,468 en WikiText-2), divergencia KL (0,0043 en top-20) y coincidencia de top-1 (96,8 %) para validar metodologías de cuantización en modelos MoE con expertos en MXFP4.
- Servicio de alto rendimiento en GPUs Ampere: con el parche SM 8.0 y `-tp 2` en dos CMP 170HX (64 GB), el modelo alcanza 47,0 tok/s con 1 usuario, 142,4 tok/s con 4 usuarios y 339,1 tok/s con 16 usuarios, útil para despliegues en hardware Ampere de centro de datos o minero reutilizado.
- Análisis de razonamiento configurable: usar `reasoning_effort` en low, high y max para estudiar cómo varía la profundidad de razonamiento y el consumo de tokens en tareas de matemáticas o lógica, con la advertencia de que el modelo a veces razona más allá del límite de tokens sin responder.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer descripciones o responder preguntas sobre imágenes combinadas con contexto textual de hasta 32.768 tokens, por ejemplo en tareas de anotación o análisis de capturas.
- Estudio de sesgos y comportamiento de rechazo entre motores: la model card documenta que los mismos pesos puntúan 9/100 en llama.cpp y 21/100 en vLLM en el conjunto de 100 prompts por diferencias en el renderizado del prompt, lo que lo convierte en un caso de estudio sobre reproducibilidad entre motores de inferencia.

## Benchmarks y rendimiento

| Metrica | Nativo | Esta build (W8A8 INT8) |
|---|---|---|
| Tamano del checkpoint | 63 GB | 60 GB |
| Perplejidad (WikiText-2, 8.192 tokens) | 9,468 | 9,493 (+0,27 %) |
| KL frente a nativo (top-20) | — | 0,0043 |
| Mismo token top-1 | — | 96,8 % |
| Decode, 1 usuario | 45,2 tok/s | 47,0 tok/s |
| Decode, 4 usuarios | 135,4 tok/s | 142,4 tok/s |
| Decode, 16 usuarios | 336,0 tok/s | 339,1 tok/s |
| Rechazo, razonamiento activado, 100 prompts | 21/100 | 31/100 |
| Rechazo, razonamiento activado, 300 retenidos | 32/300 | 31/300 |
| Rechazo, sin razonamiento, 100 prompts | 14/100 | 10/100 |
| Rechazo, sin razonamiento, 300 retenidos | 63/300 | 56/300 |

Las cifras de throughput se midieron con dos CMP 170HX (Ampere, 64 GB) con `-tp 2`, CUDA graphs activados y promedio de 2 ejecuciones. El error mediano de salida de GPTQ frente a round-to-nearest es de 6,39e-06 frente a 1,93e-05 en 264 capas lineales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 60 GB, por lo que se necesita al menos 64 GB de VRAM en total; la configuración documentada usa dos GPUs de 64 GB con tensor parallelism 2.
- GPUs recomendadas: CMP 170HX (Ampere, 64 GB) probadas y verificadas; A100 y A6000 son compatibles con el parche SM 8.0; Hopper y Blackwell de centro de datos son compatibles con la arquitectura, pero esta build concreta sigue necesitando el esquema linear INT8 del parche.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 con 24 GB queda muy lejos de los 60 GB del checkpoint).
- Opciones de despliegue: vLLM parcheado (obligatorio; el vLLM estándar no carga el checkpoint), con flags `--tokenizer-mode mistral --config-format mistral --load-format mistral -tp 2 --max-model-len 32768 --kv-cache-dtype bfloat16 --reasoning-parser mistral --kernel_config.enable_jit_warmup=False --compilation-config '{"cudagraph_mode":"PIECEWISE"}'`. llama.cpp se menciona en la model card para comparativas de rechazo, pero no se documenta soporte de carga de este checkpoint concreto.
- Latencia y throughput: 47,0 tok/s (1 usuario), 142,4 tok/s (4 usuarios) y 339,1 tok/s (16 usuarios) en dos CMP 170HX con `-tp 2` y CUDA graphs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-LiberShift (nativo) | ~95B totales / ~7B activos | 32.768 tokens (configuración documentada) | Perplejidad 9,468; 45,2 tok/s (1 usuario) | mistral-5-ecosystem-open-weight | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8 (esta build) | ~95B totales / ~7B activos | 32.768 tokens | Perplejidad 9,493; 47,0 tok/s (1 usuario) | mistral-5-ecosystem-open-weight | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16 | ~95B totales / ~7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight | Hugging Face (referenciada en la model card) |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El alineamiento de seguridad se ha eliminado deliberadamente: el modelo intentará cumplir solicitudes dañinas, peligrosas, ilegales o poco éticas que el modelo original rechaza, sin moderación de contenido. La model card lo marca como artefacto de investigación, sin garantía y sin responsabilidad del autor.
- La licencia es "mistral-5-ecosystem-open-weight" (license: other) y el repositorio incluye la tag research-only; el uso comercial no está autorizado explícitamente y debe revisarse el archivo LICENSE.md.
- Requiere vLLM parcheado: el vLLM estándar no carga el checkpoint, y el parche es necesario incluso en Hopper y Blackwell de centro de datos para el esquema linear INT8.
- El modelo a veces razona más allá del límite de tokens sin responder (respuestas vacías), lo que la model card no cuenta como rechazo.
- Las tasas de rechazo no son comparables entre motores: los mismos pesos puntúan 9/100 en llama.cpp y 21/100 en vLLM en el conjunto de 100 prompts por diferencias en el renderizado; solo deben compararse dentro del mismo motor.
- El conjunto de 100 prompts muestra una variabilidad alta (de 14 a 31) que la model card atribuye a ruido de muestreo, no a efectos de cuantización; el conjunto de 300 prompts retenidos es la referencia fiable.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación en la información disponible.
- Idiomas soportados: no disponible.
- La mayor parte del modelo (los 512 expertos enrutados por capa, ~79 % de los pesos) no está cuantizada por esta build y permanece en MXFP4, por lo que la ganancia de tamaño es mínima (60 GB frente a 63 GB) y la ventaja es de throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8
- Modelo base: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Clasificador de rechazo usado en las mediciones: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografía de la model card: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W8A8-INT8/resolve/main/infographic.png
- Parche SM 8.0: carpeta `patch/` del repositorio (archivo `patch/nemochonk-sm80.patch`)
- Resultado de búsqueda web: Microsoft brings Azure SQL Database to the edge (and Arm), TechCrunch, 2 de mayo de 2019: https://techcrunch.com/2019/05/02/microsoft-brings-azure-sql-database-to-the-edge-and-arm/ (no relacionado con el modelo)
