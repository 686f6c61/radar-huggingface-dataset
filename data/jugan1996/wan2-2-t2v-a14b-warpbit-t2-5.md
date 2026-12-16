# Jugan1996/Wan2.2-T2V-A14B-WarpBit-T2.5

## Resumen

Wan2.2-T2V-A14B-WarpBit-T2.5 es una cuantización de 2 bits del modelo de generación de vídeo texto-a-vídeo Wan2.2-T2V-A14B de Wan-AI, publicada por el usuario Jugan1996. El modelo base emplea una arquitectura DiT (Diffusion Transformer) con dos expertos MoE de 14B parámetros cada uno (27B en total) y se distribuye en formato diffusers. Esta versión aplica la técnica WarpBit v0.6 F2-X10, un esquema de cuantización sin calibración ni destilación que comprime los dos expertos de aproximadamente 54 GiB en BF16 hasta 8,98 GiB en disco (4,49 GiB por experto), con un factor de reducción de 6,0×.

La relevancia de esta ficha radica en que permite ejecutar un modelo de vídeo DiT de 27B parámetros en una GPU de consumo como la RTX 3060 de 12 GB, con un pico de VRAM de 8,11 GiB y una latencia de 26,87 s por pasada en modo Full-Turbo. El autor reporta una similitud coseno de velocidad de 0,999851 frente al modelo BF16 original, lo que indica una degradación mínima en la trayectoria de difusión. El modelo está orientado a entornos con VRAM limitada y se integra con ComfyUI y diffusers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con MoE de dos expertos |
| Parámetros totales | 27B (dos expertos de 14B) |
| Parámetros activos | No disponible (MoE de dos expertos, sin dato de activación por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 2 bits (F2-X10, 2,50 bits por peso, trellis de 1024 estados con clave de 384 bytes) |
| Idiomas soportados | Inglés y chino |
| Licencia | Apache 2.0 (el repositorio base); la runtime WarpBit se distribuye bajo AGPL 3.0 o licencia comercial |
| Formato de pesos | Diffusers (safetensors); compatible con ComfyUI |
| Tamaño en disco | 8,98 GiB totales (4,49 GiB por experto) |
| VRAM residente / pico | 4,57 GiB por experto / 8,11 GiB pico |
| Pipeline | Text-to-video |

## Arquitectura y entrenamiento

El modelo base Wan2.2-T2V-A14B es un Diffusion Transformer (DiT) con una arquitectura MoE compuesta por dos expertos de 14B parámetros cada uno, sumando 27B en total. La cuantización WarpBit v0.6 F2-X10 aplica una pre-rotación F2-Chirp (H_128 D_F2 H_128) sin entrenamiento sobre ambos expertos y los codifica en un trellis de 1024 estados con clave de 384 bytes y sin tablas de búsqueda (zero-LUT), a 2,50 bits por peso. Las capas AdaLN, scale_shift_table, patch_embedding y proj_out se mantienen en BF16 sin pérdida.

El método es 100% data-free: no requiere calibración ni destilación. El modo Full-Turbo combina GEMM en Tensor Core con acumulación FP16 y SageAttn en INT8 con Triton en los 80 bloques de atención. El autor reporta una similitud coseno de velocidad de 0,999851 frente al BF16 original y de 0,98404 frente a la cuantización H4. No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución de 832×480 y 33 fotogramas según los ejemplos del autor.
- Cuantización de 2 bits con clave criptográfica de 384 bytes (Native64 Vault).
- Modo Full-Turbo con aceleración mediante SageAttn INT8 en los 80 bloques de atención.
- Soporte para mantener ambos expertos residentes simultáneamente en una GPU de 12 GB (opción `--dual-resident`).
- Integración con diffusers (WanPipeline) y ComfyUI mediante nodo DiT.
- Soporte multilingüe limitado a inglés y chino.
- No se dispone de información sobre tool calling, function calling, agentes o modos de razonamiento, al tratarse de un modelo de generación de vídeo.

## Casos de uso

- Generación de vídeo en equipos de consumo: el modelo permite crear clips de 832×480×33f en una RTX 3060 de 12 GB con 26,87 s por pasada, lo que facilita la producción de vídeo generativo sin infraestructura de datacenter.
- Prototipado rápido de pipelines de vídeo: al caber en 8,11 GiB de VRAM pico, se puede integrar en entornos de desarrollo con GPUs de gama media para iterar sobre prompts y parámetros de muestreo.
- Integración en ComfyUI: el nodo DiT permite incorporar el modelo en flujos de trabajo visuales de generación de vídeo junto con otros nodos de preprocesado y postprocesado.
- Despliegue en entornos con VRAM limitada: la opción `--dual-resident` permite mantener ambos expertos en memoria en una GPU de 12 GB, evitando recargas entre expertos durante la inferencia.
- Investigación en cuantización de modelos de difusión: el modelo sirve como caso de estudio de cuantización data-free a 2 bits con preservación de la trayectoria de difusión (coseno 0,999851).
- Generación de vídeo multilingüe: al soportar inglés y chino, puede emplearse en aplicaciones de creación de contenido para audiencias en ambos idiomas.
- Evaluación comparativa de técnicas de cuantización: el repositorio incluye comparativas frente a BF16 y H4, útil para validar metodologías de compresión de modelos DiT.

## Benchmarks y rendimiento

| Métrica (832×480×33f) | BF16 original | WarpBit H4 | WarpBit v0.6 F2-X10 Full-Turbo |
|---|---|---|---|
| Tamaño en disco (transformer + transformer_2) | ~54,0 GiB | 14,40 GiB | 8,98 GiB total (4,49 GiB/exp, reducción 6,0×) |
| VRAM residente / pico | ~27,0 GiB/exp (OOM) | 7,25 / 10,79 GiB | 4,57 GiB/exp / 8,11 GiB pico |
| Latencia por pasada | OOM | 68,69 s/pasada | 26,87 s/pasada (2,56× más rápido que H4) |
| Similitud coseno de velocidad (Turbo vs. BF16) | 1,0000 | No disponible | 0,999851 (80/80 SageAttn) |
| Similitud coseno F2 vs. H4 | No disponible | No disponible | 0,98404 |
| Bloqueo criptográfico | No disponible | No disponible | Native64 Vault de 384 bytes |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo de generación de vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,57 GiB residente por experto y 8,11 GiB de pico en modo Full-Turbo.
- GPU recomendadas: RTX 3060 de 12 GB verificada por el autor; cualquier GPU con al menos 12 GB de VRAM puede ejecutar el modelo con ambos expertos residentes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB y superiores.
- Opciones de despliegue: diffusers (WanPipeline), ComfyUI mediante nodo DiT, runtime WarpBit v0.6.
- Latencia y throughput: 26,87 s por pasada en RTX 3060 12 GB en modo Full-Turbo (2,56× más rápido que la variante H4 con 68,69 s por pasada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-T2V-A14B (BF16) | 27B (2×14B MoE) | No disponible | ~27,0 GiB/exp (OOM en 12 GB) | Apache 2.0 | Hugging Face (Wan-AI) |
| Wan2.2-T2V-A14B-WarpBit-H4 | 27B (2×14B MoE) | No disponible | 10,79 GiB | Apache 2.0 (runtime AGPL 3.0/comercial) | Hugging Face (Jugan1996) |
| Wan2.2-T2V-A14B-WarpBit-T2.5 (este) | 27B (2×14B MoE) | No disponible | 8,11 GiB | Apache 2.0 (runtime AGPL 3.0/comercial) | Hugging Face (Jugan1996) |

## Limitaciones y advertencias

- La licencia del repositorio es Apache 2.0, pero la runtime WarpBit se distribuye bajo AGPL 3.0 o licencia comercial; es necesario revisar los términos para uso comercial.
- El modelo está cuantizado a 2 bits, lo que puede introducir artefactos visuales no cuantificados en la similitud coseno de velocidad; el autor reporta 0,999851 frente a BF16, pero no se dispone de evaluaciones perceptuales independientes.
- Los idiomas soportados se limitan a inglés y chino; no se garantiza un rendimiento adecuado en otros idiomas.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación visual o limitaciones de contexto.
- El modelo está orientado a generación de vídeo texto-a-vídeo; no soporta tool calling, agentes ni razonamiento multi-paso.
- La latencia de 26,87 s por pasada se ha medido en una RTX 3060 12 GB con resolución 832×480 y 33 fotogramas; resoluciones o duraciones mayores incrementarán los requisitos de VRAM y tiempo.
- El repositorio tiene 97 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-T2V-A14B-WarpBit-T2.5
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- GitHub WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Arquitectura WarpBit v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Nodo ComfyUI: https://github.com/Lishu-Technologies/WarpBit/tree/main/comfyui_warpbit
- ModelScope (mirror): https://modelscope.cn/models/jugan96/Wan2.2-T2V-A14B-WarpBit-T2.5
- Variante H4: https://huggingface.co/Jugan1996/Wan2.2-T2V-A14B-WarpBit-H4
