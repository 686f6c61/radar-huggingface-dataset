# mmssix/Agnes-3.1-Flash-QE-GPTQ-INT6

## Resumen

Agnes-3.1-Flash-QE-GPTQ-INT6 es una cuantización no oficial, publicada por el usuario mmssix, del modelo Agnes-AI/Agnes-3.1-Flash, un modelo de lenguaje y visión de tipo mixtura de expertos dispersa (MoE) desarrollado por el equipo Agnes / Sapiens AI. La cuantización está pensada para el motor de inferencia QEngine y dimensionada para ejecutarse en dos GPU Ampere de 24 GB (2× RTX 3090) con un pool de K/V en FP8 de 1.572.864 tokens, equivalente a 4 conversaciones de 393.216 tokens cada una, y con decodificación especulativa mediante el módulo MTP.

El modelo base combina un LM de ~42B parámetros con ~4,4B activados por token, una tabla de embeddings de n-gramas de 20B parámetros que reside en memoria del host durante la inferencia, un módulo de predicción multi-token (MTP) de 0,9B y un codificador visual de 0,45B. Soporta una ventana de contexto de 1.048.576 tokens, entrada de imagen y vídeo, razonamiento con esfuerzo configurable y llamadas a herramientas nativas.

La relevancia de este checkpoint radica en que reduce el peso de los expertos enrutados a INT6 con GPTQ y grupo de 128, con escalas en F16 y Hessianos calculados sobre 305.498 tokens de calibración, manteniendo el resto de componentes en BF16 o INT8 al cargar. El repositorio ocupa 80,0 GB, frente a los 75 GB declarados en la model card para el checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención GDN / QSA, expertos enrutados (256 por capa, top-8), experto compartido, tabla de embeddings de n-gramas, módulo MTP y codificador visual |
| Parametros totales | Modelo base: ~42B en el LM, más 20B en la tabla de n-gramas, 0,9B en MTP y 0,45B en el codificador visual |
| Parametros activos | ~4,4B por token (modelo base) |
| Longitud de contexto | 1.048.576 tokens (modelo base); el ejemplo de despliegue de QEngine usa un pool de 1.572.864 tokens con 393.216 por secuencia |
| Tipos de cuantizacion | Expertos enrutados GPTQ INT6 g128 con escalas F16; experto compartido BF16 en checkpoint e INT8 al cargar; GDN/QSA, PLE y MTP en INT8 al cargar; tabla de n-gramas, embeddings, normas, puertas, indexer y torre de visión en BF16 |
| Idiomas soportados | No disponible (la información de Hugging Face indica "no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`ngram_embedding.safetensors` para la tabla de n-gramas), más `expert_prior.bin` y `cold_experts.json` |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso con 256 expertos enrutados por capa y top-8 activos, complementado por un experto compartido. El LM tiene aproximadamente 42B parámetros con unos 4,4B activados por token. La cuantización aplica GPTQ en INT6 con tamaño de grupo 128 a los expertos enrutados, con escalas en F16 y Hessianos agregados por capa sobre 305.498 tokens de calibración. El experto compartido se guarda en BF16 y se convierte a INT8 al cargar; las capas de atención GDN/QSA, PLE y el módulo MTP también se convierten a INT8 en la carga. La tabla de n-gramas (10M × 128) permanece en BF16 a precisión completa y QEngine la lee desde la caché de páginas de NVMe.

El paquete incluye `expert_prior.bin` y `cold_experts.json`, que recogen estadísticas de enrutamiento de la ejecución de calibración para que QEngine descargue primero a RAM del host los expertos enrutados menos usados. En el ejemplo medido, 5.645 de los 12.544 expertos enrutados quedan respaldados por el host. El checkpoint conserva la torre de visión y los preprocesadores de imagen y vídeo, aunque la model card indica que la ejecución solo de texto fue lo efectivamente probado. No se dispone de datos sobre composición del dataset de entrenamiento ni sobre uso de RLHF o DPO.

## Capacidades

- Generación de texto con ventana de contexto de hasta 1.048.576 tokens.
- Razonamiento con esfuerzo configurable (modo de pensamiento con nivel de esfuerzo seleccionable).
- Llamadas a herramientas nativas (tool calling / function calling).
- Entrada multimodal de imagen y vídeo mediante el codificador visual de 0,45B y los preprocesadores incluidos.
- Inferencia acelerada mediante predicción multi-token (MTP) como borrador de decodificación especulativa.
- Uso de una tabla de embeddings de n-gramas de 10M × 128 para memorización léxica en el host.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de audio en el checkpoint.

## Casos de uso

- Atención al cliente con conversaciones largas: el pool de K/V de 1.572.864 tokens permite mantener 4 conversaciones concurrentes de hasta 393.216 tokens cada una en dos RTX 3090, con contexto suficiente para historiales e historiales de tickets extensos.
- Asistentes sobre documentación de código: la ventana de 1.048.576 tokens del modelo base permite cargar repositorios o ficheros de referencia completos y responder preguntas sobre ellos en una sola pasada.
- Análisis de imágenes en flujos de revisión: la torre de visión y los preprocesadores de imagen permiten clasificar, describir o extraer datos de capturas y fotografías dentro de una conversación con llamadas a herramientas.
- Procesamiento de vídeo con resúmenes de larga duración: el pipeline image-text-to-text sirve para generar transcripciones y resúmenes de clips con contexto acumulado entre fragmentos.
- Agentes multi-paso con herramientas: las llamadas a funciones nativas y el razonamiento de esfuerzo configurable permiten orquestar consultas a APIs, cálculo intermedio y seguimiento de estado en varias iteraciones.
- Despliegue de bajo coste en hardware de consumo profesional: con 23,6 GB de VRAM por tarjeta en 2× RTX 3090 y ~360 t/s de decodificación en un solo flujo, es viable servir el modelo en instalaciones con dos GPU de 24 GB y suficiente RAM del host para la tabla de n-gramas de 41 GB.
- Evaluación y pruebas de cuantización: las estadísticas de enrutamiento incluidas (`expert_prior.bin`, `cold_experts.json`) permiten reproducir el reparto de expertos entre VRAM y RAM durante la validación de despliegues.

## Benchmarks y rendimiento

Los únicos datos numéricos de calidad disponibles corresponden a la comparación de la cuantización frente a la referencia en BF16 sobre 6 casos retenidos y 4,8K tokens:

| Metrica | Este checkpoint (GPTQ INT6 g128) | RTN INT4 (referencia) | GPTQ 4-bit kf (referencia) |
|---|---|---|---|
| KL macro frente a BF16 | 0,0230 | 0,0699 | 0,0769 |
| Concordancia top-1 | 93,2% | 87,0% | 89,2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM medida en el ejemplo de despliegue: 23,6 GB por tarjeta en 2× RTX 3090, con 13,6 GB de RAM del host fijada (pinned) y 5.645 de 12.544 expertos enrutados respaldados por el host.
- GPU recomendadas: 2× RTX 3090 (24 GB Ampere) para el ejemplo oficial; no se documentan configuraciones con A100, H100 ni GPU de menor VRAM.
- Cabe en GPU de consumo: sí, en dos RTX 3090 de 24 GB; no se documenta una configuración de una sola tarjeta.
- Opciones de despliegue: QEngine en su versión 2.7.3 con el parche de Agnes de 48 capas (`libqflash_agnes.so` / `flash_run_agnes`, perfil `agnes_moe`), imagen `qengine:2.7.3-agnes`. El ejemplo llama a `qengine` con `--drafts mtp --max-seqs 4 --max-ctx 393216` y `FLASH_KV_AUTO_TOKENS=1572864`.
- RAM del host: la tabla de n-gramas de 41 GB se lee desde la caché de páginas, por lo que es necesario reservar memoria del host para ella.
- Tiempo de arranque: ~20 s según la medición.
- Rendimiento medido: ~360 tokens por segundo de decodificación en un solo flujo.

## Comparativa con modelos similares

No se dispone de datos comparables en la información proporcionada para modelos de la misma categoría (MoE vision-language de ~40B activados de ~4B). La única comparación disponible es interna al propio proceso de cuantización, frente a las referencias RTN INT4 y GPTQ 4-bit kf descritas en la tabla de benchmarks.

## Limitaciones y advertencias

- Es una cuantización no oficial de la comunidad, no afiliada ni respaldada por el equipo Agnes / Sapiens AI.
- Requiere una compilación específica de QEngine con el parche de Agnes de 48 capas; no se documenta compatibilidad con vLLM, llama.cpp, Ollama u otras herramientas.
- La cuantización introduce pérdida de fidelidad frente a BF16: KL macro de 0,0230 y 93,2% de concordancia top-1 sobre 6 casos, lo que no garantiza el mismo comportamiento en dominios fuera de la calibración.
- La ejecución solo de texto fue lo efectivamente probado, aunque el checkpoint incluye torre de visión y preprocesadores; no hay validación publicada de rendimiento multimodal.
- La tabla de n-gramas (41 GB) requiere memoria del host y acceso a NVMe o caché de páginas; sin ella el rendimiento y la calidad pueden degradarse.
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe.
- El recuento de parámetros de Hugging Face no está verificado y no se ha usado para inferir tamaño de pesos ni VRAM.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el repositorio base y las herramientas de cuantización pueden tener condiciones propias que conviene revisar.
- Riesgo de alucinación inherente a modelos de lenguaje generativos; no se documentan mitigaciones del autor.
- El ejemplo de despliegue desactiva `FLASH_DFLASH` y `FLASH_NGRAM_PIN`, lo que indica que algunas funciones de aceleración están desactivadas en la configuración medida.

## Enlaces

- Hugging Face: https://huggingface.co/mmssix/Agnes-3.1-Flash-QE-GPTQ-INT6
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- QEngine: https://github.com/bpx03/QEngine
