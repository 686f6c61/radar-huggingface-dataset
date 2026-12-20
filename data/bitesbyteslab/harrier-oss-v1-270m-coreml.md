# BitesBytesLab/harrier-oss-v1-270m-CoreML

## Resumen

Harrier-OSS-v1-270m-CoreML es una conversión a CoreML del modelo de embeddings multilingües `microsoft/harrier-oss-v1-270m`, publicada por BitesBytesLab y optimizada para ejecutarse íntegramente en la Apple Neural Engine (ANE) en iOS 18+ y macOS 15+. El modelo base es un `Gemma3TextModel` de 18 capas y 640 dimensiones de embedding, entrenado para generar representaciones vectoriales multilingües en más de 100 idiomas, con una puntuación de 66,5 en MTEB Multilingual v2.

La relevancia de esta conversión radica en que resuelve los problemas numéricos típicos de portar modelos Gemma 3 entrenados en BF16 a FP16 sobre ANE (desbordamiento en el stream residual, flush-to-zero de subnormales y LUTs de hardware demasiado gruesas). Para ello aplica cinco transformaciones estáticas sobre el grafo MIL sin coste en tiempo de ejecución: reescalado del residual (`α = 0,125`), amplificación de `down_proj` (`× 16`), RMSNorm espejado con `layer_norm`, GELU exacto sin LUT y atención MQA 4D con máscara causal estática.

El paquete incluye dos variantes del backbone (LUT8 de 113 MiB y FP16 de 206 MiB), una tabla de vocabulario INT8 desacoplada de 161 MiB cargada por `mmap` y el tokenizador oficial. El payload recomendado (LUT8 + embedding INT8) ocupa 274 MiB sin tokenizador, con residencia ANE verificada del 100 % y paridad GPU↔ANE de 48,7–54,2 dB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma3TextModel), 18 capas, 640 dimensiones, MQA 4:1 con `head_dim = 256` |
| Parametros totales | 270M (según nombre del modelo base); tabla de vocabulario de 262.144 × 640 = 62,6 % de los parámetros |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1024 tokens (buckets estáticos `seq_128`, `seq_256`, `seq_512`, `seq_1024`) |
| Tipos de cuantizacion | LUT8 (`kmeans`, `per_grouped_channel`, `g=32`) para las 126 capas lineales; activaciones FP16; vocabulario INT8 simétrico por fila; variante alternativa FP16 pura |
| Idiomas soportados | Multilingüe, más de 100 idiomas |
| Licencia | MIT |
| Formato de pesos | `.mlmodelc` (CoreML precompilado, `MLProgram`), `embed_tokens_q8.safetensors`, `coreml_manifest.json`, `tokenizer/` |

## Arquitectura y entrenamiento

El backbone es un `Gemma3TextModel` de 18 capas con dimensión oculta 640 y atención multi-query 4:1 (`head_dim = 256`, RoPE con `θ = 1.000.000`). La conversión a CoreML mantiene la estructura del modelo base pero reemplaza todas las RMSNorm de Gemma 3 por `ios18.layer_norm` espejado (`cat([xs, -xs])`), pre-plegando el offset `(1 + weight)` en FP64. Las 126 capas lineales se cuantizan con LUT8 (`kmeans`, `per_grouped_channel`, `g=32`) en la variante recomendada, con activaciones en FP16.

Las cinco transformaciones aplicadas para estabilidad numérica en ANE son: (1) reescalado del residual con `α = 0,125` pre-plegado en `embed_tokens` y en las 36 ganancias de `post_attention_layernorm`/`post_feedforward_layernorm`, que reduce el pico de activación de 131.781 a 16.473; (2) amplificación de `down_proj` por 16 con `eps × 256` en la normalización posterior, que elimina el acantilado FTZ en las capas 9–16 y mejora la paridad GPU↔ANE de 34,0–35,2 dB a 48,7–54,2 dB; (3) RMSNorm espejado sin `real_div`; (4) GELU exacto sin LUT (`gelu = 0`, `silu = 0` en el grafo MIL); y (5) atención MQA 4D explícita con máscara causal estática y RoPE precomputado en FP64.

El modelo base fue entrenado por Microsoft para generación de embeddings multilingües (tarea `feature-extraction` / `sentence-similarity`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de embeddings multilingües de 640 dimensiones para más de 100 idiomas.
- Similitud semántica entre frases (`sentence-similarity`) y recuperación cross-lingual (paridad Top-1 del 100 % en 8/8 casos verificados).
- Extracción de características (`feature-extraction`) para pipelines de búsqueda y clustering.
- Procesamiento por lotes con cuatro buckets de secuencia estáticos (128, 256, 512 y 1024 tokens) que comparten un único blob de pesos deduplicado (88,9 % en LUT8, 94,1 % en FP16).
- Ejecución íntegra en Apple Neural Engine con residencia verificada del 100 % (`2153/2153` operaciones en LUT8, `2171/2171` en FP16).
- Tabla de vocabulario INT8 desacoplada cargada por `mmap` con ~2–5 MB de RAM activa.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Búsqueda semántica on-device en iOS y macOS: el modelo genera embeddings de 640 dimensiones en la ANE sin salir del dispositivo, lo que permite indexar y recuperar documentos localmente con latencia baja y sin coste de red.
- Recuperación cross-lingual en aplicaciones móviles: con más de 100 idiomas y paridad Top-1 del 100 % en los casos verificados, permite consultar en un idioma y recuperar contenido en otro dentro de una app iOS 18+.
- Clustering y deduplicación de contenido en el cliente: los embeddings de 640 dimensiones sirven para agrupar noticias, notas o mensajes por similitud semántica antes de sincronizar con el servidor.
- Recomendación de contenido en el dispositivo: calcular similitud entre el perfil del usuario y el catálogo de elementos usando los vectores generados por la ANE, con privacidad por diseño.
- Filtrado de spam y moderación local: clasificar mensajes o comentarios comparando su embedding contra prototipos de spam o toxicidad, sin enviar texto a un servidor.
- RAG en el borde para asistentes personales: indexar notas, correos o documentos locales y recuperar fragmentos relevantes antes de pasarlos a un LLM generativo, reduciendo el contexto enviado a la nube.
- Análisis de similitud en pipelines de datos en macOS: procesar lotes de texto con el bucket `seq_1024` para generar embeddings de documentos largos en equipos Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MTEB Multilingual v2 (modelo base) | 66,5 |
| Residencia ANE (LUT8, `.cpuAndNeuralEngine`) | 100,0 % (2153/2153 × 4 buckets) |
| Residencia ANE (FP16, `.cpuAndNeuralEngine`) | 100,0 % (2171/2171 × 4 buckets) |
| Paridad GPU ↔ ANE (todos los buckets y casos de estrés) | 48,7–54,2 dB |
| Paridad FP32 ↔ ANE (backbone tras fix de `down_proj`) | 49,7–50,8 dB |
| Paridad cross-lingual Top-1 retrieval | 100 % (8/8) |
| NaN en inferencia | 0 |
| SNR de la tabla de vocabulario INT8 | 37,40 dB |
| Higiene MIL | `inf_nan = 0`, `gelu = 0`, `silu = 0`, `softplus = 0`, `sin = 0`, `cos = 0`, `sdpa = 0`, `transpose_matmul = 0` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo es de extracción de características, no generativo.

## Requisitos de hardware

- VRAM/RAM: el payload recomendado (LUT8 + embedding INT8) ocupa 274 MiB (283,9 MB) sin tokenizador; la variante FP16 ocupa 206 MiB de backbone más 161 MiB de vocabulario. La tabla de vocabulario se carga por `mmap` con ~2–5 MB de RAM activa.
- GPU/SoC recomendados: Apple Silicon con Neural Engine (series M y chips A a partir de iOS 18 / macOS 15). La conversión está verificada en Apple Silicon macOS con `.cpuAndNeuralEngine`.
- Cabe en dispositivos consumer: sí, en cualquier iPhone o Mac con iOS 18+ / macOS 15+ y ANE; el tamaño de 274 MiB es compatible con apps móviles.
- Opciones de despliegue: CoreML (`MLProgram`, `.mlmodelc` precompilado) con `MLComputePlan` en `.cpuAndNeuralEngine`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a CoreML).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB Multilingual v2 | Licencia | Formato |
|---|---|---|---|---|---|
| BitesBytesLab/harrier-oss-v1-270m-CoreML | 270M | 1024 tokens (buckets estáticos) | 66,5 (heredado del base) | MIT | CoreML `.mlmodelc` + safetensors INT8 |
| microsoft/harrier-oss-v1-270m | 270M | No disponible | 66,5 | MIT | Safetensors (BF16) |
| Modelos de embeddings multilingües de ~300M (p. ej. familia multilingual-e5) | ~278M | 512 tokens | No disponible en la información | MIT / Apache-2.0 según variante | Safetensors / ONNX |

La comparativa se limita al modelo base y a la categoría general de embeddings multilingües de tamaño similar; no se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo es de extracción de características (embeddings), no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Longitud máxima de contexto de 1024 tokens, limitada por los buckets estáticos de CoreML; entradas más largas requieren truncado o troceado.
- La cuantización LUT8 introduce una pérdida de precisión medida (paridad GPU↔ANE de 48,7–54,2 dB frente a FP16 pura); para aplicaciones sensibles a la precisión puede usarse la variante FP16 de 206 MiB.
- Dependencia estricta de iOS 18+ / macOS 15+ y de Apple Neural Engine; no es desplegable en Linux, Android ni Windows.
- La tabla de vocabulario INT8 tiene un SNR de 37,40 dB; errores de cuantización en tokens raros pueden afectar a la recuperación en dominios muy específicos.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al heredar el modelo base de Microsoft, los sesgos del corpus de entrenamiento original persisten.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero la similitud semántica puede producir falsos positivos en recuperación con textos ambiguos.
- Licencia MIT: permite uso comercial sin restricciones adicionales, siempre que se conserve el aviso de copyright.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente (creada el 20 de diciembre de 2026) sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/BitesBytesLab/harrier-oss-v1-270m-CoreML
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
