# llmware/z-image-mlx

## Resumen

Z-Image-Turbo-mflux-4bit es una versión cuantizada a 4 bits de los pesos del modelo Z-Image-Turbo, desarrollado por Tongyi Lab (Alibaba), un modelo de generación de imágenes texto-a-imagen de 6.000 millones de parámetros con arquitectura DiT (Diffusion Transformer) de flujo único. Esta variante ha sido publicada por el usuario llmware y cuantizada originalmente por filipstrand, y está empaquetada para ser compatible con MFLUX y MLX en macOS con Apple Silicon.

El modelo base destaca por su eficiencia: genera imágenes de alta calidad en tan solo 9 pasos de difusión, lo que lo convierte en uno de los modelos de código abierto más rápidos de su categoría. La cuantización a 4 bits reduce el tamaño del repositorio a 5,9 GB, facilitando su ejecución en equipos con memoria unificada limitada, como portátiles Mac.

Esta ficha documenta la variante cuantizada distribuida por llmware. La información disponible sobre el modelo base es limitada en la model card proporcionada, por lo que varios parámetros técnicos se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de flujo único, 6B |
| Parámetros totales | 6.000 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen) |
| Tipos de cuantización | 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con MFLUX y MLX) |

## Arquitectura y entrenamiento

Z-Image-Turbo emplea una arquitectura DiT (Diffusion Transformer) de flujo único con 6.000 millones de parámetros, orientada a la generación de imágenes a partir de texto. El modelo base está diseñado para converger en solo 9 pasos de muestreo, lo que reduce drásticamente el coste computacional frente a modelos de difusión tradicionales que requieren decenas de pasos.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens o imágenes utilizadas, ni sobre si se aplicaron técnicas de ajuste fino como RLHF o DPO. La variante aquí documentada es una cuantización a 4 bits de los pesos originales, realizada por filipstrand y redistribuida por llmware para su uso con el framework MFLUX en macOS con MLX.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image).
- Generación rápida en 9 pasos de difusión, optimizada para baja latencia.
- Ejecución en Apple Silicon mediante MLX y MFLUX.
- Pesos cuantizados a 4 bits para reducir el uso de memoria.
- No se documentan capacidades de edición de imagen, inpainting, control por pose o generación condicionada adicionales.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de difusión).

## Casos de uso

- Generación rápida de ilustraciones en local en equipos Mac con Apple Silicon: gracias a la cuantización 4-bit y a los 9 pasos de muestreo, se pueden producir imágenes en segundos sin depender de servicios en la nube.
- Prototipado de conceptos visuales para diseño de producto: permite iterar rápidamente sobre ideas de imagen con un modelo de 6B ejecutándose en memoria unificada.
- Creación de material gráfico para blogs y documentación técnica: útil para generar ilustraciones de apoyo en flujos de trabajo de desarrolladores que ya utilizan macOS.
- Evaluación de modelos de difusión en investigación: sirve como referencia cuantizada para comparar calidad y velocidad frente a otras variantes del modelo base.
- Integración en pipelines de generación de contenido en local: al ejecutarse con MFLUX, puede llamarse desde scripts de Python en un flujo automatizado de creación de assets.
- Demostraciones y pruebas de concepto en entornos con recursos limitados: el tamaño de 5,9 GB permite cargar el modelo en portátiles con 16-32 GB de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 5,9 GB en pesos 4-bit; se recomienda al menos 8-16 GB de memoria unificada en Apple Silicon para cargar el modelo y ejecutar la inferencia con margen.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con MLX; no se documenta soporte para GPU NVIDIA en esta variante concreta.
- Compatibilidad con GPU de consumo: diseñado específicamente para Mac con memoria unificada; no se indica compatibilidad con RTX 4090 u otras GPU de consumo NVIDIA.
- Opciones de despliegue: MFLUX y MLX (macOS). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo base se caracteriza por generar en 9 pasos, pero no se proporcionan cifras concretas de tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos de muestreo | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-mflux-4bit (esta variante) | 6B | 9 | 4-bit | Apache 2.0 | Hugging Face, MFLUX/MLX |
| Z-Image-Turbo (base) | 6B | 9 | pesos completos | Apache 2.0 | Hugging Face, Tongyi-MAI |
| Otras variantes cuantizadas de Z-Image-Turbo | 6B | 9 | no disponible | Apache 2.0 | Hugging Face |

No se dispone de información suficiente para comparar con modelos de generación de imagen de otros autores (por ejemplo, familias SDXL o Flux) en términos de benchmarks o rendimiento medido.

## Limitaciones y advertencias

- La cuantización a 4 bits puede introducir pérdida de calidad en las imágenes generadas respecto a los pesos completos del modelo base; no se documenta una evaluación cuantitativa de esta degradación.
- No se dispone de información sobre sesgos del modelo base ni sobre sesgos introducidos por la cuantización.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir contenido inexacto o no fiel a la descripción textual.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Z-Image-Turbo en su repositorio original.
- Esta variante está orientada exclusivamente a MLX/MFLUX en macOS; no es directamente utilizable en entornos CUDA sin reconversión de pesos.
- No se documentan idiomas soportados para los prompts; se recomienda validar el comportamiento con prompts en castellano.
- No se proporcionan datos de entrenamiento ni de evaluación, lo que limita la reproducibilidad y la comparación rigurosa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/llmware/z-image-mlx
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Cuantización original: https://huggingface.co/filipstrand/Z-Image-Turbo-mflux-4bit
- Framework MFLUX: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
