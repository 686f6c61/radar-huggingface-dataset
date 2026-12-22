# damian0815/SANA1.5_4.8B_1024px_torchao-fp8-diffusers

## Resumen

SANA1.5 4.8B (1024px) en versión torchao fp8 es una cuantización pre-aplicada del modelo de generación de imágenes texto-a-imagen SANA1.5 de Efficient-Large-Model, publicada por el usuario damian0815. El paquete aplica cuantización weight-only en fp8 (`Float8WeightOnlyConfig`, E4M3 por fila) al `SanaTransformer2DModel` y cuantización weight-only en int8 (`Int8WeightOnlyConfig`) al codificador de texto Gemma-2-2B, manteniendo el VAE (`AutoencoderDC`), el scheduler y el tokenizador como copias exactas del snapshot oficial.

El objetivo declarado es la inferencia en GPU de 16 GB de VRAM y el entrenamiento QLoRA con `torch.compile` en arquitecturas Ada, Hopper y Blackwell (`sm_89+`). El artefacto ocupa 10,70 GiB en disco y, con todos los componentes residentes en una RTX 5080, consume 10.592 MiB de VRAM. Es relevante porque permite ejecutar un modelo de difusión de 4.722.923.584 parámetros en hardware de consumo sin loader personalizado: la configuración de cuantización está declarada en los `config.json` y se carga con `SanaPipeline.from_pretrained` estándar.

La ficha se basa únicamente en los metadatos del Hub y en la model card del autor; no hay información publicada sobre el entrenamiento original de SANA1.5 en esta fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen SANA (`SanaTransformer2DModel` + VAE `AutoencoderDC` + codificador de texto Gemma-2-2B), cuantizado con torchao |
| Parametros totales | 4.722.923.584 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión; la longitud de prompt depende del tokenizador de Gemma-2-2B, no especificada en la ficha) |
| Tipos de cuantizacion | Transformer: fp8 weight-only (`Float8WeightOnlyConfig`, E4M3 per-row); text encoder: int8 weight-only (`Int8WeightOnlyConfig`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato diffusers estándar, sin `quantization.json` en la raíz) |

## Arquitectura y entrenamiento

El modelo es una cuantización de SANA1.5 4.8B a 1024px, cuyo componente principal es un `SanaTransformer2DModel` de 4.722.923.584 parámetros en total, acompañado de un VAE `AutoencoderDC`, un scheduler y un tokenizador copiados byte a byte del snapshot oficial `Efficient-Large-Model/SANA1.5_4.8B_1024px_diffusers` (commit `9468102c3cebb657f8c4b5f1e5a71e989a15f10d`). El codificador de texto es Gemma-2-2B, cuantizado a int8 para conservar la precisión de los embeddings de texto con una huella de aproximadamente 2,6 GiB.

La cuantización se aplicó con `diffusers.TorchAoConfig(Float8WeightOnlyConfig())` sobre el transformer y `transformers.TorchAoConfig(Int8WeightOnlyConfig())` sobre el text encoder, mediante `PipelineQuantizationConfig`. Los parámetros cuantizados son 486 en el transformer (`Float8Tensor`) y 182 en el text encoder (`Int8Tensor`). La toolchain de referencia es diffusers 0.43.0, transformers 5.27.1, torch 2.14.1+cu132 y torchao 0.18.0. El autor no documenta en esta ficha datos de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO); esa información no está disponible en la fuente proporcionada.

## Capacidades

- Generación de imágenes texto-a-imagen en resolución 1024x1024 (el ejemplo de la model card usa 1024x1024, 20 pasos y `guidance_scale` 4.5).
- Generación a resoluciones menores: la muestra de referencia es una imagen 512x512 con 20 pasos, cfg 4.5 y seed 42.
- Carga nativa con `diffusers` (`SanaPipeline.from_pretrained`) sin `quantization_config` adicional en tiempo de carga.
- Compatibilidad con inferencia en fp8/int8 weight-only en GPUs `sm_89+` (Ada, Hopper, Blackwell).
- Soporte declarado para entrenamiento QLoRA con `torch.compile`.
- Prompts en inglés; no se documentan capacidades multilingües.
- No se documentan capacidades de visión, audio, tool calling, agentes ni modo de razonamiento (es un modelo de difusión, no un LLM).

## Casos de uso

- Generación de imágenes de producto en catálogos: el modelo produce imágenes 1024x1024 con prompts descriptivos en inglés, adecuado para prototipado de fichas de producto en una estación de trabajo con GPU de 16 GB.
- Prototipado de pipelines de difusión en hardware de consumo: al ocupar 10.592 MiB de VRAM con todos los componentes residentes, permite iterar sobre prompts, seeds y parámetros de muestreo en una RTX 5080 sin recurrir a instancias en la nube.
- Ajuste fino con QLoRA: el autor declara el repositorio como construido para entrenamiento QLoRA con `torch.compile` en `sm_89+`, lo que permite adaptar el modelo a un estilo o dominio concreto con presupuesto de VRAM reducido.
- Evaluación de cuantización fp8/int8 en modelos de difusión: el repo incluye métricas de error de dequantización (rel-L2 de 0,0253 en `proj_out.weight`, 0,0264 en `time_embed.emb.timestep_embedder.linear_1.weight` y 0,0265 en `transformer_blocks.29.attn2.to_v.weight`), útiles como referencia para comparar esquemas de cuantización.
- Generación de bocetos e ilustraciones en herramientas internas: con 20 pasos de inferencia y cfg 4.5, el pipeline es viable para generar variantes de una imagen a partir de un prompt fijo en flujos de trabajo de diseño.
- Integración en servicios de generación de imágenes autoalojados: al ser un repo diffusers estándar con licencia Apache 2.0, se puede desplegar detrás de una API propia sin dependencias de cuantización personalizadas.
- Reproducción de resultados: la model card documenta la toolchain exacta (diffusers 0.43.0, torch 2.14.1+cu132, torchao 0.18.0) y una muestra con seed 42, lo que facilita la verificación de resultados en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (FID, CLIP score, MMLU u otros) en la información disponible. Los únicos datos de rendimiento aportados por el autor son de carga y memoria en una NVIDIA GeForce RTX 5080:

| Metrica | Valor |
|---|---|
| Tamano del artefacto en disco | 10,70 GiB |
| Carga con `from_pretrained` | 7 s |
| RSS maximo en host durante la carga | 22.800 MiB |
| Carga densa + cuantizacion al vuelo | 189 s |
| Parametros cuantizados | transformer: 486 (`Float8Tensor`); text_encoder: 182 (`Int8Tensor`) |
| VRAM tras colocar todos los componentes | 10.592 MiB |
| rel-L2 dequantizado vs denso original | `proj_out.weight` 0,0253; `time_embed.emb.timestep_embedder.linear_1.weight` 0,0264; `transformer_blocks.29.attn2.to_v.weight` 0,0265 |
| Muestra de referencia | 512x512, 20 pasos, cfg 4.5, seed 42 (media 168,0; desviación 73,9; 28.353 colores únicos) |

## Requisitos de hardware

- VRAM estimada para inferencia: 10.592 MiB medidos en una RTX 5080 con todos los componentes residentes; el autor indica que el repo está construido para inferencia en 16 GB de VRAM.
- GPU recomendadas: NVIDIA con arquitectura Ada, Hopper o Blackwell (`sm_89+`) para aprovechar fp8/int8 weight-only; la medición de referencia es en RTX 5080.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más de la generación Ada o posterior (por ejemplo, RTX 4080/4090/5080). No hay datos para tarjetas de 8 o 12 GB.
- Opciones de despliegue: `diffusers` (`SanaPipeline.from_pretrained`) con `torch_dtype=torch.bfloat16`; la configuración de cuantización se declara en los `config.json` y no debe pasarse un `quantization_config` adicional. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) porque no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles; solo se documenta el tiempo de carga (7 s) y el tiempo de cuantización al vuelo (189 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANA1.5 4.8B 1024px torchao fp8 (este repo) | 4.722.923.584 | 1024x1024; contexto no disponible | Sin benchmarks; 10.592 MiB VRAM en RTX 5080 | Apache 2.0 | Hugging Face (diffusers) |
| Efficient-Large-Model/SANA1.5_4.8B_1024px_diffusers | No disponible en la fuente | 1024x1024; contexto no disponible | No disponible | No disponible en la fuente | Hugging Face (modelo base) |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada en la fuente es con el modelo base sin cuantizar; no se han proporcionado datos de otros modelos de generación texto-a-imagen para una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo entrenado principalmente en inglés, es previsible un sesgo hacia conceptos y estilos propios de datos en inglés, aunque no hay evidencia publicada en esta ficha.
- Riesgo de alucinación visual: no se documenta; en modelos de difusión se manifiesta como artefactos o contenido inconsistente con el prompt, sin métricas publicadas aquí.
- Limitaciones de idioma: solo se declara inglés (en); no hay soporte multilingüe documentado.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de atribución y aviso de licencia; no se documentan restricciones adicionales.
- La cuantización introduce error numérico: los rel-L2 de dequantización frente al modelo denso están entre 0,0253 y 0,0265 en los pesos medidos, por lo que la salida no es idéntica a la del modelo original.
- No pasar un `quantization_config` adicional al cargar el repo; la configuración ya está declarada en los `config.json`.
- Requiere GPU `sm_89+` para el rendimiento esperado de fp8/int8 weight-only; en arquitecturas anteriores el comportamiento no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-22; es un artefacto reciente sin validación comunitaria amplia.
- No se documentan datos de entrenamiento del modelo base ni benchmarks de calidad de imagen, lo que limita la evaluación rigurosa antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/damian0815/SANA1.5_4.8B_1024px_torchao-fp8-diffusers
- Modelo base: https://huggingface.co/Efficient-Large-Model/SANA1.5_4.8B_1024px_diffusers
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
