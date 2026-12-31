# buckmazzta/cerebro-models

## Resumen
CerebroCortex-RS (repositorio `buckmazzta/cerebro-models`) es una suite de modelos y pesos neuronales para extraccion de caracteristicas, razonamiento y arquitectura cognitiva, desarrollada por el usuario de Hugging Face buckmazzta como parte del proyecto CerebroCortex-RS. Agrupa codificadores multimodales (texto, audio y series temporales), un "puente" isometrico entre modalidades basado en descomposicion de Stiefel/Procrustes, un centro de lenguaje propio ("Wernicke-1.5M", "Striatum-TRM" y "Broca-32M") y un paquete subcortical de robotica predictiva con "Pulvinar-Slots", "Cerebellum-MeanFlow" y "Purkinje-WM".

La propuesta tecnica es inusual: todos los pesos se empaquetan en `.safetensors` con cuantizacion Q8_0 alineada a 64 bytes y se ejecutan en inferencia pura en Rust mediante `mmap`, sin ONNX Runtime, sin `sqlite-vec` y sin dependencias de Python/PyTorch. Incluye kernels SIMD de CPU (AVX512_VNNI, AVX2+FMA, NEON y fallback escalar), ademas de shaders Vulkan y CUDA via CubeCL. El repositorio ocupa unos 0,3 GB y la documentacion cita metricas internas de cada organo, sin cifras publicadas de benchmarks estandar comparables.

El proyecto es relevante para desarrolladores interesados en motores de inferencia en Rust, embeddings multimodales ligeros, planificacion de herramientas sin LLM y control predictivo de baja latencia sobre CPU o GPU de consumo. Se distribuye con licencia MIT, lo que permite uso comercial sin restricciones de atribucion adicionales mas alla de la propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite heterogenea: codificadores JEPA/LeJEPA, atencion por slots, Fusion-in-Decoder con GQA (Broca-32M), TRM recursivo con "spinor" (`(S^2)^128`), MeanFlow para prediccion, puentes Stiefel/Procrustes, memoria BTSP |
| Parametros totales | No disponible como cifra unica; el centro de lenguaje incluye Broca-32M (48,14 MiB en pesos), Wernicke (~1,5M) y Striatum-TRM (~2,5 MiB); tambien hay cerebro-platonic-text-33m y -109m |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 alineada a 64 bytes y W8A8 (kernels L1D-tiled en AVX512_VNNI; constant-scale 1/127) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (Separated Q8_0, `__metadata__` preservado) |

## Arquitectura y entrenamiento
La suite combina varios componentes con papeles diferenciados. Por un lado, codificadores de representacion entrenados con objetivos auto-supervisados tipo JEPA para texto, audio y series temporales (`audio-jepa-v1`, `mts-jepa-v1`), junto con un codificador textual "cerebro-platonic-text" en versiones de 33M y 109M parametros y puentes `CJEP v4` de Stiefel Procrustes para alinear espacios entre modalidades de forma isometrica. Por otro, el "centro de lenguaje" se descompone en tres organos: Wernicke-1.5M (tokenizacion y spans UTF-8), Striatum-TRM (recursivo, con filtrado "Glial-TRM" y precision de abstencion) y Broca-32M (decodificador Fusion-in-Decoder de 8 capas con GQA y un FSM de planificacion `PlanFsm`).

El bloque subcortical de robotica incluye Pulvinar-Slots (atencion por slots en W8A8, 3,38 MiB), Cerebellum-MeanFlow (Q8_0, 5,46 MiB, NFE = 1 y K = 8 sobre MuJoCo) y Purkinje-WM (world model W8A8 de 2,08 MiB). El "organo somatico" `mts-spinor-v1`/`v1.2` (unos 519 KiB) se utiliza para representar estados fisicos como espinores de Stiefel con memoria BTSP. La model card indica que el entrenamiento se realiza en un modulo propio de Rust (`cerebro-foundry`) con Muon + AdamW y derivadas duales (`forward_jvp`), con entrenamiento cuantizado (QAT). No se detallan en la información disponible el volumen total de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Extraccion de caracteristicas multimodales: texto (33M/109M), audio y series temporales mediante codificadores JEPA.
- Alineacion isometrica entre modalidades via puentes Stiefel/Procrustes, con soporte Matryoshka (embeddings truncables a 384 dimensiones).
- Planificacion de herramientas y ejecucion de cadenas de acciones: `DirectPlan` con 67 herramientas, cadenas compuestas y precision de abstencion (`<ABSTAIN>` / `<ABSTAIN_NO_MATCH>`).
- Razonamiento recursivo de corto alcance via Striatum-TRM y "spinor recursive reasoning".
- Interfaz declarada de comunicacion con agentes mediante MCP (Model Context Protocol), segun los tags del repositorio.
- Inferencia en CPU con SIMD de cuatro niveles (AVX512_VNNI, AVX2+FMA, NEON, escalar) y en GPU via Vulkan (UMA) o CUDA (discretas).
- Integracion con robotica de 200 Hz a traves de `/dev/shm` y plomería de IPC con seqlock (latencia citada: 1,13 µs de IPC y 2,30 ms de tick p50).
- Capacidad de memoria asociativa via BTSP (no requiere actualizacion de pesos en inferencia segun la documentacion).

## Casos de uso
- Motor de recuperacion multimodal en un RAG interno: usar los codificadores JEPA de texto, audio y series temporales junto con los puentes Stiefel para indexar documentos, audios y trazas en un espacio comun y ejecutar recuperacion sin necesidad de Python ni de un LLM en el bucle.
- Clasificacion de series temporales industriales: sustituir un codificador pesado por `mts-jepa-v1` (3,7 MiB) ejecutandolo con AVX512_VNNI en CPU para detectar anomalias o regimenes en trazas de sensores, con coste energetico bajo.
- Automatizacion de agentes con herramientas: usar el Striatum-TRM y el Broca-32M para decidir la siguiente accion sobre 67 herramientas en bucle corto, con evaluaciones de abstencion que evitan invocaciones erroneas en dominios no cubiertos.
- Control predictivo para robots de bajo coste: emplear Pulvinar-Slots y Cerebellum-MeanFlow para evitar obstaculos o rechazos de empuje en un robot de 200 Hz, con latencias de tick p50 del orden de 2 ms sobre CPU o GPU de consumo.
- Inferencia embebida en dispositivos o vehículos: empaquetar los pesos Q8_0/W8A8 (menos de 60 MiB para el centro de lenguaje) y cargarlos con `mmap` en Rust, util para productos con restricciones de tamano como PLCs, drones o equipos medicos.
- Aprendizaje continuo sin reentrenamiento: aprovechar la memoria BTSP y los kernels CUDA/Vulkan para incorporar experiencias sensoriales nuevas en el "organo somatico" sin actualizar pesos globales, util en agentes que operan en entornos cambiantes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K, etc.). La model card si reporta metricas internas, que se recogen a continuacion sin comparacion directa con modelos publicos:

| Metrica interna | Valor reportado |
|---|---|
| Retrieval texto-a-texto (zero-bridge 33M ↔ 109M, R@1) | 97,0% |
| Retrieval texto-a-imagen (COCO, R@1, puentes Stiefel) | 50,1% |
| Wernicke-1.5M, span UTF-8 exacto | 99,50% |
| Broca-32M, PlanFsm valido | 100,0% |
| Broca-32M, operacion de herramienta (67 tool ops) | 88,13% |
| Striatum-TRM, precision `DirectPlan` @ 0,90 | 98,13% |
| mts-spinor-v1, R@1 sin reembedding | 90,83% (v1.1), 93,33% (v1.2) |
| Supervivencia en control (200 Hz MuJoCo, bdx-blue-01) | 70,0% global vs 50,0% lazo abierto |
| Latencia p50 de tick (mts-spinor + control) | 2,30 ms |

## Requisitos de hardware
- VRAM estimada: entre unos 60 MiB (centro de lenguaje en Q8_0/W8A8) y unos 48 MiB por el organo mayor (Broca-32M a W8A8). La suite completa en el repositorio ocupa ~0,3 GB, por lo que entra en cualquier GPU con mas de 1 GB libre.
- GPU compatibles: cualquier GPU con soporte CUDA (probado en NVIDIA GeForce RTX 5090, `sm_120` Blackwell), GPUs Vulkan sobre memoria unificada (validado en AMD Radeon 840M, con `llvmpipe` como fallback), y ejecucion en CPU en procesadores con AVX512_VNNI (Zen 5), AVX2+FMA o ARM64 NEON.
- Cabe en GPU de consumo: si, cualquier RTX o APU reciente con 2-4 GB de memoria, y tambien en Raspberry Pi 5 o portatiles x86 sin GPU.
- Despliegue: inferencia via crate Rust `cerebro-infer` con `mmap`, opciones de compilacion `--features vulkan` y `--features cuda`, y frameworks de entrenamiento propio (`cerebro-foundry`). No se menciona soporte de llama.cpp, vLLM, Ollama ni TGI.
- Latencia/throughput reportados: Wernicke 253,7 µs; Striatum-TRM 2,09 ms p50 (DirectPlan) y 1,99 ms p50 (bailout); mts-spinor 75,8 µs por tick (13,2 kHz en AVX512_VNNI); pulvinar_slots 420,7 µs; cerebellum_mf 614,0 µs; purkinje_wm 1,81 ms para un rollout paralelo `[128, 384]`; tick IoT de robotica 2,30 ms p50.

## Comparativa con modelos similares

| Modelo comparable | Parametros | Contexto | Rendimiento | Licencia | Formato/ejecucion |
|---|---|---|---|---|---|
| CerebroCortex-RS (esta suite) | Broca-32M, Wernicke-1.5M, Striatum-TRM ~2,5 MiB; texto 33M/109M | No disponible | No hay benchmarks externos; metricas internas arriba | MIT | safetensors Q8_0/W8A8, inferencia Rust (CPU/SIMD, Vulkan, CUDA) |
| Sentence-BERT / MiniLM-L6-v2 | ~22,7M | 512 tokens | MTEB estandar, ampliamente documentado | Apache 2.0 | safetensors/PyTorch, elevado consumo de Python+ONNX |
| CLIP ViT-B/32 | ~151M | 77 tokens (texto) | R@1 COCO ~50-56% | MIT | PyTorch/ONNX |
| Whisper small | ~244M | 30 s audio | WER benchmarks publicos (LibriSpeech) | MIT | PyTorch/ONNX |
| DINOv2 ViT-S/14 | ~21M | N/A (imagen) | Benchmarks publicos de vision | Apache 2.0 | PyTorch |

La comparacion directa es limitada: CerebroCortex-RS no declara resultados en benchmarks de la industria (MTEB, ImageNet, LibriSpeech) y sus resultados solo son comparables de forma interna con versiones anteriores dentro del mismo repositorio.

## Limitaciones y advertencias
- No hay resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, por lo que la comparacion con modelos consolidados es dificil y las metricas reportadas son autocontenidas y no verificadas por terceros.
- Idiomas: solo se declara ingles (`en`). No hay datos sobre rendimiento multilingue ni en castellano.
- Documentacion muy cargada de terminologia propia (JUPA, LEJUPA, SIGREG, BTSP, etc.) que complica la evaluacion independiente por terceros; se recomienda reproducir las metricas antes de adoptar en produccion.
- Menor de 2 likes y 0 descargas en el momento de la consulta: senal de adopcion muy baja, sin comunidad grande que asegure mantenimiento continuado.
- Licencia MIT: permite uso comercial, redistribucion y modificacion siempre que se conserve la nota de copyright y la licencia; no impone restricciones adicionales de uso, pero tampoco hay soporte oficial descrito.
- La inferencia requiere el crate Rust `cerebro-infer` y compilacion con `cargo`; no es posible cargar los pesos directamente con librerias Python estandar sin adaptar el formato Q8_0/W8A8.
- La ejecucion en GPU depende de CubeCL y de caracteristicas como AVX512_VNNI, `sm_120` o Vulkan con `llvmpipe`; en hardware no probado puede degradar a fallback escalar, con impacto en latencia.
- El componente robotico cita resultados en MuJoCo (simulacion); no hay evidencia publicada de despliegue real en hardware fisico.
- Falta de documentacion explicita sobre sesgos, seguridad o riesgos de alucinacion; en agentes con tool calling, la precision de abstencion reportada (`<ABSTAIN>`) no garantiza ausencia de llamadas erroneas en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/buckmazzta/cerebro-models
- Repositorio GitHub: https://github.com/buckster123/CerebroCortex-RS
- Demostracion en vivo: https://buckster123.github.io/CerebroCortex-RS/
- Metricas y documentacion adicionales: los ficheros `foundry_metrics.json`, `foundry_broca_metrics.json`, `foundry_spinor_d21_metrics.json` y `exp_f_d25_closed_loop_robotics.json` citados en la model card del repositorio.
