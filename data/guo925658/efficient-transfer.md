# guo925658/efficient-transfer

## Resumen

ET (Efficient Transfer from Softmax to Hybrid Attention) es una técnica de conversión de modelos de visión preentrenados que sustituye cada capa de atención softmax por una capa de atención híbrida que combina ventana local exacta, claves compartidas, media remota exacta, una corrección global sin escaneo y una compuerta de masa. El trabajo corre a cargo de Guangfu Guo, Xiaoqian Lu, Linsey Pang, Weiran Yao, Haolin Chen, Long Cheng y Kunpeng Liu, y se publica en el preprint arXiv:2611.31770. El repositorio `guo925658/efficient-transfer` distribuye únicamente los nuevos tensores ET (y factores LoRA en las variantes que los usan), no los pesos completos.

La relevancia del método radica en que no requiere reentrenar el modelo base: conserva todos los pesos preentrenados del profesor y ajusta los pocos parámetros nuevos por capa mediante mínimos cuadrados en forma cerrada sobre unas pocas imágenes sin etiquetar. Con cero actualizaciones de gradiente, la conversión mantiene o mejora métricas en clasificación (DeiT-S top-1 79,64; DeiT-B top-1 81,55) y generación (DiT-XL/2 FID-50K 5,61; SD3.5-Medium GenEval 0,67). El repositorio ocupa 0,2 GB e incluye carpetas para DeiT-S, DeiT-B, DeiT-B@384 (resoluciones 384, 512 y 768), DiT-XL/2 y SD3.5-Medium.

El modelo se distribuye con licencia mixta: el código ET es MIT, mientras que los pesos derivados heredan las licencias de sus profesores (Apache-2.0 para DeiT, CC-BY-NC-4.0 para DiT-XL/2 y Stability AI Community License para SD3.5-Medium). No se declaran idiomas soportados ni parámetros totales en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer con atención híbrida (ventana local exacta + claves compartidas + media remota exacta + corrección global + compuerta de masa), derivada de profesores DeiT, DiT-XL/2 y SD3.5-Medium |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de visión; resolución de entrada 224², 256², 384², 512² y 768² según carpeta) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelos de visión y text-to-image; el texto en SD3.5 depende del codificador del profesor) |
| Licencia | mixta: código MIT; pesos DeiT Apache-2.0, DiT-XL/2 CC-BY-NC-4.0, SD3.5-Medium Stability AI Community License |
| Formato de pesos | safetensors (`et_state.safetensors` y `lora.safetensors` en las variantes LoRA) |

## Arquitectura y entrenamiento

ET reemplaza cada capa de atención softmax de un transformer de visión preentrenado por una capa de atención híbrida compuesta por cuatro mecanismos: una ventana local exacta, claves compartidas, una media remota exacta y una corrección global sin escaneo, todo ello modulado por una compuerta de masa. Los pesos preentrenados del profesor se conservan íntegros y solo se ajustan los nuevos parámetros por capa mediante mínimos cuadrados en forma cerrada sobre un conjunto reducido de imágenes sin etiquetar, sin retropropagación.

El repositorio incluye configuraciones con cero actualizaciones (conversión puramente en forma cerrada) y variantes con ajuste LoRA de rango 8, tasa de aprendizaje constante y sin EMA. Para DeiT-B@384 se emplean 191 claves exactas. Los resultados publicados cubren DeiT-S, DeiT-B, DeiT-B@384 a tres resoluciones, DiT-XL/2 a 256² con 0, 250 y 1000 actualizaciones LoRA, y SD3.5-Medium con 0 y 800 actualizaciones LoRA. El código incluye kernels Triton fusionados mediante `to_fast`.

## Capacidades

- Clasificación de imágenes con DeiT-S y DeiT-B (ImageNet top-1 79,64 y 81,55 respectivamente).
- Clasificación a resoluciones superiores con DeiT-B@384 (384², 512² y 768²).
- Generación de imágenes text-to-image con DiT-XL/2 a 256² (FID-50K 5,61 sin actualizaciones; 2,36 con 1000 actualizaciones LoRA).
- Generación de imágenes text-to-image con SD3.5-Medium (GenEval 0,67 y DPG-Bench 84,04 sin actualizaciones; 0,71 y 85,07 con 800 actualizaciones LoRA).
- Ajuste fino ligero mediante LoRA de rango 8 sobre los tensores ET.
- Inferencia acelerada con kernels Triton fusionados (`to_fast`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Clasificación de imágenes a gran escala en producción: la conversión ET sobre DeiT-S o DeiT-B permite desplegar un clasificador ImageNet con atención híbrida sin reentrenar, manteniendo la precisión del profesor y potencialmente reduciendo el coste de atención.
- Clasificación a alta resolución: las variantes DeiT-B@384 con 191 claves exactas permiten procesar imágenes a 384², 512² y 768² para tareas de inspección visual o teledetección donde el detalle espacial es crítico.
- Generación de imágenes text-to-image con DiT-XL/2: el modelo convertido con 1000 actualizaciones LoRA alcanza FID-50K 2,36, adecuado para pipelines de síntesis de imágenes de investigación.
- Generación de imágenes con SD3.5-Medium: la variante con 800 actualizaciones LoRA mejora GenEval a 0,71 y DPG-Bench a 85,07, útil para prototipado de aplicaciones creativas con `diffusers`.
- Investigación en atención eficiente: el repositorio sirve como banco de pruebas para estudiar la transferencia de softmax a atención híbrida sin reentrenamiento, comparando configuraciones con 0, 250, 800 y 1000 actualizaciones.
- Ajuste ligero sobre hardware modesto: el uso de LoRA de rango 8 y mínimos cuadrados en forma cerrada reduce los requisitos de cómputo frente a un fine-tuning completo, lo que facilita experimentos en una sola GPU.
- Aceleración de inferencia con Triton: `to_fast` fusiona kernels para reducir la latencia en despliegues de visión o difusión que ya usan los profesores DeiT, DiT o SD3.5.

## Benchmarks y rendimiento

| Modelo / configuración | Métrica | Resultado |
|---|---|---|
| DeiT-S, 0 actualizaciones | ImageNet top-1 | 79,64 |
| DeiT-B, 0 actualizaciones | ImageNet top-1 | 81,55 |
| DeiT-B@384, 0 actualizaciones, 191 claves exactas | top-1 a 384² | 82,74 |
| DeiT-B@384, 0 actualizaciones, 191 claves exactas | top-1 a 512² | 81,94 |
| DeiT-B@384, 0 actualizaciones, 191 claves exactas | top-1 a 768² | 76,93 |
| DiT-XL/2, 0 actualizaciones | FID-50K | 5,61 |
| DiT-XL/2, 250 actualizaciones LoRA | FID-50K | 2,59 |
| DiT-XL/2, 1000 actualizaciones LoRA | FID-50K | 2,36 |
| SD3.5-Medium, 0 actualizaciones | GenEval / DPG-Bench | 0,67 / 84,04 |
| SD3.5-Medium, 800 actualizaciones LoRA | GenEval / DPG-Bench | 0,71 / 85,07 |

No se han publicado en la información disponible resultados comparativos frente a los profesores originales ni frente a otros métodos de atención eficiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del profesor cargado (DeiT-S, DeiT-B, DiT-XL/2 o SD3.5-Medium) y no del estado ET, que es pequeño.
- GPU recomendadas: no disponible; el ejemplo de uso emplea `model.cuda()` y `torch.bfloat16` para SD3.5-Medium, lo que sugiere GPUs con soporte de bfloat16.
- Cabe en GPU de consumo: no confirmado; los profesores DiT-XL/2 y SD3.5-Medium son modelos grandes y probablemente requieran GPUs de gama alta, pero no se aportan cifras.
- Opciones de despliegue: PyTorch con `timm` para DeiT, `diffusers` para SD3.5-Medium, y kernels Triton fusionados mediante `to_fast`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ET sobre DeiT-S | no disponible | 224² | ImageNet top-1 79,64 | Apache-2.0 (pesos) | Hugging Face |
| ET sobre DeiT-B | no disponible | 224² | ImageNet top-1 81,55 | Apache-2.0 (pesos) | Hugging Face |
| ET sobre DiT-XL/2 | no disponible | 256² | FID-50K 2,36 (1000 LoRA) | CC-BY-NC-4.0 | Hugging Face |
| ET sobre SD3.5-Medium | no disponible | 1024² en el ejemplo | GenEval 0,71, DPG-Bench 85,07 | Stability AI Community License | Hugging Face |

No se dispone de datos de los profesores originales ni de alternativas de atención eficiente en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Los pesos distribuidos no son autónomos: requieren cargar el profesor original desde su fuente oficial (DeiT, DiT-XL/2 o SD3.5-Medium).
- La licencia es mixta y las carpetas DiT-XL/2 están bajo CC-BY-NC-4.0, lo que prohíbe el uso comercial de esos pesos.
- Las carpetas SD3.5-Medium quedan sujetas a la Stability AI Community License, con posibles restricciones adicionales para uso comercial.
- No se declaran idiomas soportados ni sesgos conocidos; al derivar de profesores, hereda los sesgos de sus datos de entrenamiento originales.
- Riesgo de alucinación no evaluado en la información disponible; en las variantes text-to-image la fidelidad al prompt depende del codificador de texto del profesor.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de validación comunitaria ni de soporte a largo plazo.
- No se documentan tipos de cuantización ni requisitos de hardware, lo que dificulta planificar despliegues en producción.
- La información de la búsqueda web no es relevante para este modelo (resultado sobre Windows 11) y no aporta datos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/guo925658/efficient-transfer
- Paper (arXiv): https://arxiv.org/abs/2611.31770
- Código (GitHub): https://github.com/KwongFuk/efficient-transfer
- Página del proyecto: https://kwongfuk.github.io/efficient-transfer/
- Licencia Stability AI Community: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium/blob/main/LICENSE.md
