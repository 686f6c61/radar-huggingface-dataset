# ahmedihamdy/Ternary-Bonsai-2-4B-ANE

## Resumen

Ternary-Bonsai-2-4B-ANE es una conversión a Core ML de un modelo multimodal de lenguaje y visión de 4.000 millones de parámetros, derivado de `prism-ml/Ternary-Bonsai-2-4B-mlx-2bit` (a su vez ajustado sobre `Qwen/Qwen3.5-4B`), publicada por el usuario ahmedihamdy. Su rasgo diferencial es que la totalidad de la pila de decodificación —32 capas, cinco niveles de contexto hasta 131.072 tokens, la cabeza de vocabulario de 248.320 entradas y un codificador de visión de 24 bloques— está compilada como programas multifunción de Core ML con estado persistente (`MLState`) para ejecutarse íntegramente en el Apple Neural Engine (ANE).

El modelo resuelve un problema concreto de despliegue: la inferencia local multimodal con contexto largo en Macs con Apple Silicon sin consumir memoria de GPU ni MLX. Según las mediciones del autor en un Apple M5 Pro con 48 GB de memoria unificada, el paquete se ejecuta con 0,0 GB de GPU y `off_ane = 0` operaciones fuera del ANE, ofreciendo prefill de hasta 605-607 tok/s y decodificación de 18,5 tok/s con cuantización ternaria de 2 bits.

Es relevante ahora porque combina tres tendencias simultáneas: la cuantización extrema (ternaria/2 bits) para modelos de 4B, las arquitecturas híbridas Gated DeltaNet + atención, y la ejecución nativa en hardware de aceleración dedicada (ANE) mediante API públicas de Apple Core ML. El paquete se sirve a través de Astronomical, una aplicación macOS de código abierto bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida multimodal: 32 capas de decodificación (24 Gated DeltaNet agrupadas + 8 Grouped-Query Attention) más Vision Transformer de 24 bloques con fusor espacial 2×2; empaquetada como Core ML ML Program multifunción (`ModelDescription.functions`) |
| Parametros totales | 4B (modelo base `Qwen/Qwen3.5-4B`); pesos en cuantización ternaria de 2 bits |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) nativos, con cinco niveles compilados: 8K, 16K, 32K, 64K y 128K |
| Tipos de cuantizacion | Ternaria de 2 bits (según `prism-ml/Ternary-Bonsai-2-4B-mlx-2bit`); no se detallan otras variantes |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlmodelc` (ML Program multifunción) con `weights/weight.bin` y `embed_tokens.bin`; no se distribuye safetensors ni GGUF en este repositorio |
| Vocabulario | 248.320 tokens (cabeza de salida ligada a embeddings) |
| Librería | `coreml` |
| Tamaño del repositorio | 5,4 GB |
| Pipeline | `image-text-to-text` |
| Hardware objetivo | Apple Neural Engine (Apple Silicon, macOS 15+) |
| Fecha de publicación | 24 de diciembre de 2026 |

## Arquitectura y entrenamiento

La arquitectura combina atención lineal de tipo state-space (Gated DeltaNet agrupada, con 16 cabezas de clave expandidas a 32 cabezas de valor mediante `repeat_interleave` en el grafo) y atención estándar Grouped-Query Attention. El modelo está organizado en cuatro bloques multifunción de 8 capas cada uno, y cada bloque contiene 15 funciones (cinco niveles de contexto por tres anchos de prompt: `prompt_128`, `prompt_32`, `reply_1`), lo que totaliza 60 funciones de decodificación más `output_head` y tres buckets de visión. Se emplea un esquema de pares empaquetados y FlashAttention en línea con `LogSumExp` bancarizado hasta 128K, manteniendo un máximo de 30 buffers `MLState` por bloque (por debajo del límite de 64 estados por función de Core ML) y compartiendo un único `weight.bin` deduplicado entre las 15 funciones de cada bloque.

La cabeza de vocabulario de 248.320 × 2.560 se implementa mediante contracción multiparte `[2048, 512]` sin pesos LUT fusionados. El codificador de visión procesa parches a partir de 576 parches (384×384) o 768 parches (512×384), que se traducen en 144 o 192 tokens visuales respectivamente. El modelo es una conversión de pesos, no un entrenamiento nuevo: no se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La única variante de optimización documentada es un LM head híbrido opcional en Metal (2 bits) que acelera la cabeza de 4,68 ms a 0,91 ms con paridad coseno de 1,000000, con retorno automático a la versión pura-ANE.

## Capacidades

- Generación de texto conversacional en modo chat, con pipeline `image-text-to-text` que permite entradas de imagen y texto.
- Comprensión de imágenes: la torre de visión de 24 bloques más el fusor 2×2 convierte imágenes en tokens visuales (144 o 192 por imagen según la resolución) integrados en el contexto de texto.
- Razonamiento de contexto largo: ventana nativa de 131.072 tokens, con funciones compiladas específicas por nivel (8K, 16K, 32K, 64K, 128K).
- Capacidades de codificación: las mediciones del autor se basan en prompts de programación, lo que sugiere soporte para generación de código.
- Ejecución 100 % en Apple Neural Engine, sin uso de GPU ni de MLX.
- Paridad numérica con la referencia GPU: similitud coseno de logits de 0,999945 en fin de prompt con 1.548 tokens y acuerdo top-1 de 37/37 (100 %).
- Tool calling, function calling, modo de razonamiento explícito, soporte multi-paso de agentes, audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (no se declara lista de idiomas).

## Casos de uso

- Asistentes locales privados en macOS: integrando el paquete mediante Astronomical o Core ML directo, el modelo atiende conversaciones multi-turno sin enviar datos a la nube, con 0,0 GB de GPU y un arranque en caliente de 0,92 s; es adecuado porque toda la pila permanece en la memoria del ANE.
- Análisis de documentos largos con imágenes: con 131.072 tokens de contexto y 144-192 tokens visuales por imagen, se pueden procesar informes, expedientes o manuales técnicos extensos junto con figuras, manteniendo la ventana completa en el dispositivo.
- Asistencia de programación offline: las cifras del autor con prompts de código (prefill de 605-607 tok/s en 5.004 tokens y decodificación de 18,5 tok/s) lo hacen útil como autocompletador o generador de funciones en un IDE local sin conexión de red.
- Transcripción y descripción de capturas o diagramas: la torre de visión codifica imágenes de 384×384 en 70,8 ms y de 512×384 en 164,8 ms con coseno de 0,998 frente a la referencia GPU, suficiente para tareas de etiquetado o extracción de información en lotes.
- Prototipado de investigación en cuantización ternaria: sirve como banco de pruebas para evaluar la pérdida de calidad de pesos ternarios de 2 bits frente a la referencia `Qwen/Qwen3.5-4B` en un entorno reproducible (paridad top-1 del 100 % en el ejemplo medido).
- Servidor de inferencia local en Mac para aplicaciones internas: Astronomical expone una API local documentada (`getastronomical.com/local-api.html`), de modo que aplicaciones de escritorio pueden consumir el modelo sin infraestructura de GPU.
- Evaluación de despliegues ANE para productos Apple: el paquete demuestra un patrón de referencia (funciones multifunción, `MLState`, encadenado de IOSurface sin copia) reutilizable para otros modelos en el mismo hardware.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M5 Pro (48 GB de memoria unificada), macOS 15+, con `temperature = 0,7`, `top_p = 0,95`, `top_k = 20` y `off_ane = 0`.

| Prompt | Modo | Memoria GPU | Prefill | TTFT | Decode (T = 0,7) | Latencia decode |
|---|---|---:|---:|---:|---:|---:|
| Codificación corta (65 tok) | ANE puro | 0,0 GB | 243 tok/s | 267,8 ms | 18,5 tok/s | 54,0 ms/tok |
| Codificación media (1.548 tok) | ANE puro | 0,0 GB | 502-524 tok/s | 3,08 s | 18,5 tok/s | 54,2 ms/tok |
| Codificación larga (5.004 tok) | ANE puro | 0,0 GB | 605-607 tok/s | 8,27 s | 18,5 tok/s | 54,0 ms/tok |
| Codificación larga (5.004 tok) | LM head híbrido Metal opcional | ~0,17 GB | 606 tok/s | 8,26 s | 18,8-18,9 tok/s | 52,8-53,1 ms/tok |

| Métrica | Resultado |
|---|---|
| Carga en caliente (`reply_1` + `output_head` + `embed_tokens.bin`) | 0,92 s (+1.002 MiB de RAM, 0,0 GB de GPU) |
| Similitud coseno de logits en fin de prompt frente a referencia GPU (1.548 tokens) | 0,999945 (`non_finite = 0`) |
| Acuerdo top-1 greedy frente a referencia GPU (1.548 tokens + respuesta) | 37/37 (100 %) |
| Similitud coseno entre LM head Metal híbrido y ANE puro | 1,000000 (`non_finite = 0`, 37/37 top-1) |
| Latencia de cabeza de vocabulario aislada | ANE: 4,68 ms; Metal 2-bit: 0,91 ms (aceleración de 5,1×) |
| Codificación de visión 384×384 (576 parches → 144 tokens) | 70,8 ms, coseno 0,998755 frente a GPU |
| Codificación de visión 512×384 (768 parches → 192 tokens) | 164,8 ms, coseno 0,998253 frente a GPU |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: 0,0 GB de GPU en modo ANE puro; se emplea memoria unificada (el autor reporta +1.002 MiB de RAM en la carga en caliente). El repositorio ocupa 5,4 GB de disco.
- GPU recomendadas: Apple Silicon con Neural Engine; las cifras publicadas corresponden a un Apple M5 Pro con 48 GB de memoria unificada. No se documentan pruebas en otros chips.
- GPU de terceros (NVIDIA A100, H100, RTX 4090): no compatible con este paquete Core ML; no hay información sobre despliegue en esas GPU desde este repositorio.
- Sistema operativo: macOS 15 o superior.
- Opciones de despliegue: runtime de Core ML con API públicas; aplicación Astronomical (gratuita, código abierto Apache 2.0, escrita en Rust y Swift) con API local documentada. Despliegue en vLLM, llama.cpp, Ollama o TGI: no disponible para este formato.
- Latencia y throughput: prefill de 243 a 607 tok/s según longitud de prompt; decodificación de 18,5 tok/s (18,9 tok/s con LM head híbrido Metal); TTFT de 267,8 ms (65 tokens) a 8,27 s (5.004 tokens).
- Advertencia de carga: la primera ejecución con un chip Apple Silicon concreto compila las funciones `.mlmodelc` en la caché `coreml_model_cache` del sistema; Astronomical automatiza esta compilación tras la descarga para que las cargas posteriores ronden 1 segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|---|
| Ternary-Bonsai-2-4B-ANE (este) | 4B, ternario 2 bits | 131.072 tokens | Apache 2.0 | Core ML ML Program | Hugging Face (0 descargas, 0 likes) | 18,5 tok/s decode; prefill hasta 607 tok/s en M5 Pro |
| prism-ml/Ternary-Bonsai-2-4B-mlx-2bit | 4B, ternario 2 bits | no disponible | Apache 2.0 | MLX 2 bits | Hugging Face (modelo base) | no disponible |
| Qwen/Qwen3.5-4B | 4B | no disponible | Apache 2.0 | safetensors | Hugging Face (modelo base) | no disponible |
| Alternativas de 4B cuantizado para GGUF/Ollama | no disponible | no disponible | no disponible | GGUF | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento solo está verificado en Apple M5 Pro con 48 GB; no hay mediciones en chips M1, M2, M3 o M4, ni en configuraciones con menos memoria unificada.
- El repositorio tiene 0 descargas y 0 likes, y la tarjeta fue creada y actualizada el mismo día: no existe validación independiente de las cifras reportadas.
- Los benchmarks de contenido (razonamiento, matemáticas, código) no están publicados; la única evaluación de calidad es la paridad numérica frente a la referencia GPU, que mide fidelidad de conversión y no capacidad del modelo.
- La cuantización ternaria de 2 bits implica degradación esperable en tareas de precisión; no se documenta la magnitud de esa pérdida frente a `Qwen/Qwen3.5-4B`.
- La conversión es específica de Core ML y Apple Silicon: no hay pesos en safetensors, GGUF ni MLX en este repositorio, lo que bloquea el despliegue en Linux o en GPU NVIDIA.
- La lista de idiomas soportados no está declarada; no se puede asegurar el comportamiento en castellano ni en lenguas distintas del inglés.
- No se documentan sesgos conocidos, riesgo de alucinación evaluado, políticas de seguridad ni filtros de contenido.
- La licencia Apache 2.0 permite uso comercial, pero los derechos y obligaciones derivan de los modelos base (`prism-ml/Ternary-Bonsai-2-4B-mlx-2bit` y `Qwen/Qwen3.5-4B`), cuyos términos deben verificarse por separado.
- El modo de LM head híbrido Metal consume ~0,17 GB de GPU; el modo puro-ANE elimina ese consumo pero reduce la velocidad de la cabeza de 0,91 ms a 4,68 ms.
- La primera carga requiere compilación de las funciones Core ML en la caché del sistema; en un Mac sin esa caché, la latencia inicial será sensiblemente superior a los 0,92 s reportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-4B-ANE
- Modelo base (cuantizado MLX): https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-mlx-2bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Astronomical (aplicación): https://getastronomical.com/
- Descarga para macOS: https://getastronomical.com/download-for-mac.svg (referenciado en la model card como imagen; la descarga real figura en el GitHub)
- GitHub de Astronomical: https://github.com/aosama/astronomical
- Última release de macOS: https://github.com/aosama/astronomical/releases/latest
- Documentación de la API local: https://getastronomical.com/local-api.html
- Discord del proyecto: https://discord.gg/E8a5qmhRhr
