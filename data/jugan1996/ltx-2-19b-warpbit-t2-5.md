# Jugan1996/LTX-2-19B-WarpBit-T2.5

## Resumen

`LTX-2-19B-WarpBit-T2.5` es una cuantización de 2,50 bits por peso del modelo `Lightricks/LTX-2`, un DiT (Diffusion Transformer) conjunto de audio y vídeo de 19.000 millones de parámetros (~36,0 GiB en BF16). La cuantización la publica el usuario `Jugan1996` y utiliza la técnica WarpBit v0.6 en su variante `F2-X10`, un esquema 100 % libre de datos (sin calibración ni destilación) que reduce el transformer a 6,21 GiB en disco y 6,86 GiB de VRAM pico.

El problema que resuelve es de acceso: el modelo base en BF16 no cabe en GPUs de consumo, y las alternativas habituales (FP8 ~19 GiB, GGUF Q4 ~10,5 GiB) tampoco permiten ejecución sin offload en tarjetas de 8 GB. Esta versión cabe en una RTX 3060 de 12 GB con 6,86 GiB pico y reporta 4,30 s por pasada con el modo Full-Turbo (acumulación FP16 y SageAttention en INT8 con Triton), frente a 14,5 s por pasada de la versión v0.2 T2.5.

Es relevante ahora porque demuestra que un modelo de vídeo con audio sincronizado de 19B puede ejecutarse en hardware de consumo con una fidelidad declarada de 0,999858 de coseno en vídeo y 0,999937 en audio respecto a BF16, y con soporte tanto para CUDA (sm_80 a sm_120) como para ROCm/HIP (gfx1100, gfx1201).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) conjunto de audio y vídeo, cuantizado con WarpBit v0.6 F2-X10 (trellis de 1024 estados con clave de 384 bytes, 2,50 b/w) |
| Parametros totales | 19.000 millones (modelo base `Lightricks/LTX-2`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-video; la ventana relevante es la del prompt de texto, no especificada) |
| Tipos de cuantizacion | 2,50 bits por peso (F2-X10); existe una variante H4-Chirp de 4 bits en otro repositorio |
| Idiomas soportados | en, zh |
| Licencia | other (pesos upstream con licencia personalizada de Lightricks; runtime WarpBit con AGPL-3.0 o licencia comercial) |
| Formato de pesos | safetensors en 2 shards (6,21 GiB en disco), compatible con `diffusers` y ComfyUI |
| Tamano del repo | 21,0 GB |
| Modelo base | `Lightricks/LTX-2` (relación: cuantizado) |
| Pipeline | text-to-video (con audio nativo sincronizado) |

## Arquitectura y entrenamiento

El modelo base es un Diffusion Transformer conjunto de audio y vídeo de 19B parámetros que genera vídeo y pista de audio sincronizada a partir de texto. La cuantización `F2-X10` aplica una pre-rotación `F2-Chirp` (`H_128 D_F2 H_128`) sobre ambos flujos, el de vídeo y el de audio, y codifica los pesos en un trellis de 1024 estados sin tabla de consulta (zero-LUT) con clave de 384 bytes (`vault_key_384b.json`), a 2,50 bits por peso. El proceso es completamente libre de datos: no requiere calibración ni destilación, según declara el autor.

Los componentes sensibles a la precisión, como las capas AdaLN y los conectores entre modalidades, se mantienen en BF16 sin pérdida. El modo Full-Turbo combina GEMM en Tensor Cores con acumulación FP16 y SageAttention en INT8 implementada en Triton. El autor reporta una reducción de 5,80 veces en el tamaño del transformer respecto a BF16 y una latencia de 4,30 s por pasada frente a 6,77 s del BF16-v6 y 14,5 s de la versión v0.2 T2.5, todo medido en una RTX 3060 de 12 GB con resolución 768×512 y 49 fotogramas.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución y duración configurables; el ejemplo medido es 768×512×49 fotogramas.
- Generación conjunta de audio sincronizado con el vídeo, nativo en LTX-2.
- Ejecución en GPUs de consumo de 8 GB o más sin offload a memoria del sistema.
- Compatibilidad con `diffusers` y ComfyUI.
- Backend CUDA para sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120 (Ampere, Ada, Hopper, Blackwell).
- Backend ROCm/HIP de código único para gfx1100 (RX 7900 XTX, W7900D) y gfx1201 (RX 9070 XT), según el autor.
- Prompts en inglés y chino.
- No dispone de tool calling, razonamiento multi-paso ni modo thinking: es un modelo generativo de difusión, no un LLM.

## Casos de uso

- Generación de clips de vídeo con audio en equipos de consumo: un estudio pequeño o un creador individual puede producir vídeo con sonido sincronizado en una RTX 3060 de 12 GB o similar, sin depender de servicios en la nube, gracias a los 6,86 GiB de VRAM pico.
- Prototipado rápido de ideas audiovisuales: con 4,30 s por pasada en Full-Turbo, se pueden iterar decenas de variaciones de un plano en minutos para previsualizar guiones o storyboards antes de una producción mayor.
- Integración en ComfyUI para flujos de trabajo de postproducción: el modelo se carga como nodo dentro de un grafo donde se combina con upscalers, interpoladores de fotogramas o modelos de imagen, aprovechando su formato compatible.
- Generación de material para redes sociales en formato corto: clips de 49 fotogramas a 768×512 con audio nativo sirven como base para piezas verticales u horizontales que después se reescalan y editan.
- Evaluación e investigación sobre cuantización extrema: el repositorio publica telemetría cruda en JSON y comparativas de coseno frente a BF16, lo que permite reproducir y auditar el método F2-X10 en un entorno académico o industrial.
- Despliegue en infraestructura AMD: gracias al backend ROCm/HIP, un laboratorio con RX 7900 XTX o RX 9070 XT puede ejecutar el mismo checkpoint sin reconvertir pesos, útil para entornos que no quieren depender exclusivamente de CUDA.
- Demostraciones educativas de difusión conjunta audio-vídeo: el modelo permite explicar en clase cómo un DiT genera dos modalidades sincronizadas con un único proceso de difusión.

## Benchmarks y rendimiento

Datos declarados por el autor en una RTX 3060 de 12 GB, resolución 768×512 y 49 fotogramas, generación conjunta de audio y vídeo:

| Metrica | BF16 original | WarpBit v0.2 T2.5 | WarpBit v0.6 F2-X10 (este repo) |
|---|---|---|---|
| Tamano del transformer en disco | ~36,0 GiB | ~6,7 GiB | 6,21 GiB (2 shards, 5,80× menos) |
| VRAM residente / pico | ~36,0 GiB (OOM) | ~6,8 GiB | 6,22 GiB / 6,86 GiB |
| Latencia por pasada | OOM | 14,5 s | 4,30 s (3,37× vs v0.2) |
| Coseno de velocidad, vídeo | 1,0000 | no disponible | 0,999858 |
| Coseno de velocidad, audio | 1,0000 | no disponible | 0,999937 |
| Valores NaN | no disponible | no disponible | 0 |

El autor compara también con la variante H4-Chirp de 4 bits (9,64 GiB residente, 10,74 GiB pico), que obtiene cosenos de 0,9614 en vídeo y 0,9879 en audio. No se han publicado resultados de benchmarks estándar (FVD, CLIP score, MMLU u otros) en la información disponible.

## Requisitos de hardware

- VRAM: 6,22 GiB residente y 6,86 GiB pico para el transformer cuantizado; el repositorio completo ocupa 21,0 GB en disco, por lo que hay que contar con espacio para los pesos y los componentes auxiliares.
- GPU mínima: NVIDIA con 8 GB o más de VRAM y arquitectura sm_80 o superior (RTX 30xx, 40xx, A100, H100, Blackwell). El autor lo ha verificado en una RTX 3060 de 12 GB.
- AMD: ROCm/HIP sobre gfx1100 (RX 7900 XTX, W7900D) y gfx1201 (RX 9070 XT), con compilación mediante `warpbit build` o `csrc/build_hip.sh`.
- Entorno: Linux o WSL2, CUDA Toolkit con `nvcc`, PyTorch 2.3 o superior, Triton 3.0 o superior y `diffusers`.
- Despliegue: el runtime propio WarpBit (repositorio `Lishu-Technologies/WarpBit`), integración con `diffusers` y con ComfyUI. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia: 4,30 s por pasada en RTX 3060 con Full-Turbo; 6,77 s en la variante BF16-v6 y 14,5 s en v0.2 T2.5. No se especifica el throughput en otros modelos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | VRAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2-19B-WarpBit-T2.5 (este) | 19B (2,50 b/w) | 768×512×49f en la medición | 6,86 GiB | other (upstream + runtime AGPL/comercial) | Hugging Face, ModelScope |
| LTX-2-19B-WarpBit-H4 | 19B (4 bits) | no especificada | 10,74 GiB | other | Hugging Face |
| Lightricks/LTX-2 (BF16) | 19B | no especificada | ~36 GiB | licencia de Lightricks | Hugging Face |
| GGUF Q4 de LTX-2 | 19B (~4 bits) | no especificada | ~10,5 GiB (estimado por el autor) | según conversión | no disponible en la información |

La ventaja de esta versión frente a H4 y GGUF Q4 es la reducción de VRAM hasta el rango de 8 GB, a costa de una cuantización más agresiva (2,50 b/w). Frente al BF16, la ganancia es de 5,80 veces en tamaño con cosenos superiores a 0,999 en ambas modalidades según el autor.

## Limitaciones y advertencias

- La cuantización a 2,50 b/w introduce pérdida de fidelidad, aunque el autor reporta cosenos muy altos; conviene validar visual y auditivamente en el caso de uso concreto antes de producción.
- Los datos de rendimiento proceden de una única GPU (RTX 3060) y de una configuración concreta (768×512×49f); el rendimiento en otras tarjetas o resoluciones no está documentado.
- El soporte ROCm/HIP está verificado a nivel de kernel y telemetría, pero el autor reconoce que el throughput y las previsualizaciones por modelo se midieron en NVIDIA; no hay cifras equivalentes para AMD.
- La licencia es "other": los pesos derivan de `Lightricks/LTX-2` con su licencia personalizada y el runtime WarpBit se distribuye bajo AGPL-3.0 o licencia comercial. Es obligatorio revisar ambas antes de un uso comercial.
- Solo se declaran prompts en inglés y chino; el comportamiento en castellano no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente de la comunidad.
- Riesgo de alucinación visual y auditiva inherente a los modelos de difusión: el audio generado puede no corresponderse con la escena o contener artefactos, y el vídeo puede presentar incoherencias temporales.
- Requiere compilar el runtime con CUDA Toolkit y Triton, lo que añade complejidad de despliegue frente a un checkpoint estándar de `diffusers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jugan1996/LTX-2-19B-WarpBit-T2.5
- Modelo base: https://huggingface.co/Lightricks/LTX-2
- Variante H4-Chirp de 4 bits: https://huggingface.co/Jugan1996/LTX-2-19B-WarpBit-H4
- Repositorio del runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetría cruda v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Documentación de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/LTX-2-19B-WarpBit-T2.5
