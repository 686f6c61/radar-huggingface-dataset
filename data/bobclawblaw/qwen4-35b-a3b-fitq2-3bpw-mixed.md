# BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-mixed

## Resumen

Qwen4-35B-A3B-FITQ2-3bpw-mixed es una cuantización de precisión mixta del modelo oficial Qwen/Qwen4-35B-A3B, publicada por el usuario BobClawblaw el 22 de diciembre de 2026. El checkpoint está diseñado para servir de forma nativa en TensorFold, tanto sobre Apple Silicon con Metal 4 NAX como sobre GPUs NVIDIA CUDA (sm_80 a sm_120, incluida la RTX 5090). Se trata de un modelo MoE multimodal (image-text-to-text) con 26.109.671.979 parámetros de peso según los metadatos del Hub y un total de 35B-A3B en el modelo base, orientado a razonamiento, código, matemáticas, agentes y visión con think mode.

La particularidad de este checkpoint es el esquema de cuantización FITQ 2.0 (versión 2.0-dev), que aplica 3.00 bits por peso efectivos a los expertos enrutados mediante cinco códigos de precisión mixta (fq2 a fq4) asignados con asignación Hessiana, mientras mantiene las proyecciones densas y lm_head en fq6 (6.00 bpw) y componentes críticos como normas, routers, embeddings, cabezal MTP y torre de visión en BF16. El resultado es un checkpoint de 55.05 GiB en disco que reduce los pesos activos residentes en GPU a 13.72 GiB en modo texto, frente a los 59.1 GB del repositorio completo.

La relevancia inmediata es práctica: permite ejecutar un modelo MoE de 35B con activaciones de 3B en GPUs de 32 GB como la RTX 5090 (19.2 GiB de VRAM con KV BF16 a 64K y visión) y en Apple Silicon con decenas de miles de tokens por segundo en prefill y más de 200 tok/s en decodificación en la RTX 5090.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), 256 expertos enrutados (top-8 activos), experto compartido, hyper-connections, cabezal MTP BF16, torre de visión Qwen-VL de 27 capas y Per-Layer Embeddings (PLE) mmap en host |
| Parámetros totales | 26.109.671.979 en pesos del Hub; el modelo base se denomina 35B-A3B |
| Parámetros activos | Aproximadamente 3B (según la denominación A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada; los benchmarks se ejecutaron con KV BF16 a 64K |
| Tipos de cuantización | FITQ 2.0 (2.0-dev): retícula de 16 códigos (fq1 a fq8), tiles Hadamard 16x16, escalas FP32 por fila, a8_block_size = 128. Expertos enrutados en precisión mixta fq2, fq2p5, fq3, fq3p5 y fq4 (3.00 bpw efectivos); proyecciones densas y lm_head en fq6 (6.00 bpw); componentes críticos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards + manifest), 55.05 GiB en disco (59.112.707.853 bytes en shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida de 40 capas que combina 30 capas de Gated DeltaNet (atención lineal de estado recurrente) con 10 capas de Qwen Sparse Attention de atención completa. Incluye 256 expertos enrutados con top-8 activo, un experto compartido, hyper-connections, un cabezal MTP en BF16, una torre de visión Qwen-VL de 27 capas y Per-Layer Embeddings (PLE) que se cargan mediante mmap desde host.

La cuantización FITQ 2.0 se construyó con búsqueda LDLQ en GPU Metal native (keep = 128) sobre Hessianos BF16 de streaming causal SDPA, con 64 x 512 = 32.768 tokens de calibración multi-dominio y encogimiento Empirical Bayes. Los 20.480 tensores de expertos enrutados se asignaron a cinco códigos de precisión: fq2 (361 tensores), fq2p5 (3.474), fq3 (10.567), fq3p5 (5.126) y fq4 (952). No se menciona información sobre datos de entrenamiento, penalizaciones RLHF/DPO ni innovaciones de decoding especulativo nativas en el modelo base: el checkpoint se documenta como "undrafted".

## Capacidades

- Generación de texto y razonamiento con think mode (etiquetas think), con cero fugas verificadas en las pruebas de logic gate.
- Resolución de problemas matemáticos: 98,0% en GSM8K-50 en ambas plataformas.
- Soporte de tool calling y function calling: 5/5 PASS en ambas plataformas.
- Soporte de agentes multi-paso: Hermes Agentic con 12K de sistema y 4 saltos aprobado con 4/4 módulos.
- Salida estructurada: 18/18 PASS en ambas plataformas.
- Capacidades de visión: pipeline image-text-to-text con torre Qwen-VL de 27 capas, 6/6 (100%) en pruebas de visión.
- Conocimiento y razonamiento general: MMLU-57 con 49/57 (86,0%) en M5 Ultra y 50/57 (87,7%) en RTX 5090.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Inferencia nativa en TensorFold sobre Apple Silicon Metal 4 NAX y NVIDIA CUDA (sm_80 a sm_120), con precarga en mmap del host de los PLE.

## Casos de uso

- Atención al cliente automatizada multi-turno: el modelo puede gestionar conversaciones con contexto largo (pruebas verificadas a 35K tokens) gracias a la ventana de KV BF16 a 64K y al bajo coste de los pesos activos en GPU, lo que permite mantener sesiones largas con 19.2 GiB de VRAM en RTX 5090.
- Generación de código en producción: soporta tool calling y function calling (5/5 PASS), por lo que puede integrarse en pipelines de CI/CD para revisión, generación de parches o llamadas a herramientas de build/test.
- Agentes automatizados multi-salto: Hermes Agentic de 4 saltos con 12K de sistema se supera en 3,4 s en RTX 5090, lo que lo hace adecuado para orquestadores de agentes con tool use y salidas estructuradas.
- Razonamiento matemático y resolución de problemas: con GSM8K-50 al 98,0%, es apto para asistentes de cálculo, tutorización matemática o validación de razonamientos en pipelines internos.
- Procesamiento de documentos con visión: la torre Qwen-VL está incluida en el caché de 19.2 GiB con KV a 64K, por lo que puede realizar OCR, extracción de información de facturas, descripción de imágenes y QA visual en entornos con GPU de 32 GB.
- Sustitución de modelos densos de 30-40B en servidores Apple Silicon: con 13,72 GiB de pesos activos y 7.113 tok/s en prefill a 35K, encaja en Macs con memoria unificada grande (M5 Ultra, 256 GB) para servir en local con baja latencia.
- Despliegue de bajo coste en RTX 5090: 234,1 tok/s en decodificación y 13,3K-16,0K tok/s en prefill permiten servir un MoE de 35B en una sola GPU de consumo para prototipado y producción interna.

## Benchmarks y rendimiento

Los siguientes datos provienen de la "recipe-harness logic gate qualification" del autor (64K BF16 KV, --vision --thinking) sobre TensorFold feat/fitq2-full-stack @ 30e0724896:

| Prueba | Apple M5 Ultra (Metal 4 NAX) | NVIDIA RTX 5090 (CUDA) |
|---|---|---|
| Logic (thinking off) | 10/10 (100%) @ 94,4 tok/s wall | 10/10 (100%) @ 218,8 tok/s wall |
| Logic (thinking on) | 10/10 (100%) @ 86,9 tok/s wall, 0 leaks | 10/10 (100%) @ 215,5 tok/s wall, 0 leaks |
| MMLU-57 (1/subject, seed 2026) | 49/57 (86,0%) @ 79,2 tok/s | 50/57 (87,7%) @ 213,1 tok/s |
| GSM8K-50 | 49/50 (98,0%) @ 85,0 tok/s | 49/50 (98,0%) @ 215,8 tok/s |
| Cold prefill (4,4K / 17,5K / 35K) | 6.737 / 7.033 / 7.113 tok/s | 13.291 / 14.345 / 13.391 tok/s |
| Hermes Agentic (12K sys, 4 hops) | PASS (4/4 módulos, 23,5K pico, 9,9 s) | PASS (4/4 módulos, 23,5K pico, 3,4 s) |
| Structured Output | 18/18 PASS | 18/18 PASS |
| Tool Calling | 5/5 PASS | 5/5 PASS |
| Vision | 6/6 (100%) @ 54,0 tok/s | 6/6 (100%) @ 157,2 tok/s |

Fidelidad de logits frente a la referencia BF16 (evaluación en M5 Ultra sobre multi_2048, wiki_2048, code_1024 y gsm8k_1024):

| Modelo | Avg KL | Avg Top-1 | Avg Top-5 | Avg dPPL |
|---|---|---|---|---|
| BF16 Reference (causal streaming) | 0,00000 | 100,00% | 100,00% | 0,0000 |
| FITQ 2.0 4.0 bpw | 0,03242 | 95,21% | 99,77% | -0,0095 |
| FITQ 2.0 3.0 bpw mixed (este repo) | 0,06385 | 92,96% | 99,66% | +0,0241 |

## Requisitos de hardware

- Pesos activos en GPU: 13,72 GiB en modo texto (medido en Apple M5 Ultra con Metal 4 NAX); 19,2 GiB de VRAM en RTX 5090 con KV BF16 a 64K y torre de visión cargada.
- Almacenamiento: 55,05 GiB en disco (16 shards safetensors + manifest), de los cuales 38,15 GiB son Per-Layer Embeddings BF16 cargados por mmap desde host.
- GPU recomendadas: NVIDIA RTX 5090 (Blackwell, 32 GB) verificada; se soportan CUDA sm_80 a sm_120, por lo que es compatible con A100, H100 y otras GPUs de esa familia, aunque no se han publicado mediciones específicas en ellas.
- Apple Silicon: ejecutado en M5 Ultra (256 GB) con Metal 4 NAX; el requisito real es memoria unificada suficiente para los 38,15 GiB de PLE mmap y los 13,72 GiB de pesos activos en GPU.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con KV a 64K y visión; en GPUs de menos de 32 GB el margen se reduce, y no se han facilitado datos para 24 GB o menos.
- Motores de despliegue: TensorFold (rama feat/fitq2-full-stack, commit 30e0724896), con backends Metal 4 NAX y CUDA A8 + M=1 Graph. No se han documentado otros runtimes (vLLM, llama.cpp, Ollama, TGI) para este formato FITQ 2.0.
- Latencia y throughput medidos: M5 Ultra a 103,7 tok/s (decodificación greedy) y 6.737-7.113 tok/s en cold prefill (4,4K-35K); RTX 5090 a 234,1 tok/s (decodificación greedy) y 13,3K-16,0K tok/s en cold prefill. En visión: 54,0 tok/s en M5 Ultra y 157,2 tok/s en RTX 5090.

## Comparativa con modelos similares

| Modelo | Formato y cuantización | Parámetros | Contexto | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-mixed (este) | FITQ 2.0 mixed, 3,00 bpw expertos + fq6 denso (55,05 GiB en disco) | 26,1B en pesos del Hub (base 35B-A3B) | No disponible; tests a 64K KV BF16 | Apache 2.0 | MMLU-57 86,0-87,7%; GSM8K-50 98,0%; 218,8-94,4 tok/s wall (logic) |
| BobClawblaw/Qwen4-35B-A3B-FITQ2-4bpw | FITQ 2.0 a 4,0 bpw | Mismo modelo base | No disponible; mismo harness | Apache 2.0 | KL media 0,03242; Top-1 95,21% frente a 92,96% del 3 bpw |
| BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2 | EXL3 a 4 bpw | Mismo modelo base | No disponible | Apache 2.0 | No disponible en la información proporcionada |
| Qwen/Qwen4-35B-A3B (base) | BF16 | 35B-A3B | No disponible | Apache 2.0 | Referencia de logits con KL 0 y Top-1 100% en el harness del autor |

La comparación entre los tres checkpoints cuantizados del mismo autor muestra el compromiso: el 3 bpw reduce el tamaño en disco a 55,05 GiB y mantiene GSM8K al 98,0%, pero cae aproximadamente 2,3 puntos porcentuales en Top-1 de logits frente al 4 bpw (92,96% vs 95,21%) y duplica la KL media (0,06385 vs 0,03242). No hay datos del checkpoint EXL3-4bpw-v2 más allá de su enlace.

## Limitaciones y advertencias

- El checkpoint es una cuantización de precisión mixta con pérdida: frente al BF16 de referencia se observa una caída de 7,04 puntos en Top-1 medio (92,96% vs 100%) y una KL media de 0,06385, lo que puede traducirse en divergencias en tareas sensibles a tokens de baja probabilidad.
- Los datos lingüísticos no están disponibles; no se puede confirmar el multilingüismo del modelo base a partir de la información proporcionada.
- No se documenta la longitud de contexto oficial del modelo base en la información proporcionada; las pruebas están limitadas a 64K con KV BF16.
- El formato FITQ 2.0 (2.0-dev) solo se ha verificado en TensorFold (rama feat/fitq2-full-stack), con backends Metal 4 NAX y CUDA A8. No hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad a producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B y del formato FITQ 2.0 (2.0-dev), que puede no estar estabilizado.
- La carga de los PLE (38,15 GiB) se hace por mmap desde host, por lo que entornos con poca memoria del sistema pueden sufrir latencias impredecibles aunque la VRAM sea suficiente.
- El tamaño en disco (55,05 GiB) es mayor que lo que sugiere el bpw efectivo de 3 bits, porque una fracción importante son embeddings BF16 mmap; no confundir con un checkpoint de 3 bpw puro en todos los tensores.
- El checkpoint se ha validado principalmente con decodificación greedy y sin draft/speculative decoding; no hay datos sobre muestreo estocástico ni sobre rendimiento con batch > 1.
- Riesgo de alucinación no cuantificado en la documentación; los benchmarks del autor (logic gate, MMLU-57 y GSM8K-50) son conjuntos pequeños (50-57 ítems) y no sustituyen una evaluación exhaustiva.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-mixed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint hermano FITQ2-4bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-4bpw
- Checkpoint hermano EXL3-4bpw-v2: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2
- Rama TensorFold feat/fitq2-full-stack: https://github.com/cantkow/TensorFold/tree/feat/fitq2-full-stack
- Dashboard M5 Ultra (run 20261223-004130-logic): https://recipes.c21r.com/target/qwen4-35b-a3b-fitq2-3bpw-mixed-m5/20261223-004130-logic/
- Logic traces M5 Ultra: https://recipes.c21r.com/logic/qwen4-35b-a3b-fitq2-3bpw-mixed-m5/
- Dashboard RTX 5090 (run 20261223-004902-logic): https://recipes.c21r.com/target/qwen4-35b-a3b-fitq2-3bpw-mixed-5090/20261223-004902-logic/
- Logic traces RTX 5090: https://recipes.c21r.com/logic/qwen4-35b-a3b-fitq2-3bpw-mixed-5090/
