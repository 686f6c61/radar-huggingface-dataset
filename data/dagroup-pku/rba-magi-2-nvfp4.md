# DAGroup-PKU/RBA-MAGI-2-NVFP4

## Resumen

RBA-MAGI-2-NVFP4 es un checkpoint pre-cuantizado en NVFP4 del transformer de generación conjunta de audio y vídeo `sand-ai/MAGI-2`, desarrollado por el grupo DAGroup-PKU. El modelo original tiene 482.000 millones de parámetros totales y 40 capas, y está orientado a la tarea text-to-video con salida de audio y vídeo sincronizados. Esta variante comprime el checkpoint BF16 de 898,81 GiB a 277,81 GiB (factor 3,24x) mediante cuantización FP4 (`E2M1` con escalas `E4M3FN` por bloques de 16 elementos).

La relevancia de esta versión radica en su integración con el motor de inferencia open source `DAGroup-PKU/RBA-MAGI-2`, que permite ejecutar el modelo sin offload en 8 GPUs Blackwell o en una única tarjeta de 96 GB (en modo Full-RAM o en modo 64 GB de DRAM + NVMe), lo que reduce de forma drástica la barrera de hardware para un modelo de casi medio billón de parámetros.

El checkpoint conserva en BF16/FP32 los 784 tensores no expertos de alta sensibilidad (capas multimodales, atención GQA con attention sinks, routers, normas, embeddings, shared expert y el `split_linear` del enrutado Top-8/256), y solo cuantiza los pesos de los expertos enrutados de las capas 2 a 37.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas, GQA 64:8, attention sinks, shared expert y HyperConnection (`mHC`) de 4 flujos en Capas 38-39 |
| Parametros totales | 482B (según model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4: `E2M1` empaquetado en uint8 + escalas `float8_e4m3fn` por bloque de 16 con `global_gain = 1024.0`, layout swizzled `32x4x4` (CuTe); tensores sensibles en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible (derivada de `sand-ai/MAGI-2`, sujeta a su LICENSE y NOTICE) |
| Formato de pesos | safetensors (37 shards, 277,81 GiB) |

## Arquitectura y entrenamiento

El modelo base `sand-ai/MAGI-2` es un transformer MoE de 40 capas y 482B parámetros para generación conjunta de audio y vídeo a partir de texto. La arquitectura incluye atención con GQA de 64 cabezas sobre 8 (64:8) y attention sinks, un módulo `MultiHeadMoE` con enrutado discreto Top-8 sobre 256 expertos por capa, un `shared_expert` común y `HyperConnection` (`mHC`) de 4 flujos en las capas multimodales `mm_layers = [0, 1, 38, 39]`. El modelo se describe (en los datos del autor) como un sistema de integración por 16 pasos de Euler, lo que sugiere un esquema de difusión o flow-matching en el espacio latente.

En esta versión NVFP4, la cuantización se aplica únicamente a los pesos de los expertos enrutados de las capas 2 a 37 (`W_gate_up` y `W_down`), mientras que los 784 tensores no expertos se mantienen en BF16/FP32 para preservar la fidelidad del enrutado. La model card reporta, en capas muestreadas (02, 19 y 37), una similitud coseno superior a 0,9965 y un error L2 relativo de ~0,082 respecto a los pesos BF16 originales. No se proporcionan datos sobre el dataset de entrenamiento, el número de tokens vistos ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado.
- Generación conjunta de audio y vídeo (audio-video generation).
- Arquitectura MoE con enrutado discreto Top-8/256 a lo largo de 16 pasos de Euler.
- Capas multimodales dedicadas (`mm_layers = [0, 1, 38, 39]`) para el manejo de entradas de texto, vídeo y audio.
- Integración con el motor de inferencia `RBA-MAGI-2` para backends `pro6000` (SM120) y `b300` (SM100/SM103).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Generación de clips de vídeo con audio sincronizado para creadores de contenido: el modelo produce conjuntamente pista visual y sonora a partir de un prompt textual, lo que reduce el trabajo de post-producción.
- Prototipado de escenas para cine o publicidad: permite generar borradores de plano con audio ambiente y diálogos básicos en un único paso de inferencia.
- Investigación en generación multimodal: sirve como referencia reproducible de un modelo de casi 500B parámetros en formato FP4, útil para estudiar el impacto de la cuantización en la calidad de vídeo y audio.
- Síntesis de vídeo para simulación y entornos virtuales: generación de escenas con audio de referencia para entrenamiento de modelos de percepción o conducción autónoma.
- Generación de contenido para doblaje o localización: el modelo base puede generar audio alineado con la escena visual, lo que facilita pipelines de localización lingüística.
- Despliegue en entornos con recursos limitados: gracias al modo `nvme_64g` del motor RBA-MAGI-2, puede ejecutarse en una única tarjeta de 96 GB con DRAM de 64 GB + almacenamiento NVMe, adecuado para prototipos en clústeres pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta métricas de reconstrucción de pesos (similitud coseno y error L2) frente al checkpoint BF16, no métricas de calidad de vídeo o audio (como FVD, CLAP o ViCLIP).

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 277,81 GiB en NVFP4; para inferencia en memoria se requiere un total de ~278 GiB de memoria combinada entre GPUs (o GPU + DRAM + NVMe según el modo).
- 8x GPU Blackwell para el modo sin offload (por ejemplo, 8x RTX PRO 6000 SM120 o 8x B300 SM100/SM103).
- Una única tarjeta de 96 GB en modo `--dram-mode in_memory` (Full-RAM) o `--dram-mode nvme_64g` (64 GB DRAM + NVMe).
- GPU compatibles: NVIDIA Blackwell B300 (SM100/SM103) y RTX PRO 6000 (SM120). No se documenta soporte para RTX 4090, A100 ni H100.
- No cabe en GPUs de consumo (RTX 4090, RTX 5090) dado el tamaño del checkpoint.
- Opciones de despliegue: motor `DAGroup-PKU/RBA-MAGI-2` con flag `--kernel-backend pro6000` o `--kernel-backend b300`. Los encoders de texto (`Qwen3.5-27B`) y los decoders VAE (`turbo_vae`, `ear_vae`, `vae`) se cargan desde `sand-ai/MAGI-2`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RBA-MAGI-2-NVFP4 | 482B | no disponible | NVFP4 (E2M1 + E4M3FN bloque-16) | no disponible | Hugging Face, 182 descargas, 8 likes |
| `sand-ai/MAGI-2` | 482B | no disponible | BF16 (898,81 GiB) | no disponible | Hugging Face (base de este checkpoint) |
| Otros modelos text-to-video MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas, ni de modelos MoE equivalentes de generación conjunta de audio y vídeo en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible explícitamente: la model card indica que el checkpoint está sujeto a la LICENSE y NOTICE de `sand-ai/MAGI-2`, pero esas condiciones no figuran en la información disponible; verificar antes de uso comercial.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no documentado; al ser un modelo generativo multimodal puede producir contenido incoherente o no fiel al prompt.
- Limitaciones de idioma y contexto: no disponibles.
- La cuantización NVFP4 reduce la precisión de los pesos de expertos (error L2 relativo ~0,082), lo que puede degradar la fidelidad audiovisual frente al checkpoint BF16 original.
- El modelo requiere hardware Blackwell específico (SM100/SM103/SM120) y 278 GiB de almacenamiento/memoria; no es ejecutable en GPUs no Blackwell sin soporte de kernels NVFP4.
- El uso en producción exige el motor `RBA-MAGI-2` y la carga de componentes auxiliares (encoder de texto Qwen3.5-27B y VAEs) desde el repositorio base, lo que complica el despliegue.
- No hay información sobre latencia, throughput ni requisitos térmicos/energéticos en el modo de 8 GPUs o en modo NVMe.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/DAGroup-PKU/RBA-MAGI-2-NVFP4
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Motor de inferencia: https://github.com/DAGroup-PKU/RBA-MAGI-2
