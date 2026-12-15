# BitesBytesLab/EmbeddingGemma-2-CoreML

## Resumen

EmbeddingGemma-2-CoreML es una conversión a CoreML del modelo `google/embeddinggemma-2` realizada por BitesBytesLab, optimizada para ejecutarse íntegramente en la Apple Neural Engine (ANE) de dispositivos iOS 18+ y macOS 15+. El modelo original es un codificador multimodal (texto e imagen) que proyecta entradas a un espacio de embeddings de 768 dimensiones con truncamiento Matryoshka a 512d, 256d y 128d, pensado para recuperación semántica multilingüe.

La conversión emplea una estrategia de precisión mixta en tres niveles (FP16 + LUT8 + LUT6) junto con una tabla de vocabulario INT8 alojada en el host mediante `mmap`, logrando un payload desplegable de 445 MiB (464,0 MB) sin el tokenizer. El autor reporta una residencia del 100,0 % en ANE (0 GPU / 0 CPU), 0 NaN y una paridad coseno de 0,9990–0,9999 frente a PyTorch FP32 en las cuatro dimensiones Matryoshka, verificado en un iPhone 17 Pro físico con chip A19 Pro.

Su relevancia radica en que permite recuperación semántica multimodal completamente en dispositivo en el ecosistema Apple, sin depender de la nube, con un tamaño reducido y con fidelidad numérica cercana al modelo original en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ViT para visión + modelo de lenguaje Gemma con capas globales y deslizantes, más proyección de embeddings); conversión CoreML `MLProgram` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (funciones `seq_128`, `seq_512`, `seq_1024` en el paquete MultiFunction de texto) |
| Tipos de cuantizacion | CoreML: FP16 + LUT8 (kmeans) + LUT6 (kmeans); vocabulario host: INT8 simétrico por fila |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `.mlmodelc` precompilado + `embed_tokens_q8.safetensors` + `coreml_manifest.json` + tokenizer |

## Arquitectura y entrenamiento

La conversión parte de `google/embeddinggemma-2`, un modelo multimodal de embeddings con torre de visión ViT y torre de texto basada en Gemma. La torre de visión procesa imágenes sRGB de 768×768 en rejilla fija y produce 256 tokens suaves de dimensión 512 (`[1, 256, 512]`). La torre de texto emplea un paquete MultiFunction con tres funciones (`seq_128`, `seq_512`, `seq_1024`) con un 96,8 % de deduplicación de pesos, y devuelve `[1, T, 768]`. La torre de audio del modelo original fue podada.

El esquema de cuantización se diseñó tras perfilar el checkpoint FP32 y detectar tres fuentes de desbordamiento en FP16: la multiplicación por `sqrt(768)` en `Gemma4VisionPooler` antes de `embed_vision` RMSNorm (que elevaba `mean(x²)` a 1,79×10⁶), picos de |x| = 1.511 en `vision_tower.layers.0.mlp.down_proj` y picos de |x| = 1.589 con outliers de peso de hasta 23,3× en `per_layer_projection` de las capas 14–22. Las soluciones aplicadas incluyen fusionar `embed_vision` en el grafo de visión absorbiendo `sqrt(768)` en RMSNorm, sustituir cada RMSNorm por `ios18.layer_norm` preescalado con media cero, reescribir las 64 activaciones `gelu_pytorch_tanh` como composiciones algebraicas exactas, y evitar `ios18.sdpa` mediante una implementación explícita de GQA con máscara aditiva. La tabla de vocabulario (`262.144 × 512`) se decoupló al host en INT8 simétrico por fila (SNR de 42,30 dB) con `embed_scale = 22.625` preplegado en BF16; una ablación con INT4 mostró que esta última concentraba casi toda la deriva coseno residual.

## Capacidades

- Generación de embeddings de texto multilingües con dimensión nativa de 768 y truncamiento Matryoshka a 512, 256 y 128 dimensiones.
- Embeddings de imagen (ViT de 768×768 sRGB) para recuperación semántica multimodal.
- Recuperación cruzada texto-imagen y imagen-texto en un espacio compartido.
- Ejecución 100 % en Apple Neural Engine (ANE) en iOS 18+ y macOS 15+, sin uso de GPU ni CPU para los grafos principales.
- Tabla de vocabulario desacoplada en el host con `mmap` (aproximadamente 2–4 MB de RAM activa).
- Soporte de tres longitudes de secuencia precompiladas (128, 512 y 1024 tokens).
- Compatible con el pipeline `feature-extraction` y con convenciones de `sentence-transformers` (incluye `config_sentence_transformers.json`).

## Casos de uso

- Búsqueda semántica en aplicaciones iOS: indexar documentos, notas o correos en el dispositivo y recuperar fragmentos relevantes mediante similitud coseno sobre embeddings de 768d o truncados a 256d para ahorrar almacenamiento, sin enviar datos a la nube.
- Recuperación multimodal en la app Fotos: generar embeddings de imágenes en ANE y permitir búsquedas en lenguaje natural ("playa al atardecer") cruzando consultas de texto con vectores de imagen.
- Clasificación y agrupamiento de contenido local: usar los embeddings como características para clustering de noticias, detección de duplicados o etiquetado automático en macOS, aprovechando el truncamiento Matryoshka a 128d para reducir el coste de índices.
- Asistentes offline con memoria semántica: almacenar turnos de conversación como embeddings y recuperar contexto relevante antes de invocar a un LLM local, todo dentro del dispositivo.
- Filtrado de spam o moderación de contenido en el dispositivo: comparar mensajes entrantes contra un conjunto de embeddings de referencia precalculados, con latencia baja y sin conexión.
- Recomendación de contenido en apps de lectura o podcasts: calcular embeddings de artículos o episodios en el dispositivo y sugerir elementos similares sin servidor de inferencia.
- Indexación de código o documentación técnica en herramientas de desarrollo para macOS: recuperación semántica local sobre repositorios o manuales, aprovechando la ventana de 1024 tokens.

## Benchmarks y rendimiento

El autor reporta métricas de fidelidad numérica y de ejecución en hardware físico (iPhone 17 Pro, A19 Pro), no benchmarks estándar de tareas:

| Metrica | Valor reportado |
|---|---|
| Residencia en ANE (visión) | 100,0 % (2277/2277 operaciones) |
| Residencia en ANE (texto) | 100,0 % (3870/3870 × 3 funciones) |
| Valores NaN | 0 |
| Tasa de acierto zero-copy `outputBackings` | 100 % |
| Paridad coseno vs PyTorch FP32 | 0,9990–0,9999 en las 4 dimensiones Matryoshka |
| SNR del vocabulario INT8 | 42,30 dB |
| Deriva coseno con vocabulario INT4 (ablación) | `en_med`: 0,99381 frente a 0,99910 con INT8 |
| MAE de similitud cross-modal (INT4 vs INT8) | 0,00362 frente a 0,00184 |
| Tamaño del payload desplegable | 445 MiB (464,0 MB) sin tokenizer |
| Tamaño torre de visión | 172 MiB (180,4 MB) |
| Tamaño torre de texto | 145 MiB (148,9 MB) |
| Tamaño vocabulario INT8 | 128 MiB (134,7 MB) |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- Dispositivo objetivo: iPhone o iPad con iOS 18+ y chip con ANE (verificado en iPhone 17 Pro con A19 Pro), o Mac con macOS 15+.
- Almacenamiento: aproximadamente 445 MiB para el payload del modelo más 31 MiB del tokenizer.
- RAM activa estimada: 2–4 MB para la tabla de vocabulario vía `mmap`; el resto de pesos se cargan en ANE.
- No requiere GPU dedicada ni ejecución en CPU para los grafos principales (0 GPU / 0 CPU reportado).
- Despliegue: CoreML (`MLProgram`, `.mlmodelc` precompilado) mediante la librería `coreml`; no se mencionan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada (la model card se corta en la sección de benchmarks de carga y memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| EmbeddingGemma-2-CoreML (este) | no disponible | 1024 tokens | Texto + imagen | Apache 2.0 | CoreML / ANE (iOS 18+, macOS 15+) |
| google/embeddinggemma-2 | no disponible | no disponible | Texto + imagen (+ audio en original) | Apache 2.0 | PyTorch / safetensors |
| Otros modelos de embeddings en dispositivo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita al modelo base del que deriva, ya que no se dispone de datos de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- La torre de audio del modelo original fue podada; no hay soporte de embeddings de audio.
- La entrada de imagen está fijada a 768×768 sRGB en rejilla fija; no se admite resolución variable.
- La longitud máxima de secuencia es de 1024 tokens, con funciones precompiladas para 128, 512 y 1024; no hay soporte para longitudes arbitrarias sin reconversión.
- El modelo está restringido a plataformas Apple (iOS 18+, macOS 15+); no es portable a Linux, Windows ni Android.
- La cuantización LUT6 en capas deslizantes introduce una deriva coseno pequeña (0,9990–0.9999 frente a FP32); para aplicaciones que exijan paridad exacta con FP32 habría que reconsiderar la precisión.
- El autor advierte que la inferencia ingenua en FP16 del modelo original provoca desbordamientos de activación; esta conversión los corrige, pero cualquier modificación del grafo debe auditarse de nuevo.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de embeddings, el riesgo se traslada a la calidad de la recuperación.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; verificar el cumplimiento de las condiciones de la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente (creada el 15 de diciembre de 2026) sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/BitesBytesLab/EmbeddingGemma-2-CoreML
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Paper referenciado en tags: arxiv:2610.37364 (no se dispone de URL verificada en la información proporcionada)
