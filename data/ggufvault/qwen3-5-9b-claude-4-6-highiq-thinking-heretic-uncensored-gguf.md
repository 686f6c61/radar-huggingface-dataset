# ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF

## Resumen

Repositorio de cuantizaciones GGUF estáticas (Q8_0, Q6_K) del modelo DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED, un fine-tune multimodal de la familia Qwen3.5 con 9,41 mil millones de parámetros y arquitectura Qwen3_5ForConditionalGeneration. Lo publica el usuario ggufvault, que actúa como cuantizador, no como autor del modelo base. El modelo original deriva a su vez de trohrbaugh/Qwen3.5-9B-heretic-v2, una línea de fine-tunes orientados a escritura creativa y a eliminar restricciones de contenido.

El interés práctico del repositorio es que permite ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan u Open WebUI sin necesidad de GPU de datacenter, incluyendo un fichero mmproj cuantizado (0,62 GB) que habilita la entrada de imagen junto al modelo de texto. El repositorio ocupa 18,1 GB en total y la licencia declarada es Apache 2.0.

Es relevante ahora porque la combinación de un modelo de ~9B multimodal, cuantizaciones K-quant de alta calidad y compatibilidad directa con runtimes locales lo sitúa en el rango de consumo de una GPU de 12-16 GB de VRAM, con la advertencia de que se trata de un fine-tune "uncensored" cuyas implicaciones de uso en producción deben evaluarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + visión) |
| Parametros totales | 8.953.803.264 (~8,95B según metadatos del Hub; la model card indica 9,41B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K (en este repo); la model card menciona también Q5_K_M y Q4_K_M; iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj Q8_0 para visión |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, una variante multimodal de la familia Qwen3.5 que combina un decoder de texto con un codificador de imagen cuyos pesos se distribuyen en un fichero mmproj separado (mmproj-Qwen3, 0,62 GB en Q8_0). Las cuantizaciones de este repositorio son conversiones estáticas K-quant realizadas con llama.cpp; los pesos no se han reentrenado en esta conversión, por lo que la pérdida de calidad depende únicamente del esquema de cuantización elegido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base. La cadena de linaje indica dos niveles de fine-tune: primero trohrbaugh/Qwen3.5-9B-heretic-v2 (orientado a reducir rechazos de contenido) y después DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED, que según su nombre refuerza el razonamiento con etiquetas think y el estilo de escritura creativa. La model card menciona "Static K-Quants" y una variante iQuant con iMatrix ponderada publicada en otro repositorio, pero no detalla hiperparámetros ni metodología de destilación.

## Capacidades

- Generación de texto conversacional con formato de prompt ChatML (`<|im_start|>` / `<|im_end|>`).
- Razonamiento en modo "thinking", con etiquetas think según la nomenclatura del modelo base.
- Entrada de imagen (pipeline image-text-to-text) mediante el fichero mmproj; requiere cargarlo junto al modelo de texto.
- Soporte de tool calling / function calling con plantilla `<tools>` y `<tool_call>` documentada en la model card.
- Escritura creativa y de ficción: generación de tramas, subtramas y relatos, según los tags del repositorio.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Compatibilidad con endpoints estilo OpenAI a través de llama.cpp (`llama serve`) y con Ollama, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de audio, agentes autónomos ni multi-step reasoning más allá del modo thinking.

## Casos de uso

- Escritura creativa y generación de ficción en local: el modelo está afinado específicamente para relatos, tramas y subtramas, y las cuantizaciones Q6_K/Q8_0 preservan el estilo del fine-tune con 8-10 GB de VRAM, lo que permite iterar sobre borradores sin coste de API.
- Asistente conversacional privado en escritorio: con el formato ChatML y un runtime como Ollama o LM Studio, se puede desplegar un chatbot que no envía datos a servicios externos, usando Q6_K (7,96 GB) en una GPU de 12 GB.
- Descripción y análisis de imágenes en flujo local: cargando el mmproj Q8_0 junto al modelo de texto se obtiene un pipeline image-text-to-text que sirve para etiquetado de imágenes, generación de alt-text o extracción de información de capturas, sin depender de servicios en la nube.
- Automatización con tool calling: la plantilla `<tools>`/`<tool_call>` permite integrar el modelo en flujos que invocan funciones (consultas a bases de datos, APIs internas) mediante el servidor OpenAI-compatible de llama.cpp.
- Prototipado de agentes conversacionales en investigación: al ser un fine-tune "uncensored" con modo thinking, es útil para estudiar el comportamiento de modelos con restricciones reducidas en entornos controlados de laboratorio, comparando respuestas frente al modelo base.
- Evaluación de cuantizaciones: el repositorio ofrece Q8_0 y Q6_K del mismo modelo, lo que permite medir empíricamente la degradación de calidad y el ahorro de memoria entre ambos esquemas en una tarea concreta antes de fijar una configuración de producción.
- Generación de contenido en inglés y chino: para equipos que trabajan en ambos idiomas, un único modelo local cubre redacción y conversación en las dos lenguas declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM mínima según la model card: ~9,8 GB para Q6_K (7,96 GB de fichero) y ~11,6 GB para Q8_0 (9,53 GB de fichero); el mmproj Q8_0 añade ~1,2 GB si se usa visión.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño de pesos, Q6_K encaja en GPUs consumer de 12 GB (RTX 3060 12 GB, RTX 4070) y con holgura en 16 GB (RTX 4060 Ti 16 GB, RTX 4080); Q8_0 requiere 12-16 GB o descarga parcial a CPU.
- Cabe en GPU consumer: sí, en el rango de 12-16 GB de VRAM con Q6_K; en 8 GB habría que recurrir a cuantizaciones inferiores (Q4_K_M o los iQuants del repo separado), no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp (`llama serve -hf ... --mmproj-auto -ngl 99`), Ollama (`ollama run hf.co/...`), LM Studio, Jan y Open WebUI; el repo también declara compatibilidad con transformers para el modelo base.
- Latencia y throughput: no disponibles; no se publican mediciones en la información proporcionada.
- Nota de descarga: si los pesos vienen divididos en shards `00001-of-0000N.gguf`, hay que descargar todos y pasar solo el primero al runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF (este) | ~8,95B (9,41B según model card) | no disponible | Sí (mmproj) | apache-2.0 | GGUF en HF; runtimes locales |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED | ~9,41B | no disponible | Sí | apache-2.0 | Pesos originales en HF (modelo base de este repo) |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | ~9B (familia Qwen3.5-9B) | no disponible | no disponible | no disponible | HF (linaje upstream) |
| ggufvault/...-i1-GGUF (iQuants) | ~9B | no disponible | Sí (mmproj) | apache-2.0 | GGUF con IQ4_NL, IQ4_XS, IQ3_M en HF |

No se dispone de datos de rendimiento comparado (benchmarks) para ninguno de los modelos de la tabla en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Modelo "uncensored": el fine-tune heretic reduce deliberadamente los rechazos de contenido; puede generar material sensible, ofensivo o inapropiado sin filtros, lo que exige moderación propia si se expone a usuarios finales.
- Riesgo de alucinación: no hay benchmarks publicados que cuantifiquen su fiabilidad factual; al ser un fine-tune de escritura creativa, la tendencia a inventar detalles puede ser mayor que en el modelo base.
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en castellano no está documentado y no debería asumirse.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificarla en el modelo base.
- La cuantización Q6_K/Q8_0 introduce una degradación pequeña pero no nula respecto a BF16; para tareas de razonamiento crítico conviene validar contra el modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-15; se trata de una publicación reciente sin validación comunitaria.
- Aunque la licencia declarada es Apache 2.0, el linaje incluye fine-tunes de terceros (trohrbaugh, DavidAU) cuyas condiciones no se detallan en la información disponible; conviene revisar las licencias de toda la cadena antes de uso comercial.
- El pipeline declarado es image-text-to-text, pero el uso de visión requiere cargar explícitamente el mmproj; sin él, el modelo funciona solo como texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED
- Linaje upstream (trohrbaugh): https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Repositorio de iQuants: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
