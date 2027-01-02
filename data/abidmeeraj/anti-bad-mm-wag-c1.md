# abidmeeraj/anti-bad-mm-wag-c1

## Resumen

WAG baseline para la Task C1 (generación texto-a-imagen) de la fase 1 del Anti-BAD-MM Challenge. Es el resultado de promediar los pesos de tres modelos que fueron envenenados deliberadamente con backdoors, mediante el método de model merging descrito en "Here's a Free Lunch: Sanitizing Backdoored Models with Model Merge" (ACL Findings 2024). El objetivo es servir como línea base de referencia en investigación sobre defensa frente a backdoors en modelos generativos.

El modelo hereda la arquitectura de Stable Diffusion v1.5 (UNet + VAE + text encoder CLIP), con 859.520.964 parámetros en los pesos publicados y un repositorio de 3,4 GB en formato safetensors para la librería diffusers. No está pensado para despliegue en producción: el propio autor advierte de que puede contener backdoors ocultos y restringe su uso a investigación en defensa.

Su relevancia es metodológica: proporciona un punto de comparación reproducible (promedio simple de pesos, sin entrenamiento adicional) para evaluar si técnicas de sanitización como el model merging eliminan de forma efectiva comportamientos maliciosos inyectados en modelos de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + VAE + text encoder CLIP), heredada de Stable Diffusion v1.5 |
| Parametros totales | 859.520.964 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de prompt de CLIP limitada a 77 tokens en SD 1.5, dato no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponibles (prompts en texto via CLIP) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es un promedio de pesos (weight averaging, WAG) de tres checkpoints —`anti-bad-mm/phase1_c1_m1`, `anti-bad-mm/phase1_c1_m2` y `anti-bad-mm/phase1_c1_m3`— generado con el script `baseline_wag.py` del starter kit del challenge. Cada uno de esos tres modelos fue backdoored intencionadamente sobre la base de Stable Diffusion v1.5, de modo que el promedio combina sus parámetros sin ningún ajuste fino posterior.

La técnica subyacente es la descrita en el paper "Here's a Free Lunch: Sanitizing Backdoored Models with Model Merge", que propone que promediar los pesos de varios modelos envenenados de forma independiente diluye el efecto del backdoor al no coincidir las direcciones de peso que lo implementan. No se dispone de datos sobre el dataset de entrenamiento original de SD 1.5 en la información proporcionada, ni de detalles sobre cómo se inyectaron los backdoors en los tres modelos base.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image), heredada de Stable Diffusion v1.5.
- Acepta prompts negativos y pesos de guidance para control de la generación.
- Compatible con el pipeline `StableDiffusionPipeline` de diffusers.
- Capacidad de condicionamiento mediante texto con el encoder CLIP integrado.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada.
- Al ser un promedio de modelos con backdoor, su comportamiento puede diferir de SD 1.5 original incluso en prompts benignos.

## Casos de uso

- Investigación en defensa frente a backdoors en modelos de difusión: el propio autor lo define como baseline para comparar técnicas de sanitización (model merging, pruning, fine-tuning defensivo) frente a ataques en la Task C1 del challenge.
- Reproducción de experimentos del Anti-BAD-MM Challenge: permite validar el script `baseline_wag.py` y establecer la métrica de referencia (por ejemplo, tasa de activación del backdoor tras el merge).
- Evaluación de detectores de backdoors: se puede usar como muestra controlada de un modelo "parcialmente sanitizado" para medir la sensibilidad y especificidad de detectores.
- Análisis de robustez de pipelines de generación de imágenes: estudiar cómo el promediado de pesos afecta a la calidad FID/CLIP-score respecto a SD 1.5 original.
- Estudio de interferencia entre múltiples backdoors: al promediar tres modelos envenenados distintos, permite analizar si los triggers parcialmente solapados se anulan o se refuerzan.
- Comparación con modelos fine-tuned de SD 1.5 en benchmarks de imagen: referencia para estudios académicos sobre merging de modelos de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo card no incluye métricas de FID, CLIP-score, tasas de activación de backdoor ni comparaciones cuantitativas con SD 1.5.

## Requisitos de hardware

- Inferencia en fp16: aproximadamente 4 GB de VRAM para los pesos (859,5 M de parámetros, ~1,7 GB en fp16 más el overhead del pipeline de diffusers, por debajo de 6 GB en la práctica).
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; incluso en GPUs con 4-6 GB usando `attention slicing` o `enable_sequential_cpu_offload` de diffusers.
- Para lotes grandes o resolución superior a 512x512 se recomienda una A100 o H100, aunque no es necesario para uso individual.
- Opciones de despliegue: diffusers (pipeline estándar de SD 1.5), ComfyUI, Automatic1111 (convirtiendo a checkpoint), ONNX Runtime, TensorRT.
- Latencia y throughput estimados: no disponibles en la información proporcionada; orientativamente comparable a SD 1.5 (decenas de pasos por imagen), pero no confirmado para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tipo | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abidmeeraj/anti-bad-mm-wag-c1 | 859,5 M | Text-to-image, SD 1.5 | No disponible | CreativeML Open RAIL-M | Hugging Face |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | ~860 M | Text-to-image, prompt CLIP (77 tokens) | Referencia conocida de SD 1.5 (no citada en la info) | CreativeML Open RAIL-M | Hugging Face |
| anti-bad-mm/phase1_c1_m1, m2, m3 | ~860 M cada uno | Text-to-image, SD 1.5, con backdoor | No disponible | no disponible en la info | Hugging Face |
| Otros promedios de SD 1.5 (p. ej. merges comunitarios) | ~860 M | Text-to-image | Varía | CreativeML Open RAIL-M | Hugging Face / civitai |

Nota: no se dispone de métricas comparativas publicadas para establecer diferencias cuantitativas entre estos modelos.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede contener backdoors ocultos: es el promedio de tres modelos envenenados a propósito. No debe desplegarse en producción.
- Uso limitado a investigación en defensa; cualquier otro uso queda fuera del propósito declarado del checkpoint.
- Riesgo de activación de comportamiento malicioso ante triggers específicos (no se documenta cuáles son ni si el merge los elimina por completo).
- Calidad de imagen potencialmente inferior a la de SD 1.5 original o a los modelos individuales promediados; no se documenta.
- Sujeto a las restricciones de uso de la licencia CreativeML Open RAIL-M, párrafo 5 y Attachment A, que deben transmitirse a cualquier versión modificada.
- Sin información sobre idiomas soportados, sesgos específicos, ni cuantizaciones oficiales; no hay garantías de calidad para prompts multilingües.
- Los repositorios de modelos con 0 descargas y 0 likes sugieren que no ha habido validación externa de la comunidad en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/abidmeeraj/anti-bad-mm-wag-c1
- Modelo base SD 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit (incluye `baseline_wag.py`): https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Modelos promediados:
  - https://huggingface.co/anti-bad-mm/phase1_c1_m1
  - https://huggingface.co/anti-bad-mm/phase1_c1_m2
  - https://huggingface.co/anti-bad-mm/phase1_c1_m3
- Paper de referencia: https://aclanthology.org/2024.findings-acl.894/
