# Abiray/Ming-Image-0.2-Design-GGUF

## Resumen

Ming-Image-0.2-Design-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo de difusion inclusionAI/Ming-Image-0.2-Design, publicadas por el usuario Abiray. No se trata de un modelo nuevo, sino de una redistribucion optimizada para su uso en ComfyUI mediante el nodo ComfyUI-GGUF. El paquete incluye tanto las cuantizaciones del modelo de difusion DiT como las del codificador de texto, que es un modelo Mixture-of-Experts Ling Mini 2.0 de aproximadamente 17.000 millones de parametros. El objetivo es reducir los requisitos de VRAM y RAM para que el modelo pueda ejecutarse en GPUs de consumo.

El repositorio tiene un tamano de 47,9 GB e incluye cinco variantes del modelo de difusion (desde Q2_K de 4,63 GB hasta Q6_K de 5,91 GB) y dos variantes del codificador de texto (Q3_K_M de 9,69 GB y Q4_K_M de 12,0 GB). Las cuantizaciones se han generado mediante "raw packed-byte donor stitching", un metodo que segun el autor evita la perdida por desquantizacion y recuantizacion. Se preservan tensores criticos como los de atencion Q/K/V, AdaLN, los 38 bancos de expertos MoE y los bloques de vision necesarios para edicion de imagenes.

El modelo base esta orientado a text-to-image e image-editing con enfasis en tipografia, lo que lo hace relevante para tareas de generacion de diseno grafico con texto legible. La licencia no esta disponible en la informacion proporcionada, lo que supone una limitacion importante para su adopcion en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion DiT (modelo de imagen) + codificador de texto MoE Ling Mini 2.0 |
| Parametros totales | 6.154.901.056 (modelo de difusion, dato de safetensors); codificador de texto MoE de ~17B segun la model card |
| Parametros activos | No disponible (el codificador de texto es MoE con 38 bancos de expertos, pero no se especifica el numero de activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K (difusion); Q3_K_M, Q4_K_M (text encoder); tensores criticos en BF16 y F32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (con VAE oficial en safetensors BF16 requerido aparte) |

## Arquitectura y entrenamiento

El modelo base Ming-Image-0.2-Design combina un modelo de difusion basado en transformer (DiT) con un codificador de texto que es un modelo de lenguaje Mixture-of-Experts denominado Ling Mini 2.0, de aproximadamente 17.000 millones de parametros. El codificador de texto incluye 38 bancos de expertos 3D MoE y dispone de bloques de vision (`vision.*`), un conector (`connector.*`) y proyecciones de edicion (`proj_directvlm.*`), lo que habilita tanto generacion texto-a-imagen como edicion de imagenes. El modelo de difusion emplea atencion con tensores Q/K/V empaquetados y capas AdaLN.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio GGUF no detalla el proceso de entrenamiento del modelo original, solo el proceso de cuantizacion. Las cuantizaciones se generaron con "raw packed-byte donor stitching" para evitar perdida por desquantizacion, manteniendo los embedders, normas, biases y capas de salida final en BF16. Los tensores de atencion `to_q`/`to_k`/`to_v` se mantienen uniformes en Q6_K para permitir la fusion limpia de `qkv.weight` en ComfyUI-GGUF. Los 38 router gates MoE, embeddings, `lm_head` y proyecciones de puente de edicion permanecen en BF16.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con soporte para relaciones de aspecto de diseno y resolucion recomendada de 1024x1024.
- Edicion de imagenes (image-editing) gracias a la preservacion de los bloques de vision, conector y proyecciones de puente en el codificador de texto.
- Generacion de tipografia y texto legible dentro de imagenes, con especial enfasis en fidelidad de layout y ortografia segun las notas del autor.
- Comprension de prompts complejos mediante el codificador de texto MoE Ling Mini 2.0.
- Integracion con ComfyUI mediante los nodos `UnetLoaderGGUF`, `CLIPLoaderGGUF` y `VAELoader`.
- Soporte de latentes de 16 canales mediante `EmptySD3LatentImage`.
- No se ha documentado soporte de tool calling, agentes, audio ni modo thinking.

## Casos de uso

- Generacion de carteles y material promocional con texto integrado: el modelo esta optimizado para tipografia, por lo que puede generar disenos con titulares legibles y layout coherente usando prompts descriptivos en ComfyUI con 12-15 pasos de muestreo.
- Edicion de imagenes existentes en flujos de diseno grafico: los bloques de vision y las proyecciones de edicion preservados permiten modificar elementos de una imagen manteniendo el resto del contenido, util para iterar sobre bocetos.
- Prototipado rapido en GPUs de consumo: la variante Q2_K (4,63 GB) permite ejecutar el modelo en GPUs de 6-8 GB de VRAM, lo que facilita pruebas en estaciones de trabajo modestas.
- Creacion de mockups de producto con texto: la variante Q5_K_M (5,60 GB) ofrece fidelidad casi BF16 en microdetalle y tipografia, adecuada para generar mockups con etiquetas y marcas legibles.
- Automatizacion de variantes de diseno: mediante la API de ComfyUI se pueden encadenar generaciones con distintos prompts para producir variaciones de un mismo diseno, aprovechando el codificador de texto Q4_K_M (12,0 GB) por su comprension de prompts practicamente sin perdida.
- Investigacion en cuantizacion de modelos multimodales: el repositorio documenta el proceso de cuantizacion mixta con verificaciones de similitud coseno y SQNR, lo que lo convierte en un caso de estudio para quienes investigan tecnicas de compresion de modelos de difusion con componentes MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente proporciona metricas de fidelidad de cuantizacion respecto a BF16:

| Variante | Similitud coseno (bulk) | SQNR (dB) |
|---|---:|---:|
| Difusion Q2_K | 0,9574 | 10,54 |
| Difusion Q3_K_M | 0,9885 | 16,36 |
| Difusion Q4_K_M | 0,9974 | 22,87 |
| Difusion Q5_K_M | 0,9993 | 28,78 |
| Difusion Q6_K | 0,9998 | 34,94 |
| Text encoder Q3_K_M (MoE) | 0,9886 | 16,40 |
| Text encoder Q4_K_M (MoE) | 0,9974 | 22,90 |

## Requisitos de hardware

- VRAM estimada para el modelo de difusion: desde ~5 GB (Q2_K) hasta ~6 GB (Q6_K) solo para los pesos; debe sumarse el codificador de texto (9,69-12,0 GB) y el VAE BF16.
- VRAM total estimada en carga simultanea: aproximadamente 15-18 GB para la combinacion Q4_K_M de difusion + Q4_K_M de text encoder + VAE.
- GPUs recomendadas: RTX 3060 12 GB o superior para las variantes ligeras; RTX 4070 Ti / 4080 / 4090 (16-24 GB) para las combinaciones de mayor calidad; A100/H100 para produccion a gran escala.
- Cabe en GPU de consumo: si, con la variante Q2_K de difusion y Q3_K_M de text encoder en GPUs de 12 GB; en GPUs de 8 GB es necesario descargar componentes a RAM del sistema.
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (requiere PR #484 y PR #486 hasta su fusion en main); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de difusion.
- Latencia y throughput: no disponibles. La model card recomienda 12-15 pasos con sampler `euler`/`simple` y `ModelSamplingflux` con shift 1.15.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de difusion texto-a-imagen, por lo que no es posible establecer una comparativa rigurosa con alternativas como FLUX, SD3.5 o modelos similares.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base inclusionAI/Ming-Image-0.2-Design antes de usarlo en produccion.
- Idiomas soportados no documentados: se desconoce el rendimiento en castellano u otros idiomas distintos del ingles.
- Riesgo de alucinacion tipografica: aunque el modelo esta optimizado para texto, la generacion de tipografia en modelos de difusion puede producir errores ortograficos o caracteres deformados, especialmente en cuantizaciones bajas (Q2_K).
- Dependencia de PRs no fusionados: el uso requiere ComfyUI-GGUF con los PRs #484 y #486 aplicados, lo que anade fragilidad al despliegue hasta que se integren en `main`.
- El VAE no debe cuantizarse: es obligatorio usar el VAE BF16 oficial de Comfy-Org, lo que anade ~1-2 GB adicionales de VRAM.
- Cuantizaciones bajas (Q2_K, Q3_K_M) degradan el microdetalle y la fidelidad tipografica; para produccion se recomienda Q4_K_M o superior.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.
- El repositorio es una cuantizacion de terceros, no una publicacion oficial de inclusionAI; la responsabilidad de validacion recae en el usuario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Abiray/Ming-Image-0.2-Design-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- PR #484 (soporte QKV empaquetado para difusion Ming-Image): https://github.com/city96/ComfyUI-GGUF/pull/484
- PR #486 (soporte MoEExperts 3D cuantizados y tokenizer_json): https://github.com/city96/ComfyUI-GGUF/pull/486
- VAE oficial BF16: https://huggingface.co/Comfy-Org/Ming-Image/blob/main/vae/ming_image_vae_bf16.safetensors
- Carpeta VAE Comfy-Org: https://huggingface.co/Comfy-Org/Ming-Image/tree/main/vae
- Text encoders oficiales Comfy-Org: https://huggingface.co/Comfy-Org/Ming-Image/tree/main/text_encoders
