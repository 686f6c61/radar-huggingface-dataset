# damian0815/SANA1.5_1.6B_1024px_torchao-fp8-diffusers

## Resumen

SANA1.5 1.6B (1024px) en versión torchao fp8 es una cuantización preaplicada del modelo de difusión text-to-image SANA1.5, desarrollado originalmente por Efficient-Large-Model (NVIDIA) y redistribuido por damian0815 en formato compatible con diffusers. El modelo base es un transformer de difusión de 1.6B parámetros para generación de imágenes a 1024x1024 píxeles, acompañado de un text encoder Gemma-2-2B y un VAE AutoencoderDC.

La relevancia de esta ficha reside en la cuantización: el transformer usa TorchAO fp8 weight-only (Float8WeightOnlyConfig, E4M3 por fila) y el text encoder usa TorchAO int8 weight-only (Int8WeightOnlyConfig), reduciendo el artefacto a 6.39 GiB y permitiendo inferencia en GPUs consumer de 16 GB VRAM (medido: 6096 MiB residentes en una RTX 5080). Está pensado para inferencia en 16 GB y para entrenamiento QLoRA con torch.compile en arquitecturas Ada, Hopper y Blackwell (sm_89+).

La cuantización se declara en los `config.json` de transformer y text_encoder, de modo que `SanaPipeline.from_pretrained` la aplica automáticamente sin configurar un `quantization_config` adicional. El VAE, el scheduler y el tokenizer son copias byte a byte del snapshot oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (SanaTransformer2DModel) con text encoder Gemma-2-2B y VAE AutoencoderDC |
| Parametros totales | 1.6B (modelo base); parametros cuantizados: 166 en transformer (Float8Tensor) y 182 en text_encoder (Int8Tensor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; no se especifica longitud de prompt) |
| Tipos de cuantizacion | FP8 weight-only (E4M3 por fila) en transformer; INT8 weight-only en text encoder |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato diffusers estandar, con quantization_config en transformer/config.json y text_encoder/config.json) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusión text-to-image basado en `SanaPipeline` de diffusers. El componente generativo principal es un `SanaTransformer2DModel` de 1.6B parámetros, acompañado de un text encoder Gemma-2-2B que codifica el prompt y un VAE `AutoencoderDC` que decodifica latentes a imagen. La cuantización aplicada es weight-only: los pesos del transformer se almacenan en FP8 E4M3 con escala por fila y los del text encoder en INT8, manteniendo la precisión de los embeddings de texto con una huella de aproximadamente 2.6 GiB para el text encoder.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si el modelo base empleó RLHF o DPO; la model card de esta ficha no documenta el proceso de entrenamiento del modelo original. La innovación técnica destacable de esta redistribución es la integración nativa con diffusers: la cuantización se aplica mediante `diffusers.TorchAoConfig(Float8WeightOnlyConfig())` y `transformers.TorchAoConfig(Int8WeightOnlyConfig())` a través de `PipelineQuantizationConfig`, y queda declarada en los `config.json`, por lo que `from_pretrained` la aplica sin cargador personalizado. La pérdida de fidelidad medida (rel-L2 de pesos dequantizados frente al original denso) es de 0.0256 en `proj_out.weight`, 0.0261 en `time_embed.emb.timestep_embedder.linear_1.weight` y 0.0265 en `transformer_blocks.9.attn2.to_v.weight`.

## Capacidades

- Generación de imágenes text-to-image a resolución 1024x1024 píxeles (también admite resoluciones menores, como 512x512).
- Inferencia con `SanaPipeline` de diffusers usando `torch_dtype=torch.bfloat16` y `pipe.to("cuda")`.
- Carga directa mediante `from_pretrained` sin `quantization_config` adicional, ya que la cuantización está declarada en los ficheros de configuración.
- Compatible con `torch.compile` para entrenamiento QLoRA en GPUs Ada, Hopper y Blackwell (sm_89+).
- Soporte de prompts en inglés (único idioma declarado).
- No dispone de tool calling, function calling, modo thinking, visión ni audio: es exclusivamente un modelo de generación de imágenes.

## Casos de uso

- Generación de imágenes en GPUs consumer de 16 GB: el modelo completo ocupa 6096 MiB en VRAM tras la carga en una RTX 5080, lo que permite ejecutar el pipeline a 1024x1024 en tarjetas como la RTX 4060 Ti 16 GB, RTX 4070 Ti Super o RTX 5080 sin offloading.
- Prototipado rápido de pipelines text-to-image: la carga con `from_pretrained` tarda 7 segundos (frente a 55 segundos de carga densa más cuantización en caliente), lo que acelera iteraciones en notebooks y entornos de desarrollo.
- Fine-tuning QLoRA con `torch.compile`: el modelo está construido específicamente para entrenamiento QLoRA en arquitecturas sm_89+, permitiendo adaptar el modelo a estilos o dominios concretos con requisitos de VRAM reducidos.
- Generación de assets para aplicaciones web y móviles: la resolución nativa de 1024x1024 y el formato diffusers estándar facilitan la integración en backends de generación de imágenes bajo licencia Apache 2.0.
- Servicios de generación de imágenes autoalojados: al ser un artefacto de 6.39 GiB con licencia permisiva, es adecuado para despliegues on-premise donde no se quiere depender de APIs externas.
- Evaluación comparativa de cuantización: los datos de rel-L2 y el sample incluido (`sample_fp8_seed42_512.png`, 512x512, 20 pasos, cfg 4.5, seed 42) sirven como referencia para medir el impacto de FP8/INT8 frente al modelo denso en tareas de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente métricas de carga y cuantización en una NVIDIA GeForce RTX 5080:

| Metrica | Valor |
|---|---|
| Tamano del artefacto | 6.39 GiB |
| Carga con `from_pretrained` | 7 s (peak host RSS 14423 MiB) |
| Carga densa + cuantizacion en caliente | 55 s |
| VRAM tras colocacion (todos los componentes residentes) | 6096 MiB |
| Parametros cuantizados | transformer: 166 (Float8Tensor); text_encoder: 182 (Int8Tensor) |
| rel-L2 dequantizado vs original denso | proj_out.weight 0.0256; time_embed.emb.timestep_embedder.linear_1.weight 0.0261; transformer_blocks.9.attn2.to_v.weight 0.0265 |

## Requisitos de hardware

- VRAM estimada para inferencia: 6096 MiB con todos los componentes residentes en una RTX 5080; el artefacto en disco ocupa 6.39 GiB.
- GPU recomendadas: arquitecturas Ada, Hopper y Blackwell (sm_89+) para la cuantización FP8 y el entrenamiento QLoRA con torch.compile. La medición de referencia se realizó en una NVIDIA GeForce RTX 5080.
- Cabe en GPU consumer de 16 GB VRAM (por ejemplo, RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 5080) según los requisitos declarados por el autor.
- Opciones de despliegue: `SanaPipeline` de diffusers (librería declarada); no se documentan otras opciones como vLLM, llama.cpp u Ollama, que no aplican a un modelo de difusión.
- Latencia y throughput: no se proporcionan datos de latencia por imagen ni de throughput; solo tiempos de carga (7 s con `from_pretrained`, 55 s con carga densa y cuantización en caliente).
- Toolchain de referencia: diffusers 0.43.0, transformers 5.27.1, torch 2.14.1+cu132, torchao 0.18.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANA1.5 1.6B 1024px torchao-fp8 (este) | 1.6B | 1024x1024 | FP8 weight-only (transformer) + INT8 (text encoder) | Apache 2.0 | Hugging Face, diffusers |
| Efficient-Large-Model/SANA1.5_1.6B_1024px_diffusers (modelo base) | 1.6B | 1024x1024 | Densa (sin cuantizar) | Apache 2.0 | Hugging Face, diffusers |
| Otras variantes SANA1.5 | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al modelo base denso: la versión cuantizada reduce el artefacto a 6.39 GiB y la VRAM residente a 6096 MiB, con una pérdida rel-L2 de aproximadamente 0.026 en los pesos medidos, a cambio de una carga en 7 s frente a 55 s de cuantización en caliente. No se dispone de datos de benchmarks de calidad de imagen que permitan comparar frente a otros modelos de difusión.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo text-to-image entrenado con datos web, es esperable heredar los sesgos del dataset original, pero no hay datos publicados al respecto.
- Riesgo de alucinación: no aplica en el sentido de texto; en generación de imágenes, el riesgo es la fidelidad al prompt, que no se ha evaluado en esta ficha.
- Limitaciones de contexto o idioma: solo inglés declarado; los prompts en otros idiomas pueden degradar la calidad.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones estándar de atribución y aviso de licencia.
- Caveats para producción: no se debe pasar un `quantization_config` adicional al cargar el repositorio, ya que la cuantización está preaplicada y declarada en los `config.json`; la cuantización FP8 requiere GPU con soporte sm_89+ (Ada, Hopper o Blackwell); la pérdida rel-L2 de ~0.026 en pesos dequantizados implica una degradación numérica frente al modelo denso que conviene validar visualmente en el caso de uso concreto; el repositorio no es un formato MLX-affine (no tiene `quantization.json` en la raíz) y debe cargarse con diffusers estándar.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/damian0815/SANA1.5_1.6B_1024px_torchao-fp8-diffusers
- Modelo base: https://huggingface.co/Efficient-Large-Model/SANA1.5_1.6B_1024px_diffusers
- Snapshot de origen: `Efficient-Large-Model/SANA1.5_1.6B_1024px_diffusers` commit `b77948f2b4eed5c728e9b828ccff07f7427b43cc`
- Sample incluido: `sample_fp8_seed42_512.png` (512x512, 20 steps, cfg 4.5, seed 42)
