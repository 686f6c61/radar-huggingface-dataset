# junmo-k/embeddinggemma-2-ane

## Resumen

EmbeddingGemma 2 ANE es una conversión a Core ML de `google/embeddinggemma-2`, el modelo de embeddings de Google basado en la familia Gemma. El trabajo lo firma el desarrollador independiente junmo-k y su objetivo es ejecutar el modelo de forma íntegra sobre la Apple Neural Engine (ANE), sin intervención de la GPU, mediante `MLComputeUnits.cpuAndNeuralEngine`. El paquete forma parte del proyecto ANERun, un servidor y CLI de embeddings en Swift de código abierto, aunque puede consumirse desde cualquier cliente Core ML que respete el contrato de host descrito en el `manifest.json`.

El modelo produce embeddings de 768 dimensiones con normalización L2 idénticos a los de `SentenceTransformer("google/embeddinggemma-2")` (mean pooling sobre todos los tokens y normalización posterior), con un coseno de al menos 0,99993 para textos de hasta 8192 tokens y de 0,99992 para imágenes en las pruebas del autor. Soporta truncamiento Matryoshka a 512, 256 y 128 dimensiones conservando los primeros valores y renormalizando.

La relevancia de esta conversión es práctica: permite embeddings multimodales (texto e imagen) en local sobre hardware Apple Silicon, con una ventana de contexto de 8192 tokens y sin depender de servicios en la nube. El paquete ocupa 1,0 GB en el repositorio y está publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder) derivado de Gemma, convertido a Core ML ML Program en fp16; atención windowed en 20 de 24 capas y atención global en 4 |
| Parametros totales | no disponible (el paquete publica pesos en fp16 y una tabla de embeddings de 262.144 × 512 en bf16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (ventana deslizante de 512 tokens a cada lado en las capas windowed) |
| Tipos de cuantizacion | Pesos en fp16 (ML Program); tabla de embeddings en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | Multilingüe (heredado del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mlpackage` (Core ML), `embeddings.bf16`, `position_embeddings.f16`, `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder de la familia Gemma, con 24 capas de atención de las cuales 20 emplean atención deslizante windowed de 512 tokens por lado y 4 mantienen atención global. La conversión a Core ML reorganiza el grafo con reescrituras numéricamente neutras que la ANE necesita: RMSNorm que divide cada fila por su valor máximo absoluto como protección frente al desbordamiento en fp16, un layout de atención "fold" que pliega las cabezas Q que comparten una misma cabeza K/V en la dimensión de fila (el layout habitual con `repeat_interleave` es mal compilado por la ANE en las capas globales), máscaras como entradas en tiempo de ejecución, RoPE con tablas constantes en posiciones absolutas y una implementación explícita de GELU mediante `x·(0.5 + 0.5·tanh(x·(c + c′x²)))` en el encoder de visión y en las funciones de 64, 128 y 3072–8192 tokens.

El paquete comparte una única copia de los pesos entre 13 funciones (`embed_64` a `embed_1280`, `winp1536_b512`, `winp2048_b512` y `winl3072_b512` a `winl8192_b512`), lo que reduce el tamaño de 3,4 GB a 371 MB. La conversión se realizó con coremltools 9.0 sobre la revisión `f9972ac22e696a105c482202646979e33e4b5a1e` del checkpoint original (sha256 verificado), con compilación posterior mediante `coremlcompiler`. El proceso completo tarda unos 11 minutos en un Mac mini M4 usando solo CPU, y una segunda compilación limpia reprodujo los pesos, el `model.mil` compilado, la tabla de tokens y el self-test byte a byte. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, el número de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones, normalizados en L2, equivalentes a los del modelo original.
- Embeddings multimodales: incluye un encoder de visión (`vision_70`, `vision_140`, `vision_280`) para imágenes.
- Contexto largo de hasta 8192 tokens, con una única llamada a la Neural Engine por texto completo.
- Truncamiento Matryoshka a 512, 256 y 128 dimensiones conservando las primeras `d` componentes y renormalizando.
- Similitud semántica de frases (sentence-similarity) y extracción de características (`feature-extraction`).
- Soporte multilingüe heredado del modelo base.
- Ejecución íntegra en la Neural Engine con `MLComputeUnits.cpuAndNeuralEngine`, sin uso de GPU.
- Autotest de carga con 16 pruebas doradas (una por función) para validar la integridad del paquete.
- No se documentan en la información disponible capacidades de tool calling, agentes, generación de texto libre ni modo thinking; se trata de un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica local en aplicaciones macOS e iOS: el modelo indexa documentos y consultas en el dispositivo con embeddings de 768 dimensiones, sin enviar datos a la nube, gracias a la ejecución sobre la Neural Engine.
- Clasificación y agrupamiento de textos: los embeddings permiten clustering y clasificación zero-shot de tickets, correos o reseñas en local; el truncamiento Matryoshka a 128 dimensiones reduce el coste de almacenamiento del índice.
- Recuperación aumentada (RAG) en hardware Apple: se usa como encoder de recuperación en pipelines RAG que corren en un Mac, con contexto de 8192 tokens para fragmentos largos.
- Búsqueda multimodal texto-imagen: el encoder de visión permite indexar imágenes junto a textos en una misma espacio de embeddings y recuperar imágenes a partir de descripciones o viceversa.
- Deduplicación y detección de near-duplicates: la similitud coseno entre embeddings permite detectar documentos casi idénticos en corpus grandes con contexto largo.
- Servidor de embeddings local con ANERun: el CLI `anerun models install --model embeddinggemma-2` descarga el paquete, verifica cada archivo contra `manifest.json` y lo compila en el Mac, lo que facilita desplegar un servicio de embeddings en una máquina de desarrollo o un servidor interno.
- Filtrado y moderación de contenido en el dispositivo: la similitud semántica permite comparar mensajes con listas de referencia sin salir del dispositivo, útil en aplicaciones de mensajería con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí documenta métricas de fidelidad de la conversión:

| Metrica | Valor |
|---|---|
| Coseno frente a la referencia fp32 (texto hasta 8192 tokens) | ≥ 0,99993 |
| Coseno frente a la referencia fp32 (imagenes) | ≥ 0,99992 |
| Coseno con layout `repeat_interleave` en `winp2048_b512` | 0,960 |
| Coseno con layout `repeat_interleave` en `winl4096_b512` | 0,952 |
| Coseno con layout `repeat_interleave` en `winl8192_b512` | 0,885 |
| Tamano del paquete con pesos compartidos | 371 MB (texto) |
| Tamano sin compartir pesos | 3,4 GB |
| Tiempo de compilacion | ~5 s por `.mlpackage` |
| Tiempo de conversion completo | ~11 min en Mac mini M4 (solo CPU) |

## Requisitos de hardware

- Ejecución sobre Apple Neural Engine con `MLComputeUnits.cpuAndNeuralEngine`; no se usa la GPU.
- Requiere macOS 15 o superior (los ML Programs se generan con ese mínimo).
- Almacenamiento: 1,0 GB para el repositorio completo; el paquete de texto son 371 MB, el de visión 292 MB y la tabla de embeddings 256 MB.
- Memoria: no se documenta un requisito explícito de RAM unificada; el modelo está pensado para Apple Silicon (el autor cita un Mac mini M4 para la conversión).
- Compilación necesaria en la máquina que ejecuta el modelo (`xcrun coremlcompiler compile X.mlpackage .` o `MLModel.compileModel(at:)`), de unos 5 segundos.
- Despliegue mediante Core ML en Swift; el proyecto ANERun ofrece un servidor y CLI de embeddings (`anerun models install --model embeddinggemma-2`).
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, al ser un paquete Core ML específico de Apple.
- No se documentan cifras de latencia ni de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma 2 ANE (junmo-k) | no disponible | 8192 tokens | Core ML (ANE) | Apache-2.0 | Hugging Face, 97 descargas |
| google/embeddinggemma-2 | no disponible | 8192 tokens | safetensors | Apache-2.0 | Hugging Face (modelo base) |
| Otros modelos de embeddings multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el modelo base del que deriva esta conversión. No se dispone de datos de benchmarks ni de especificaciones de alternativas comparables en la documentación consultada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La ejecución está atada a Apple Silicon y macOS 15 o superior; no funciona en otras plataformas ni en GPU dedicadas.
- Los `.mlpackage` publicados deben compilarse en la máquina de destino; no se distribuyen los `.mlmodelc` compilados.
- El autor documenta que ciertas construcciones (máscaras constantes en el grafo, posiciones/RoPE como entrada en tiempo de ejecución, layout `repeat_interleave`) producen resultados incorrectos en la ANE; los clientes deben respetar el contrato de host del `manifest.json`.
- Riesgo de sesgos y alucinaciones semánticas heredado del modelo base, no documentado en la información disponible.
- El truncamiento Matryoshka exige renormalizar tras conservar las primeras `d` componentes; un uso incorrecto degrada la similitud.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribución indicada en `NOTICE`.
- El modelo tiene 97 descargas y 0 likes en el momento de la consulta; no se documentan validaciones externas independientes del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junmo-k/embeddinggemma-2-ane
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio ANERun: https://github.com/junmo-kim/ANERun
