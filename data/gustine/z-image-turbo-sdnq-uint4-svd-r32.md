# gustine/Z-Image-Turbo-SDNQ-uint4-svd-r32

## Resumen

Z-Image-Turbo-SDNQ-uint4-svd-r32 es una versión cuantizada a 4 bits del modelo de generación de imágenes Tongyi-MAI/Z-Image-Turbo, publicada por el usuario gustine como respaldo de la cuantización original de Disty0. Utiliza la técnica SDNQ (un esquema de cuantización de tipo entero con descomposición SVD de rango 32) para reducir el peso del modelo de 12,3 GB en BF16 a aproximadamente 3,5 GB, manteniendo la arquitectura del transformer de difusión original.

El modelo está pensado para inferencia de texto a imagen de alta calidad con muy pocos pasos de denoising (9 pasos en el ejemplo de la model card, con `guidance_scale=0.0`). Es relevante porque permite ejecutar un modelo de generación de imágenes de 3.276 millones de parámetros en GPUs de consumo con VRAM limitada, manteniendo el pipeline `ZImagePipeline` de diffusers y la compatibilidad con matmul cuantizado en GPUs AMD, Intel ARC y Nvidia.

Al tratarse de una cuantización post-entrenamiento de un modelo base ya compacto, el objetivo principal es reducir el requisito de memoria sin necesidad de reentrenar, y la licencia Apache 2.0 facilita su uso en aplicaciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (pipeline ZImagePipeline / Z-Image-Turbo) |
| Parametros totales | 3.276.637.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UINT4 con SVD de rango 32 (SDNQ); el repo tambien se etiqueta como 8-bit |
| Idiomas soportados | no disponible (modelo texto-a-imagen; el prompt del ejemplo esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

El modelo es una cuantización a 4 bits del Z-Image-Turbo de Tongyi-MAI. La arquitectura subyacente es un transformer de difusión dentro del pipeline `ZImagePipeline` de diffusers. La cuantización SDNQ aplica cuantización entera de 4 bits (UINT4) con una descomposición SVD de rango 32 para compensar la pérdida de precisión, y se aplica tanto al transformer como al text encoder según el ejemplo de uso.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o refinamiento) no están disponibles en la información proporcionada. El repositorio no documenta un entrenamiento adicional propio: es un checkpoint de cuantización post-entrenamiento del modelo original. La model card incluye una comparación visual entre el modelo BF16 original (12,3 GB) y la versión SDNQ UINT4 (3,5 GB), pero no reporta métricas cuantitativas de degradación.

## Capacidades

- Generación de imágenes texto-a-imagen mediante `ZImagePipeline` de diffusers.
- Inferencia con muy pocos pasos: el ejemplo usa `num_inference_steps=9` y `guidance_scale=0.0`.
- Soporte de prompts detallados en inglés (el ejemplo incluye un prompt largo con múltiples elementos descriptivos).
- Compatibilidad con matmul cuantizado INT8 mediante `apply_sdnq_options_to_model(..., use_quantized_matmul=True)` en GPUs AMD, Intel ARC y Nvidia.
- Soporte opcional de `torch.compile` para acelerar la inferencia.
- Descarga en CPU mediante `pipe.enable_model_cpu_offload()`.
- No se documentan capacidades de tool calling, agentes, visión de entrada ni multilingüismo en la información disponible.

## Casos de uso

- Generación de ilustraciones en un portátil o equipo de escritorio con GPU de consumo: con ~3,5 GB en UINT4 y el ejemplo usando `enable_model_cpu_offload()`, el modelo cabe en GPUs con 8 GB de VRAM y permite generar imágenes de 1024x1024 en pocos pasos.
- Prototipado rápido de prompts en investigación: la inferencia en 9 pasos acelera la iteración sobre prompts y parámetros de muestreo sin requerir hardware dedicado.
- Aplicaciones de diseño asistido por texto: el modelo puede integrarse en herramientas que conviertan descripciones de producto o escenas en bocetos visuales, aprovechando la licencia Apache 2.0 para uso comercial.
- Generación de arte conceptual y material de marketing: el ejemplo de la model card genera retratos detallados con vestuario y elementos decorativos, adecuado para pruebas de concepto visuales.
- Pipelines de generación de datos sintéticos para entrenamiento de modelos de visión: la generación rápida permite producir lotes de imágenes etiquetadas por prompt en entornos con recursos limitados.
- Demos y herramientas de terceros que consumen modelos diffusers: al ser compatible con `diffusers.ZImagePipeline` y exponer pesos en safetensors, se integra directamente en aplicaciones existentes del ecosistema diffusers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una comparación visual cualitativa entre el modelo BF16 original (12,3 GB) y la versión SDNQ UINT4 (3,5 GB), sin métricas numéricas (FID, CLIP score u otras).

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 3,5 GB para los pesos en UINT4; el modelo BF16 original ocupa 12,3 GB.
- GPU recomendadas: el ejemplo habilita matmul cuantizado INT8 en GPUs AMD, Intel ARC y Nvidia; usa `enable_model_cpu_offload()` para reducir la posición de memoria.
- Encaje en GPU de consumo: sí, con ~3,5 GB de pesos es viable en GPUs con 8 GB o más de VRAM; con GPU de 6 GB puede requerir offloading adicional.
- Opciones de despliegue: diffusers (`ZImagePipeline`), con soporte de `torch.compile`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas de texto, no aplicables a este pipeline de difusión).
- Latencia y throughput: no disponibles (el ejemplo usa 9 pasos de inferencia, pero no se reportan tiempos medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Licencia | Contexto / pasos |
|---|---|---|---|---|---|
| Z-Image-Turbo-SDNQ-uint4-svd-r32 | 3.276.637.248 | UINT4 + SVD r32 (SDNQ) | ~3,5 GB | Apache 2.0 | 9 pasos en ejemplo |
| Tongyi-MAI/Z-Image-Turbo (BF16) | 3.276.637.248 | BF16 | 12,3 GB | Apache 2.0 (heredada) | 9 pasos en ejemplo |
| Disty0/Z-Image-Turbo-SDNQ-uint4-svd-r32 | 3.276.637.248 | UINT4 + SVD r32 | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks ni de información de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la fidelidad de las imágenes frente al modelo BF16 original; la model card solo ofrece una comparación visual sin métricas cuantitativas.
- Riesgo de alucinación visual y de textos mal renderizados en las imágenes generadas, como en cualquier modelo texto-a-imagen; no hay evaluación documentada.
- Sesgos conocidos del modelo base no disponibles.
- Idiomas soportados no documentados formalmente; el ejemplo usa solo inglés.
- La etiqueta del repositorio incluye `8-bit` además de `4-bit`, lo que puede generar confusión sobre la precisión real de los pesos.
- El repositorio es un respaldo de Disty0/Z-Image-Turbo-SDNQ-uint4-svd-r32; para uso en producción conviene referenciar el original o verificar cuál se mantiene.
- Licencia Apache 2.0: uso comercial permitido según la licencia del modelo base, pero no se ofrece garantía ni soporte documentado por parte del autor del respaldo.
- Sin datos de latencia, throughput ni calidad medidos, no es posible garantizar su comportamiento en producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/gustine/Z-Image-Turbo-SDNQ-uint4-svd-r32
- Repositorio original de la cuantización: https://huggingface.co/Disty0/Z-Image-Turbo-SDNQ-uint4-svd-r32
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Repositorio SDNQ: https://github.com/Disty0/sdnq
