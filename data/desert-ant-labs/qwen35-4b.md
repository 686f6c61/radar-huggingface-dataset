# desert-ant-labs/qwen35-4b

## Resumen

Qwen3.5-4B en formato Desert Ant es una conversión cuantizada del modelo Qwen3.5-4B de Qwen (Alibaba Cloud), empaquetada en el formato propietario `.antk` para su uso con el SDK Desert Ant. El modelo original es un LLM híbrido multimodal de 4.000 millones de parámetros con capacidades de visión, orientado a inferencia local en dispositivos con recursos limitados (móviles, portátiles y equipos de escritorio con 6 GB o más de memoria).

La conversión la realiza Desert Ant Labs y no incluye entrenamiento adicional: se trata de pesos cuantizados del modelo base bajo licencia Apache-2.0. Se distribuye en dos ediciones cuantizadas (Silver sub-4-bit y Standard NL4 4-bit), ambas con el codificador de visión Q8 embebido en el fichero de pesos y con soporte para decodificación especulativa nativa mediante la cabeza MTP (multi-token prediction) de Qwen3.5.

Su relevancia radica en que permite ejecutar un modelo multimodal de 4B con contexto conversacional en plataformas muy diversas (iOS, macOS, Android, Linux, Windows) a velocidades de decodificación elevadas —hasta 871 tokens/s en una RTX 5090 y 129 tokens/s en un Mac mini M6— con un peso en disco de entre 2,66 y 2,81 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con DeltaNet y atención completa, cabeza MTP (multi-token prediction) nativa, codificador de visión Q8 embebido |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Silver: mixta 3-bit/4-bit (NL3/NL4); Standard: 4-bit no lineal (NL4) en todas las capas |
| Idiomas soportados | inglés y multilingüe (según etiquetas de la model card; lista completa no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propietario del SDK Desert Ant); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida que combina capas DeltaNet (atención lineal) con capas de atención completa, lo que reduce el coste computacional en secuencias largas manteniendo capacidad de recuperación de contexto. Incluye además una cabeza nativa de multi-token prediction (MTP) que habilita decodificación especulativa, acelerando la generación al predecir varios tokens por paso. El modelo es multimodal: incorpora un codificador de visión que en esta conversión se cuantiza a Q8 y se embebe en el mismo fichero de pesos (361 MB adicionales, cargado de forma perezosa en Metal y Vulkan en la primera imagen).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO; esos datos corresponden a la model card upstream de Qwen y no están incluidos en la información proporcionada. La conversión de Desert Ant Labs no añade entrenamiento: aplica cuantización mixta (en Silver: capas de borde 0-3 y 28-31 en 4-bit, proyecciones `down` en 4-bit en las 32 capas, proyecciones `gate`/`up` interiores en 3-bit en capas 4-27, y atención DeltaNet y completa en 4-bit) y empaqueta los pesos en `.antk` con el tokenizer upstream.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (thinking mode) explícito.
- Comprensión de imágenes junto a texto (pipeline `image-text-to-text`): descripción, preguntas sobre imágenes y razonamiento visual.
- Generación y asistencia de código.
- Razonamiento y matemáticas (el modelo base Qwen3.5 está orientado a tareas de razonamiento).
- Soporte multilingüe según las etiquetas del modelo (inglés y multilingüe; lista completa no disponible).
- Decodificación especulativa mediante la cabeza MTP nativa (acelera la generación en el SDK).
- Sesiones multi-turno gestionadas por el SDK (`llm.session()` en Swift).
- Selección explícita de backend (Metal, CUDA, Vulkan, CPU) en el SDK.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en móvil y tableta: integrar el modelo en apps iOS/iPadOS y Android mediante el SDK (Swift o Kotlin) para chat y preguntas sobre imágenes sin conexión, aprovechando que el peso Silver ocupa 2,66 GB y cabe en dispositivos con 6 GB de memoria.
- Chat de escritorio con privacidad: ejecutar el modelo en Mac, Linux o Windows con el CLI (`da run qwen3.5-4b`) para consultas generales, resúmenes y ayuda de código sin enviar datos a la nube.
- Análisis de imágenes en el borde: usar la entrada multimodal (texto + imagen) para tareas como extracción de información de capturas, descripción de documentos o accesibilidad visual, con el codificador de visión Q8 embebido y carga perezosa en Metal/Vulkan.
- Asistencia de programación en IDE o terminal: emplear el modelo para explicar código, generar fragmentos y responder preguntas técnicas en local, con latencias bajas (871 tokens/s en RTX 5090, 189 tokens/s en MacBook Pro M4 Max).
- Evaluación y benchmarking de despliegue: usar `da bench qwen3.5-4b --share` para medir throughput en el hardware objetivo antes de integrar el modelo en producción.
- Prototipado de agentes conversacionales multi-turno: aprovechar las sesiones del SDK y el modo de razonamiento para construir flujos de diálogo con estado en aplicaciones Swift/Kotlin.
- Servicio de inferencia en GPU de consumo: desplegar la edición NL4 (2,81 GB) en una GPU NVIDIA con CUDA o en una GPU AMD con Vulkan para servir peticiones de texto e imagen con alta velocidad de decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son de velocidad de decodificación (tokens/s, Desert Ant SDK 7.1.0, generación de 256 tokens tras cuatro prompts, greedy, media de medianas sobre 5 ejecuciones alternas):

| Dispositivo | Desert Ant | llama.cpp | MLX |
|---|---:|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 871 | 594 | — |
| Mac Studio M3 Ultra (96 GB) | 275 | — | — |
| MacBook Pro M4 Max (36 GB) | 189 | — | — |
| Mac mini M5 Pro (24 GB) | 179 | — | — |
| MacBook Pro M1 Max (32 GB) | 142 | — | — |
| Mac mini M6 (32 GB) | 129 | 72,3 | 55,6 |
| AMD Radeon 780M (30 GB, Vulkan) | 60,5 | 41,1 | — |
| Mac mini M1 (16 GB) | 43,6 | — | — |

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2,66 GB (Silver) o 2,81 GB (NL4) de pesos, más overhead de contexto y del codificador de visión (361 MB, carga perezosa). La model card indica que el modelo está pensado para dispositivos con 6 GB o más de memoria.
- GPU recomendadas: NVIDIA con CUDA (RTX 5090 medida a 871 tokens/s), Apple Silicon con Metal (M1 a M6, M3 Ultra, M4 Max), GPUs AMD con Vulkan (Radeon 780M medida a 60,5 tokens/s).
- Cabe en GPU de consumo: sí; cabe en Mac mini M1 de 16 GB (43,6 tokens/s) y en iGPU AMD Radeon 780M.
- Opciones de despliegue: SDK Desert Ant (Swift para Apple, Kotlin para Android), CLI Desert Ant (`da run`, `da bench`), backends Metal, CUDA, Vulkan y CPU. No se indica soporte para vLLM, llama.cpp, Ollama o TGI con este formato `.antk`; las cifras de llama.cpp y MLX de la tabla son comparativas del autor, no formatos soportados por este repositorio.
- Latencia y throughput: ver tabla de la sección anterior (desde 43,6 tokens/s en Mac mini M1 hasta 871 tokens/s en RTX 5090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (Desert Ant, este repo) | 4B | no disponible | Sí (texto + imagen) | Apache-2.0 | `.antk` (SDK Desert Ant) |
| Qwen/Qwen3.5-4B (upstream) | 4B | no disponible | Sí (texto + imagen) | Apache-2.0 | Pesos originales en Hugging Face |
| llama.cpp (ejecución de Qwen3.5-4B) | 4B | no disponible | no disponible | MIT (runtime) | GGUF; 72,3 tokens/s en Mac mini M6 según la tabla del autor |
| MLX (ejecución de Qwen3.5-4B) | 4B | no disponible | no disponible | MIT (runtime) | Pesos MLX; 55,6 tokens/s en Mac mini M6 según la tabla del autor |

La comparativa se limita al mismo modelo base en distintos runtimes; no se dispone de datos de benchmarks de calidad para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Estado beta: la model card marca el paquete como "Beta"; no se garantiza estabilidad de API ni de formato.
- Formato propietario `.antk`: los pesos solo son utilizables con el SDK Desert Ant; no hay conversión documentada a GGUF, safetensors u otros formatos en la información disponible.
- Cuantización agresiva: la edición Silver usa 3-bit en proyecciones interiores `gate`/`up` de las capas 4-27, lo que puede degradar la calidad frente al modelo base en tareas sensibles (matemáticas, código complejo).
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni tasas de alucinación; como todo LLM de 4B, es propenso a errores factuales.
- Contexto e idiomas: la longitud de contexto no está documentada en la información disponible; la lista completa de idiomas tampoco (solo "en" y "multilingual").
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base es de Qwen (Alibaba Cloud) y la conversión es de Desert Ant Labs; conviene verificar las condiciones del SDK y de la model card upstream.
- Dependencia de hardware: el rendimiento varía fuertemente según backend (43,6 tokens/s en Mac mini M1 frente a 871 en RTX 5090); el codificador de visión se carga de forma perezosa en Metal y Vulkan, lo que añade latencia en la primera imagen.
- Sin soporte documentado de tool calling ni de agentes multi-paso en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/qwen35-4b
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos v0.2.3: https://huggingface.co/desert-ant-labs/qwen35-4b/tree/v0.2.3
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Guía del LLM: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- CLI: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Script de instalación: https://desertant.com/install.sh
- Gráfica de velocidad: https://raw.githubusercontent.com/Desert-Ant-Labs/desert-ant-core/main/docs/models/assets/qwen35-4b/speed-sdk-7.1.0.png
