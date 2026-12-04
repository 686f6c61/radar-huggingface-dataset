# chrisjaustin/Qwen4-35B-A3B-SHI4-GGUF

## Resumen

Qwen4-35B-A3B-SHI4-GGUF es una cuantización especializada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario chrisjaustin. No se trata de un modelo nuevo, sino de un checkpoint GGUF reempaquetado con los formatos propietarios de cuantización "Shifter" (SHI4-G8 y SQ6-G8A1S1) para su uso exclusivo con el motor de inferencia shifter-780m, orientado a GPUs integradas AMD RDNA3 (Radeon 780M, gfx1103) mediante Vulkan puro.

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas que combina GDN-sigmoid (Gated Delta Network) con atención block-sparse QSA Lightning Indexer, cuatro flujos de Hyper-Connections, una tabla PLE (Per-Layer N-gram Embedding) de n-gramas en la capa 1 y un drafter MTP integrado para decodificación especulativa. Es un modelo MoE con 256 expertos, de los cuales 8 están activos, y 35B parámetros totales (A3B indica aproximadamente 3B activos).

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de 35B parámetros en hardware de consumo integrado (iGPU Radeon 780M) con cuantización agresiva a 4.5 bpw más un head de 6 bits, alcanzando velocidades de prefill cercanas a 950 tok/s y decode de hasta 34 tok/s con MTP. Sin embargo, su compatibilidad está estrictamente limitada al runtime shifter-780m y no funciona con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido GDN-sigmoid + QSA block-sparse attention + 4-stream Hyper-Connections + PLE n-gram + MTP drafter |
| Parametros totales | 35B (modelo base) |
| Parametros activos | ~3B (MoE, 256 expertos, 8 activos) |
| Longitud de contexto | 65K (shortlist MTP reportado); contexto nativo del base no disponible |
| Tipos de cuantizacion | SHI4-G8 (4.5 bpw, expertos enrutados), SQ6-G8A1S1 (6-bit head), int8-channel (densos), BF16/F32 (routers, norms, convs) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formatos Shifter personalizados; no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B, desarrollado por el equipo Qwen, presenta una arquitectura de 40 capas que integra Gated Delta Networks con activación sigmoide, atención block-sparse mediante QSA Lightning Indexer (top-512), cuatro flujos de Hyper-Connections y una tabla PLE de n-gramas de 160M filas en la capa 1. Incluye además un drafter MTP (Multi-Token Prediction) integrado en mtp.layers.0 para decodificación especulativa sin pérdida.

Esta versión cuantizada fue convertida desde los shards BF16 de unsloth/Qwen4-35B-A3B-GGUF. Los expertos enrutados (256 por capa, 8 activos, en 40 capas más mtp.layers.0) se cuantizan con Shifter SHI4-G8 usando rotación Hadamard normalizada H512 (4.5 bpw: 4 bits core más 0.5 bits de corrección dispersa). El head de salida LM usa SQ6-G8A1S1 con rotación H512 (397.3 MB, error relativo 0.0212; perplejidad WikiText-2 de 5.5749 frente a 5.5209 con head INT8). Las proyecciones densas (GDN, atención QSA, experto compartido, Hyper-Connections, PLE key/value, embedding de tokens) se cuantizan a int8-channel (INT8 por canal de salida más escala BF16 por fila), mientras que routers, GDN a/b, QSA indexer qk_proj, norms y convs permanecen en BF16/F32.

Las puertas de verificación reportadas incluyen oráculo Float64 con cos = 0.9984, KL = 6.84e-03 y coincidencia exacta de argmax; check-decode con KL = 1.95e-06 a 4K; check-verify con 100% de coincidencia argmax para T=2..5; y determinismo bit-exacto (max_abs = 0.0) a 1K, 4K y 8K. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno gracias a la arquitectura del modelo base Qwen4.
- Razonamiento con modo thinking configurable (enable_thinking en la API OpenAI-compatible del runtime).
- Decodificación especulativa sin pérdida mediante el drafter MTP integrado (K=3, hasta 66.7% de aceptación).
- Capacidades de código y matemáticas heredadas del modelo base (no verificadas en esta ficha).
- Gestión de contexto largo: ventana reportada de 65K con shortlist MTP.
- Servidor compatible con la API de OpenAI (endpoint /v1/chat/completions) a través de shifter-780m.
- Soporte de plantilla de chat embebida y tokenizer incluido en el GGUF.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en iGPU AMD RDNA3: el modelo está diseñado específicamente para ejecutarse en Radeon 780M (gfx1103) con Vulkan puro, permitiendo desplegar un modelo de 35B en un portátil o mini-PC sin GPU dedicada, con ~22.4 GiB residentes en memoria compartida.
- Asistente de código en estación de trabajo: mediante el servidor OpenAI-compatible de shifter-780m, se puede integrar en editores o pipelines locales para autocompletado y generación de funciones, aprovechando el modo thinking desactivable para respuestas rápidas.
- Procesamiento de documentos largos: con contexto de 65K y prefill de ~940 tok/s en caliente, es adecuado para resumir o extraer información de documentos extensos en hardware integrado.
- Prototipado de agentes conversacionales: la API compatible con OpenAI permite conectar frameworks de agentes existentes sin adaptadores, aunque el soporte de tool calling no está confirmado.
- Investigación en cuantización: sirve como referencia práctica para estudiar formatos Shifter (SHI4, SQ6) y comparar métricas de fidelidad (KL, cos, argmax) frente a cuantizaciones INT8 o BF16.
- Evaluación de decodificación especulativa: el drafter MTP integrado permite medir tasas de aceptación y aceleración en hardware de consumo, útil para investigación en optimización de inferencia.
- Despliegue en entornos con restricciones de VRAM: al usar memoria unificada y tabla engram en SSD, permite ejecutar modelos grandes donde una GPU dedicada no es viable.

## Benchmarks y rendimiento

Rendimiento medido en AMD Radeon 780M, Ryzen 7 8745HS, DDR5-5600, RADV:

| Carga de trabajo | Engram frío (NVMe) | Engram caliente | Notas |
|---|---:|---:|---|
| Prefill, 1.000 tokens | 600–651 tok/s (1.54–1.67 s) | 760 tok/s (1.32 s) | Dense WMMA FA (pos < 2051) |
| Prefill, 4.000 tokens | 799–808 tok/s (4.95–5.01 s) | 935–949 tok/s (4.22–4.28 s) | Grouped masked WMMA QSA + async PLE prefetch |
| Prefill, 8.000 tokens | 807 tok/s (9.91 s) | 940 tok/s (8.52 s) | Escalado lineal más allá de 2K vía top-512 QSA |
| Decode, 1.5K / 4K / 8K (1 tok) | — | 22.1–22.5 tok/s (42.3–43.5 ms) | Gap wall-vs-GPU de 0.40–0.57 ms vía Layer-0 PLE overlap |
| Decode + MTP sin pérdida (K=3), 4K | — | 34.1 tok/s (2.52 tok/rnd, 66.7% aceptación) | --mtp-vocab 65536, 2.80 ms/draft wall (84.4% step-1) |
| Decode + MTP sin pérdida (K=3), 1.5K / 8K | — | 25.1–26.3 / 25.7 tok/s | 1.43–1.57 tok/rnd |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~22.4 GiB residentes en Vulkan con shortlist MTP de 65K, más la tabla engram externa (21.76 GB en Q8_0, o variantes Q5_1 / IQ4_NL / BF16).
- GPU objetivo: AMD Radeon 780M (gfx1103, RDNA3 integrada). No se reporta compatibilidad con otras GPU.
- No cabe en GPUs de consumo con menos de 22 GiB de memoria unificada o dedicada; requiere memoria compartida del sistema en el caso de iGPU.
- Almacenamiento: se recomienda SSD NVMe para la tabla engram externa (impacto significativo en prefill: 600 vs 760 tok/s en 1K).
- Opciones de despliegue: exclusivamente shifter-780m (C++20, glslc, libvulkan). No compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: prefill de 760–949 tok/s en caliente; decode de 22.1–22.5 tok/s sin MTP y hasta 34.1 tok/s con MTP K=3 a 4K.
- Requisitos de compilación: C++20, glslc, libvulkan, numpy, tokenizers, jinja2, huggingface_hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SHI4-GGUF (este) | 35B totales / ~3B activos | 65K (shortlist MTP) | GGUF Shifter (SHI4/SQ6/int8) | Apache 2.0 | shifter-780m (Vulkan) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors BF16 | Apache 2.0 | vLLM, TGI, transformers |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | no disponible | GGUF estándar | Apache 2.0 | llama.cpp y derivados |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de benchmarks estándar que permitan contrastar con alternativas de otros fabricantes. La diferencia clave frente a la versión de unsloth es el formato de cuantización propietario y el runtime específico para RDNA3.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona con llama.cpp estándar ni con otros runtimes convencionales; requiere shifter-780m.
- Hardware objetivo muy específico: diseñado para Radeon 780M (gfx1103); no se reporta funcionamiento en otras GPU AMD, NVIDIA o Intel.
- Dependencia de SSD: la tabla engram externa debe descargarse por separado y su rendimiento depende de la velocidad del almacenamiento (diferencias de hasta 25% en prefill en frío vs caliente).
- Idiomas soportados no documentados en esta ficha; no se puede garantizar calidad multilingüe sin verificación.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta cuantización.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Soporte de tool calling y function calling no confirmado.
- La licencia Apache 2.0 permite uso comercial, pero el formato Shifter y el runtime shifter-780m tienen su propia licencia y condiciones (consultar el repositorio de GitHub).
- Los benchmarks publicados son exclusivamente de rendimiento (throughput/latencia), no de calidad (MMLU, HumanEval, GSM8K), por lo que la degradación de calidad frente al BF16 solo está acotada por métricas de fidelidad (KL, cos, PPL).
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente sin validación comunitaria independiente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/chrisjaustin/Qwen4-35B-A3B-SHI4-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF BF16 de referencia (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Runtime shifter-780m: https://github.com/busterwood/shifter-780m
- Repositorio Shifter (cuantización): https://github.com/yufenghuang/shifter
- Paper Shifter (arXiv:2611.33080): https://arxiv.org/abs/2611.33080
- Perfil del autor de Shifter: https://huggingface.co/hif1000
