# bitsbyteslab/harrier-oss-v1-270m-CoreML

## Resumen

Harrier-OSS-v1-270M (CoreML) es una conversión nativa para el Apple Neural Engine (ANE) del modelo de embeddings multilingüe `microsoft/harrier-oss-v1-270m`, publicada por bitsbyteslab bajo licencia MIT. El modelo base es un `Gemma3TextModel` de 18 capas que genera embeddings de 640 dimensiones en más de 100 idiomas, con una puntuación de 66.5 en MTEB Multilingual v2. Esta conversión permite ejecutar el modelo íntegramente en el ANE en dispositivos con iOS 18+ o macOS 15+, lo que lo hace relevante para aplicaciones de búsqueda semántica, similitud de frases y recuperación de información totalmente on-device, sin depender de la nube.

El repositorio incluye dos variantes del backbone: una recomendada con cuantización LUT8 (113 MiB) y una de referencia en FP16 (206 MiB), ambas con 100 % de residencia en ANE y verificadas contra PyTorch FP32 y BF16 nativo con paridad de 48.7–54.2 dB entre GPU y ANE. El payload desplegable recomendado (LUT8 más tabla de embeddings INT8) ocupa 274 MiB. La conversión incorpora cinco transformaciones de grafo específicas para resolver problemas de estabilidad numérica del ANE con modelos entrenados en BF16, como desbordamientos residuales y el flush-to-zero de FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3TextModel (transformer decoder usado como extractor de embeddings) |
| Parametros totales | no disponible (el 62.6 % corresponde a la tabla de embeddings de 262 144 × 640) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (buckets estáticos de 128, 256, 512 y 1024) |
| Tipos de cuantizacion | LUT8 (kmeans, per_grouped_channel, g=32) en pesos lineales; FP16 en activaciones; INT8 simétrico por fila en la tabla de embeddings; variante FP16 pura |
| Idiomas soportados | multilingüe (más de 100 idiomas) |
| Licencia | MIT |
| Formato de pesos | CoreML `.mlmodelc` (MLProgram precompilado) y `safetensors` (tabla de embeddings INT8) |

## Arquitectura y entrenamiento

El backbone es un `Gemma3TextModel` de 18 capas con atención MQA 4:1, `head_dim` de 256, RoPE con θ = 1 000 000 y activaciones `gelu_pytorch_tanh`, reutilizado como extractor de características para producir embeddings de dimensión 640. No es un modelo MoE. El modelo base fue entrenado por Microsoft (harrier-oss-v1-270m); los detalles del corpus de preentrenamiento, número de tokens y ajuste fino (RLHF/DPO) no están disponibles en la información proporcionada.

La conversión a CoreML es la aportación técnica principal de esta ficha. La conversión naive a FP16 falla en el ANE por desbordamiento residual (activaciones que superan el máximo FP16 de 65 504 a partir de la capa 7, con pico de 131 781 en la capa 15), subnormales flush-to-zero y LUTs de hardware imprecisas. Se aplicaron cinco transformaciones: reescalado del flujo residual con α = 0.125 preplegado en los embeddings y las 36 ganancias de layernorm (sin coste computacional y matemáticamente idéntico en salida); amplificación pre-norma de `down_proj` (× 16.0) que elimina un desplome de −11.5 dB en las capas 9–16 por FTZ y sube la paridad GPU ↔ ANE de ~34 dB a 48.7–54.2 dB; RMSNorm implementado como `layer_norm` espejado de media cero para los 109 RMSNorm de Gemma 3 (sin NaN en posiciones de padding); sustitución exacta y sin desbordamiento de GELU; y atención 4D manual con máscara causal estática y RoPE precomputado, evitando `scaled_dot_product_attention` del ANE. El empaquetado usa 4 funciones con formas estáticas (buckets seq_128/256/512/1024) que comparten un blob de pesos deduplicado (88.9 % de deduplicación en LUT8) y una tabla de vocabulario INT8 desacoplada vía `mmap` con 2–5 MB de RAM activa.

## Capacidades

- Extracción de embeddings (feature extraction) de 640 dimensiones para cualquier texto de entrada hasta 1024 tokens.
- Similitud de frases (sentence similarity) y búsqueda semántica.
- Recuperación cross-lingüe: paridad Top-1 del 100 % (8/8) verificada en casos multilingües.
- Cobertura multilingüe en más de 100 idiomas.
- Ejecución 100 % on-device en Apple Neural Engine, con residencia verificada del 100 % (0 GPU / 0 CPU) y 0 NaN.
- No soporta generación de texto, tool calling, agentes ni modalidades de visión o audio: es un modelo de embeddings.

## Casos de uso

- Búsqueda semántica on-device en apps iOS/macOS: los embeddings de 640 dimensiones permiten indexar documentos localmente y consultar sin conexión, con un payload de solo 274 MiB apto para apps móviles.
- Recuperación aumentada (RAG) local: el modelo puede generar los embeddings de chunks y consultas en el dispositivo, manteniendo la privacidad del usuario al no enviar texto a servidores.
- Deduplicación y clustering de contenido multilingüe: la cobertura de más de 100 idiomas permite agrupar textos en distintos idiomas en un mismo espacio vectorial.
- Clasificación semántica por similitud (zero-shot): etiquetado de mensajes o tickets comparando embeddings contra descripciones de categorías, sin entrenamiento adicional.
- Detección de duplicados en teclado, notas o apps de mensajería: los buckets de secuencia estáticos (128–1024) cubren desde frases cortas hasta párrafos completos con latencia determinista en ANE.
- Búsqueda cross-lingüe en bibliotecas personales: un usuario puede buscar en castellano contenido indexado en inglés u otros idiomas, apoyándose en la paridad Top-1 del 100 % verificada en retrieval cross-lingüe.

## Benchmarks y rendimiento

Datos publicados en la model card sobre calidad y paridad numérica:

| Metrica | Valor |
|---|---|
| MTEB Multilingual v2 (modelo base) | 66.5 |
| Residencia ANE (LUT8 y FP16) | 100.0 % (0 GPU / 0 CPU) |
| Paridad GPU ↔ ANE | 48.7–54.2 dB |
| Paridad FP32 ↔ ANE del backbone | 49.7–50.8 dB |
| NaN en ejecución | 0 |
| Paridad Top-1 retrieval cross-lingüe | 100 % (8/8) |
| SNR de la tabla de embeddings INT8 | 37.40 dB |
| Identidad de salida tras reescalado residual (FP32) | 114.09 dB, cos = 1.00000000 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible (no aplicable por tratarse de un modelo de embeddings).

## Requisitos de hardware

- Requiere Apple Silicon con iOS 18+ o macOS 15+ (MLProgram); el ANE es el objetivo principal.
- Payload desplegable recomendado: 274 MiB (LUT8 de 113 MiB + embeddings INT8 de 161 MiB), excluyendo el tokenizador (33 MiB).
- La variante FP16 de referencia ocupa 206 MiB de pesos.
- RAM activa durante inferencia: aproximadamente 2–5 MB para la tabla de vocabulario vía `mmap`; el resto del modelo reside en el ANE.
- No requiere GPU discretas ni servidores (A100, H100, etc.): está diseñado para iPhone, iPad y Mac con ANE.
- Despliegue: CoreML `.mlmodelc` precompilado, integrable en apps Xcode; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras concretas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano aprox. | Dim. embedding | Contexto | Idiomas | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| harrier-oss-v1-270m-CoreML | 270 M (payload 274 MiB) | 640 | 1024 | 100+ | MIT | ANE (iOS/macOS) |
| all-MiniLM-L6-v2 | 22 M | 384 | 256 | 1 (inglés) | Apache 2.0 | multiplataforma |
| multilingual-e5-small | 118 M | 384 | 512 | 100 | MIT | multiplataforma |
| bge-m3 | 568 M | 1024 | 8192 | 100 | MIT | multiplataforma |

Harrier-OSS-v1-270M se posiciona entre multilingual-e5-small y bge-m3 en tamaño, con 66.5 en MTEB Multilingual v2 y la ventaja diferencial de una conversión ANE verificada con residencia del 100 %, algo que las alternativas genéricas no ofrecen de serie.

## Limitaciones y advertencias

- No genera texto: solo produce embeddings; no sirve para chat, código ni razonamiento.
- Longitud de contexto limitada a 1024 tokens con formas estáticas por buckets; textos más largos requieren fragmentación.
- Los buckets de secuencia son estáticos (128/256/512/1024): el padding a bucket puede penalizar eficiencia en entradas de longitud intermedia.
- La paridad numérica se ha verificado en Apple Silicon; no hay garantías publicadas para otras plataformas.
- La conversión depende de transformaciones específicas del modelo base (rescalado α = 0.125, `down_proj` × 16.0); no es un procedimiento genéricamente reutilizable sin auditoría numérica propia.
- El repositorio registra 0 descargas y 0 likes: comunidad y soporte prácticamente inexistentes.
- Licencia MIT: sin restricciones para uso comercial.
- Riesgo de alucinación: no aplicable (modelo de embeddings), aunque errores de recuperación semántica afectarán a cualquier sistema RAG construido sobre él.

## Enlaces

- Ficha del modelo CoreML: https://huggingface.co/bitsbyteslab/harrier-oss-v1-270m-CoreML
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
