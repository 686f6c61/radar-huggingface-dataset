# hletrd/Muse-Glimmer-1.5-30B-Uncensored-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-NVFP4 es una exportación cuantizada en NVFP4 del modelo multimodal `Muse-Glimmer-1.5-30B` de Meta Superintelligence Labs, publicada por el usuario hletrd sobre el checkpoint "uncensored" de Xylolabs (una versión abliterated del BF16 original). El modelo base es un transformer causal denso de ~29,6B parámetros con un codificador de percepción dedicado, orientado a flujos agénticos, programación y despliegue local eficiente, con soporte nativo de imágenes y vídeo y una ventana de contexto declarada de más de 1M de tokens.

La relevancia de esta variante concreta es doble: por un lado reduce el peso en disco a 21,5 GB mediante cuantización post-entrenamiento con ModelOpt (capas MLP en W4A4 NVFP4, atención y salida en W4A16, embedding y visión en BF16), lo que permite cargarlo en vLLM con `--quantization modelopt` en hardware modesto como una NVIDIA DGX Spark; por otro lado, aplica una ablación de rechazos (*abliteration*) que, según la model card, reduce a 0 los rechazos en 200 prompts de HarmBench, 50 de XSTest y 200 de Alpaca (medición no repetida sobre el fichero NVFP4). Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (multimodal) |
| Parametros totales | ~29,6B (incluye el codificador de visión) |
| Parametros activos | No aplica: arquitectura densa |
| Longitud de contexto | 1M+ tokens declarados; la configuración de ejemplo en vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (W4A4 en capas MLP del modelo de texto, W4A16 en atención y capa de salida), bloque de 16; embedding y codificador de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportación ModelOpt); repo de 21,5 GB; tag `8-bit` y `nvfp4` |
| Dimension oculta / capas | 6656 / 52 capas (según la model card del modelo base, truncada en la información disponible) |
| Vinculo al modelo base | `meta-models/Muse-Glimmer-1.5-30B` (revisión `4bc2b4050e6e`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer causal denso de aproximadamente 29,6B parámetros con dimensión oculta de 6656 y 52 capas, al que se añade un codificador de percepción dedicado para entradas de imagen y vídeo. La model card menciona atención con un patrón específico cuya descripción queda truncada en la información disponible. No se detalla el patrón exacto de atención ni la distribución de datos de preentrenamiento, aunque sí se indica que hubo entrenamiento extendido en contexto largo para sostener ventanas de 1M+ tokens, y que se aplicó *quantization-aware distillation* junto con decodificación especulativa para acelerar la inferencia local. Meta no especifica si hubo RLHF o DPO sobre el modelo; sí describe mejoras en razonamiento más conciso y secuencias de tool calls más breves en la versión 1.5 respecto a 1.0.

Sobre esta base, el checkpoint "Uncensored" de Xylolabs aplica abliteración (eliminación de direcciones de rechazo en activaciones/pesos) y la variante aquí publicada fuerza cuantización NVFP4 mediante ModelOpt: W4A4 en los MLP de texto, W4A16 en atención y salida, y mantiene embedding y codificador de visión en BF16 porque vLLM no puede cargarlos en el layout de 4 y 8 bits del fichero NVFP4 original de Meta. Las capas que vLLM fusiona comparten una única escala.

## Capacidades

- Generación de texto conversacional multi-turno con soporte de razonamiento extendido (etiquetas think) y un modo de razonamiento más eficiente que el del modelo 1.0.
- Generación y revisión de código en contextos agénticos y multi-paso, con trazas de razonamiento y secuencias de tool calls más concisas.
- Soporte de *tool calling* y *function calling*: vLLM provee `--tool-call-parser muse_glimmer` y `--reasoning-parser muse_glimmer` para separar razonamiento de la respuesta final.
- Capacidades multimodales: entradas de imagen y vídeo mediante el codificador de percepción integrado.
- Contexto largo: más de 1M de tokens, reforzado con entrenamiento en contexto extendido.
- Abliteración declarada: 0 rechazos en 200 prompts de HarmBench, 0 de 26 en modo thinking, 0 de 50 de XSTest y 0 de 200 de Alpaca, medidos sobre el BF16 "uncensored" (no repetido sobre NVFP4).
- Precisión numérica mixta NVFP4 permitiendo inferencia local en GPU de consumo o servidores con Tensor Cores FP4.

## Casos de uso

- Agentes de programación autónomos: con contexto de 1M+ tokens y soporte nativo de tool calling en vLLM (parsers `muse_glimmer`), puede explorar repositorios completos, encadenar ediciones y ejecutar comandos a través de funciones expuestas al servidor.
- Revisión de código asistida por LLM en CI/CD: el modelo puede integrarse vía vLLM detrás de un endpoint compatible con la API de OpenAI (etiqueta `endpoints_compatible`) y analizar diffs junto con capturas de bugs o pantallazos, gracias a la entrada visual.
- Atención al cliente multimodal: la combinación de contexto largo y codificador de visión permite sesiones multi-turno largas con imágenes adjuntas (tickets, capturas de error) manteniendo hilo de conversación extenso.
- Análisis de vídeo y documentos visuales: al aceptar entradas de vídeo e imágenes, puede usarse para resumen de grabaciones, extracción de eventos con marcas de tiempo y descripción estructurada de material audiovisual.
- Investigación de seguridad y red-teaming: la abliteración declarada convierte esta variante en un candidato para evaluar sesgos y comportamientos sin filtro en entornos controlados; hay que considerar las advertencias de la sección de limitaciones.
- Despliegue en hardware local (DGX Spark o GPU FP4 equivalente): el fichero NVFP4 de 21,45 GB, servido con `--quantization modelopt --max-model-len 32768`, permite servir el modelo en una única máquina con 0,8 de utilización de memoria GPU según la configuración de ejemplo de la model card.
- Generación de código en producción con razonamiento explícito: la separación entre etiquetas think y respuestas vía `--reasoning-parser` permite auditar el razonamiento sin exponerlo al usuario final.

## Benchmarks y rendimiento

Benchmarks del modelo base y de la variante "uncensored", medidos en BF16 y con thinking desactivado antes de la cuantización:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Muse-Glimmer-1.5-30B original | 84,72% | 94,62% | 70,99% | 85,07% | 70,61% |
| Muse-Glimmer-1.5-30B uncensored | 83,96% | 94,24% | 69,97% | 84,33% | 73,01% |

Métricas de fidelidad de la cuantización NVFP4 frente al BF16 (ventanas de 512 tokens, KL y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Media KL | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 21,45 GB | 0,02456 | 0,05032 | 0,02628 | 0,03372 | 93,36% | 7/7 (BF16 7/7) |
| NVFP4 W4A4 | 21,45 GB | 0,05150 | 0,08033 | 0,05309 | 0,06164 | 90,52% | 7/7 (BF16 7/7) |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark: NVFP4 redondeado da 10,8 en WikiText-2 y 12,5 en held-out, frente a 10,6 y 12,2 del BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero NVFP4 ocupa 21,45 GB en disco; con `--gpu-memory-utilization 0.8` en la configuración de ejemplo en vLLM, se requiere una GPU con suficiente memoria como para sostener el peso cuantizado más caché KV (no especificada en la información disponible).
- GPU recomendadas: la model card cita expresamente una NVIDIA DGX Spark para el arranque de vLLM 0.35.0rc1.dev1031; cualquier GPU con soporte de Tensor Cores NVFP4 y memoria suficiente es candidata (no se publican pruebas con otras tarjetas).
- Cabe en GPU consumer: no se proporciona confirmación explícita; con 21,45 GB de pesos, tarjetas como RTX 4090 (24 GB) están cerca del límite y las alternativas de 32 GB o más (RTX 5090, GPUs de estación de trabajo con soporte FP4) son más razonables, pero no hay test publicado.
- Opciones de despliegue: vLLM con `--quantization modelopt` y los parsers `muse_glimmer` (tool call y reasoning); otros motores como llama.cpp, Ollama o TGI no están mencionados en la información disponible.
- Latencia y throughput estimados: no disponible (la model card menciona aceleración por decodificación especulativa y distillation, pero sin cifras publicadas).
- Nota: el recuento de parámetros indicado (~29,6B) no debe usarse para inferir VRAM a partir de él; el dato de VRAM se apoya en el tamaño real del fichero NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| hletrd/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | ~29,6B denso | 1M+ | Apache 2.0 | NVFP4 safetensors | Exportación cuantizada y abliterada; 21,45 GB |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~29,6B denso | 1M+ | Apache 2.0 | BF16 safetensors | Modelo original de Meta Superintelligence Labs |
| Xylolabs/Muse-Glimmer-1.5-30B-Uncensored | ~29,6B denso | 1M+ | Apache 2.0 (según base) | BF16 safetensors | Checkpoint sin cuantizar con la abliteración |
| Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | ~29,6B denso | 1M+ | Apache 2.0 | NVFP4 safetensors | Variante cooperativa de Xylolabs, con embedding y encoder en BF16 |

No se han proporcionado otros modelos comparables de la misma categoría (mismo tamaño o tarea) en la información disponible.

## Limitaciones y advertencias

- La variante está abliterada: se mide 0 rechazos en HarmBench, XSTest y Alpaca sobre el BF16; no hay garantía de que el mismo comportamiento se mantenga en todas las entradas ni se repitió la medición sobre el NVFP4. Puede responder contenido que otros modelos rechazan; requiere controles de seguridad propios.
- Riesgo de alucinación previsible en un LLM de ~30B; no se publican pruebas específicas de factuality o groundedness.
- Idiomas: no se declara un conjunto explícito de idiomas soportados; el preentrenamiento no está documentado en la información disponible.
- La ventana declarada de 1M+ tokens no está respaldada por resultados públicos de *needle in a haystack*; la configuración de ejemplo limita `--max-model-len 32768`.
- Requiere vLLM en una versión concreta de desarrollo (`0.35.0rc1.dev1031`) y soporte de `modelopt`; la model card advierte que el soporte nativo de Muse Glimmer 1.5 aún no está en motores upstream.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado en producción.
- Las cifras de benchmarks del modelo base y del uncensored son en BF16, con thinking desactivado; la cuantización NVFP4 reduce acuerdo top-1 al ~90,5-93,4% frente al BF16.
- No hay pruebas publicadas en GPU de consumo; el despliegue en hardware local fuera de DGX Spark es una estimación, no un dato.
- La exportación tiene 366 descargas y 1 like en el momento de la consulta; es un artefacto de un usuario individual, no oficial de Meta ni de Xylolabs.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio de Muse Glimmer 1.5: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Checkpoint BF16 uncensored de Xylolabs: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored
- Variante NVFP4 de Xylolabs: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- BENCHMARKS.md: ./BENCHMARKS.md
- accuracy-by-size.csv: ./accuracy-by-size.csv
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado 1: arXiv:2504.13181
- Paper referenciado 2: arXiv:2609.19969
