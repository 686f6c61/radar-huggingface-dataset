# litert-community/Qwen3-32B

## Resumen

Qwen3-32B en formato LiteRT-LM es una conversión cuantizada del modelo denso Qwen3-32B de Qwen (Alibaba), empaquetada por la comunidad litert-community para su ejecución con el runtime LiteRT-LM sobre backend GPU (WebGPU). El repositorio ofrece dos artefactos: una versión int4 de 19,6 GB y una versión int8 de 32,9 GB, ambas con una ventana de contexto de 4.096 tokens en el runtime (frente a los 32.768 tokens nativos del modelo original).

El modelo base es un transformer denso de 32.800 millones de parámetros con 64 capas, 64 cabezas de consulta y 8 cabezas clave-valor, con modo de razonamiento (thinking) activable o desactivable mediante la plantilla de chat. La relevancia de esta conversión radica en que permite ejecutar un modelo de 32B en equipos con GPU integrada o Apple Silicon mediante WebGPU, sin necesidad de CUDA ni de servidores dedicados, a costa de reducir el contexto efectivo a 4.096 tokens.

La conversión se realizó con litert-torch 0.10.0 y ai-edge-quantizer 0.10.1, y los pesos se externalizaron a una sección TFLiteWeights para reducir el tamaño del grafo. El rendimiento medido en un Apple M4 Max (128 GB) es de 15,88 tokens/s en decodificación para int4 y 13,23 tokens/s para int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 64 capas, 64 cabezas Q, 8 cabezas KV |
| Parametros totales | 32,8 mil millones (modelo base Qwen3-32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en el runtime LiteRT-LM (32.768 nativos en el modelo base) |
| Tipos de cuantizacion | int4 blockwise (bloques de 32) e int8 per channel |
| Idiomas soportados | Ingles (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm) con pesos externalizados en seccion TFLiteWeights |

## Arquitectura y entrenamiento

El modelo base Qwen3-32B es un transformer denso con 64 capas, 64 cabezas de atención de consulta y 8 cabezas clave-valor (GQA), con 32.768 tokens de contexto nativo. Incorpora un modo de razonamiento que el modelo activa antes de responder salvo que se desactive mediante la plantilla de chat (parámetro `enable_thinking`). El modelo original fue entrenado por Qwen; los detalles de composición del dataset, número de tokens y método de alineación (RLHF/DPO) no están disponibles en la información proporcionada.

La conversión a LiteRT-LM se exportó desde el checkpoint bf16 (revisión `9216db57`) con litert-torch y compuestos GPU, generando firmas de prefill y decode. La versión int4 cuantiza las capas lineales del decodificador en bloques de 32 con búsqueda de clip (11 escalas candidatas por bloque, refinadas por mínimos cuadrados y almacenadas en fp16), mientras que el lm_head y la tabla de tokens usan int8 per channel. La versión int8 usa int8 per channel en todas las capas lineales, lm_head y tabla de tokens. En ambas, las activaciones se declaran en fp32 (se probó fp16 en int8 con una mejora del 1,2 % en la mediana de decode, dentro de la variabilidad entre ejecuciones).

## Capacidades

- Generación de texto en inglés con modo de razonamiento (thinking) activable o desactivable.
- Razonamiento multi-paso y resolución de problemas matemáticos básicos (verificado con la pregunta "What is 17 + 25?").
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen3-32B).
- Soporte de conversaciones multi-turno mediante la plantilla de chat incluida en los metadatos (canal `thought`, token de parada `<|im_end|>`).
- Muestreo configurado por defecto: top-k 20, top-p 0,95, temperatura 0,6.
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo puede ejecutarse en un Mac con chip M4 Max (128 GB) mediante WebGPU, con 15,88 tokens/s en decodificación para la versión int4, lo que permite asistentes locales sin conexión a la nube.
- Prototipado de aplicaciones con razonamiento en equipos sin GPU NVIDIA: la versión int4 (19,6 GB) cabe en memoria unificada de equipos Apple de gama alta y permite probar flujos de thinking mode sin infraestructura CUDA.
- Generación de código en entornos de desarrollo local: el modelo base Qwen3-32B destaca en código; la conversión permite integrarlo en editores o scripts locales con un contexto de 4.096 tokens, adecuado para fragmentos de código y consultas puntuales.
- Educación y experimentación con cuantización: el repositorio documenta el proceso de conversión (clip search, externalización de pesos), lo que lo convierte en material de referencia para investigadores que estudian el impacto de la cuantización int4/int8 en la fidelidad de tokens.
- Evaluación de runtimes alternativos: útil para comparar el rendimiento de LiteRT-LM frente a MLX o llama.cpp en el mismo hardware, ya que el autor reporta comparaciones de coincidencia de tokens con la conversión 4-bit de MLX (4.571 frente a 4.548 de 5.100 posiciones).
- Despliegue en dispositivos con memoria limitada: la versión int8 (32,9 GB) ofrece mayor fidelidad que int4 a costa de más memoria, adecuada para equipos con 64 GB o más de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad y fidelidad de tokens:

| Metrica | int4 | int8 |
|---|---|---|
| Decodificacion (tokens/s) | 15,88 | 13,23 |
| Prefill (tokens/s) | 159,58 | 157,80 |
| Tamano del archivo | 19,6 GB | 32,9 GB |
| Coincidencia de siguiente token vs. original | 4.571 / 5.100 posiciones | No disponible |
| Coincidencia de siguiente token vs. MLX 4-bit | 4.548 / 5.100 posiciones | No disponible |

Mediciones realizadas en Apple M4 Max (128 GB, macOS 27.0) con LiteRT-LM v0.19.1, 1.024 tokens de prefill, 256 de decode y caché KV de 2.048 tokens. Ambas versiones superaron la comprobación de precisión del runtime.

## Requisitos de hardware

- VRAM/memoria estimada: 19,6 GB para int4 y 32,9 GB para int8 (tamano de archivo; la memoria en ejecución es algo mayor por activaciones y caché KV).
- GPU recomendadas: Apple M4 Max (128 GB) es el hardware de referencia medido; no se reportan mediciones en GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon de gama alta con memoria unificada suficiente (64 GB o más para int8; 32 GB o más para int4).
- Backend: solo GPU (WebGPU); el backend CPU de LiteRT-LM mostró deriva en la elección de tokens para int8 y no se probó int4 en CPU.
- Opciones de despliegue: LiteRT-LM 0.19.1 y 0.19.2 desde PyPI; se requiere compilar el runtime desde el tag para usar las flags de benchmark y sampler.
- Latencia y throughput: 15,88 tokens/s decode y 159,58 tokens/s prefill (int4); 13,23 tokens/s decode y 157,80 tokens/s prefill (int8), en M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| litert-community/Qwen3-32B (int4) | 32,8B | 4.096 (runtime) | Apache 2.0 | LiteRT-LM, GPU |
| litert-community/Qwen3-32B (int8) | 32,8B | 4.096 (runtime) | Apache 2.0 | LiteRT-LM, GPU |
| Qwen/Qwen3-32B (original bf16) | 32,8B | 32.768 | Apache 2.0 | Hugging Face, safetensors |
| Conversion 4-bit de MLX community | 32,8B | No disponible | No disponible | MLX |

La conversión LiteRT-LM reduce el contexto efectivo de 32.768 a 4.096 tokens y restringe la ejecución a GPU con WebGPU, pero habilita el despliegue en Apple Silicon sin CUDA. La fidelidad de tokens de la versión int4 es comparable a la conversión 4-bit de MLX (4.571 frente a 4.548 de 5.100 posiciones).

## Limitaciones y advertencias

- Contexto reducido: 4.096 tokens en el runtime frente a 32.768 nativos del modelo base, lo que limita tareas que requieran ventanas largas.
- Solo backend GPU: el backend CPU de LiteRT-LM mostró deriva en la elección de tokens para int8; int4 no se probó en CPU.
- Idiomas: los metadatos declaran solo inglés, aunque el modelo base Qwen3-32B es multilingüe; no se garantiza el rendimiento en otros idiomas en esta conversión.
- Riesgo de alucinación: inherente al modelo base; la cuantización int4 puede aumentar la deriva en token choices (se documentan fallos de precisión con escalas min-max simples antes del clip search).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-32B tiene su propia licencia enlazada; verificar compatibilidad.
- El script de clip search para int4 no es público, lo que dificulta reproducir la conversión.
- Sin datos de benchmarks estandar ni de rendimiento en GPU NVIDIA; las mediciones se limitan a Apple M4 Max.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Licencia: https://huggingface.co/Qwen/Qwen3-32B/blob/main/LICENSE
- Repositorio de conversion (int8): https://github.com/john-rocky/hf-to-litertlm/tree/main/qwen3_32b_work
- Herramienta de externalizacion: https://github.com/john-rocky/hf-to-litertlm/tree/2c2de3a5f35c831b015fd7fc18da130903b6e3b4/tools/externalize
- Paper Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
