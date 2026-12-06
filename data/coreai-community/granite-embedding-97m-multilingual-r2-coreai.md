# coreai-community/Granite-Embedding-97M-Multilingual-R2-CoreAI

## Resumen

Granite-Embedding-97M-Multilingual-R2-CoreAI es la exportación a formato nativo de Apple del modelo de embeddings de IBM `ibm-granite/granite-embedding-97m-multilingual-r2`, publicada por el usuario coreai-community (espejo de `mlboydaisuke/Granite-Embedding-97M-Multilingual-R2-CoreAI`, cuyo repositorio canónico es el CoreAI Model Zoo). No es un modelo generativo, sino un codificador de texto que produce embeddings de 384 dimensiones normalizados a norma unitaria mediante pooling CLS, pensado para búsqueda semántica y recuperación de información en local.

Su relevancia radica en el despliegue: los pesos se empaquetan como bundles `.aimodel` que se ejecutan sobre la GPU o el Neural Engine de dispositivos Apple con iOS 27 y macOS 27, a través del runtime Core AI (sucesor de Core ML). Con 97 millones de parámetros y 390 MB en fp32, es el embedder más pequeño del catálogo Core AI, lo que lo hace apto para indexar y consultar colecciones de notas o documentos directamente en un iPhone sin conexión.

La arquitectura es ModernBERT: 12 capas, dimensión oculta 384, 12 cabezas de atención de 32 dimensiones y vocabulario de 180.000 tokens, con atención global solo en las capas 0, 3, 6 y 9 y atención local de ventana deslizante en el resto. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, 12 capas, hidden 384, 12 cabezas x 32, MLP GLU 1536 con SiLU) |
| Parametros totales | 97 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 o 512 tokens segun la variante de exportacion (S = 128 o 512) |
| Tipos de cuantizacion | fp32 en las variantes publicadas; el catalogo menciona variantes `fp32-s128` y bundles precompilados para iPhone 17 Pro |
| Idiomas soportados | multilingue (etiquetas `multilingual`, `ja`, `en`; el modelo base declara cobertura multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | bundles `.aimodel` (Core AI) compilados con `coreai-torch`; el modelo base en Hugging Face usa safetensors |
| Dimension del embedding | 384, pooling CLS + normalizacion L2 dentro del grafo |
| Vocabulario | 180.000 tokens |
| Atencion | global en capas 0, 3, 6, 9 (RoPE theta 150.000); local con ventana deslizante de radio inclusivo 64 (129 claves por consulta interior, RoPE theta 160.000) |
| Entrada del grafo | `input_ids` [1, S] int32, `attention_mask` [1, S] int32; batch = 1 |
| Salida del grafo | `embedding` [1, 384] fp32 |
| Tamano del repo | 2,8 GB |

## Arquitectura y entrenamiento

El modelo es un codificador ModernBERT de 12 capas sin sesgos en atención, MLP ni LayerNorm (epsilon 1e-5). La innovación arquitectónica principal es la combinación de atención global en cuatro capas (0, 3, 6 y 9) con atención local de ventana deslizante de radio 64 en las ocho restantes, lo que reduce el coste computacional en secuencias largas manteniendo capacidad de modelado global. La capa 0 prescinde de pre-norm de atención porque la LayerNorm de embeddings cumple esa función. El pooling es CLS seguido de normalización L2, ambos integrados en el grafo exportado.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base de IBM; esos datos corresponden a la model card de `ibm-granite/granite-embedding-97m-multilingual-r2` y no se incluyen en la información proporcionada. La exportación a Core AI no reentrena el modelo: convierte los pesos y fija el contrato de tokenización, que exige tokenizar con el `tokenizer.json` del checkpoint (regex `Split(Isolated)` → `ByteLevel` sin espacio prefijo → byte BPE con `ignore_merges = true`), truncar el cuerpo a S−2 y envolver con `[CLS 179934]` y `[SEP 179938]`, rellenando con PAD 179935. La similitud se calcula por producto escalar entre vectores unitarios y el modelo no soporta truncamiento de dimensiones.

## Capacidades

- Generación de embeddings de frase y documento: una pasada forward sobre la rejilla de tokens devuelve un único vector unitario de 384 dimensiones.
- Búsqueda semántica y recuperación densa: adecuado para similitud frase-frase, frase-documento y recuperación de pasajes.
- Extracción de características (`feature-extraction`) para pipelines de clasificación, clustering y deduplicación sobre embeddings.
- Multilingüe, con japonés e inglés entre los idiomas declarados explícitamente.
- Ejecución en dispositivo (on-device) en Apple Silicon, sin necesidad de servidor ni conexión de red.
- No soporta tool calling ni function calling: es un codificador, no un generador.
- No soporta razonamiento multi-paso ni modo thinking: no hay bucle autorregresivo, ni caché KV, ni cabeza de lenguaje.
- No soporta visión ni audio.

## Casos de uso

- Búsqueda semántica en notas personales en iOS: la app de ejemplo CoreAISearchiOS descarga la variante `ios/fp32-s128` y busca por significado en las notas del usuario, con 16,5 ms por consulta en un iPhone 18 Pro (iOS 27.2).
- Indexación local de documentos sin conexión: al ejecutarse como `.aimodel` en GPU o Neural Engine, permite construir un índice vectorial en el propio dispositivo y evitar enviar texto sensible a un servidor.
- Deduplicación y clustering de textos multilingües: los vectores unitarios de 384 dimensiones permiten agrupar documentos por similitud coseno con umbrales estables.
- Filtrado y enrutamiento en pipelines RAG: usar el embedder como primera etapa de recuperación en un dispositivo Apple antes de invocar un LLM generativo más grande.
- Clasificación de tickets o correos por similitud con prototipos: se calcula el embedding del texto entrante y se compara por producto escalar con embeddings de referencia precalculados.
- Búsqueda en catálogos o bases de conocimiento japonesas e inglesas: la cobertura de ambos idiomas permite consultas cruzadas sin traducción intermedia.
- Preprocesado en apps de macOS 27: integración en herramientas de escritorio que necesiten similitud de frases con latencia baja y sin dependencias de red.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de recuperación (MTEB u otros) para esta exportación. Indica explícitamente que la calidad de recuperación relativa a EmbeddingGemma-300m y Qwen3-Embedding-0.6B no se midió, y que el conjunto de pruebas usado (35 textos, 4 consultas, 12 documentos) es un instrumento de paridad, no un benchmark.

Los datos medidos disponibles son de latencia y fidelidad numérica en iPhone 17 Pro (iOS 27.0 build 24A437, GPU preferente, 105 muestras en caliente, estado térmico fair):

| Variante | S | Fidelidad vs HF | Carga | Primera tras carga | Mediana en caliente | Huella pico |
|---|---:|---|---:|---:|---:|---:|
| fp32 | no disponible en el extracto | gate de 1.362 casos contra `AutoTokenizer` | no disponible | no disponible | no disponible | no disponible |

La tabla de la model card aparece truncada en la información proporcionada, por lo que los valores numéricos de latencia, huella de memoria y error máximo no están disponibles. Sí se documenta que la puerta de validación cubre 681 textos × 2 rejillas = 1.362 casos, incluyendo todos los tokens añadidos en cinco contextos de frontera, y que detecta cuatro mutaciones (padding con 0, pérdida del SEP, stripping y `ignore_merges=false`).

## Requisitos de hardware

- VRAM o memoria unificada: 390 MB en fp32 para el modelo; la huella pico medida corresponde al proceso completo de la app, tokenizador y hashing de ficheros incluidos.
- GPU recomendadas: GPU o Neural Engine de Apple Silicon; la model card cita ejecución en iPhone 17 Pro y iPhone 18 Pro, y bundles compilados para macOS 27 e iOS 27.
- Cabe en hardware de consumo: sí, en cualquier dispositivo Apple Silicon compatible con iOS 27 o macOS 27; es el embedder más pequeño del catálogo Core AI (390 MB frente a 1,2 GB de EmbeddingGemma-300m y 1,1 GB de Qwen3-Embedding-0.6B).
- Opciones de despliegue: runtime Core AI mediante `AIModel.run` en bruto (no usa el motor de Apple para modelos de lenguaje, `coreai-sequential` ni `coreai-pipelined`); exportación con `coreai-torch`; el modelo base puede desplegarse con sentence-transformers, vLLM u otras herramientas compatibles con safetensors, aunque esas opciones no se documentan en esta ficha.
- Latencia: 16,5 ms por consulta en iPhone 18 Pro (iOS 27.2, mediana de 10 consultas en un lanzamiento); el resto de cifras de latencia y throughput no están disponibles en el extracto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Arquitectura | Licencia | Formato |
|---|---|---:|---:|---|---|---|
| Granite-Embedding-97M-Multilingual-R2-CoreAI | 97 M | 128 o 512 | 384 | ModernBERT (encoder) | Apache-2.0 | `.aimodel` (Core AI) |
| EmbeddingGemma-300m | 300 M | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3-Embedding-0.6B | 600 M | no disponible | no disponible | decoder causal usado como encoder | no disponible | no disponible |

La model card sitúa a Granite-Embedding-97M como el más pequeño del catálogo (390 MB frente a 1,2 GB y 1,1 GB) y el primero con arquitectura de encoder, ya que los otros embedders del catálogo son decodificadores causales ejecutados como encoders. No se han publicado comparaciones de calidad de recuperación entre los tres en la información disponible.

## Limitaciones y advertencias

- Es un codificador, no un generador: no produce texto, no admite instrucciones ni razonamiento multi-paso.
- La ventana de contexto queda fijada en tiempo de exportación (128 o 512 tokens); el truncamiento del cuerpo a S−2 es obligatorio y silencioso si se hace mal.
- El contrato de tokenización es estricto: usar el `tokenizer.json` del checkpoint con `ignore_merges = true`, conservar espacios en bruto, no aplicar stripping y rellenar con PAD 179935. Un BPE que ignore la bandera tokeniza de forma distinta y degrada los embeddings sin aviso.
- No soporta truncamiento de dimensiones; los vectores son siempre de 384 dimensiones.
- La calidad de recuperación frente a alternativas no está medida; no debe asumirse paridad con EmbeddingGemma-300m o Qwen3-Embedding-0.6B.
- Los sesgos del modelo base de IBM no se documentan en la información proporcionada; al ser multilingüe con etiquetas `ja` y `en`, la cobertura de otros idiomas puede ser desigual.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de recuperaciones irrelevantes si los umbrales de similitud no se calibran por dominio.
- Dependencia de plataforma: requiere iOS 27 o macOS 27 y el runtime Core AI; no es portable a otros sistemas sin reexportar el modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio es un espejo: las actualizaciones llegan primero al repositorio canónico del CoreAI Model Zoo.

## Enlaces

- Hugging Face: https://huggingface.co/coreai-community/Granite-Embedding-97M-Multilingual-R2-CoreAI
- Repositorio canónico (espejo origen): https://huggingface.co/mlboydaisuke/Granite-Embedding-97M-Multilingual-R2-CoreAI
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- CoreAI Model Zoo: https://github.com/john-rocky/coreai-model-zoo
- Ficha del modelo en el zoo: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/granite-embedding-97m/README.md
- Receta de tokenización: https://github.com/john-rocky/coreai-model-zoo/blob/main/conversion/granite_embedding/_granite_tokenizer.py
- App de ejemplo CoreAISearchiOS: https://github.com/john-rocky/coreai-samples/tree/main/CoreAISearchiOS
- Benchmark de LLMs en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench
- Leaderboard DeviceMark: https://devicemark.github.io/
