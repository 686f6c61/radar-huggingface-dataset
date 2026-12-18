# gizai/Qwen3.5-9B-Gizlang-Q4

## Resumen
Qwen3.5-9B-Gizlang-Q4 es una cuantización de 4 bits del modelo multimodal Qwen3.5-9B de Qwen, empaquetada en el formato propietario gizstack por el autor gizai. El modelo base combina 24 capas de atención lineal Gated DeltaNet con 8 capas de atención completa, una cabeza de predicción multi-token (MTP) para decodificación especulativa y una torre de visión nativa, lo que permite procesar entradas de imagen y texto.

La relevancia de esta versión radica en que reduce el checkpoint BF16 original de unos 19 GB a un paquete de 7,43 GB (2,6× de compresión) mediante cuantización Q4 con codebooks y Hadamard, más una cabeza LM de 6 bits, de modo que pesos y caché KV de 4 bits (hasta 122,5K posiciones) caben en una GPU de consumo de 8 GB. El paquete incluye decodificación especulativa MTP integrada y se sirve mediante el motor `@giz/llm` de GizStack con APIs compatibles con OpenAI, Anthropic y MCP.

Es importante señalar que no se trata de un checkpoint estándar NVFP4, FP8 ni GGUF: vLLM, Transformers y llama.cpp no pueden cargarlo, y el motor de inferencia es un binario cerrado gratuito bajo la GizStack Inference Free License, aunque el compilador, runtime y CLI son de código abierto (Apache-2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: 24 capas Gated DeltaNet (atención lineal) + 8 capas de atención completa + 1 capa MTP; torre de visión nativa (Qwen3_5ForConditionalGeneration) |
| Parametros totales | 5.425.826.960 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens configurable; 122.500 posiciones de caché KV en 4 bits dentro de 8 GB de VRAM |
| Tipos de cuantizacion | Q4 con codebook y Hadamard en lineales, cabeza LM en 6 bits, caché KV de 4 bits (opción `--kv 2` de 2 bits disponible) |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | gizstack (ramas por formato, p. ej. `cb4`); safetensors de 6,51 GB (`model.safetensors`) + 912 MB (`visual.safetensors`); no compatible con GGUF, NVFP4 ni FP8 estándar |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-9B emplea una arquitectura híbrida de 32 capas: 24 capas de Gated DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste de contexto largo, y 8 capas de atención completa estándar. Incluye además una cabeza Multi-Token Prediction (MTP) para decodificación especulativa y una torre de visión que habilita el pipeline image-text-to-text.

Esta versión Gizlang-Q4 no reentrena el modelo: es una conversión del checkpoint BF16 de Qwen/Qwen3.5-9B a formato gizstack con cuantización de 4 bits mediante codebooks y transformadas de Hadamard en las capas lineales, cabeza LM en 6 bits y pesos de embeddings y visión organizados en niveles. El paquete pesa 7,43 GB en el repositorio (6,51 GB de lineales GPU-residentes más 912 MB de visión). No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO en el modelo original.

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imagen y texto (pipeline image-text-to-text) con torre de visión nativa; soporte de entradas de vídeo añadido en la versión v0.2.2.
- Generación de código y matemáticas (capacidades heredadas del modelo base; sin benchmarks publicados en la información disponible).
- Tool calling / function calling, con reporte de capacidades vía `/v1/models` (`vision`, `video`, `tool_calling`, `reasoning`).
- Soporte de agentes mediante MCP (Model Context Protocol) y APIs compatibles con OpenAI y Anthropic.
- Decodificación especulativa MTP integrada (hasta 3,8× de aceleración según el autor).
- Capacidades multilingües en inglés, chino, coreano, japonés y otros idiomas.
- Modo de razonamiento (etiquetas think) reportado en las capacidades del servidor.
- Inferencia en CPU y GPU; caché KV cuantizada de 2 y 4 bits; `--script-guard` para bloquear fugas entre escrituras.

## Casos de uso
- Asistente multimodal local en portátil con GPU de 8 GB: el paquete cabe completo en VRAM (4,4 GB de lineales más caché KV de 4 bits) y permite conversaciones con imágenes sin conexión a la nube, con latencia de ~193 tok/s en RTX 4060 Laptop.
- Atención al cliente automatizada: la ventana de hasta 131.072 tokens y 122,5K posiciones de caché KV permiten gestionar conversaciones multi-turno con historial extenso y adjuntos de imagen.
- Agentes con tool calling en pipelines MCP: la compatibilidad con OpenAI, Anthropic y MCP permite integrar el modelo como backend de agentes que invocan herramientas externas en flujos multi-paso.
- Análisis de documentos con imágenes: al soportar image-text-to-text, se puede usar para extraer información de capturas, gráficos o documentos escaneados combinados con texto.
- Generación de código asistida en local: el modelo puede servir como copiloto en entornos sin acceso a internet, con decodificación especulativa MTP para reducir latencia en prompts de código.
- Procesamiento de vídeo en flujos de inspección o monitorización: el soporte de entradas de vídeo (v0.2.2) permite analizar secuencias en aplicaciones de vigilancia o control de calidad, con cancelación instantánea de conexiones.
- Despliegue en hardware AMD (Strix Halo) o Apple Silicon: el motor soporta ROCm/HIP y Metal, con ~48 tok/s en Radeon 8060S y contexto completo en memoria unificada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de rendimiento de inferencia:

| Hardware | Configuración | Decodificación (1 stream) | Multi-stream / Prefill | Capacidad KV |
|---|---|---|---|---|
| RTX 4060 Laptop (8 GB, sm_89) | `--slots 4 --context 65536 --kv 4` | ~193 tok/s (MTP 56% aceptación; 51 tok/s sin draft) | 359 tok/s (c2); 1.532 tok/s (prefill 1K) | 118K–122,5K posiciones (1,47 GB VRAM libre) |
| AMD Radeon 8060S (Strix Halo, gfx1151) | `--slots 4 --context 32768 --kv 4` | ~48 tok/s (greedy) | 886–895 tok/s (prefill 1K) | Contexto completo en UMA |

Nota metodológica del autor: las formas de tensor son idénticas a las de Ornith-1.5-9B-Gizlang-Q4 (24 capas DeltaNet + 8 de atención + 1 MTP), por lo que los tiempos de prefill y paso son equivalentes; los tok/s efectivos con MTP varían según la tasa de aceptación por dominio.

## Requisitos de hardware
- VRAM estimada: 4,4 GB de lineales GPU-residentes más embeddings y visión en niveles; el paquete completo ocupa 7,43 GB en disco y cabe en 8 GB de VRAM con 1,47 GB libres para caché KV de 4 bits.
- GPU recomendadas: RTX 4060 Laptop, RTX 3060 Ti, RTX 4070 Laptop (8 GB); para mayor concurrencia y caché KV de 8 bits, GPUs de 12–24 GB o superiores.
- GPU de consumo: sí, cabe en GPUs consumer de 8 GB; también soporta AMD ROCm/HIP (Radeon 8060S) y Apple Silicon (Metal).
- Opciones de despliegue: exclusivamente el motor `@giz/llm` de GizStack mediante `giz serve` (instalación vía `npm install -g @gizai/cli` o binario directo). No es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~193 tok/s en RTX 4060 Laptop con MTP (56% de aceptación) frente a 51 tok/s sin draft; prefill de 1K a 1.532 tok/s; ~48 tok/s en Radeon 8060S; prefill de 886–895 tok/s en esa misma GPU.
- Requisitos de sistema: sin Python, PyTorch ni CUDA toolkit; binario compilado único con plugins firmados; soporte de Linux, macOS y Windows.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Gizlang-Q4 (este) | 5,43B (Q4) | Hasta 131K; 122,5K KV en 8 GB | ~193 tok/s en RTX 4060 Laptop (MTP) | Apache-2.0 (pesos); motor cerrado | Solo GizStack (`giz serve`) |
| Qwen/Qwen3.5-9B (BF16 original) | ~9B (BF16, ~19 GB) | No disponible en la información | No disponible | Apache-2.0 | Hugging Face; carga en vLLM/Transformers |
| Ornith-1.5-9B-Gizlang-Q4 | Misma forma de tensor (24 DeltaNet + 8 atención + 1 MTP) | 122,5K KV en 8 GB (según nota del autor) | Idéntico en prefill y paso; MTP variable | No disponible en la información | GizStack |

No se dispone de datos de benchmarks comparativos ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al heredar el modelo base, es previsible que arrastre los sesgos de Qwen3.5-9B.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento o visión sin verificación.
- Limitaciones de contexto e idioma: los idiomas declarados son en, zh, ko, ja y multilingual; el rendimiento en castellano no está verificado. La ventana máxima práctica depende de la VRAM disponible (118K–122,5K posiciones en 8 GB con KV de 4 bits).
- Restricciones de licencia: los pesos son Apache-2.0, pero el motor de inferencia `@giz/llm` es un binario cerrado gratuito bajo la GizStack Inference Free License; el uso comercial del motor está sujeto a esa licencia, no a Apache-2.0.
- Caveat de portabilidad: el formato gizstack no es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI; el despliegue queda atado al ecosistema GizStack.
- Caveat de cuantización: la cuantización Q4 con codebooks y Hadamard puede degradar la precisión respecto al BF16 original; no se publican evaluaciones de calidad que lo cuantifiquen.
- Métricas del autor: los tok/s y la aceleración de 3,8× provienen de mediciones del propio autor y no han sido verificadas de forma independiente.
- Repositorio con 166 descargas y 0 likes en el momento de la consulta; comunidad reducida y poca validación externa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/gizai/Qwen3.5-9B-Gizlang-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Rama de formato cb4: https://huggingface.co/gizai/Qwen3.5-9B-Gizlang-Q4/tree/cb4
- Documentación de formatos GizStack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia del motor de inferencia: https://gizstack.com/license#gizstack-inference
- Repositorio gizlang: https://github.com/gizai/gizlang
- Changelog: https://gizstack.com/changelog
- GizBench: https://bench.gizstack.com
- Modelo MoE relacionado: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Plataforma giz.ai: https://giz.ai
