# Cianidos/Darwin-180B-RSI-R3-Sushi-4bpw

## Resumen

Darwin-180B-RSI-R3-Sushi-4bpw es un empaquetado cuantizado del modelo Darwin-180B-RSI-R3 (desarrollado por FINAL-Bench) realizado por Cianidos, pensado para inferencia local en Apple Silicon mediante el runtime Sushi. A pesar del nombre comercial "180B", el checkpoint safetensors real contiene 36.556.177.299 parámetros totales, lo que sitúa al modelo en la categoría de ~36B. Se trata de un modelo de mezcla de expertos (MoE) con capacidades de razonamiento, visión-lenguaje y contexto largo, derivado de la familia Qwen (etiqueta qwen4_exp y licencia qwen-community-1.0).

El pack no es un checkpoint nativo de ExLlamaV3, GGUF ni Transformers: es un formato Sushi que incluye la tabla n-gram, los pesos de visión y la cabeza MTP nativa. Está diseñado para máquinas con suficiente memoria unificada (probado en un Apple M5 Max con 128 GiB) y emplea streaming de expertos desde SSD. El repositorio ocupa aproximadamente 100,5 GB, de los cuales 32 GB corresponden a la tabla n-gram en disco.

Su relevancia radica en permitir ejecutar localmente un modelo MoE multimodal de contexto nativo 262.144 tokens en hardware de consumo Apple, con cuantización selectiva: expertos enrutados en EXL3 K4 y tronco denso en MLX affine 8 bits. Es una opción de nicho pero técnicamente interesante para investigadores que trabajan en ecosistema Apple y necesitan privacidad y contexto largo sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, multimodal (visión-lenguaje), con cabeza MTP nativa |
| Parametros totales | 36.556.177.299 (según safetensors; el nombre comercial indica "180B") |
| Parametros activos | no disponible (top-10 routing, 512 expertos por capa en 48 capas enrutadas) |
| Longitud de contexto | 262.144 tokens nativos; extensible a 1.048.576 con yarn_factor 4 en tiempo de servicio |
| Tipos de cuantizacion | Expertos enrutados EXL3 K4 (MCG, window 15, out_scales svh, ldlq-rotated); tronco denso MLX affine 8-bit (group size 64); tabla n-gram affine 4-bit (group size 32) |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | Sushi pack (safetensors indexados + ngram_table.bin); no GGUF, no checkpoint Transformers estándar |

## Arquitectura y entrenamiento

El modelo base Darwin-180B-RSI-R3 es un transformer de mezcla de expertos con 48 capas de expertos enrutados, 512 expertos por capa y routing top-10. Incorpora una cabeza MTP (multi-token prediction) nativa y un codificador de visión, lo que lo convierte en un modelo image-text-to-text. La variante aquí descrita no reentrena ni ajusta el modelo: es una conversión de pesos BF16 a un formato cuantizado para Apple Silicon.

La cuantización se realizó con Sushi 1.7.3 sobre MLX 0.32.3 con NAX habilitado. Los expertos enrutados se cuantizaron a EXL3 K4 con calibración sobre una mezcla de prosa y código de 65.536 tokens, 16 expertos por lote y factorización de Hessiana en float64. Se retuvieron los 512 expertos por capa sin poda. El tronco denso se convirtió a MLX affine 8 bits con group size 64. La tabla n-gram se cuantizó a 4 bits con group size 32. El tiempo de conversión fue de aproximadamente 2 h 21 min. No se aplicó fine-tuning adicional ni RLHF en esta conversión; las capacidades de razonamiento provienen del modelo base original.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de razonamiento (reasoning) heredado del modelo base.
- Comprensión de imagen y texto (pipeline image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y conversación multimodal.
- Contexto largo nativo de 262.144 tokens, ampliable a 1.048.576 mediante yarn_factor 4 en el servidor Sushi.
- Capacidades multilingües en inglés, coreano, chino, japonés y otros idiomas (multilingual).
- Predicción multi-token (MTP) nativa para acelerar la decodificación.
- Soporte de API compatible con OpenAI (`/v1`) y con Anthropic a través del servidor Sushi.
- Tabla n-gram incluida para decodificación especulativa basada en n-gramas.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado en la información proporcionada, aunque el modo reasoning del modelo base lo hace plausible.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar contratos, informes o papers de cientos de páginas junto con figuras, gracias a su contexto nativo de 262.144 tokens y su capacidad visión-lenguaje, todo ello en local sobre un Mac de 128 GiB.
- Asistencia de investigación en privado: investigadores que manejan datos sensibles pueden ejecutar razonamiento y análisis multimodal sin enviar información a servicios en la nube, usando el servidor Sushi con API compatible con OpenAI.
- Procesamiento de corpus multilingües (inglés, coreano, chino, japonés): útil para traducción asistida, resumen y extracción de información en entornos donde no se dispone de conectividad o se requiere confidencialidad.
- Prototipado de agentes con contexto largo: la ventana de 1M tokens (con yarn_factor 4) permite mantener historiales de conversación y estados de herramientas muy extensos en un solo contexto, adecuado para experimentos de agentes multi-paso.
- Generación asistida de código en local: aunque no se documenta tool calling, el modelo puede usarse para autocompletado y explicación de código en un flujo de trabajo de desarrollo sobre Apple Silicon, con la ventaja de privacidad total.
- Evaluación comparativa de cuantizaciones: el pack incluye métricas KLD y throughput medidos, lo que lo convierte en una referencia útil para estudiar el impacto de la cuantización EXL3 K4 frente a la variante K2.5 en el mismo modelo base.
- Demostraciones y docencia: el servidor Sushi ofrece una interfaz web de chat y dashboard, lo que facilita mostrar un modelo multimodal de contexto largo en talleres o clases sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una pantalla KLD (`sushi kld compare`) y mediciones de throughput realizadas en un M5 Max con 128 GiB, pero los valores concretos no se incluyen en el extracto proporcionado.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |
| KLD (frente a BF16) | no disponible (medido, valor no incluido) | no disponible |
| Throughput | no disponible (medido, valor no incluido) | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el pack reporta 68,46 GB de bytes de pesos indexados; el proceso en ejecución ocupó 66–68 GB de huella con un modelo cargado y caché de prefijo de contexto largo. Se necesita memoria adicional para KV, estado recurrente, computación temporal y caché de ficheros del sistema operativo.
- Hardware probado: Apple M5 Max con 128 GiB de memoria unificada, macOS 27.2 (se requiere macOS 26.2 o superior para esta versión de Sushi), SSD externo por USB/Thunderbolt y alimentación de red.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en Macs de 48 GiB: para esos equipos el autor remite a la variante K2.5 (`Darwin-180B-RSI-R3-Sushi-2.5bpw`), medida para 48 GiB.
- No es compatible con CUDA ni con GPUs NVIDIA: el runtime es MLX/Sushi para Apple Silicon.
- Opciones de despliegue: Sushi 1.7.3 (servidor con API compatible OpenAI y Anthropic, interfaz web y dashboard). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Streaming de expertos desde SSD: el pack está diseñado para mantener la mayor parte de la caché de expertos residente; `--ssd-budget-gb` es un objetivo de residencia en RAM, no un límite duro de memoria total.
- Latencia y throughput: medidos por el autor en el M5 Max, pero los valores no se incluyen en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Darwin-180B-RSI-R3-Sushi-4bpw (este) | 36,56B totales (MoE) | 262.144 nativo; 1.048.576 con yarn | qwen-community-1.0 | Sushi / MLX, Apple Silicon | Cuantización EXL3 K4 + affine 8-bit |
| Darwin-180B-RSI-R3-Sushi-2.5bpw | no disponible | no disponible | qwen-community-1.0 | Sushi / MLX, Apple Silicon | Variante hermana del mismo autor, medida para 48 GiB |
| Darwin-180B-RSI-R3 (BF16 original) | 36,56B totales (MoE) | 262.144 nativo | qwen-community-1.0 | Transformers / BF16 | Modelo base sin cuantizar, de FINAL-Bench |
| Otros MoE multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El nombre "180B" del repositorio no coincide con el recuento real de parámetros (36,56B): conviene no asumir el tamaño por el identificador.
- Formato propietario: solo funciona con Sushi 1.7.3 (otras versiones no han sido probadas) y exclusivamente en Apple Silicon con macOS 26.2 o superior. No es portable a CUDA, ROCm ni a otros runtimes.
- Requiere descargar todos los shards y el fichero `ngram_table.bin`; omitir la tabla n-gram rompe el pack aunque no sea un safetensors.
- La cuantización introduce pérdida de calidad respecto al BF16 original; el autor publica una pantalla KLD pero no se incluyen los valores en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información proporcionada.
- Sesgos conocidos: no documentados en la información disponible; al derivar de la familia Qwen, pueden heredarse sesgos del modelo base.
- Idiomas soportados limitados a en, ko, zh, ja y multilingüe; el castellano no figura explícitamente, por lo que el rendimiento en español no está garantizado.
- Licencia qwen-community-1.0: es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial, ya que la licencia se etiqueta como "other" y puede imponer restricciones adicionales.
- El contexto de 1.048.576 tokens depende de yarn_factor 4 aplicado en tiempo de servicio, no está incluido en el pack; la calidad con esa extensión no está validada en la información disponible.
- En máquinas de 128 GiB no se puede cargar un segundo pack Darwin junto a este: el servidor rechaza la operación en lugar de hacer swapping.
- `--expert-pick-tolerance 0` preserva el routing exacto de expertos; relajar este valor puede degradar la calidad.
- El calibrado de la cuantización usó un corpus de 65.536 tokens de prosa y código; dominios muy distintos (por ejemplo, matemáticas puras o lenguajes de programación exóticos) pueden sufrir mayor degradación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-4bpw
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Revisión del modelo base usada en la conversión: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3/tree/31e434388ffcb0dcb7897fed33b3bc70302384e1
- Variante hermana K2.5: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-2.5bpw
- Runtime Sushi: https://github.com/beamivalice/sushi
- Paper referenciado (arXiv:2605.14386): https://arxiv.org/abs/2605.14386
- Paper referenciado (arXiv:2609.20269): https://arxiv.org/abs/2609.20269
