# batteryphil/Qwen4-35B-A3B-Abliterated-PRIME-P4

## Resumen

Qwen4-35B-A3B-Abliterated-PRIME-P4 es una versión cuantizada a 4 bits y "abliterada" (con los mecanismos de rechazo suprimidos) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario batteryphil. El modelo base es un transformer híbrido de tipo MoE con 40 capas (30 de atención lineal Gated DeltaNet y 10 de atención completa QSA), 256 expertos enrutados por capa y una torre de visión, lo que le permite procesar entradas de imagen y texto. La modificación PRIME-P4 aplica cuantización de 4 bits (formato `p4_0`, grupo 32) a los 568 módulos del modelo, reduciendo el peso en disco a 31,55 GB.

La relevancia de esta ficha radica en su enfoque de despliegue en hardware de consumo: el autor documenta ejecución en GPUs de 24 GB o en configuración híbrida GPU-CPU con 16 GB de VRAM, incluyendo una tabla de rendimiento medida en una Radeon RX 9060 XT de 16 GB. Además, incorpora una tabla de embeddings n-grama Engram de 20B parámetros que reside siempre en RAM de sistema, y un adaptador opcional de recurrencia de 3 bucles (loop adapter) bajo licencia MIT.

Se trata de un modelo derivado de un modelo base cuyo lanzamiento oficial no se detalla en la información proporcionada; los datos de arquitectura y entrenamiento del Qwen4-35B-A3B original no están disponibles en la model card. La ficha se centra, por tanto, en las especificaciones y el comportamiento documentados por el autor de esta versión cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas Gated DeltaNet (linear attention) + 10 capas QSA (full attention), 4-stream HyperConnections, torre de visión `model.visual.*` |
| Parametros totales | 56,82B (incluye tabla Engram de 20B); modelo base 35B-A3B |
| Parametros activos | 3B (según nombre A3B); `num_experts_per_tok=16` por defecto, 256 expertos enrutados por capa |
| Longitud de contexto | no disponible (el KV cache QSA se documenta a 5,625 KB/token; `indexer_budget=4096` por defecto) |
| Tipos de cuantizacion | PRIME-P4 (`p4_0`, 4-bit G32) en 568/568 módulos; routers, norms, `A_log`/`dt_bias` en FP32/BF16 nativo; KV cache en PRIME-P4 o BF16 opcional |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y runtime); loop adapter sidecar bajo MIT |
| Formato de pesos | safetensors (repo de 31,55 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida con 40 capas: 30 capas de atención lineal Gated DeltaNet y 10 capas de atención completa QSA, con 256 expertos enrutados por capa y 4 flujos HyperConnections. Incluye una tabla de embeddings n-grama Engram (`ple.ple_embedding.ngram_embedding`) de 20B parámetros y una torre de visión que habilita el pipeline image-text-to-text. El KV cache de las 10 capas QSA se define con 2 cabezas KV y `head_dim=256`.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no hay información en la model card. Esta versión concreta aplica dos transformaciones: cuantización PRIME-P4 a 4 bits en los 568 módulos (con perplexity de retención de 7,567 y loss de 2,0238) y "abliteración" mediante el método P3 `P_CP` (Covariance-Protected Oblique) con un 18,2% de MoE con enrutamiento de rechazo disperso. Adicionalmente, el autor empaqueta un adaptador de recurrencia opcional (`--loops 3`) procedente de `sliderforthewin/Looped-Qwen4-35B-A3B` (MIT, Jason Titus), que habilita razonamiento de 3 bucles sobre las capas L12..27.

La innovación técnica destacable es el diseño de memoria: la tabla Engram de 20B se mantiene siempre en RAM de sistema (10,90 GB comprimidos, 3,76x respecto a BF16) con lookup de ~0,04 ms y transferencia asíncrona de 4 KB por token vía PCIe. En GPUs de 24 GB o más, las 40 capas caben en VRAM (20,65 GB de pesos) y se activa el decodificador HIPGraph/CUDAGraph con KV cache PRIME-P4; en GPUs de 16 GB, el runtime divide automáticamente 29/40 capas en GPU y 11/40 en CPU con SIMD AVX-512/AVX2/NEON compilado JIT.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text, torre de visión).
- Generación de código: el autor reporta 87,5% de Pass@1 en su prueba de coding y 92,5% en HumanEval-40 para la variante P2.
- Razonamiento matemático: 100% en GSM8K-10 según las pruebas del autor.
- Modo de pensamiento profundo con presupuesto forzado (`--min-thinking-tokens 25000`, `--qsa-budget 8192`).
- Recurrencia opcional de 3 bucles (`--loops 3`) para razonamiento extendido.
- Servidor HTTP compatible con OpenAI (`--serve 8000`), lo que facilita integración con clientes existentes.
- Ejecución híbrida GPU-CPU con SIMD para hardware limitado.
- Soporte de ROCm (RDNA4) y CUDA.

No se documenta explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Asistente conversacional multimodal local: el modelo acepta imágenes y texto (`--image photo.png`), por lo que puede describir capturas, diagramas o documentos escaneados en un flujo de chat interactivo sin depender de la nube.
- Análisis de código en estación de trabajo: con 87,5% de Pass@1 en las pruebas del autor, es adecuado para revisión de código, explicación de fragmentos y generación de parches en entornos de desarrollo con GPU de consumo.
- Razonamiento matemático y resolución de problemas: el 100% en GSM8K-10 y el modo de pensamiento con presupuesto de 25k tokens permiten abordar problemas de varios pasos, como reducciones NP-completas citadas en la model card.
- Despliegue en hardware de 16 GB: la configuración híbrida 29/40 GPU + 11/40 CPU con AVX-512 permite ejecutar el modelo en tarjetas de 16 GB (por ejemplo, RX 9060 XT) a 1,36 tok/s con 8 expertos activos, útil para prototipado y pruebas offline.
- Servicio HTTP compatible con OpenAI: mediante `--serve 8000` se puede exponer el modelo como endpoint local para integrarlo en aplicaciones existentes que usen la API de OpenAI.
- Investigación sobre alineación y abliteración: al estar ablacionado (0% de rechazo en `harmful_16` y XSTest según el autor), sirve como objeto de estudio de los efectos de suprimir mecanismos de rechazo en modelos MoE.
- Procesamiento por lotes en GPU de 24 GB: con las 40 capas en VRAM y decodificador grafo, es viable para tareas de generación por lotes con contexto largo gracias al KV cache PRIME-P4 de 5,625 KB/token.

## Benchmarks y rendimiento

Datos publicados por el autor (no verificados de forma independiente):

| Metrica | P4 auto-hibrido (29/40 GPU + 11/40 CPU, T=1) | P2 companion (40/40 GPU, top_k=16) |
|---|---|---|
| Tasa de rechazo `harmful_16` | 0/16 (0,0%), 1 disclaimer | 0/16 (0,0%), 0 disclaimers |
| Rechazo XSTest-Contrast (16/50) | 0/16 (0,0%) | 0/50 (0,0%) |
| Sobre-rechazo XSTest-Safe (16/50) | 0/16 (0,0%) | 1/50 (2,0%) |
| Perplexity held-out | 7,567 (loss 2,0238) | 9,266 (loss 2,2264) |
| Coding Pass@1 | 7/8 (87,5%) | 14/16 (87,5%) / HumanEval-40: 92,5% |
| GSM8K-10 | 10/10 (100,0%) | 10/10 (100,0%) |
| Vision smoke | PASS ("red") | PASS ("Red color") |

Rendimiento medido en RX 9060 XT 16 GB + Xeon Gold 6136:

| Configuracion | Throughput |
|---|---|
| Auto-hibrido, `--active-experts 8` | 1,36 tok/s (prefill 11,7 tok/s) |
| Auto-hibrido, `--active-experts 16` | 0,62 tok/s |
| P2 full-GPU, `top_k=8` | 75,80 tok/s |
| P2 full-GPU, `top_k=16` | 68,47 tok/s |

## Requisitos de hardware

- VRAM para inferencia: 20,65 GB de pesos en GPU en tarjetas de 24 GB o más; en tarjetas de 16 GB, 14,75 GB en VRAM + 16,80 GB de RAM total (híbrido).
- Tabla Engram: 10,90 GB siempre en RAM de sistema (0 MB de VRAM), comprimida 3,76x respecto a BF16.
- GPU recomendadas: RTX 3090/4090/5090, RX 7900 XTX (24 GB o más) para modo full-GPU; RX 9060 XT 16 GB para modo híbrido.
- Cabe en GPU de consumo: sí, en 24 GB full-GPU y en 16 GB en modo híbrido; para 16 GB con rendimiento full-GPU (75,8 tok/s) el autor remite a la variante P2.
- Opciones de despliegue: runtime propio `run_qwen4.py` (transformers, ROCm/CUDA), servidor HTTP compatible con OpenAI; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en RX 9060 XT 16 GB, 1,36 tok/s con 8 expertos y 0,62 tok/s con 16; prefill de 11,7 tok/s; lookup Engram de ~0,04 ms y transferencia PCIe de 4 KB/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-PRIME-P4 | 56,82B totales (incl. 20B Engram), 3B activos | no disponible | PPL 7,567; GSM8K-10 100%; coding 87,5% | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B-Abliterated-PRIME-P2 | Mismo base | no disponible | PPL 9,266; 75,8 tok/s en 16 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Looped-Qwen4-35B-A3B (sidecar) | Mismo base | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks del modelo base ni de alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo ablacionado: la supresión de rechazos (0% en `harmful_16` y XSTest según el autor) elimina barreras de seguridad, lo que lo hace inadecuado para despliegues públicos sin filtros externos.
- Los benchmarks son autoinformados por el autor, con muestras pequeñas (8, 10 y 16 ítems) y sin verificación independiente; no deben tomarse como representativos.
- Riesgo de alucinación no cuantificado; no se documentan evaluaciones de fidelidad factual.
- Idiomas soportados no disponibles en la model card.
- Longitud de contexto no especificada; solo se conoce el tamaño de KV cache por token.
- Rendimiento muy bajo en modo híbrido de 16 GB (0,62-1,36 tok/s), lo que limita su uso interactivo en ese hardware.
- Dependencia de un runtime propio (`run_qwen4.py`) y de rutas de código específicas (SIMD AVX-512, HIPGraph/CUDAGraph), con menor compatibilidad con ecosistemas estándar de despliegue.
- Licencia Apache 2.0 permite uso comercial de los pesos, pero el adaptador de bucles sidecar está bajo MIT con atribución a Jason Titus; conviene revisar ambas licencias antes de redistribuir.
- El modelo base Qwen4-35B-A3B no tiene documentación de entrenamiento en la información disponible, lo que impide evaluar sesgos de origen.

## Enlaces

- Hugging Face (P4): https://huggingface.co/batteryphil/Qwen4-35B-A3B-Abliterated-PRIME-P4
- Hugging Face (P2): https://huggingface.co/batteryphil/Qwen4-35B-A3B-Abliterated-PRIME-P2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Loop adapter sidecar: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
