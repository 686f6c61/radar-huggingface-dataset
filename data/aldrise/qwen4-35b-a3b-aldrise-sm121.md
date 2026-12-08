# ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121

## Resumen

Qwen4-35B-A3B-ALDRISE-SM121 es una distribución de pesos cuantizados y un drafter especulativo específicamente empaquetados para el motor de inferencia propietario ALDRISE Engine V5.8.5, sobre el modelo base Qwen/Qwen4-35B-A3B. Lo desarrolla ALDRISE (Aldridge Research in Intelligent Systems Engineering) y no se trata de un fine-tune de pesos en el sentido clásico, sino de una conversión del modelo base a formatos binarios propios del motor (trellises QTIP, LUTs Lloyd-Max, block-diffusion drafter) para ejecutarse en hardware Blackwell (sm_121a/sm_120a), incluyendo una única NVIDIA DGX Spark (GB10).

El modelo base es un MoE de 35B parámetros totales con 3B activos y contexto nativo de 1.048.576 tokens, según los tags del repositorio. La distribución ocupa 32,3 GB en disco (30,5 GiB), con 28,86 GiB residentes en pesos y 39,10 GiB de RAM activa a plena capacidad de 1M de contexto, e incorpora decodificación especulativa con verificación matemáticamente exacta respecto a la distribución cuantizada objetivo.

Su relevancia radica en que demuestra inferencia de un MoE de 35B con contexto de 1M a velocidades de cientos a miles de tokens por segundo en un único dispositivo de consumo profesional (DGX Spark), algo que normalmente requiere múltiples GPUs de datacenter. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); incluye capas Attn y GDN, 81 Hyper-Connections, 40 capas con 256 expertos enrutados y 40 expertos compartidos |
| Parámetros totales | 35B (modelo base) |
| Parámetros activos | 3B (modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M) nativo |
| Tipos de cuantización | MoE trellises QTIP Hadamard-64 a 3,25 bpp (3,42 bpp en gate_up_proj, 2,91 bpp en down_proj); PLE en 4-bit Block-32 Gaussian Lloyd-Max LUT + escalas FP8; drafter en 3-bit Hadamard-32; spine denso en BF16 cuantizado a FP8 8-bit en el arranque |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios propios de ALDRISE Engine (.bin, trellises QTIP), safetensors en el repo, directorios dspark16_v3_q3 y base_dense_bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 40 capas, 256 expertos enrutados por capa más 40 expertos compartidos, con atención estándar (Attn) combinada con capas GDN (probablemente Gated DeltaNet u operador de estado recurrente similar), 81 Hyper-Connections y una tabla de Per-Layer Embedding (PLE) de 20B parámetros. El contexto nativo es de 1.048.576 tokens. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

La contribución de ALDRISE es de compresión y despliegue, no de entrenamiento: convierte los pesos a trellises QTIP (Quantization with Trellises and Incoherence Processing) con transformadas de Hadamard, cuantiza la tabla PLE a 4 bits con cuantización vectorial Lloyd-Max gaussiana por bloques de 32, y añade un drafter de difusión por bloques (Q4-DSpark-16 con WideEngram-56) de 3 bits para decodificación especulativa. La verificación especulativa es exacta (0-TV, divergencia de variación total nula) respecto a la distribución cuantizada objetivo, lo que significa que el muestreo no se desvía del modelo cuantizado. La fidelidad de la cuantización se evalúa sobre suites ejecutables de código y razonamiento en lugar de sobre perplejidad.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modo de razonamiento de alta intensidad ("2-Phase" en los benchmarks de AIME y GPQA).
- Generación de código en Python, C++20, JavaScript y SQL, evaluada con ejecución real de tests (HumanEval, MBPP, EvalPlus).
- Razonamiento matemático de competición (AIME 2025) y STEM de nivel graduado (GPQA-Diamond).
- Contexto largo nativo de 1M de tokens con direccionamiento verbatim verificado (recuperación de passcodes en la ventana completa).
- Edición de repositorios y refactorización de ficheros de 2K a 16K tokens con el modo Dual-SAM v2.1.
- Decodificación multi-stream: hasta 64 flujos concurrentes con estado y muestreo independientes por flujo.
- Decodificación especulativa integrada con verificación exacta respecto a la distribución cuantizada.
- Soporte de tool calling, function calling y comportamiento agéntico: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción sobre hardware local: con 445,4 tok/s en HumanEval+ y 93,9% de pass@1, el modelo puede alimentar asistentes de código o pipelines de CI/CD que generen y validen tests en un único DGX Spark, sin depender de APIs externas.
- Refactorización masiva de repositorios: el modo Dual-SAM v2.1 alcanza 1.539–1.846 tok/s en ediciones de ficheros de 2K–16K tokens con alta superposición de contexto, adecuado para herramientas que reescriben código existente manteniendo coherencia con el original.
- Análisis de bases de código completas: el contexto de 1M tokens permite cargar repositorios enteros o documentación extensa y hacer preguntas de recuperación verbatim, verificado con passcodes en la ventana completa.
- Servicio de inferencia multi-tenant en un solo nodo: con 64 flujos concurrentes a 1.895,6 tok/s de decodificación, un único Spark puede atender a decenas de usuarios simultáneos con estado aislado por flujo.
- Razonamiento matemático y científico asistido: con 80,0% en AIME 2025 y 75,3% en GPQA-Diamond en modo de dos fases, sirve para tutoría, verificación de derivaciones o generación de problemas con solución comprobada.
- Evaluación y benchmarking de modelos en hardware de borde: al ser una distribución autónoma con QuickGate de 8 puertas y validación en ~34 segundos, es útil para laboratorios que comparan fidelidad de cuantización sobre suites ejecutables.
- Prototipado de agentes con contexto largo: la combinación de 1M de contexto y decodificación rápida permite mantener historiales de conversación y trazas de herramientas extensas sin truncar, aunque el soporte explícito de tool calling no está documentado.

## Benchmarks y rendimiento

Resultados publicados por el autor en una única NVIDIA DGX Spark (GB10, TP=1), con verificación 0-TV respecto al objetivo cuantizado:

| Carga y benchmark | Resultado (pass@1) | Throughput (1x Spark) |
|---|---|---|
| HumanEval (164 tareas, T=0, tope 2K) | 93,9% (154/164) | 445,4 tok/s E2E |
| EvalPlus HumanEval+ (164 tareas) | 87,8% (144/164) | 445,4 tok/s E2E |
| MBPP (378 tareas, T=0, tope 2K) | 88,4% (334/378) | 194,2 tok/s E2E |
| EvalPlus MBPP+ (378 tareas) | 75,9% (287/378) | 194,2 tok/s E2E |
| AIME 2025 (30 tareas, 2 fases, tope 28K) | 80,0% (24/30) | 247,5 tok/s E2E |
| GPQA-Diamond (198 tareas, 2 fases, tope 12K) | 75,3% (149/198) | 178,7 tok/s E2E |
| Suite propia 81 tareas Python/C++20/SQL (media de 2 semillas) | 72,8% (vs. 65,4% del BF16 denso de 41,7 GiB) | 280–299 tok/s E2E |
| 37 tareas Python/C++20/JS sin solapamiento | 100% de paso estructural (Q4-DSpark-16) | 309,4 tok/s (327,2 en C++20) |
| Refactorización de repositorio (2K–16K, Dual-SAM v2.1, T=0,60) | 0-TV exacto respecto al objetivo cuantizado | 1.539,1–1.845,7 tok/s |
| Contexto completo de 1M tokens | Verificación verbatim de passcode | 2.803,8 tok/s prefill / 122,2 tok/s decode |
| 64 flujos concurrentes (MAX_BATCH=64) | Estado y muestreo independientes | 1.895,6 tok/s decode (1.433,7 E2E) |

No se han publicado comparaciones con modelos de referencia en la información disponible; los únicos datos comparativos son internos (frente al mismo modelo en BF16 denso).

## Requisitos de hardware

- VRAM/RAM: 28,86 GiB de pesos residentes; 39,10 GiB de RAM activa total a plena capacidad de 1M de contexto (10,18 GiB de KV FP8 + índice QSA NVFP4 y 0,06 GiB de estado recurrente GDN en FP32).
- GPU objetivo: NVIDIA DGX Spark (GB10, sm_121a) o GPUs Blackwell (sm_120a). El formato binario es específico de estas arquitecturas.
- Memoria del sistema: en un DGX Spark de 128 GB quedan ~88 GiB libres a contexto completo. No se documenta el comportamiento en GPUs consumer con menos memoria unificada.
- Cabe en GPU consumer: no confirmado; el requisito de 39,10 GiB de RAM activa excede la VRAM de la mayoría de GPUs consumer actuales, aunque la arquitectura de memoria unificada del Spark lo hace viable en ese dispositivo.
- Opciones de despliegue: exclusivamente ALDRISE Engine V5.8.5 (scripts setup_and_download.sh y serve_tp1.sh). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que los pesos usan formatos binarios propietarios.
- Latencia y throughput: 445,4 tok/s E2E en generación de código en frío, 1.539–1.846 tok/s en edición con solapamiento, 2.803,8 tok/s de prefill y 122,2 tok/s de decode a 1M de contexto, y 1.895,6 tok/s de decode con 64 flujos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ALDRISE-SM121 | 35B totales / 3B activos | 1M | Apache-2.0 | Pesos en HF, motor propietario | Cuantizado a 3,25 bpp, solo Blackwell |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache-2.0 | Pesos en HF, ecosistema estándar | BF16, requiere mucho más hardware |
| Otras distribuciones cuantizadas del mismo base | 35B totales / 3B activos | 1M | Apache-2.0 | GGUF/AWQ/GPTQ típicamente | No disponibles en la información proporcionada |

No se dispone de datos de benchmarks de terceros para establecer una comparación de rendimiento con alternativas; la única referencia publicada es la comparación interna con el BF16 denso (72,8% vs. 65,4% en la suite propia de 81 tareas).

## Limitaciones y advertencias

- Dependencia total del motor propietario ALDRISE Engine V5.8.5: los pesos no son cargables en vLLM, llama.cpp, Ollama, TGI ni transformers estándar, lo que limita la portabilidad y crea dependencia de un único proveedor.
- Restricción de hardware: los binarios están compilados para sm_121a/sm_120a (Blackwell). No funcionan en GPUs Ampere, Hopper ni en CPU.
- La exactitud especulativa (0-TV) es respecto a la distribución cuantizada, no al modelo BF16 original; la fidelidad frente al original se mide solo de forma indirecta mediante suites ejecutables.
- Riesgo de alucinación: no documentado por el autor; como todo modelo generativo, presente, pero sin tasas publicadas.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingüe.
- Soporte de tool calling, function calling y agentes: no documentado en la model card.
- Los benchmarks son autoinformados por el autor, con protocolos propios (Dual-SAM v2.1, 2-Phase, QuickGate) y sin replicación independiente; deben tomarse con cautela.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Uso comercial: permitido por Apache-2.0, pero sujeto a las condiciones del motor ALDRISE Engine, cuya licencia de uso no se detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor: https://github.com/Aldrise/aldrise-qwen4-spark
- Informe técnico: https://aldrise.com/releases/v5-8-5/
- X / Twitter: https://x.com/AldriseAI
