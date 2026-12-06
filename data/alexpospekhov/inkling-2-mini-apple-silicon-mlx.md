# alexpospekhov/Inkling-2-Mini-Apple-Silicon-MLX

## Resumen

Inkling-2-Mini es un modelo de lenguaje y visión de tipo Mixture of Experts (MoE) desarrollado por Thinking Machines, con 26.070.385.152 parámetros totales (26,4B según la model card). Esta ficha concreta, publicada por alexpospekhov, es un paquete de pesos cuantizados y optimizados específicamente para Apple Silicon bajo la librería MLX y el framework propietario SwiftRuntime, manteniendo intactos los 128 expertos originales en NVFP4 (capas 0-19) y MXFP8 (capas 20-23) sin recuantización de expertos.

El modelo resuelve el problema de ejecutar un VLM MoE de gran tamaño de forma local en hardware Apple Silicon (Macs con 32 GB o más de memoria unificada), con un consumo de pesos de 20,07 GB y soporte de contexto largo de hasta 768K tokens mediante paginación Quest-256 e índice KV INT8. Incorpora decodificación especulativa con drafters DSpark Q4/Q8 y DFlash 2, además de una torre de visión de 318M parámetros ejecutada en el Neural Engine (ANE) mediante LUT8.

Es relevante ahora porque demuestra inferencia sin Python en tiempo de ejecución, con 43 kernels Metal personalizados, una API compatible con OpenAI servida localmente y un rendimiento medido de hasta 95,4 tok/s en dominios JSON en un M3 Max de 48 GB, superando ampliamente la implementación de referencia mlx-vlm (21,8 tok/s). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión (VLM), pesos NVFP4 (capas 0-19) y MXFP8 (capas 20-23), proyecciones densas Q8 simétrico grupo 64 |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | no disponible (MoE con 128 expertos; top-8 en modo lossless) |
| Longitud de contexto | hasta 768K tokens (medido con Quest-256, páginas de 64 tokens) |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23), Q8 simétrico grupo 64 (proyecciones densas), Q4/Q8 (drafters DSpark), LUT8 (torre de visión ANE) |
| Idiomas soportados | multilingüe (la model card no detalla lista; se midió ruso en benchmarks) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con artefactos .mlmodelc y .aimodelc para Core AI / ANE |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con torre de visión de 318M parámetros. El paquete preserva los 128 expertos del modelo base en sus cuantizaciones originales NVFP4 y MXFP8, mientras que las proyecciones densas se recuantizan de BF16 a Q8 simétrico con tamaño de grupo 64, con una divergencia KL de 0,0027 frente a BF16. Se incluyen drafters DSpark Q4/Q8 y soporte para DFlash 2 con decodificación especulativa mediante árbol (Tree-W6, profundidad de borrador 5, temperatura 3,0).

El runtime emplea 43 kernels Metal personalizados, sin Python en ejecución, sobre mlx-swift. El modelo base es thinkingmachines/Inkling-2-Mini; la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación destacable es la combinación de decodificación especulativa DFlash 2/DSpark, paginación de KV con Quest-256 e índice KV INT8 a partir de 16.384 tokens, y ejecución de la visión en el Neural Engine con latencia de 18,5 ms por recorte en M3 Max con macOS 27.3+.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 768K tokens verificados con passkey al 50%).
- Razonamiento matemático: 95,6% en GSM8K completo (1.261/1.319) y 80,0% en AIME 2026 (24/30).
- Generación de código (benchmarks en Swift con 48,7-69,6 tok/s según modo).
- Procesamiento de imagen y texto (pipeline image-text-to-text) con torre de visión de 318M en ANE.
- Soporte multilingüe (se midió ruso; la lista completa no está detallada).
- Modo de razonamiento configurable mediante `reasoning_effort` (0,0 a 0,9 en los benchmarks).
- Decodificación especulativa con drafters DSpark y DFlash 2 (Tree-W6).
- Servidor local compatible con la API de OpenAI en el puerto 8070.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: la model card muestra un agente de código local en ejecución, pero no detalla API formal de agentes.

## Casos de uso

- Asistente de código local en Mac: el modelo puede ejecutarse como agente de programación en SwiftRuntime con 48,7-69,6 tok/s en tareas Swift, sin conexión a la nube, aprovechando la API compatible con OpenAI en localhost.
- Análisis de documentos largos: con 768K tokens de contexto y passkey verificado, es adecuado para resumir o consultar contratos, informes o bases de código extensas en una sola pasada (prefill de ~652 tok/s).
- Procesamiento de imágenes con texto: la torre de visión en ANE (18,5 ms por recorte) permite clasificación, descripción o extracción de información de capturas y fotos en aplicaciones macOS nativas.
- Atención al cliente multilingüe: conversaciones multi-turno con contexto largo y capacidad multilingüe, desplegado localmente para evitar enviar datos sensibles a terceros.
- Razonamiento matemático y tutoría: con 95,6% en GSM8K y 80% en AIME, sirve para resolver y explicar problemas paso a paso con `reasoning_effort` ajustable.
- Generación estructurada JSON: 85,7-95,4 tok/s en dominio JSON, útil para pipelines de extracción de datos y rellenado de formularios en aplicaciones de escritorio.
- Prototipado de investigación en Apple Silicon: permite validar un VLM MoE de 26B en hardware de consumo (32 GB+) sin GPU dedicada, con snapshots de KV reanudables en 0,47 s (128K) o 3,08 s (512K).

## Benchmarks y rendimiento

Rendimiento medido en un MacBook Pro M3 Max de 48 GB (macOS 27.3, Swift 6.4.4, `iogpu.wired_limit_mb=40960`):

| Benchmark | Split | Exact match | Decode mediano (tok/s) |
|---|---|---:|---:|
| MathArena/aime_2026 | 30/30 | 80,0% (24/30) | 63,8 |
| openai/gsm8k | 1.319/1.319 | 95,6% (1.261/1.319) | 82,4 |

Decodificación de contexto corto (DFlash 2, effort 0,0):

| Modo | JSON (tok/s) | Math (tok/s) | Swift (tok/s) | Ruso (tok/s) |
|---|---:|---:|---:|---:|
| Lossless top-8, W=6 | 85,7 | 79,2 | 48,7 | 49,0 |
| Dynamic Top-P, W=6 | 95,4 | 91,3 | 64,4 | 54,0 |
| Dynamic Top-P, W=4 | 92,2 | 92,5 | 69,6 | 62,8 |

Escalado de contexto largo (Quest-256, páginas de 64 tokens):

| Contexto | Prefill (tok/s) | Decode (tok/s) | Huella (GiB) | Passkey @ 50% |
|---:|---:|---:|---:|:---:|
| 128K | 656,1 | 50,0 | 22,0 | PASS |
| 512K | 654,7 | 47,2 | 28,6 | PASS |
| 768K | 651,8 | 52,5 | 32,4 | PASS |

Referencia: mlx-vlm 0.8.2 en Python alcanzó 21,8 tok/s en modo plano y 31,5 tok/s con DSpark a effort 0,9.

## Requisitos de hardware

- RAM: mínimo 32 GB de memoria unificada; 48 GB recomendado para contexto de 512K-768K (requiere `sudo sysctl iogpu.wired_limit_mb=40960`).
- Huella de memoria: 20,8 GB de pesos; 22,0 GiB a 128K; 28,6 GiB a 512K; 32,4 GiB a 768K (incluye KV INT8 y índice Quest).
- GPU: Apple Silicon (M-series); benchmarks en M3 Max de 48 GB. No se soportan GPU NVIDIA/AMD.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon con 32 GB o más; no aplica a GPUs discretas.
- Sistema operativo: macOS 15 o superior; macOS 27.3+ para visión en ANE con `.aimodelc` (18,5 ms por recorte).
- Despliegue: SwiftRuntime (build con Swift 6, `swift build -c release`), servidor compatible OpenAI en el puerto 8070. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 65,7 tok/s de media en modo lossless top-8; 76,3-79,3 tok/s con Dynamic Top-P (95,3% de paridad top-1 y KL 0,113 frente a top-8).
- Reanudación de snapshots: 0,47 s para 128K (2,61 GB) en NVMe interno; 3,08 s para 512K (9,57 GB) desde SSD USB4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (esta ficha, MLX) | 26,4B (MoE) | 768K | Apache-2.0 | Hugging Face, SwiftRuntime | Optimizado Apple Silicon, visión ANE |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B (MoE) | no disponible | Apache-2.0 | Hugging Face | Pesos originales; referencia upstream |
| Inkling-2-Mini Apple Silicon CoreAI | 26,4B (MoE) | no disponible | Apache-2.0 | Hugging Face | Requiere M3 Max macOS 27.3+, 2,4 GB RAM sucia |
| mlx-vlm 0.8.2 (runtime Python) | no disponible | no disponible | no disponible | GitHub | 21,8 tok/s plano, 31,5 tok/s con DSpark |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo la referencia de rendimiento de mlx-vlm.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no cuantificado; los benchmarks reportados son de exact match en matemáticas, no de fidelidad factual.
- Limitación de plataforma: exclusivo para Apple Silicon con macOS 15+; no ejecutable en GPU NVIDIA, AMD ni en Linux/Windows.
- Requiere al menos 32 GB de memoria unificada; contextos de 512K-768K exigen 48 GB y ajuste de `iogpu.wired_limit_mb`.
- El modo Dynamic Top-P es lossy (95,3% de paridad top-1); para resultados estrictamente reproducibles debe usarse top-8 lossless.
- La model card no detalla la lista completa de idiomas soportados ni la composición del entrenamiento del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el paquete depende de SwiftRuntime y mlx-swift, cuyas licencias deben verificarse por separado.
- El rendimiento medido corresponde a un único M3 Max de 48 GB; en chips inferiores (M1/M2/M3 base) el throughput y el contexto máximo serán menores.
- El modelo base es de Thinking Machines; esta ficha es una cuantización de terceros y no está avalada por el autor original.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/alexpospekhov/Inkling-2-Mini-Apple-Silicon-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio SwiftRuntime: https://github.com/alexpospekhov/inkling-2-mini-apple-silicon
- Artículo técnico completo: https://github.com/alexpospekhov/inkling-2-mini-apple-silicon/blob/main/ARTICLE.md
- Benchmarks (traces): https://github.com/alexpospekhov/inkling-2-mini-apple-silicon/tree/main/benchmarks
- mlx-swift: https://github.com/ml-explore/mlx-swift
- Colección Apple Silicon: https://huggingface.co/collections/alexpospekhov/inkling-2-mini-for-apple-silicon-6b0c0d29294d30cac49efa8d
- Build Core AI: https://huggingface.co/alexpospekhov/Inkling-2-Mini-Apple-Silicon-CoreAI
- Drafters DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- DOI: https://doi.org/10.57967/hf/12190
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
