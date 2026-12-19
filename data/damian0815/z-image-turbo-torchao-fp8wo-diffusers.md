# damian0815/Z-Image-Turbo-torchao-fp8wo-diffusers

## Resumen

Z-Image-Turbo-torchao-fp8wo-diffusers es una version cuantizada del modelo de generacion de imagenes Tongyi-MAI/Z-Image-Turbo, publicada por el usuario damian0815. Se trata de un pipeline text-to-image de tipo difusion que ha sido cuantizado con TorchAO: el transformer principal (ZImageTransformer2DModel) usa cuantizacion fp8 weight-only en formato E4M3 por fila, y el text encoder Qwen3-4B usa cuantizacion int8 weight-only. El VAE, el scheduler y el tokenizer se mantienen identicos al snapshot oficial.

El modelo resuelve el problema de desplegar un pipeline de generacion de imagenes de ~6.150 millones de parametros con un consumo de VRAM reducido: el repo ocupa 10,03 GiB en disco y requiere 10.796 MiB de VRAM con todos los componentes residentes en una NVIDIA GeForce RTX 5080. La carga con `from_pretrained` tarda unos 3 segundos, frente a los 59 segundos que llevaria cargar en denso y cuantizar al vuelo.

Su relevancia radica en que la cuantizacion viene preaplicada y declarada en los `config.json`, de modo que se carga con `diffusers` estandar sin loader personalizado. Ademas, esta pensado para inferencia en Ada/Hopper/Blackwell (sm_89+) y para entrenamiento QLoRA con `torch.compile` en Blackwell (sm_100+/sm_120), donde Float8WeightOnlyConfig compila limpiamente con TorchInductor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (ZImageTransformer2DModel) con text encoder Qwen3-4B y VAE |
| Parametros totales | 6.156.762.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 weight-only (E4M3 per-row) en transformer; int8 weight-only en text encoder |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

El pipeline sigue la arquitectura de Z-Image-Turbo: un transformer de difusion (ZImageTransformer2DModel) que genera imagenes a partir de embeddings de texto producidos por un text encoder Qwen3-4B, con un VAE que decodifica las latentes en pixeles. Sobre esta base, el autor ha aplicado cuantizacion post-entrenamiento con TorchAO: `Float8WeightOnlyConfig` (E4M3, escalado por fila) en 276 parametros del transformer y `Int8WeightOnlyConfig` en 252 parametros del text encoder, conservando la precision de los embeddings de texto a 7 bits con la misma huella de ~4 GiB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta version es que la cuantizacion fp8 weight-only compila con TorchInductor en Blackwell, lo que segun el autor produce pasos de entrenamiento entre 1,26 y 1,32 veces mas rapidos con menor VRAM en QLoRA. La perdida de fidelidad medida como rel-L2 tras de-cuantizar frente al denso original es de 0,0265 en los pesos comprobados (`context_refiner.0.attention.to_q.weight`, `layers.0.attention.to_k.weight`, `layers.14.attention.to_out.0.weight`).

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts en ingles.
- Receta Turbo: inferencia con pocos pasos (9 pasos en el ejemplo de la model card, `guidance_scale=0.0`).
- Resoluciones configurables, con ejemplo a 1024x1024 y muestra a 512x512.
- Carga nativa en `diffusers` mediante `ZImagePipeline.from_pretrained` sin configuracion de cuantizacion adicional.
- Compatible con `torch.compile` para entrenamiento QLoRA en Blackwell.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes en produccion con VRAM limitada: el pipeline completo cabe en 10.796 MiB, por lo que se puede servir en una RTX 5080 o GPU consumer de gama alta sin recurrir a offload.
- Prototipado rapido de assets visuales: la carga en ~3 segundos y la receta Turbo de 9 pasos permiten iterar sobre prompts con baja latencia.
- Fine-tuning QLoRA en Blackwell: el uso de fp8 weight-only compilable con TorchInductor acelera los pasos de entrenamiento entre 1,26 y 1,32 veces y reduce el consumo de VRAM frente a int8 weight-only.
- Servicios de generacion de imagenes por API: al ser un repo diffusers estandar con `quantization_config` declarado, se integra en pipelines existentes sin loader propio.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia para medir el impacto de fp8 weight-only frente al modelo denso original usando la metrica rel-L2 publicada.
- Despliegue en entornos con almacenamiento ajustado: el artefacto ocupa 10,03 GiB frente al snapshot denso, lo que facilita distribucion en imagenes de contenedor o nodos con disco limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible. Los unicos datos numericos publicados son de rendimiento de carga y memoria en una NVIDIA GeForce RTX 5080:

| Metrica | Valor |
|---|---|
| Tamano del artefacto | 10,03 GiB |
| Carga con `from_pretrained` | 3 s (RSS pico en host: 23.587 MiB) |
| Carga densa + cuantizacion al vuelo | 59 s |
| Parametros cuantizados | transformer: 276 (`Float8Tensor`); text_encoder: 252 (`Int8Tensor`) |
| VRAM tras colocar todos los componentes | 10.796 MiB |
| rel-L2 de-cuantizado vs denso | 0,0265 en los pesos comprobados |
| Muestra | 512x512, 8 pasos, cfg 0, seed 42 (media 149,3; desviacion 68,7; 21.210 colores unicos) |

## Requisitos de hardware

- VRAM estimada: 10.796 MiB con todos los componentes residentes en una RTX 5080.
- GPU recomendadas: Ada, Hopper o Blackwell (sm_89+); el autor cita explicitamente la RTX 5080 para inferencia y Blackwell (sm_100+/sm_120) para QLoRA con `torch.compile`.
- Cabe en GPU consumer de gama alta con al menos ~11 GB de VRAM; no se documenta comportamiento en GPUs de menor capacidad.
- Despliegue: `diffusers` 0.42.1 con `ZImagePipeline`; toolchain probada con transformers 5.22.1, torch 2.15.0+cu132 y torchao 0.18.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusion de este tipo).
- Latencia: carga en ~3 s; no se publica throughput ni tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| damian0815/Z-Image-Turbo-torchao-fp8wo-diffusers | 6.156.762.240 | no disponible | 10.796 MiB VRAM (RTX 5080); carga 3 s | apache-2.0 | Hugging Face (diffusers) |
| Tongyi-MAI/Z-Image-Turbo (denso) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otras cuantizaciones TorchAO de Z-Image-Turbo (p. ej. int8 weight-only) | no disponible | no disponible | el autor indica que fp8 compila mejor en Blackwell que int8 | apache-2.0 (base) | no disponible |

No se dispone de datos de benchmarks de calidad de imagen para comparar frente a otros modelos de difusion de la misma categoria.

## Limitaciones y advertencias

- Solo soporta prompts en ingles (idioma declarado: en).
- La cuantizacion introduce perdida de fidelidad frente al denso: rel-L2 de 0,0265 en los pesos medidos; no se publica evaluacion perceptual del impacto.
- No se debe pasar `quantization_config` ni un segundo cuantizador al cargar este repo.
- Requiere GPU Ada/Hopper/Blackwell (sm_89+); no se garantiza funcionamiento en arquitecturas anteriores.
- No es un repo MLX-affine: no hay `quantization.json` en la raiz, solo safetensors diffusers estandar.
- Riesgo de sesgos y alucinacion visual inherente al modelo base; no se documentan analisis de sesgo en la informacion disponible.
- Licencia apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Tongyi-MAI/Z-Image-Turbo.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/damian0815/Z-Image-Turbo-torchao-fp8wo-diffusers
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
