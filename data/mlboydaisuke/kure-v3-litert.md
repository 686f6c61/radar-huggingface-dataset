# mlboydaisuke/KURE-v3-LiteRT

## Resumen

KURE-v3-LiteRT es la conversión a formato LiteRT (`.tflite`) del modelo de recuperación densa bilingüe coreano-inglés nlpai-lab/KURE-v3, publicada por el usuario mlboydaisuke. El objetivo es llevar un modelo de embeddings de 2048 dimensiones a inferencia en dispositivo (on-device), principalmente en Android, sin depender de servidores ni de frameworks de Python en producción. El archivo contiene los pesos en fp16 con cómputo en float y expone cuatro firmas de ejecución (`embed_64`, `embed_128`, `embed_256`, `embed_512`) según la longitud de la secuencia de entrada.

El modelo original KURE-v3 es un fine-tune de nvidia/Nemotron-3-Embed-1B-BF16, orientado a retrieval denso en coreano e inglés con prefijos de tarea (`query: ` y `passage: `). Esta conversión conserva el pooling de media enmascarada y la normalización L2 dentro del grafo, de modo que una sola llamada devuelve el vector final listo para calcular similitud coseno. La motivación práctica es clara: permitir búsqueda semántica y RAG local en aplicaciones móviles con un único archivo de 2,29 GB.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de exportación a LiteRT con verificación numérica frente al modelo original (coseno mínimo de 0,999999999989 en x86-64 y 0,999999999985 en un Pixel 8a). Por otro, expone una limitación importante: la conversión recorta la ventana de 8192 tokens del original a 512 tokens por texto, lo que condiciona su uso en documentos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings densos); base nvidia/Nemotron-3-Embed-1B-BF16, fine-tune KURE-v3 |
| Parametros totales | no disponible (el modelo base se denomina "1B"; el archivo tflite ocupa 2.285.902.240 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por texto en esta conversión (el original KURE-v3 admite hasta 8192) |
| Tipos de cuantizacion | Pesos fp16 con cómputo float; salida float32 |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 (modelo base Nemotron-3-Embed-1B-BF16 bajo OpenMDW 1.1) |
| Formato de pesos | LiteRT (`.tflite`), archivo único `KURE-v3_fp16.tflite` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder de la familia Nemotron-3-Embed, adaptado mediante fine-tune por nlpai-lab para recuperación densa coreano-inglés. El modelo produce embeddings de 2048 dimensiones y espera prefijos de tarea explícitos: `query: ` para consultas y `passage: ` para documentos. El entrenamiento original de KURE-v3 no se detalla en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible).

La conversión a LiteRT es el elemento técnico diferencial de este repositorio. Se exportó el grafo con cuatro firmas de longitud fija (64, 128, 256 y 512 tokens) para evitar formas dinámicas en el runtime móvil, se incluyó el pooling de media enmascarada y la normalización L2 dentro del grafo, y se convirtieron a fp16 los pesos de las operaciones soportadas. La entrada son dos tensores int32 de forma [1, S] (`input_ids` y `attention_mask`), con relleno a la derecha usando el id 11. La salida es `output_0`, float32 de forma [1, 2048]. El tokenizador no está incluido en el archivo y debe obtenerse del repositorio original en la revisión `5b0494e801cd5cc21234012df1b83cfdb42b2065`.

## Capacidades

- Generación de embeddings de recuperación densa (dense retrieval) para pares consulta-documento en coreano e inglés.
- Similitud coseno directa entre vectores normalizados L2, sin postprocesado adicional.
- Búsqueda semántica y recuperación de pasajes para pipelines RAG.
- Procesamiento on-device en CPU arm64 (verificado en Pixel 8a con Android API 36) y en CPU x86-64 de escritorio.
- Ejecución mediante el runtime ai-edge-litert, sin dependencia de PyTorch en inferencia.
- Soporte de cuatro longitudes de secuencia precompiladas que permiten elegir la firma más pequeña que encaje en cada texto.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica local en aplicaciones Android: indexar un corpus de documentos coreanos o ingleses y ejecutar la consulta en el propio dispositivo con la firma `embed_128` o `embed_256`, evitando enviar texto del usuario a un servidor.
- RAG en movilidad sin conexión: recuperar pasajes relevantes de una base local antes de pasarlos a un modelo generativo, con la ventaja de que el embedding se calcula en el terminal y solo se transmiten los pasajes seleccionados.
- Deduplicación y agrupación de textos: calcular embeddings de titulares, comentarios o reseñas y agrupar por similitud coseno para detectar contenido repetido en coreano e inglés.
- Filtrado previo en pipelines de moderación o clasificación: usar la similitud frente a un conjunto de textos de referencia etiquetados para descartar casos claros antes de invocar un modelo mayor.
- Búsqueda en documentación técnica bilingüe: indexar manuales y notas con prefijo `passage: ` y consultar con `query: `, aprovechando el soporte nativo de ambos idiomas.
- Prototipado rápido en escritorio: validar la calidad de recuperación de KURE-v3 con el runtime LiteRT en Python antes de integrar el mismo archivo en una app móvil, manteniendo paridad numérica con el modelo original.
- Sistemas de recomendación basados en contenido: representar ítems y perfiles de usuario como vectores de 2048 dimensiones y ordenar candidatos por producto escalar en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de recuperación (por ejemplo, MIRACL, Ko-StrategyQA o MTEB) en la información disponible. La model card solo aporta verificaciones de paridad numérica frente al modelo original en fp32:

| Entorno | Coseno mínimo | Coseno medio | Mismo orden de ranking |
|---|---:|---:|---:|
| Linux x86-64 CPU | 0,999999999989 | 0,999999999997 | 16/16 consultas |
| Pixel 8a, Android arm64 CPU, 6 hilos | 0,999999999985 | 0,999999999995 | 16/16 consultas |

El conjunto de prueba consta de 40 textos (16 consultas y 24 pasajes) en coreano e inglés. En el ejemplo de la model card, las similitudes obtenidas (0,5386; 0,0148; -0,0206) coinciden con las del original en fp32 hasta el cuarto decimal. No se han medido latencia ni throughput en el dispositivo.

## Requisitos de hardware

- VRAM/RAM: un proceso Linux x86-64 que ejecutó las cuatro firmas con ai-edge-litert 2.1.6 y 6 hilos alcanzó un pico de 20,0 GiB de memoria residente. En Android el pico no se midió; cada proceso ejecutó una sola firma.
- GPU recomendadas: no aplica ni está probado; la conversión está orientada a CPU. No se ha validado en GPU ni NPU.
- Consumer GPU: no procede, el artefacto es para CPU; en escritorio conviene disponer de al menos 24 GB de RAM para ejecutar todas las firmas en un mismo proceso.
- Despliegue: ai-edge-litert (Python, `ai_edge_litert.interpreter.Interpreter` con `get_signature_runner`) y runtime LiteRT en Android. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no medidos en el teléfono; no disponibles.
- Almacenamiento: 2,29 GB para el archivo `.tflite` más el tokenizador de KURE-v3 descargado por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Formato | Licencia |
|---|---|---|---|---|---|
| KURE-v3-LiteRT (esta ficha) | no disponible (base "1B") | 512 tokens | ko, en | LiteRT `.tflite` fp16 | Apache 2.0 |
| nlpai-lab/KURE-v3 (original) | no disponible (base "1B") | 8192 tokens | ko, en | safetensors (transformers) | Apache 2.0 |
| nvidia/Nemotron-3-Embed-1B-BF16 | 1B (según denominación) | no disponible | no disponible | BF16 | OpenMDW 1.1 |

La comparación con alternativas de embeddings multilingües de tamaño similar (por ejemplo, familia BGE-M3 o E5) no está disponible en la información proporcionada. La diferencia clave frente al original es el contexto: 512 frente a 8192 tokens, a cambio de un runtime sin PyTorch y con pooling y normalización integrados.

## Limitaciones y advertencias

- Ventana de 512 tokens por texto, prefijos y tokens especiales incluidos; los textos más largos deben dividirse antes de tokenizar. El original admite hasta 8192.
- Es obligatorio anteponer `query: ` o `passage: ` según el rol del texto; omitir el prefijo degrada la recuperación.
- El tokenizador no está incluido en el archivo y debe cargarse desde nlpai-lab/KURE-v3 en la revisión indicada.
- El relleno debe hacerse a la derecha con el id 11 y la máscara debe marcar 1 en todos los tokens reales; un manejo incorrecto de la máscara altera la media enmascarada.
- No probado en iPhone, GPU ni NPU; el rendimiento en esos entornos es desconocido.
- Consumo de memoria elevado en escritorio: hasta 20 GiB residentes al ejecutar las cuatro firmas en un mismo proceso.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de recuperaciones irrelevantes si se usa fuera del dominio coreano-inglés o con textos truncados de forma agresiva.
- Sesgos: no documentados en la información disponible; al derivar de Nemotron-3-Embed, puede heredar sesgos de su corpus de entrenamiento.
- Licencia: el artefacto es Apache 2.0, pero el modelo base Nemotron-3-Embed-1B-BF16 está bajo OpenMDW 1.1; conviene revisar `LICENSE-OpenMDW-1.1`, `NOTICE` y `THIRD_PARTY_NOTICES.md` antes de un uso comercial.
- El archivo es una versión modificada de KURE-v3 (exportación a LiteRT y conversión de pesos a fp16); debe conservarse el aviso de modificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/KURE-v3-LiteRT
- Modelo original: https://huggingface.co/nlpai-lab/KURE-v3
- Revisión del modelo base usada en la conversión: https://huggingface.co/nlpai-lab/KURE-v3/tree/5b0494e801cd5cc21234012df1b83cfdb42b2065
- Modelo base de KURE-v3: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
- Licencia Apache 2.0 del repositorio: https://huggingface.co/mlboydaisuke/KURE-v3-LiteRT/blob/main/LICENSE
- Licencia OpenMDW 1.1: https://huggingface.co/mlboydaisuke/KURE-v3-LiteRT/blob/main/LICENSE-OpenMDW-1.1
- Aviso legal: https://huggingface.co/mlboydaisuke/KURE-v3-LiteRT/blob/main/NOTICE
- Avisos de terceros: https://huggingface.co/mlboydaisuke/KURE-v3-LiteRT/blob/main/THIRD_PARTY_NOTICES.md
