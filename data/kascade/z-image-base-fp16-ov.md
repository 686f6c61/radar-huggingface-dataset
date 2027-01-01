# kascade/z-image-base-fp16-ov

## Resumen

Z-Image Base FP16 OV es una conversión no oficial del modelo de generación de texto a imagen Z-Image Base, desarrollada originalmente por Tongyi-MAI (通义实验室, Alibaba), a formato OpenVINO IR en precisión fp16 con formas dinámicas. La conversión la mantiene el usuario de Hugging Face `kascade` y no cuenta con aval del autor original. El modelo resuelve la generación de imágenes fotorrealistas a partir de prompts textuales en entornos Intel (GPU Arc, CPU, iGPU), permitiendo inferencia local sin depender de CUDA ni de GPUs de NVIDIA.

El modelo subyacente es un Diffusion Transformer (DiT) de flujo único (S3-DiT) de 6,15 mil millones de parámetros, acompañado de un text encoder Qwen3-4B y un VAE. Al ser la variante Base (no destilada), requiere CFG con negative prompt y entre 28 y 50 pasos de muestreo, lo que lo diferencia de variantes destiladas más rápidas pero menos controlables.

Su relevancia actual radica en que es una de las primeras conversiones de Z-Image a OpenVINO que funciona en hardware Intel consumer (Arc B370 iGPU), con un pipeline completo en Python mediante `openvino-genai`, y con variantes cuantizadas int8 e int4 disponibles para CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (S3-DiT, flujo único) con text encoder Qwen3-4B y VAE |
| Parametros totales | 6,15 B (transformer) + 4 B (text encoder) + VAE; ~10,2 B en total |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión, no de contexto textual) |
| Tipos de cuantizacion | fp16 (esta variante), int8, int4 (variantes separadas), GGUF (variante separada) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (fp16, formas dinámicas); tokenizer/detokenizer también en IR |

Componentes y tamaños en esta variante fp16:

| Componente | Precision | Tamano |
|---|---|---|
| transformer (6,15 B) | fp16 | 11,74 GB |
| text_encoder (Qwen3-4B) | fp16 | 7,48 GB |
| vae_decoder / vae_encoder | fp16 | 0,09 / 0,07 GB |
| tokenizer (OpenVINO IR) | — | ~7 MB |
| Total | — | ~18,95 GB |

## Arquitectura y entrenamiento

Z-Image Base es un Diffusion Transformer de flujo único (S3-DiT) de 6,15 B de parámetros que procesa las embeddings textuales del prompt junto con el latente de ruido en un único flujo de atención, en lugar de la arquitectura de doble flujo típica de modelos como SDXL o FLUX. El text encoder es Qwen3-4B, lo que aporta una comprensión semántica del prompt más rica que CLIP o T5 en su rango de tamaño. El VAE se encarga de codificar y decodificar entre espacio latente y píxeles.

Esta conversión a OpenVINO no modifica los pesos ni realiza entrenamiento alguno: es una traducción de diffusers a OpenVINO IR. Los cambios técnicos introducidos por el conversor son la exportación por componentes (cada uno en un proceso separado), la conversión a formas dinámicas y la descomposición del GroupNorm del VAE en operadores básicos de media y varianza para compatibilidad con bf16. Se incluyen scripts de reproducción para exportación y cuantización con NNCF. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto a imagen en resoluciones de 512 a 2048 píxeles (múltiplos de 16).
- Soporte de CFG y negative prompt, al ser la variante Base no destilada.
- Control fino del resultado mediante guidance_scale (3,0–5,0) y pasos de muestreo (28–50).
- Reproducibilidad mediante `rng_seed`.
- Text encoder Qwen3-4B, con mejor seguimiento de prompts complejos que encoders CLIP/T5 pequeños.
- Ejecución en hardware Intel: GPU Arc, iGPU y CPU mediante `openvino-genai`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de texto a imagen).
- No soporta visión ni audio (entrada solo textual, salida imagen RGB uint8).
- Capacidades multilingües: no disponibles/documentadas en la información proporcionada.

## Casos de uso

- Generación de imágenes en equipos Intel sin GPU NVIDIA: gracias a OpenVINO IR, el modelo puede ejecutarse en iGPU Intel Arc (B370) o CPU, permitiendo prototipado local de texto a imagen en portátiles Core Ultra sin CUDA.
- Iteración creativa con control negativo: al ser variante Base con CFG y negative_prompt, es adecuado para tareas donde se necesita excluir artefactos concretos (marcas de agua, deformidades) con control explícito.
- Generación de ilustraciones fotorrealistas de alta resolución: soporta hasta 2048×2048, apto para prototipos de diseño editorial o generación de fondos fotográficos.
- Investigación comparativa de diffusion transformers: el formato OpenVINO con formas dinámicas facilita benchmarkear S3-DiT frente a modelos de doble flujo en entornos Intel.
- Integración en pipelines de imagen por lotes en CPU: las variantes int8 e int4 (9,58 GB y 5,25 GB) permiten desplegar generación de imágenes en servidores sin GPU, aceptando mayor latencia.
- Pruebas de cuantización y compatibilidad OpenVINO: útil para desarrolladores que quieran validar exportaciones fp16/int8/int4 y comportamiento de VAE en bf16 sobre hardware Intel.
- Generación reproducible con seed fija: para datasets sintéticos o pruebas A/B con condiciones controladas (steps, guidance, seed constantes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, FID, CLIPScore, etc.). Sí se proporcionan mediciones de latencia de inferencia:

| Resolucion | Tiempo (28 pasos, CFG 4.0, bf16) | Por paso |
|---|---|---|
| 512×512 | 67,8 s | 2,42 s/paso |
| 1024×1024 | 173,7 s | 6,20 s/paso |

Condiciones: Intel Arc B370 iGPU / Core Ultra 5 338H / 32 GB RAM / OpenVINO GenAI 2026.5.1, text encoder + transformer en GPU, VAE en CPU. Carga y primera compilación: ~47–49 s.

## Requisitos de hardware

- VRAM/espacio de pesos: ~19 GB en fp16 (transformer 11,74 GB + text encoder 7,48 GB + VAE 0,16 GB). En int8 baja a 9,58 GB y en int4 a 5,25 GB.
- GPU recomendadas: Intel Arc (discretas e iGPU Arc B370); funciona en CPU (lento, con matemáticas f32). No hay datos para A100, H100 o RTX 4090 (la conversión es específica de OpenVINO).
- Compatibilidad con GPU de consumo: específicamente diseñada para GPU Intel Arc iGPU; el autor reporta funcionamiento en Arc B370. La ejecución en consumer GPU NVIDIA no es el objetivo de esta conversión.
- Despliegue: `openvino-genai >= 2026.5.1` (`Text2ImagePipeline`), script `scripts/run_zimage_base.py`, y exportación/quantización con `openvino`, `optimum-intel`, `nncf`, `diffusers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato); la variante GGUF existe aparte para stable-diffusion.cpp.
- Ajuste crítico: usar `INFERENCE_PRECISION_HINT="bf16"` para el transformer y text encoder en GPU, y situar el VAE en CPU (fp32). Con fp16 por defecto en GPU se producen NaN y salida negra.
- Latencia y throughput: 512² en 67,8 s y 1024² en 173,7 s (28 pasos, CFG) en Arc B370. El autor reporta ~154 s con f32 en debug a 512² 4 pasos.
- Limitación adicional: el NPU de OpenVINO no está soportado porque requiere formas estáticas y esta conversión usa formas dinámicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kascade/z-image-base-fp16-ov | ~10,2 B (transformer 6,15 B + TE 4 B) | No disponible (difusión) | Apache-2.0 | OpenVINO IR, Hugging Face |
| Tongyi-MAI/Z-Image (original) | ~10,2 B | No disponible (difusión) | Apache-2.0 | Diffusers, Hugging Face |
| kascade/z-image-base-int8-ov | mismos pesos int8 | No disponible | Apache-2.0 | OpenVINO IR int8 (CPU) |
| kascade/z-image-base-gguf | mismos pesos GGUF | No disponible | Apache-2.0 | GGUF para stable-diffusion.cpp |

No se dispone de datos de rendimiento comparado con otras familias (FLUX, SDXL) en la información proporcionada; la comparativa se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- Conversión no oficial: no cuenta con aval de Tongyi-MAI; el autor indica que el repositorio se eliminará si el autor original lo solicita.
- Riesgo de NaN y salida negra si se usa fp16 por defecto en GPU Intel: las activaciones intermedias superan el rango de fp16 (65504). Es obligatorio bf16 en transformer/text encoder y VAE en CPU.
- Variantes int8 e int4 solo recomendadas para CPU; en GPU no están soportadas con bf16 por falta de los operadores de cuantización dinámica de pesos en bf16.
- Rendimiento lento en iGPU: ~3 minutos para 1024² en Arc B370, no apto para flujos de tiempo real.
- Número alto de pasos y CFG obligatorios (28–50 pasos) por ser variante base no destilada, con doble forward por paso.
- NPU de OpenVINO no soportado (formas dinámicas).
- Sesgos y alucinaciones: no hay documentación específica en la información proporcionada; como modelo de imagen generativa, puede fabricar contenido visual plausible pero incorrecto.
- Idiomas soportados no declarados oficialmente en esta ficha; el prompt se pasa por un text encoder Qwen3-4B.
- No apto para tareas de texto, código, razonamiento ni tool calling al ser un pipeline text-to-image.
- Licencia Apache-2.0 del modelo base; la conversión conserva esa licencia, con la salvedad de la falta de aval oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kascade/z-image-base-fp16-ov
- Modelo original: https://huggingface.co/Tongyi-MAI/Z-Image
- Variante int8: https://huggingface.co/kascade/z-image-base-int8-ov
- Variante int4: https://huggingface.co/kascade/z-image-base-int4-ov
- Variante GGUF: https://huggingface.co/kascade/z-image-base-gguf
