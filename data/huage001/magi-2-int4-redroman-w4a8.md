# Huage001/MAGI-2-INT4-RedRoman-W4A8

## Resumen

MAGI-2-INT4-RedRoman-W4A8 es una cuantización a 4 bits del modelo de generación de vídeo a partir de texto MAGI-2, desarrollado originalmente por Sand AI y adaptada de forma independiente por el usuario Huage001 mediante la receta RedRoman. El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 36 capas MoE y proyecciones densas, y esta versión cuantiza únicamente los expertos enrutados para reducir el espacio en disco a entre 264 y 278 GiB según el formato de checkpoint, frente a los 1076,5 GB del repositorio completo.

La relevancia de esta ficha radica en que ofrece tres formatos de cuantización INT4 (INT4-G64, MXFP4 y NVFP4) compatibles con distintos backends y aceleradores: A100 para W4A4 nativo, Ascend 910B para W4A16 y Ascend 950DT o GPUs NVIDIA SM100/SM120 para W4A4 con NVFP4. La generación base se apoya en modelos auxiliares como Qwen3.5-27B y los VAE de Wan 2.2, EAR y TurboVAED, e incorpora etapas opcionales de superresolución con LTX-2.5 y Wan 2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (36 capas MoE) con proyecciones densas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 firmado (W4A4/W4A16, grupos de 64), MXFP4 (grupos de 32), NVFP4 (grupos de 16) |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement v1.0 |
| Formato de pesos | safetensors (1.152 shards de expertos y 41 shards densos por checkpoint) |

## Arquitectura y entrenamiento

El modelo base MAGI-2 se estructura como una red de mezcla de expertos con 36 capas MoE y un conjunto de 41 shards densos. La versión cuantizada conserva los pesos calibrados del original byte a byte en el checkpoint INT4-G64, mientras que MXFP4 y NVFP4 emplean disposiciones diferentes con rotación H32 y suavizado Gate/Up por cabeza, dejando la proyección Down sin suavizar. La receta RedRoman aplica SmoothQuant y ajuste por error cuadrático medio (MSE) en INT4-G64, y el backend de inferencia determina la precisión de activación (W4A4 o W4A16).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base. El repositorio incluye estadísticas latentes de audio y dos índices JSON, además de un archivo SHA256.json para verificar los 1.196 archivos por checkpoint.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video).
- Generación base asistida por Qwen3.5-27B como modelo de lenguaje auxiliar.
- Decodificación mediante Wan 2.2 VAE, EAR VAE y TurboVAED.
- Superresolución opcional con LTX-2.5 (DiT, VAE de audio y vídeo, dos upscalers) y Wan 2.1.
- Integración con FlashVSR v1.1 para etapas de upscaling avanzadas.
- Soporte de distintos formatos de cuantización según el hardware (A100, Ascend 910B, Ascend 950DT, NVIDIA SM100/SM120).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de clips publicitarios a partir de guiones de texto: el pipeline text-to-video permite producir vídeo directamente desde descripciones textuales, y las etapas de superresolución con LTX-2.5 o Wan 2.1 elevan la resolución final para entregables de calidad.
- Prototipado rápido de storyboards: los tres checkpoints INT4 reducen el espacio en disco a unos 265-278 GiB, lo que permite desplegar el modelo en un único nodo con A100 o Ascend y generar variaciones de escenas antes de invertir en renderizado completo.
- Investigación sobre cuantización de modelos MoE: la disponibilidad de INT4-G64, MXFP4 y NVFP4 con recetas documentadas (SmoothQuant, rotación H32, suavizado Gate/Up) permite comparar precisiones de activación W4A4 y W4A16 en un mismo modelo.
- Armonización de audio y vídeo: el repositorio incluye estadísticas latentes de audio y la etapa LTX-2.5 incorpora VAE de audio, lo que habilita la generación conjunta de pistas sonoras sincronizadas.
- Despliegue en hardware no NVIDIA: el checkpoint MXFP4 está orientado a Ascend 950DT y el INT4-G64 a Ascend 910B en modo W4A16, lo que facilita la inferencia en infraestructura Huawei sin depender de GPUs NVIDIA.
- Upcaling de vídeo existente: el uso de FlashVSR v1.1 con los ficheros projector.safetensors y decoder_head.safetensors de Upsampler_Wan21 permite aplicar superresolución a material ya generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el modelo ocupa entre 264,31 GiB (MXFP4) y 277,81 GiB (NVFP4) en disco por checkpoint, más unos 55,34 GiB de ficheros auxiliares.
- GPU recomendadas: NVIDIA A100 (INT4-G64 en W4A4 nativo, NVFP4 con implementación de referencia), NVIDIA SM100 y SM120 (NVFP4 W4A4 con kernels nativos), Ascend 910B (INT4-G64 en W4A16) y Ascend 950DT (MXFP4 en W4A4).
- No cabe en GPU de consumo: el volumen de pesos (más de 260 GiB por checkpoint) excede la memoria de tarjetas como la RTX 4090.
- Opciones de despliegue: el repositorio incluye scripts propios (`prepare_base.py --aux` y `prepare_quant.py --quant int4|mxfp4|nvfp4 --source download`) y descarga mediante `huggingface_hub`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-INT4-RedRoman-W4A8 | no disponible (MoE, 36 capas) | no disponible | no disponible | MAGI Model Community License v1.0 | Hugging Face, 45 descargas |
| sand-ai/MAGI-2 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| LTX-2.5 | no disponible | no disponible | no disponible | Licencia propia de Lightricks | Requiere solicitud y cuenta autorizada |
| Wan 2.1 / Wan 2.2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (Wan-AI) |

Los modelos comparables identificados en la documentación (MAGI-2 base, LTX-2.5 y Wan 2.1/2.2) aparecen únicamente como componentes o referencias de licencia, sin datos públicos de parámetros, contexto o benchmarks en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser un modelo text-to-video, puede heredar sesgos del dataset de entrenamiento del modelo base, no documentado.
- Riesgo de alucinación visual y semántica en la generación de vídeo: no se han publicado evaluaciones de fidelidad al prompt.
- La cuantización INT4 puede degradar la calidad respecto al modelo BF16 original; solo los expertos enrutados están cuantizados y la proyección Down queda sin suavizar en MXFP4 y NVFP4.
- Licencia restrictiva: el uso comercial del modelo, sus derivados o sus salidas requiere autorización previa por escrito según la Sección III de la MAGI Model Community License Agreement. La Sección V.2 restringe el uso para desarrollar o mejorar otros modelos de IA.
- Los componentes de terceros (LTX-2.5, Wan 2.1/2.2, Qwen3.5-27B, EAR VAE, FlashVSR, UniLatent) mantienen sus licencias respectivas; UniLatent conserva la licencia MIT.
- El modelo requiere una cantidad de espacio en disco muy elevada (más de 260 GiB por checkpoint y 55,34 GiB adicionales de ficheros auxiliares) y verificación de integridad mediante SHA256.json antes de su uso.
- No se documentan idiomas soportados, por lo que el multilingüismo no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Huage001/MAGI-2-INT4-RedRoman-W4A8
- Repositorio Economic-MAGI-2 (model card citada): https://huggingface.co/Huage001/Economic-MAGI-2
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Receta RedRoman: https://github.com/RedRoman/MAGI-2-INT4
- Licencia MAGI: https://huggingface.co/Huage001/Economic-MAGI-2/blob/main/LICENSE
- NOTICE: https://huggingface.co/Huage001/Economic-MAGI-2/blob/main/NOTICE
- Modificaciones: https://huggingface.co/Huage001/Economic-MAGI-2/blob/main/MODIFICATIONS.md
- Guía MXFP4: https://huggingface.co/Huage001/Economic-MAGI-2/blob/main/MXFP4/README.md
- Guía NVFP4: https://huggingface.co/Huage001/Economic-MAGI-2/blob/main/NVFP4/README.md
- Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Wan 2.2 TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- EAR VAE: https://huggingface.co/earlab/EAR_VAE
- TurboVAED: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- UniLatent support profiles: https://huggingface.co/RedRoman/UniLatent/tree/main/support_profiles
- Wan 2.1 T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Upsampler LTX25: https://huggingface.co/Huage001/Economic-MAGI-2/tree/main/Upsampler_LTX25
- Upsampler Wan21: https://huggingface.co/Huage001/Economic-MAGI-2/tree/main/Upsampler_Wan21
- Lightricks LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- FlashVSR v1.1: https://huggingface.co/JunhaoZhuang/FlashVSR-v1.1
- FlashVSR conditioning fijo: https://huggingface.co/deAPI-ai/flashvsr-v1-1
