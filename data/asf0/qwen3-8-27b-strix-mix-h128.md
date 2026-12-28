# asf0/Qwen3.8-27B-Strix-Mix-H128

## Resumen

Qwen3.8-27B-Strix-Mix-H128 es una cuantización densa mixta del modelo base Qwen/Qwen3.8-27B, publicada por el usuario asf0 el 28 de diciembre de 2026 y orientada de forma exclusiva al hardware AMD Strix Halo (arquitectura gfx1151, stack libstrix). Combina capas LUT16-g32 rotadas con Hadamard-128 y capas W8-g32 en un backbone denso, con un overlay de safetensors precalculado (strix_overlay_v1) y un proceso de ajuste end-to-end KL-QAD de 160 pasos. El repositorio ocupa 23,2 GB, de los cuales aproximadamente 22,0 GiB corresponden a los pesos en disco.

El modelo resuelve un problema muy concreto: ejecutar un LLM denso de 27B en el subsistema NPU/ROCm de los APU Strix Halo con kernels especializados (LUT16 y W5) y decodificación especulativa DFlash2, algo que el vLLM estándar en GPUs NVIDIA o AMD no soporta sin variantes específicas. La model card reporta una divergencia KL respecto a BF16 de 0,01015 a contexto de 2k, un 96,06 % de acierto top-1 y un resultado en GSM8K emparejado de 239/250 (95,6 %), superior al del propio FP8 de referencia según el autor.

Es relevante ahora porque demuestra una ruta viable para inferencia de modelos de 27B con capacidades de imagen y texto sobre hardware de consumo/edge AMD, aunque con una dependencia fuerte de un stack propietario del autor y sin cifras de benchmarks convencionales como MMLU o HumanEval. La model card no detalla la arquitectura interna más allá de las etiquetas "dense" y "image-text-to-text" heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag `dense`), pipeline image-text-to-text; detalles internos no disponibles |
| Parametros totales | No disponible (nombre comercial "27B"; el recuento del repo no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (se usa depth=2048 en la evaluación de KLD) |
| Tipos de cuantizacion | LUT16-g32 + W8-g32 mixtos con rotación Hadamard-128; overlay `strix_overlay_v1`; checkpoint de ~22,0 GiB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers), overlay safetensors propio |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint Qwen/Qwen3.8-27B en la que se aplica un esquema mixto denso: bloques con cuantización LUT16 de grupo 32 rotados mediante matrices Hadamard-128, combinados con bloques W8 de grupo 32 y un overlay de safetensors precalculado que se carga con el formato strix_overlay_v1. Las normas fundidas con Hadamard-128 y los kernels LUT16/W5 se ejecutan en el stack libstrix sobre ROCm gfx1151 (Strix Halo).

El ajuste posterior es un proceso KL-QAD de 160 pasos, cuyo objetivo es minimizar la divergencia KL respecto al modelo en BF16 y reducir la pérdida de calidad típica de la cuantización agresiva. La model card indica que la validación de presión de caché KV (kv_pressure.py) pasa con 17 preemptiones, 12/12 limpios y 0 corruptos. No se detalla la composición del dataset de ajuste, ni si hubo RLHF, DPO, ni el número de tokens utilizados en el entrenamiento original de Qwen3.8-27B.

## Capacidades

- Generación de texto y conversación multi-turno (tag `conversational`), heredada del modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada multimodal con salida textual.
- Razonamiento con modo "thinking" desactivable, tal como se usa en la evaluación GSM8K (n=250, thinking off).
- Decodificación especulativa DFlash2 (s=7) integrada en el stack libstrix, con dos configuraciones de paralelismo de draft (n=1 y n=4).
- Capacidades de código, matemáticas y tool calling: no confirmadas explícitamente en la model card; se heredan en la medida en que las tenga el modelo base, pero no están documentadas.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Aceleración en NPU Strix Halo vía STRIX_NPU=1, con perfil de ocupación del 78,3 % en contexto de 8k.

## Casos de uso

- Inferencia local multimodal en portátiles o mini-PCs con AMD Strix Halo: usar la receta qwen3.8-27b-strix-mix-df2.yaml con Docker Compose para levantar el servidor strix-vllm con los pesos LUT16/W8 en la NPU, logrando ~40 tok/s en un solo flujo.
- Asistentes de documentación con imágenes: aprovechar el pipeline image-text-to-text para describir capturas, diagramas o documentos escaneados sin salir del dispositivo, con la ventaja de privacidad de la ejecución local.
- Servidores de bajo consumo en edge: desplegar un modelo denso de 27B en un APU con 22 GiB de pesos y decodificación especulativa DFlash2, reservando un segundo contenedor para lotes largos (n=4, ~113 tok/s).
- Evaluación comparativa de métodos de cuantización: el modelo sirve como referencia reproducible de LUT16 + W8 + Hadamard-128 + KL-QAD frente a FP8, BF16 o W4A16 en GPUs convencionales (vía la colección GSQ-RCO Universal).
- Prototipado de agentes conversacionales con modo thinking apagado: el checkpoint ha sido validado en GSM8K con thinking off (95,6 % con n=250), lo que sugiere un buen punto de partida para pipelines de razonamiento corto en hardware local.
- Validación de memoria KV en producción: el autor incluye kv_pressure.py para probar la gestión de la caché KV con preemptiones; útil como prueba de regresión antes de desplegar en usuarios finales.
- Pruebas de kernels ROCm/gfx1151: investigadores de compiladores y kernel engineers pueden usar el modelo para benchmarkear Hadamard-128 fundidas y kernels LUT16/W5 en Strix Halo.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los del propio autor, evaluados en AMD Strix Halo con strix-vllm, WikiText-2 (depth=2048, bos) y GSM8K emparejado con n=250 y thinking off:

| Metrica | Valor |
|---|---|
| BOS-KLD @ 2k (STRIX_NPU=1, vs BF16) | 0,01015 (p95 = 0,0367) |
| Acierto top-1 vs BF16 | 96,06 % |
| Perplejidad WikiText-2 | 3,802 → 3,814 (+0,33 %) |
| GSM8K emparejado (n=250) | 239/250 (95,6 %), frente a FP8 237/250 (+4/-2, McNemar p = 0,6875) |
| Velocidad DFlash2 (s=7, n=1) | 40,7 tok/s |
| Velocidad DFlash2 (s=7, n=4) | 113,4 tok/s |
| Ocupación NPU @ 8k | 78,3 % |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM: aproximadamente 22,0 GiB de pesos en disco (repositorio de 23,2 GB); no cabe en GPUs de 16 GB, sí en Strix Halo (memoria unificada de 32 GB o más) y en GPUs de 24 GB o superiores si se portara a otro stack, aunque la model card es explícita: es una cuantización exclusiva para AMD Strix Halo.
- GPU recomendadas: APU AMD Strix Halo con gfx1151 y NPU habilitada (STRIX_NPU=1). Para GPUs NVIDIA/AMD con vLLM estándar, el autor remite a la colección GSQ-RCO Universal W4A16.
- Cabe en GPU de consumo: en iGPU/NPU Strix Halo con memoria unificada; no en GPUs de consumo con 8–16 GB de VRAM dedicada.
- Opciones de despliegue: exclusivamente el stack libstrix del autor (imagen Docker strix-vllm) mediante la receta qwen3.8-27b-strix-mix-df2.yaml; no hay soporte documentado para llama.cpp, Ollama ni TGI. La carga en transformers requiere la librería libstrix para strix_overlay_v1.
- Latencia y throughput estimados: 40,7 tok/s con un flujo (n=1) y 113,4 tok/s con cuatro (n=4), con decodificación especulativa DFlash2 (s=7) y un 78,3 % de ocupación del NPU en contexto de 8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Strix-Mix-H128 | "27B" (sin verificar) | No disponible | KLD 0,01015; GSM8K 95,6 %; 40,7/113,4 tok/s | Apache 2.0 | Hugging Face, requiere libstrix |
| Qwen/Qwen3.8-27B (BF16) | 27B (según nombre) | No disponible | Referencia de cuantización; no se reportan cifras propias | Apache 2.0 (heredada) | Hugging Face |
| FP8 de Qwen3.8-27B | 27B (según nombre) | No disponible | GSM8K 237/250 (94,8 %) en la misma evaluación | Apache 2.0 (heredada) | No especificada en la fuente |
| GSQ-RCO Universal W4A16 (vLLM) | 27B (según nombre) | No disponible | No disponible | Apache 2.0 | Hugging Face (colección del autor) |

## Limitaciones y advertencias

- Dependencia total del stack libstrix: sin la imagen strix-vllm y los kernels Hadamard-128/LUT16/W5, el checkpoint no es utilizable en vLLM estándar ni en NVIDIA/AMD convencionales.
- Restricción de hardware: solo funciona en AMD Strix Halo (gfx1151) con NPU; la model card lo califica de "exclusivo".
- Cifras de rendimiento autoinformadas por el autor, de un único evaluador y con hasta 250 ejemplos en GSM8K; no equivalen a benchmarks oficiales de Qwen ni a un conjunto de pruebas independiente.
- No hay datos de idiomas, longitud de contexto, sesgos ni alucinación en la model card.
- Al ser una cuantización agresiva (LUT16-g32 combinada con W8-g32), la pérdida de calidad en tareas de generación creativa o código puede no estar reflejada en la única métrica publicada (GSM8K/Perplejidad).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo es nuevo y no ha sido validado por terceros.
- El recuento de parámetros no está verificado; los 27B del nombre son una etiqueta comercial.
- La licencia Apache 2.0 aplica al checkpoint, pero el uso en producción no cubre las dependencias libstrix, cuya licencia y mantenimiento no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/Qwen3.8-27B-Strix-Mix-H128
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio libstrix: https://github.com/asf0/libstrix
- Receta de despliegue: https://github.com/asf0/libstrix/blob/main/docker/recipes/qwen3.8-27b-strix-mix-df2.yaml
- Colección GSQ-RCO Universal W4A16 (vLLM): https://huggingface.co/collections/asf0/gsq-rco-universal-w4a16-vllm-6b2b65be55a93c00ea0d837c
