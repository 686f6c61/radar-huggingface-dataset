# gizai/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es un paquete de pesos cuantizados en NVFP4 del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario gizai. Se trata de un modelo MoE (mezcla de expertos) de tipo vision-lenguaje con 35 mil millones de parametros nominales y aproximadamente 3 mil millones activos por token, empaquetado junto con un motor de inferencia propietario llamado Gizlang que promete ejecutarlo sin dependencias de Python, PyTorch ni el toolkit CUDA.

El paquete incluye decodificacion especulativa DFlash 2, atencion dispersa QSA y compresion de n-gramas PLE en formato Q4_0, con el objetivo declarado de maximizar el throughput en una unica GPU de consumo. El autor reporta 6.901 tok/s a 32x de concurrencia en una RTX 5090 de 32 GB, y compatibilidad sin reconversion con GPUs Blackwell (sm_120), Ada de 24 GB (RTX 4090, sm_89) y AMD ROCm/HIP (gfx1151).

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal multilingue (ingles, chino, coreano, japones) bajo licencia Apache 2.0; por otro, expone un ecosistema de inferencia alternativo (Gizlang) con APIs compatibles con OpenAI, Anthropic y MCP. Conviene senalar que el repositorio tiene cero descargas en el momento de la consulta y que los datos de rendimiento provienen exclusivamente del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer vision-lenguaje (qwen4_moe) |
| Parametros totales | 35B nominales (20.212.075.520 en safetensors del repo) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | Hasta 167K tokens reportados en prefill (configuracion de servidor; contexto base del modelo no disponible) |
| Tipos de cuantizacion | NVFP4 (4 bits float), con compresion Q4_0 para n-gramas PLE |
| Idiomas soportados | Ingles, chino, coreano, japones, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (NVFP4), empaquetado para el motor Gizlang |
| Tamano del repo | 33,6 GB |
| Modalidad | Image-text-to-text (vision + lenguaje) |
| Compatibilidad API | OpenAI, Anthropic, MCP |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token, disenado para tareas multimodales de imagen y texto. La model card del paquete no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base original de Qwen, que no se incluye en la informacion disponible.

La aportacion tecnica del paquete gizai se centra en la inferencia, no en el entrenamiento. Destacan: kernels MoE fusionados (gate_up, SiLU y cuantizacion NVFP4 en un solo paso), atencion dispersa QSA con swizzle XOR-8 sobre Tensor Cores, decodificacion especulativa DFlash 2 con borrador de sufijos Solo Wide-64 activado por umbral de confianza, y un mecanismo de sueno/despertar via CUDA VMM que libera 29,37 GB de VRAM preservando los grafos CUDA. Tambien incorpora cache de prefijo en disco a traves de capas recurrentes y GDN.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino, coreano y japones.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento y codigo, heredados del modelo base Qwen4-35B-A3B.
- Soporte de function calling y tool calling a traves de la API compatible con OpenAI.
- Integracion con agentes mediante el endpoint MCP (`/mcp`).
- Compatibilidad directa con Claude Code mediante la API de Anthropic (`/v1/messages`).
- Decodificacion especulativa optimizada para edicion repetitiva de codigo (Wide-64).
- Capacidad de suspender y reanudar el servidor liberando VRAM (`/v1/sleep`, `/v1/wake`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto largo (hasta 167K tokens en prefill segun el autor) y atender multiples sesiones simultaneas gracias a los 64 slots de concurrencia del motor Gizlang.
- Asistentes de codigo en produccion: la decodificacion especulativa Wide-64 alcanza 1.925-4.273 tok/s en ediciones repetitivas de codigo, lo que lo hace adecuado para autocompletado e integracion en pipelines de CI/CD mediante la API compatible con OpenAI.
- Agentes autonomos con herramientas: el soporte nativo de MCP y function calling permite construir agentes multi-paso que invocan APIs externas, bases de datos o sistemas de ficheros.
- Analisis de documentos con imagenes: al ser un modelo vision-lenguaje, puede procesar capturas, diagramas o formularios escaneados junto con instrucciones textuales.
- Despliegue en estaciones de trabajo con una sola GPU: el paquete esta pensado para ejecutarse en una RTX 5090 (32 GB) o incluso una RTX 4090 (24 GB) sin reconversion de pesos, lo que facilita prototipado local sin infraestructura cloud.
- Servicio multilingue para el mercado asiatico: cubre ingles, chino, coreano y japones, util para plataformas de soporte o traduccion en esos idiomas.
- Integracion con Claude Code: al exponer `/v1/messages` y `/v1/messages/count_tokens`, puede sustituir al backend de Anthropic en flujos de desarrollo asistido.

## Benchmarks y rendimiento

Los datos disponibles provienen exclusivamente de la model card del autor y miden throughput del motor Gizlang, no calidad del modelo en tareas estandar (MMLU, HumanEval, GSM8K no se reportan).

| Motor | Configuracion | Concurrencia 32x | Concurrencia 16x | Decodificacion simple | Prefill largo (20K-167K) |
|---|---|---|---|---|---|
| Gizlang | NVFP4 + DFlash 2, slots 64, kv 8 | 6.901 tok/s | 5.571 tok/s | 547 / 1.074 tok/s | 24,3K-28,6K tok/s |
| Basalt v0.7.0 | NVFP4 + DFlash 2, misma GPU | 5.638 tok/s | 4.877 tok/s | 533 / 1.131 tok/s | 23,9K-28,8K tok/s |
| Strata | NVFP4 fork | 3.018 tok/s (128x, 1K ctx) | no disponible | 582 tok/s @1K | 1,9K-3,1K tok/s |
| SGLang | NVFP4 | no disponible | no disponible | 249 tok/s oficial | ~5,9K tok/s (8K) |
| llama.cpp | Q4_K_XL + MTP | 156 tok/s (4x, portatil) | no disponible | 205-224 tok/s | 3,4K-4,0K tok/s |
| vLLM | FP8 (60,2 GB total) | no cabe en 1x 32 GB | no cabe | 203 tok/s (2x RTX 3090) | 6,9K tok/s (2x3090) |

El autor reporta tambien 449 tok/s en RTX 4090 y 82 tok/s en AMD Strix Halo gfx1151. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 33,6 GB en disco; en RTX 5090 el autor reporta un uso de 29,0 GiB que puede liberarse a 1,0 GiB con `/v1/sleep`.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB, sm_120) como objetivo principal; H100 y B200 mencionadas como compatibles; RTX 4090 (24 GB, sm_89) ejecuta el modelo integramente en VRAM con DFlash 2.
- Cabe en GPU de consumo: si, en RTX 5090 y RTX 4090; en AMD Strix Halo (gfx1151, 40+ GiB UMA) a 82 tok/s.
- Opciones de despliegue: motor Gizlang mediante `npm install -g @gizai/cli` o binario directo (Linux, macOS, Windows); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete NVFP4 concreto.
- Latencia y throughput: 547 tok/s en decodificacion conversacional, 1.074 tok/s en estructurada y 6.901 tok/s a 32x de concurrencia en RTX 5090; 324-449 tok/s en RTX 4090.
- El binario de Gizlang ocupa 66 MB y no requiere Python, PyTorch, toolkit CUDA ni glibc en Linux (static-pie).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 | 35B | ~3B | hasta 167K (prefill) | Apache 2.0 | NVFP4 safetensors | Paquete optimizado para Gizlang |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | BF16 safetensors | Modelo original de Qwen |
| Basalt v0.7.0 (runtime) | no aplica | no aplica | no aplica | no disponible | binario nativo | Motor comparable en la misma GPU |

La comparacion relevante en la informacion disponible es frente al modelo base y frente al motor Basalt, no frente a otros modelos de la misma categoria, ya que no se proporcionan datos de modelos alternativos como Llama, Mistral o Gemma.

## Limitaciones y advertencias

- El repositorio registra cero descargas y un solo like en el momento de la consulta: no hay validacion independiente de la comunidad.
- Todos los datos de rendimiento proceden del autor; la comparacion con Basalt se presenta como head-to-head pero no ha sido verificada externamente.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que no es posible evaluar la fidelidad del modelo cuantizado frente al base.
- La cuantizacion NVFP4 puede degradar la calidad frente al BF16 original; el autor no documenta perdida de precision.
- El modelo esta disenado para el motor Gizlang; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI para este paquete concreto.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el binario Gizlang es propietario y su licencia de uso no se detalla en la informacion disponible.
- El soporte de idiomas se limita a ingles, chino, coreano y japones; el castellano no figura entre los idiomas declarados.
- El contexto maximo real del modelo base no se especifica; los 167K corresponden a la configuracion de prefill del motor, no necesariamente a la ventana de atencion del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Servicio del autor: https://giz.ai
- Instalador: https://gizstack.com/ai/install
- Receta vLLM citada: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B.md
- Benchmarks de terceros citados: https://github.com/lifeidle/Qwen4-35B-A3B-Benchmarks
- Datos de rendimiento por GPU: https://llamaperf.com/gpu/rtx-5090
