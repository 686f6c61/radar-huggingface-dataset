# goodmai/gemma-4-31B-it-PV-MACaQ-3.2bpw-MLX

## Resumen

`goodmai/gemma-4-31B-it-PV-MACaQ-3.2bpw-MLX` es una cuantización híbrida de 3,2 bits por peso (bpw) del modelo `google/gemma-4-31B-it-qat-q4_0-unquantized`, publicada por el usuario goodmai y optimizada para ejecutarse en Apple Silicon mediante MLX. El objetivo es reducir el peso en memoria de los 62,55 GB originales en BF16 hasta 15,82 GB (una compresión de 3,95x), permitiendo que un modelo de 31B de parámetros quepa en un Mac de 24 GB de memoria unificada.

La receta combina dos esquemas distintos: los 60 bloques densos de MLP (180 módulos) se cuantizan a 3 bits con el método PV-MACaQ (afín con `group_size=64` y bloque Hadamard de 64, más ajuste fino cerrado de dos rondas en dos pasos P y V), mientras que las capas de atención y `embed_tokens` (231 módulos) se mantienen en 4 bits afín para preservar la precisión en tareas de matemáticas y código. La torre de visión y las capas de normalización se conservan en BF16 nativo.

Es relevante ahora porque demuestra que técnicas de cuantización agresivas con ajuste fino de escalas y bias pueden reducir el error de cuantización frente a la cuantización directa (round-to-nearest), con una ganancia media de SQNR de +0,87 dB y una reducción de MSE del 18,1 % en los módulos MLP a 3 bits, todo ello orientado a despliegue local en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Gemma 4, 31B) con torre de visión; cuantización híbrida 3-bit/4-bit sobre MLX |
| Parametros totales | 31B (según nombre del modelo base; recuento no verificado en la ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3-bit afín PV-MACaQ (`group_size=64`, `hadamard_block=64`, `scale_dtype=bfloat16`) en MLP; 4-bit afín (`group_size=64`) en atención y embeddings; BF16 en torre de visión y normas |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card indica que cada repositorio de modelo lleva su propia licencia de pesos) |
| Formato de pesos | safetensors (formato MLX), 15,82 GB en total |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint `google/gemma-4-31B-it-qat-q4_0-unquantized`, es decir, un Gemma 4 de 31B de parámetros ya sometido a QAT (quantization-aware training) a 4-bit por Google. Sobre ese checkpoint, goodmai aplica una receta híbrida de cuantización en la librería MLX: los 60 bloques de MLP denso se comprimen a 3-bit mediante PV-MACaQ, un esquema afín con bloques Hadamard de 64 que incluye un barrido de recorte por MSE y dos rondas de ajuste cerrado PV-Tuning (paso P sobre `pre_scale` y paso V sobre escala, bias y código). Las capas de atención y el embedding se mantienen a 4-bit afín para no degradar la precisión en razonamiento matemático y generación de código.

Las métricas medidas por el autor indican un SQNR medio de 15,42 dB en los módulos MLP a 3 bits con PV-MACaQ, frente a 14,55 dB con cuantización RTN a 3 bits (una mejora de +0,87 dB) y una reducción del 18,1 % en MSE respecto a RTN. El tiempo de construcción de la cuantización fue de 442,7 segundos. No se detallan en la información disponible los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), ni innovaciones de inferencia como decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y matemáticas: la preservación de atención y embeddings en 4 bits está orientada explícitamente a mantener precisión en matemáticas y código.
- Generación de código, gracias a la retención de atención a 4 bits.
- Capacidades de visión: la torre de visión se conserva en BF16 nativo, por lo que el modelo mantiene entrada multimodal de imagen.
- Soporte de conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Integración con agentes y tool calling a través del servidor Basalt, que expone APIs compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Ejecución local en Apple Silicon mediante MLX.

## Casos de uso

- Asistente conversacional local en Mac de 24 GB: el modelo cabe en memoria unificada gracias a sus 15,82 GB de pesos, permitiendo conversaciones multi-turno sin conexión a la nube.
- Generación de código en estación de trabajo: la atención a 4 bits preserva la precisión en código, y el servidor Basalt expone una API compatible con OpenAI para integrarlo en editores o pipelines locales.
- Razonamiento matemático asistido: el ajuste PV-MACaQ reduce el error de cuantización en los MLP, lo que ayuda a mantener la calidad en problemas de varios pasos.
- Análisis de documentos con imágenes: la torre de visión en BF16 permite procesar capturas, diagramas o PDFs escaneados localmente.
- Agentes autónomos con MCP: el modo `--mcp` de Basalt permite conectar el modelo a herramientas externas y ejecutar flujos multi-paso en local.
- Prototipado de investigación en cuantización: el repositorio sirve como referencia reproducible de la receta PV-MACaQ con métricas de SQNR y MSE publicadas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, los datos no salen del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de cuantización:

| Metrica | Valor |
|---|---|
| Modulos MLP a 3-bit PV-MACaQ | 180 |
| Modulos atencion + embedding a 4-bit | 231 |
| Tamano de entrada (BF16) | 62,55 GB |
| Tamano de salida | 15,82 GB (3,95x) |
| SQNR medio MLP 3-bit RTN (g64) | 14,55 dB |
| SQNR medio MLP 3-bit PV-MACaQ (g64, H64) | 15,42 dB (+0,87 dB) |
| Reduccion media de MSE vs RTN 3-bit | 18,1 % |
| Tiempo de construccion | 442,7 s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~16 GB solo para pesos; con overhead de contexto y KV cache, el objetivo declarado es un Mac de 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con al menos 24 GB de memoria unificada (etiqueta `24gb-mac`, `apple-silicon`). No está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en Mac con chip de la familia M con 24 GB o más (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max y superiores).
- Opciones de despliegue: Basalt (`basalt serve --model goodmai/gemma-4-31B-it-PV-MACaQ-3.2bpw-MLX --rest`), que expone APIs OpenAI, Anthropic y MCP; la librería es MLX, por lo que no es compatible con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `goodmai/gemma-4-31B-it-PV-MACaQ-3.2bpw-MLX` | 31B | no disponible | 3,2 bpw híbrida MLX (15,82 GB) | no disponible | Hugging Face, MLX/Basalt |
| `google/gemma-4-31B-it-qat-q4_0-unquantized` | 31B | no disponible | 4-bit QAT (BF16 sin cuantizar, 62,55 GB) | no disponible | Hugging Face, Google |
| Otras cuantizaciones MLX de Gemma 4 31B | 31B | no disponible | 4-bit o inferiores | no disponible | Hugging Face |

La ventaja de esta variante frente al checkpoint base es el tamaño (3,95x menor) y la preservación de la torre de visión en BF16; frente a cuantizaciones MLX estándar a 4 bits, ofrece menor huella de memoria con una ganancia medida de SQNR en MLP gracias a PV-MACaQ. No se dispone de comparativas de rendimiento en tareas frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: la model card indica que cada repositorio de modelo lleva su propia licencia de pesos, por lo que hay que consultar la licencia del modelo base de Google antes de cualquier uso comercial.
- La cuantización a 3 bits en los MLP introduce pérdida de precisión (SQNR medio de 15,42 dB); aunque se reduce el error frente a RTN, puede afectar a tareas sensibles a la precisión numérica.
- No se han publicado benchmarks de tareas, por lo que la calidad real en producción no está verificada.
- El recuento de parámetros no está verificado en la ficha; el tamaño de 31B procede del nombre del modelo base.
- Solo funciona en Apple Silicon con MLX; no es desplegable en GPUs NVIDIA ni con runtimes estándar como vLLM o llama.cpp.
- No se especifican los idiomas soportados ni la longitud de contexto; hay que remitirse al modelo base de Google.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos sobre sesgos del checkpoint cuantizado.
- El modelo tiene muy poca tracción (62 descargas, 0 likes), por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/gemma-4-31B-it-PV-MACaQ-3.2bpw-MLX
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Basalt (GitHub): https://github.com/goodmai/basalt
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
