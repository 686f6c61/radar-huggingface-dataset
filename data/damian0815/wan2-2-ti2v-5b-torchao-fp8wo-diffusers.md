# damian0815/Wan2.2-TI2V-5B-torchao-fp8wo-diffusers

## Resumen

Wan2.2-TI2V-5B-torchao-fp8wo-diffusers es una version pre-cuantizada del modelo de generacion de video Wan 2.2 TI2V 5B de Wan-AI, publicada por el usuario damian0815. Aplica cuantizacion solo de pesos (weight-only) con TorchAO sobre dos componentes del pipeline de diffusers: el transformer WanTransformer3DModel en FP8 (E4M3 por fila) y el text encoder UMT5EncoderModel en INT8 (por fila). El resto de componentes (scheduler, tokenizer y VAE con AutoencoderKLWan) se copian sin modificar del snapshot original.

El objetivo es reducir el coste de carga y entrenamiento del modelo de video 5B en GPUs Ada, Hopper y Blackwell (sm_89+), permitiendo inferencia con WanPipeline y QLoRA con torch.compile sin necesidad de un cargador personalizado. El repositorio ocupa 14,6 GB y declara 304 parametros cuantizados en el transformer y 168 en el text encoder.

Es relevante porque ofrece un artefacto estandar de diffusers (safetensors con quantization_config incluido en el config.json de cada componente), lo que evita el paso de cuantizacion en tiempo de carga: 7 segundos frente a 134 segundos en la GPU de referencia (RTX 5080).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion de video (Wan 2.2 TI2V 5B) con WanTransformer3DModel y UMT5EncoderModel |
| Parametros totales | No disponible de forma verificada (el repo declara 304 parametros cuantizados en transformer y 168 en text_encoder; no especifica parametros totales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Transformer: TorchAO FP8 weight-only (Float8WeightOnlyConfig, E4M3 per-row). Text encoder: TorchAO INT8 weight-only (Int8WeightOnlyConfig, per-row). VAE e scheduler sin cuantizar |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato diffusers estandar) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion de un modelo base ya entrenado (Wan-AI/Wan2.2-TI2V-5B-Diffusers, snapshot b8fff7315c768468a5333511427288870b2e9635). El transformer (WanTransformer3DModel) se cuantiza en FP8 con formato E4M3 y escala por fila, y el text encoder (UMT5EncoderModel) en INT8 por fila mediante TorchAO. El VAE (AutoencoderKLWan), el scheduler y el tokenizer son copias byte a byte del original, y el autor recomienda mantener el VAE en fp32 para preservar la calidad del video.

La herramienta de cuantizacion es PipelineQuantizationConfig con la combinacion transformer:fp8wo y text_encoder:int8wo. Las herramientas indicadas son diffusers 0.42.1, transformers 5.22.1, torch 2.15.0 y torchao 0.18.0. No se informa de detalles sobre datos de entrenamiento, tokenizacion ni tecnicas de RLHF/DPO del modelo base en la informacion disponible.

## Capacidades

- Generacion de video texto-a-video (pipeline text-to-video) mediante WanPipeline.
- Generacion de video imagen-a-video (TI2V: texto e imagen a video), segun la denominacion del modelo base.
- Control de resolucion, numero de frames y pasos de inferencia por llamada (ejemplo: 832x480, 17 frames, 8 pasos, guidance 5.0).
- Inferencia y entrenamiento QLoRA con torch.compile en GPUs Ada, Hopper y Blackwell (sm_89+).
- Carga directa con diffusers sin loader personalizado ni quantization_config manual.
- Soporte de offload de CPU con enable_model_cpu_offload (0 MiB de VRAM tras el placement).
- Soporte de carga en formato diffusers estandar; no requiere archivos adicionales en la raiz.
- Solo prompts en ingles (idioma declarado: en).
- No se informa de soporte de tool calling, agentes ni capacidades de audio.

## Casos de uso

- Generacion de clips cortos para prototipado: usar WanPipeline con 832x480 y pocos pasos (8) para producir clips de prueba de 17 frames en una GPU consumer sm_89+ sin cuantizar en tiempo de carga (7 s en lugar de 134 s segun el autor).
- Ajuste fino con QLoRA: entrenar adaptadores sobre el transformer cuantizado en FP8 en GPUs Ada/Hopper/Blackwell, aprovechando que el repo esta construido para ello y que el VAE permanece en fp32 para calidad.
- Investigacion sobre cuantizacion de modelos de video: comparar el comportamiento del transformer FP8 y el text encoder INT8 frente al modelo denso, usando las metricas rel-L2 proporcionadas (0.0264 en el transformer y 0.0091-0.0131 en el text encoder).
- Integracion en pipelines de diffusers: cargar el modelo con `WanPipeline.from_pretrained` sin configuracion extra, lo que simplifica su despliegue en servicios de generacion de video.
- Despliegue con offload de CPU: usar enable_model_cpu_offload para ejecutar inferencia en equipos con VRAM limitada, dado el pico de RSS de host de ~46926 MiB reportado en la RTX 5080.
- Generacion imagen-a-video a partir de una imagen de referencia (TI2V) para animar ilustraciones o productos, con prompts en ingles.
- Evaluacion de calidad de video cuantizado: reproducir la semilla 42 (832x480, 17 frames) del ejemplo del autor (mean 206.1, std 52.9) para comparar frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si publica metricas de carga y fidelidad en NVIDIA GeForce RTX 5080:

| Metrica | Valor |
|---|---|
| Tamano del artefacto | 13,61 GiB |
| Carga con from_pretrained (plano) | 7 s, pico RSS 46926 MiB |
| Carga densa + cuantizacion al vuelo | 134 s, pico RSS 41433 MiB |
| Parametros cuantizados | transformer 304 (Float8Tensor), text_encoder 168 (Int8Tensor) |
| VRAM tras placement (cpu_offload) | 0 MiB |
| rel-L2 transformer vs denso | 0.0263-0.0265 (ej. `blocks.19.ffn.net.2.weight` 0.0264) |
| rel-L2 text_encoder vs denso | 0.0091-0.0131 (ej. `encoder.block.0.layer.0.SelfAttention.q.weight` 0.0091) |

## Requisitos de hardware

- GPU recomendadas: NVIDIA Ada, Hopper o Blackwell (sm_89+) por requisito de FP8 en TorchAO; el ejemplo del autor se ejecuta en una RTX 5080.
- VRAM: no se proporciona una cifra de VRAM de inferencia; con enable_model_cpu_offload la VRAM tras placement es 0 MiB y el pico de RAM del host es de 46926 MiB.
- Tamano en disco: 14,6 GB el repositorio, 13,61 GiB el artefacto descrito.
- Compatibilidad consumer: si, en GPUs consumer con sm_89 o superior (Ada/Blackwell) segun el requisito declarado.
- Opciones de despliegue: diffusers (WanPipeline) y torch.compile; no se informa de soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de generacion de video: no disponible.
- El VAE debe mantenerse en fp32 segun el autor para preservar la calidad del video.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| damian0815/Wan2.2-TI2V-5B-torchao-fp8wo-diffusers | No disponible (transformer FP8, text encoder INT8) | No disponible | apache-2.0 | Hugging Face (diffusers) |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo base, sin cuantizar) |

No se dispone de datos de otros modelos comparables de texto-a-video en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta prompts en ingles (idioma declarado: en).
- No es un repo MLX-affine: no tiene quantization.json en la raiz; debe cargarse con diffusers estandar.
- No se debe pasar un quantization_config adicional al cargar, pues cada componente ya declara su configuracion.
- La cuantizacion introduce desviaciones respecto al modelo denso (rel-L2 hasta 0.0265 en el transformer y 0.0131 en el text encoder), lo que puede afectar ligeramente la calidad del video.
- Requiere GPUs con sm_89 o superior para FP8; no se describe el comportamiento en GPUs anteriores.
- Riesgo de alucinacion/artefactos visuales no evaluado en la informacion disponible.
- Sin datos publicados de benchmarks de calidad de video ni de throughput.
- El numero de descargas y likes es 0 en el momento de la consulta; es un artefacto reciente y poco validado.
- Se recomienda no cuantizar el VAE y mantenerlo en fp32.

## Enlaces

- Hugging Face: https://huggingface.co/damian0815/Wan2.2-TI2V-5B-torchao-fp8wo-diffusers
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
