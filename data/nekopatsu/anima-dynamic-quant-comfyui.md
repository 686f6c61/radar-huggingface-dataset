# NekoPatsu/Anima-Dynamic-Quant-ComfyUI

## Resumen

Anima-Dynamic-Quant-ComfyUI es un conjunto de cuantizaciones de precisión mixta del modelo de difusión texto-a-imagen Anima, publicado por NekoPatsu. El modelo base, circlestone-labs/Anima, se distribuye en dos variantes (una oficial de 2B parámetros y otra no oficial de 2,9B), y este repositorio ofrece tres niveles de compresión diseñados para reducir el uso de VRAM en GPUs de consumo sin sacrificar fidelidad visual de forma significativa.

La propuesta técnica se apoya en una combinación de rotación de Hadamard (ConvRot) y GPTQ para llevar pesos y activaciones a INT8, W6A8 y W4A4, con calibración personalizada de activaciones. Los pesos se empaquetan en los layouts nativos de comfy-kitchen, de modo que no se necesita ningún plugin adicional, ni bitsandbytes, ni nodos personalizados: basta con ComfyUI o Forge-Neo actualizados.

El repositorio ocupa 22,1 GB y está pensado para el pipeline text-to-image. Es relevante para quienes quieran ejecutar Anima en tarjetas Turing o posteriores con requisitos de memoria ajustados, eligiendo entre tres compromisos calidad/velocidad claramente definidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (base: circlestone-labs/Anima); detalles internos no disponibles |
| Parametros totales | 2B (variante oficial) y 2,9B (variante no oficial) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 + ConvRot-GPTQ INT8; BF16 + INT8 + W6A8 (gs=16); BF16 + INT8 + W5A8 + ConvRot-W4A4 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors con layouts nativos de comfy-kitchen |
| Tamano del repositorio | 22,1 GB |

## Arquitectura y entrenamiento

El modelo base Anima es un generador texto-a-imagen del que la model card no detalla la arquitectura interna (tipo de backbone, mecanismo de atención o composición del dataset de entrenamiento). Lo que sí se documenta es el proceso de cuantización posterior: se aplican rotaciones de Hadamard (ConvRot) combinadas con GPTQ y una calibración personalizada de activaciones para generar mezclas de precisión mixta. Los tres niveles disponibles son: quality (63% de pesos en BF16 más ConvRot-GPTQ INT8), balanced (47% en BF16 más INT8 y W6A8 con group size 16) y compact (38% en BF16 más INT8, W5A8 y ConvRot-W4A4).

Los pesos resultantes se empaquetan en los layouts nativos de comfy-kitchen, lo que evita dependencias de runtime adicionales. La model card indica que el tier quality iguala o supera la fidelidad del modelo completo en FP16 (3,90 GiB) y además es más rápido. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de prompts de texto (pipeline text-to-image).
- Tres niveles de cuantización con distinto equilibrio entre fidelidad visual, uso de VRAM y velocidad.
- Inferencia en GPUs NVIDIA Turing (RTX 20-series) o posteriores mediante kernels INT8/INT4.
- Compatibilidad con ComfyUI y Forge-Neo usando comfy-kitchen >= 0.2.42, sin nodos personalizados ni bitsandbytes.
- Carga mediante el nodo Load Diffusion Model con weight_dtype = default y Shift = 3.0.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modalidades adicionales (audio, vídeo).

## Casos de uso

- Prototipado rápido en GPUs de consumo: el tier compact (38% BF16) permite iterar sobre prompts en tarjetas con VRAM limitada, manteniendo una calidad aceptable para exploración creativa.
- Producción con VRAM ajustada: el tier balanced (47% BF16) ofrece un compromiso entre consumo de memoria y composición nítida, adecuado para servicios de generación de imágenes con presupuesto de GPU contenido.
- Generación de alta fidelidad en estaciones de trabajo: el tier quality mantiene una fidelidad equiparable al FP16 con mayor velocidad, útil para pipelines de render final donde la calidad es prioritaria.
- Integración en flujos ComfyUI existentes: al usar los layouts nativos de comfy-kitchen, se puede sustituir el checkpoint FP16 por una de estas cuantizaciones sin reescribir los grafos de nodos.
- Despliegue en Forge-Neo: los mismos pesos funcionan en Forge-Neo actualizado, lo que facilita montar interfaces web de generación de imágenes sin plugins extra.
- Experimentación con cuantización: investigadores interesados en técnicas ConvRot + GPTQ pueden comparar los tres tiers sobre el mismo modelo base para estudiar la degradación de calidad por nivel de compresión.

## Benchmarks y rendimiento

La model card proporciona una puntuación interna (Score: media en % de capacidad dividida por desviación estándar, con FP16 como 100%):

| Tier | Tamano (% BF16) | Mezcla de precision | Score |
|---|---|---|---|
| quality | 63% | BF16 + ConvRot-GPTQ INT8 | 99,1% |
| balanced | 47% | BF16 + INT8 + W6A8 (gs=16) | 91,0% |
| compact | 38% | BF16 + INT8 + W5A8 + ConvRot-W4A4 | 80,2% |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de generación de imágenes.

## Requisitos de hardware

- GPU NVIDIA con CUDA (RTX 20-series / Turing o posterior recomendada). CPU, MPS y XPU no están soportados para los kernels INT8/INT4.
- Dependencias: Forge-Neo o ComfyUI actualizados y comfy-kitchen >= 0.2.42 (`pip install -U comfy-kitchen`). No se requiere bitsandbytes ni plugins de compresión.
- Archivos auxiliares obligatorios: `qwen_3_06b_base.safetensors` (text encoder) y `qwen_image_vae.safetensors` (VAE) oficiales de Anima.
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 22,1 GB y el modelo base FP16 se referencia en 3,90 GiB, por lo que los tiers compact y balanced deberían reducir sustancialmente ese requisito, aunque no se publican cifras exactas.
- Opciones de despliegue: ComfyUI (nodo Load Diffusion Model con weight_dtype = default y Shift = 3.0) y Forge-Neo.
- Latencia y throughput: no disponibles; la model card afirma que el tier quality es más rápido que el FP16 completo, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Anima-Dynamic-Quant-ComfyUI (este) | 2B / 2,9B (base) | No disponible | No disponible | Hugging Face, ComfyUI/Forge-Neo |
| circlestone-labs/Anima (FP16) | 2B / 2,9B | No disponible | No disponible | Hugging Face |
| Otras cuantizaciones de Anima | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre alternativas comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo funciona en GPUs NVIDIA con CUDA; no hay soporte para CPU, MPS ni XPU en los kernels INT8/INT4.
- Requiere comfy-kitchen >= 0.2.42 y versiones actualizadas de ComfyUI o Forge-Neo; versiones antiguas pueden no cargar los layouts nativos.
- Es imprescindible usar weight_dtype = default en Load Diffusion Model; forzar fp8 o fp16 puede degradar o romper la inferencia.
- Los archivos auxiliares (text encoder y VAE) deben ser los oficiales de Anima; otros pueden producir resultados incorrectos.
- El tier compact pierde aproximadamente un 20% de fidelidad respecto a FP16 según la métrica interna del autor, lo que puede ser perceptible en detalles finos.
- La licencia no está especificada, por lo que el uso comercial queda sin garantías legales hasta confirmación del autor.
- No se documentan sesgos, riesgos de alucinación visual ni limitaciones idiomáticas del modelo base.
- La puntuación de calidad proviene de una evaluación interna del autor (con mención a "Gemini 4"), no de un benchmark independiente.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Anima-Dynamic-Quant-ComfyUI
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- comfy-kitchen (dependencia): no disponible como enlace directo en la información proporcionada
- Forge-Neo: no disponible como enlace directo en la información proporcionada
- ComfyUI: no disponible como enlace directo en la información proporcionada
