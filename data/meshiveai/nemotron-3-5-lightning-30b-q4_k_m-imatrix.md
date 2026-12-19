# MESHIVEAI/Nemotron-3.5-Lightning-30B-Q4_K_M-Imatrix

## Resumen

Nemotron-3.5-Lightning-30B-Q4_K_M-Imatrix es una cuantización GGUF en formato Q4_K_M con matriz de importancia (imatrix) del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por NVIDIA y cuantizado por MESHIVEAI. Se trata de un modelo de lenguaje de arquitectura híbrida `nemotron_h_moe` que combina capas Mamba-2, capas de mezcla de expertos (MoE) y un pequeño número de capas de atención, con un total de 31,6 mil millones de parámetros de los cuales solo 3,2 mil millones están activos por token, más una capa MTP (multi-token prediction) de 1,3 mil millones.

El modelo resuelve el problema de ejecutar un LLM de gran tamaño en hardware de consumo o de gama profesional con VRAM limitada: al ser MoE y estar cuantizado a aproximadamente 6,2 bits por peso efectivos, cada token generado lee solo unos 2,32 GiB de pesos. Su contexto nativo alcanza hasta 1.048.576 tokens (1M), gracias a que solo 6 de las 52 capas son de atención con caché KV creciente, mientras que las 23 capas Mamba-2 mantienen un estado fijo de unos 48 MiB.

Es relevante ahora porque demuestra que es viable desplegar un modelo de 30B con contexto de un millón de tokens en una GPU de 32 GB (por ejemplo, RTX 5090 o RTX PRO 6000 Blackwell) mediante llama.cpp u Ollama, con licencia OpenMDW 1.1 y soporte multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h_moe` híbrida: 52 capas (23 Mamba-2, 23 MoE con 128 expertos, top-6 y 1 compartido, 6 de atención) |
| Parametros totales | 31,6 B (32.913.266.240 según metadatos del Hub), más capa MTP de 1,3 B |
| Parametros activos | 3,2 B por token (NVIDIA declara 30B totales / 3B activos) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q4_K_M con imatrix; tipos de peso reales: Q5_0 ×116, Q8_0 ×26, Q4_K ×31, F16 ×1, F32 ×243 (~6,2 bits por peso) |
| Idiomas soportados | Inglés, español, francés, alemán, italiano, japonés (tags del Hub: en, ko) |
| Licencia | OpenMDW 1.1 (license: other) |
| Formato de pesos | GGUF (23,68 GiB / 25.430.739.744 bytes) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla híbrida `nemotron_h_moe` de 52 capas: 23 capas Mamba-2 (modelo de espacio de estados), 23 capas MoE con 128 expertos por capa, enrutamiento top-6 más un experto compartido, y 6 capas de atención con 2 cabezas KV de 128 dimensiones. El vocabulario es de 131.072 tokens. La capa MTP adicional de 1,3 mil millones de parámetros permite predicción multi-token y decodificación especulativa. Los pesos del enrutador MoE no están cuantizados.

La cuantización se realizó con `llama-quantize` de llama.cpp en formato Q4_K_M sobre una conversión F16 del modelo base, usando una matriz de importancia calculada sobre 604 fragmentos de Wikitext-2 (train) y embebida en los metadatos GGUF (`quantize.imatrix.*`). Debido a que el tamaño oculto (2688) y el ancho de experto (1856) no son múltiplos de 256, 142 de los 173 tensores cuantizados caen a Q5_0 o Q8_0: por tamaño, el archivo es 68% Q5_0, 31% Q8_0 y menos de 1% Q4_K. El hardware usado fue una NVIDIA RTX PRO 6000 Blackwell Workstation Edition de 96 GB. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional con plantilla de chat embebida en el GGUF.
- Razonamiento y modo de pensamiento con delimitadores de etiquetas think, preservados si no se fuerza una plantilla heredada.
- Tool calling y function calling, siempre que se use la plantilla de chat nativa.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües en inglés, español, francés, alemán, italiano y japonés.
- Contexto largo de hasta 1M tokens con coste de caché KV reducido.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Generación de código y matemáticas (capacidad esperada del modelo base, no verificada con benchmarks en la información disponible).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana de contexto y a que solo 6 capas mantienen caché KV creciente, lo que abarata el coste de historiales extensos.
- Análisis de documentos extensos: resumen y preguntas sobre contratos, informes o bases de código de cientos de miles de tokens en una sola pasada, con un estado Mamba-2 fijo de unos 48 MiB.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD mediante servidor compatible con OpenAI (`llama-server`), usando la plantilla de chat nativa para no romper los delimitadores de razonamiento.
- Agentes autónomos multi-paso: el modo de pensamiento y el soporte de function calling permiten orquestar herramientas y razonamiento encadenado en tareas de automatización.
- Despliegue en GPU de consumo o gama profesional: al leer solo ~2,32 GiB de pesos por token, es viable en una RTX 5090 de 32 GB o una RTX PRO 6000 Blackwell, con Ollama o llama.cpp.
- Asistente multilingüe para mercados europeos y japoneses: cubre inglés, español, francés, alemán, italiano y japonés en un único modelo cuantizado.
- Evaluación de cuantizaciones: el propio repositorio documenta el procedimiento de medición de perplejidad y divergencia KL frente a BF16, útil para validar la pérdida de calidad en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio solo documenta el método para medir perplejidad y divergencia KL frente a la referencia BF16 con `llama-perplexity`, sin incluir valores numéricos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 23,68 GiB; una tarjeta de 24 GB no es suficiente. Con contexto de 32k se necesitan ~23,9 GiB; con 128k, ~24,5 GiB; con 256k, ~25,2 GiB; con 1M, ~29,7 GiB (~26,9 GiB usando caché KV en q8_0). Añadir 1–2 GiB para contexto CUDA y buffers de cómputo.
- GPU recomendadas: RTX 5090 de 32 GB, RTX PRO 6000 Blackwell (96 GB en la cuantización original), A100/H100 de 40/80 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 32 GB como la RTX 5090; no en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` compatible con OpenAI), Ollama; requiere una build con soporte nativo de kernel Nemotron MoE.
- Para 1M de contexto en 32 GB usar `--cache-type-k q8_0 --cache-type-v q8_0` con flash attention.
- Latencia y throughput: no disponibles; cada token generado lee ~2,32 GiB de pesos (los 6 expertos enrutados de 128 más las capas compartidas).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base BF16 (nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) es la alternativa directa sin cuantizar, con mayor precisión pero sin cabida en GPUs de 32 GB. No se indican otras alternativas comparables.

## Limitaciones y advertencias

- El archivo no es realmente Q4_K: el 68% es Q5_0 y el 31% Q8_0, por lo que ocupa más de lo que sugiere el nombre Q4_K_M (~6,2 bits por peso).
- Requiere una build de llama.cpp con kernel Nemotron MoE nativo; versiones antiguas pueden fallar o degradar el rendimiento.
- Forzar plantillas de chat heredadas rompe el tool calling y los delimitadores de razonamiento.
- Riesgo de alucinación no cuantificado en la información disponible; no hay benchmarks publicados que lo midan.
- La licencia OpenMDW 1.1 es "other": conviene revisar el archivo LICENSE antes de uso comercial.
- La lista de idiomas difiere entre la model card (en, es, fr, de, it, ja) y los tags del Hub (en, ko); no hay confirmación de coreano en la model card.
- El contexto de 1M en 32 GB exige cuantizar la caché KV a q8_0 con flash attention; sin ello no cabe.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/MESHIVEAI/Nemotron-3.5-Lightning-30B-Q4_K_M-Imatrix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- GPU Pods de Meshive: https://meshive.ai/pods?utm_source=huggingface&utm_medium=model_card&utm_campaign=Nemotron-3.5-Lightning-30B-Q4_K_M-Imatrix
- Documentación de Ollama en Meshive: https://docs.meshive.ai/recipes/llm-inference/ollama-open-webui/
