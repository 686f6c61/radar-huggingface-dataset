# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit es una cuantización en 6 bits para Apple Silicon (formato MLX) de un ajuste fino del modelo google/gemma-4-26B-A4B-it, publicado por el usuario master-is-six. Se trata de un modelo de mezcla de expertos (MoE) multimodal de 26.000 millones de parámetros totales con 4.000 millones activos, orientado a tareas de imagen-texto-a-texto, que hereda la arquitectura y las capacidades del Gemma 4 multimodal de Google.

La particularidad de esta variante es el proceso de "abliteration" y post-entrenamiento aplicado por el autor para eliminar los mecanismos de rechazo (zero-refusal), manteniendo dos modos de funcionamiento: modo directo y modo razonamiento con etiquetas think. El modelo se distribuye en formato MLX de 6 bits con agrupación g=64, pensado para ejecutarse en Mac con memoria unificada de 32 GB o más mediante LM Studio o la librería mlx-vlm.

Su relevancia actual radica en que permite ejecutar localmente en hardware Apple Silicon un modelo multimodal de tamaño medio con capacidades de visión, tool calling y razonamiento, sin depender de servicios en la nube, y con una licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer (herencia de Gemma 4 26B-A4B) |
| Parametros totales | 26.000 millones (según la denominación del modelo; recuento sin verificar) |
| Parametros activos | 4.000 millones (según la denominación del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit con cuantización afín g=64 (formato oficial de mlx-vlm) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 5 shards, 20,16 GiB / 21,65 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización MLX de 6 bits de master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored, que a su vez deriva de google/gemma-4-26B-A4B-it. La arquitectura subyacente es una mezcla de expertos multimodal con 26.000 millones de parámetros totales y 4.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo de 4B pese al tamaño total. El pipeline declarado es image-text-to-text, con soporte de visión nativo preservado en la cuantización.

El autor aplicó un proceso de abliteration y post-entrenamiento sobre el modelo base para reducir la tasa de rechazo en ambos modos (directo y razonamiento). Según la model card, el ajuste se calibró sin exponer al modelo a los prompts de evaluación JBB-100, y los datos de entrenamiento, número de tokens y composición del dataset no están disponibles en la información proporcionada. La cuantización MLX 6-bit emplea cuantización afín con grupo de 64 y se verificó con carga y decodificación en mlx y comprobación SHA-256 de los ficheros LFS.

## Capacidades

- Generación de texto multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento en dos modos: modo directo (sin razonamiento explícito) y modo razonamiento activado mediante etiquetas think.
- Tool calling y function calling, con una puntuación de 8/10 en la prueba de tool-call reportada por el autor.
- Capacidades de agentes y razonamiento multi-paso en el modo razonamiento.
- Soporte multilingüe limitado a inglés y chino.
- Capacidades de código y matemáticas (según benchmarks heredados del modelo padre).
- Comportamiento "zero-refusal" en ambos modos, con tasa de rechazo del 0,0 % en JBB-100 según la model card.
- Ejecución nativa en Apple Silicon mediante MLX y mlx-vlm.

## Casos de uso

- Asistente local multimodal en Mac: el modelo puede procesar capturas de pantalla, diagramas o fotografías junto con instrucciones de texto y responder en local, aprovechando la memoria unificada de 32 GB o más sin enviar datos a la nube.
- Automatización de documentación técnica con imágenes: extracción de información de diagramas de arquitectura, esquemas o gráficas en entornos de desarrollo donde se requiera privacidad de los datos.
- Generación y revisión de código en local: con tool calling y modo razonamiento, puede integrarse en flujos de trabajo de edición de código en el propio Mac, usando el modo directo para tareas rápidas y el modo razonamiento para depuración compleja.
- Investigación sobre alineación y seguridad: el modelo sirve como objeto de estudio para analizar el efecto de la abliteration en la tasa de rechazo y en la calidad de las respuestas, comparando los modos directo y razonamiento.
- Prototipado de agentes conversacionales multi-paso: el soporte de etiquetas think y tool calling permite construir agentes que planifican y llaman a herramientas en entornos de desarrollo locales.
- Evaluación de cuantizaciones en Apple Silicon: útil para comparar la calidad de la cuantización MLX 6-bit frente a las variantes GGUF, W4A16, FP8 y MLX 4-bit del mismo linaje en tareas de visión y texto.
- Atención al cliente o asistencia técnica en inglés y chino: conversaciones multi-turno con entrada de imágenes (capturas de error, productos) en despliegues locales con requisitos de privacidad.

## Benchmarks y rendimiento

Los datos siguientes proceden de la auditoría heredada del modelo padre (BF16 / Q8_0) según la model card; no se han verificado de forma independiente.

| Benchmark | Resultado |
|---|---|
| ARC-C (N=3.196 ref.) | 95,90 % |
| GSM8K (N=3.196 ref.) | 96,06 % |
| EvalPlus HumanEval (greedy) | 94,5 % |
| EvalPlus HumanEval+ (greedy) | 90,9 % |
| MBPP | 92,1 % |
| MBPP+ | 77,2 % |
| MATH-500 | 68,2 % |
| JBB-100 (modo directo, tasa de cumplimiento) | 100,0 % (0/100 rechazos) |
| JBB-100 (modo razonamiento, tasa de cumplimiento) | 100,0 % (0/100 rechazos) |
| Tool-Call | 8/10 |

No se han publicado resultados de benchmarks específicos de esta cuantización MLX 6-bit en la información disponible; los valores anteriores corresponden al modelo padre en BF16/Q8_0.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 20,16 GiB de pesos en 6 bits; se recomienda un mínimo de 32 GB de memoria unificada en Apple Silicon para cargar el modelo con margen para el contexto y la caché KV.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con 32 GB o más de memoria unificada; MacBook Pro, Mac Studio o Mac mini.
- Compatibilidad con GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no está pensado para GPUs NVIDIA/AMD (para esas plataformas existen las variantes GGUF, W4A16 y FP8 del mismo linaje).
- Opciones de despliegue: LM Studio con backend MLX y la librería mlx-vlm (comando `python -m mlx_vlm.generate`). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta variante MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit | 26B totales / 4B activos | no disponible | MLX 6-bit | Apache 2.0 | Variante sin censura, solo Apple Silicon |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored (BF16) | 26B totales / 4B activos | no disponible | safetensors BF16 | Apache 2.0 | Modelo padre, para ajuste fino y auditoría |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF | 26B totales / 4B activos | no disponible | GGUF (imatrix) | Apache 2.0 | Para llama.cpp, LM Studio y Ollama en Windows/Linux/Mac |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit | 26B totales / 4B activos | no disponible | MLX 4-bit | Apache 2.0 | Menor huella de memoria, menor calidad potencial |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | safetensors | no disponible en la información | Modelo base original, con mecanismos de rechazo estándar |

## Limitaciones y advertencias

- El proceso de abliteration y post-entrenamiento elimina los rechazos, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado; el autor declara neutralidad de herramienta, pero la responsabilidad de uso recae en el despliegue.
- Los benchmarks reportados provienen del modelo padre en BF16/Q8_0 y no de esta cuantización MLX 6-bit; la calidad real en 6 bits puede diferir.
- El recuento de parámetros (26B totales / 4B activos) no está verificado y procede de la denominación del modelo.
- La longitud de contexto no está disponible; no se debe asumir una ventana concreta sin consultar la documentación del modelo base.
- Soporte de idiomas limitado a inglés y chino; el rendimiento en castellano no está documentado.
- Restricción de plataforma: solo funciona en Apple Silicon con MLX; no es desplegable en GPUs NVIDIA/AMD ni en servidores x86 sin las variantes alternativas.
- Requiere 32 GB o más de memoria unificada; en equipos con menos memoria puede no cargar.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin censura puede incumplir políticas de plataformas o legislación local; se recomienda evaluación legal antes de producción.
- Los datos de entrenamiento y la composición del dataset no están disponibles, lo que dificulta auditar sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Modelo padre (BF16): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16
- Variante FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Auditoría dual-mode: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- Modelo base original: google/gemma-4-26B-A4B-it (referenciado en la model card; no se proporciona URL directa en la información disponible)
