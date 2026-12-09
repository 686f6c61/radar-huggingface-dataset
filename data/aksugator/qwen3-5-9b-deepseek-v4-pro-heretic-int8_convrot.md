# aksugator/Qwen3.5-9B-DeepSeek-V4-Pro-heretic-int8_convrot

## Resumen

Este repositorio contiene una conversión a `int8_convrot` del modelo `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, un checkpoint de 9B parámetros derivado de Qwen3.5-9B al que se le aplicó una destilación de razonamiento a partir de DeepSeek-V4-Pro (SFT y GSPO sobre unas 250.000 muestras de matemáticas y STEM) y posteriormente una ablación de rechazos mediante Heretic v2.0.0.dev0. La conversión la firma el usuario aksugator y no introduce ningún cambio más allá del reempaquetado de pesos.

El resultado es un text encoder empaquetado para ComfyUI con cuantización int8 tensorwise y ConvRot, con un tamaño de 9,75 GB frente a los aproximadamente 19,3 GB del padre en bf16. Incluye 1.409 tensores, de los cuales 549 pertenecen a la torre de visión, y conserva la cabeza MTP (multi-token prediction). No es un checkpoint de transformers: no carga con `AutoModelForCausalLM.from_pretrained` y está pensado para el `CLIPLoader` de ComfyUI.

Su relevancia es acotada y muy específica: sirve como encoder de texto (y visión) en flujos de generación de imagen de ComfyUI, en particular los que usan el tipo `qwen_image` (MOSS-Image / Krea 2). No es un modelo para servir por API ni para razonamiento general en producción; es una pieza de un pipeline de difusión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B) con torre de visión y cabeza MTP; pesos reempaquetados en int8 tensorwise + ConvRot |
| Parámetros totales | 9B (heredados del modelo base Qwen3.5-9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | int8 tensorwise + ConvRot; gruposize 256 (lenguaje y MTP), 64 (proyecciones de entrada de atención/MLP de visión), 16 (proyecciones de salida del MLP de visión); escalas F32 por fila |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (int8_convrot, 9,75 GB; 1.409 tensores) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3.5-9B, un transformer de 9B parámetros con capacidad multimodal (torre de visión incluida) y una cabeza MTP para predicción multi-token. Sobre esa base, el repositorio `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B` aplicó una destilación del razonamiento de DeepSeek-V4-Pro mediante SFT y GSPO sobre aproximadamente 250.000 muestras de matemáticas y STEM. Posteriormente, `xtools-at` aplicó una ablación de rechazos con Heretic v2.0.0.dev0 (ARA, capas 9 a 24), dando lugar al checkpoint heretic/uncensored.

La contribución de este repositorio es exclusivamente de cuantización: el conversor `Star Ultimate Model Converter` reempaquetó las capas lineales a int8 tensorwise con ConvRot, manteniendo una escala F32 por fila de salida y cuantizando la cabeza MTP con los mismos parámetros que el modelo de lenguaje. No hay fine-tune nuevo ni ablación adicional en esta build. Los kernels int8 y los parches de atención provienen de la build de ComfyUI que soporta `int8_convrot`; PyTorch estándar no es suficiente.

## Capacidades

- Generación de texto y razonamiento: hereda la destilación de razonamiento de DeepSeek-V4-Pro sobre datos matemáticos y STEM.
- Razonamiento matemático y de dominio STEM, reforzado por el entrenamiento SFT + GSPO del modelo intermedio.
- Procesamiento multimodal imagen-texto: incluye torre de visión (549 tensores) y pipeline `image-text-to-text`.
- Codificación de texto y de imagen para pipelines de difusión en ComfyUI (tipo `qwen_image` / MOSS-Image / Krea 2).
- Predicción multi-token (cabeza MTP) conservada y cuantizada.
- Multilingüe limitado a inglés y chino.
- Sin comportamiento de rechazo aprendido (modelo abliterated/uncensored).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Generación de imagen en ComfyUI con MOSS-Image / Krea 2: se carga el archivo en `ComfyUI/models/text_encoders/`, se añade un `CLIPLoader` con tipo `qwen_image` y se usa como encoder de texto del pipeline de difusión. Es el caso de uso principal y para el que fue empaquetado.
- Flujos image-text-to-text dentro de ComfyUI: al conservar la torre de visión, puede emplearse como encoder conjunto de imagen y texto en grafos que combinen comprensión y generación.
- Investigación sobre abliteración y cuantización: permite comparar el comportamiento del padre bf16 (19,3 GB) frente a esta build int8 (9,75 GB) en tareas de razonamiento y formato, midiendo la pérdida introducida por la cuantización.
- Experimentación con modelos sin filtros de rechazo en entornos controlados: útil para estudiar sesgos, robustez y alineación en investigación académica, siempre con revisión humana de las salidas.
- Prototipado de asistentes técnicos en inglés o chino sobre matemáticas y STEM: el modelo conserva el refuerzo de razonamiento de la destilación, aunque en esta build la precisión es inferior a la del bf16.
- Evaluación de pipelines de cuantización int8 ConvRot: sirve como referencia para validar que los kernels de ComfyUI cargan correctamente gruposize 256/64/16 y escalas por fila en un modelo multimodal con cabeza MTP.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al padre bf16/NVFP4 y, según el propio autor, no son transferibles a este archivo cuantizado:

| Benchmark | Resultado (bf16/NVFP4 del padre) | Este archivo int8 |
|---|---|---|
| GSM8K | 94,5 % | no transferible |
| MMLU-Pro | 90,53 % | no transferible |

No se han publicado resultados de benchmarks específicos para esta conversión int8_convrot en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 9,75 GB; se necesita al menos esa cantidad más overhead de activaciones y contexto. Una GPU de 12 GB puede ser ajustada; 16 GB o más es recomendable.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080/4070 Ti Super (16 GB), A100 o H100 para despliegues de mayor volumen.
- Cabe en GPU de consumo: sí, en tarjetas de 12-16 GB o superiores, siempre que la build de ComfyUI soporte `int8_convrot` y los kernels asociados.
- Opciones de despliegue: exclusivamente ComfyUI con soporte de `int8_convrot` (misma build que carga `qwen3.5_9b_int8_convrot` / `qwen3vl_8b-int8_convrot`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con transformers estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (int8_convrot) | 9B | no disponible | safetensors int8_convrot | Apache-2.0 | Hugging Face, uso en ComfyUI |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (padre bf16) | 9B | no disponible | safetensors bf16 (~19,3 GB) | Apache-2.0 | Hugging Face |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | 9B | no disponible | safetensors | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | no disponible | safetensors | Apache-2.0 | Hugging Face |

La comparativa se limita a la cadena de procedencia porque no se dispone de datos de benchmarks ni de contexto para modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: no tiene comportamiento de rechazo aprendido y producirá salidas sin filtrar. La responsabilidad legal y ética del uso recae en quien lo despliega.
- La cuantización int8 es con pérdida: se esperan diferencias en razonamiento, formato y comportamiento en contexto largo respecto al padre bf16.
- Los números de GSM8K y MMLU-Pro del padre no se transfieren a este archivo; no deben citarse como rendimiento de esta build.
- No es un checkpoint de transformers: `AutoModelForCausalLM.from_pretrained` fallará. Solo funciona con el `CLIPLoader` de ComfyUI y una build con soporte `int8_convrot`.
- No se incluyen archivos de configuración ni tokenizer; ComfyUI los aporta para el tipo CLIP de Qwen3.5.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de 9B, agravado por la cuantización y por la ausencia de rechazos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es una build no oficial de la comunidad, sin afiliación ni respaldo de Alibaba Cloud, DeepSeek, Jackrong ni xtools-at.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aksugator/Qwen3.5-9B-DeepSeek-V4-Pro-heretic-int8_convrot
- Modelo base (ablación Heretic): https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Destilación DeepSeek-V4-Pro: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Profesor de la destilación: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
