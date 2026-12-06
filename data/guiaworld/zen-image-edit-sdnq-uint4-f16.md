# GuiAworld/zen-image-edit-SDNQ-uint4-f16

## Resumen

Zen Image Edit es un pipeline de difusion para generacion y edicion de imagenes derivado de Qwen-Image-2.1, publicado por el usuario GuiAworld en Hugging Face bajo el identificador `GuiAworld/zen-image-edit-SDNQ-uint4-f16`. Su aportacion principal es sustituir el codificador de texto nativo (Qwen3-VL-8B, 17,5 GB en fp16) por un modelo mucho mas pequeno, Qwen3.5-0.8B (1,7 GB en fp16), acompanado de un adaptador de fusion de texto de 158M parametros integrado dentro del propio DiT. El resultado es una carpeta diffusers autocontenida que no necesita cargar un codificador de 17,5 GB.

El modelo resuelve el problema del coste de memoria y de almacenamiento en pipelines de edicion de imagen de alta calidad: mantiene el transformer DiT de Qwen-Image-2.1 (32 capas, 14,5 GB en fp16) pero reduce drasticamente el peso del codificador de texto, con una similitud coseno de 0,95 en texto y 0,97 en las posiciones de vision frente al codificador nativo. Ademas, incluye un VAE decodificador reentrenado que elimina una retícula de 2 px que el decodificador original dejaba en la salida.

La variante concreta de este repositorio aplica cuantizacion SDNQ uint4 con f16, lo que reduce el peso de los pesos del transformer y del adaptador. El modelo esta pensado para text-to-image, edicion con una o varias imagenes de condicion y generacion con canal alfa (RGBA), con una resolucion de salida de 1024 px por defecto y un pico de VRAM de aproximadamente 17,5 GB en la version fp16 completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de Qwen-Image-2.1, 32 capas, con adaptador de fusion de texto de 158M integrado |
| Parametros totales | 3.971.855.366 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condiciones de hasta ~2000 tokens en inferencia a 1024 px) |
| Tipos de cuantizacion | SDNQ uint4 con f16 (variante del repo); el modelo base admite fp16 y GGUF Q5_K en el repo de recoilme |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (licencia `other` con nombre `qwen-research`) |
| Formato de pesos | safetensors (libreria diffusers) |
| Modelo base | Qwen/Qwen-Image-2.1 y Qwen/Qwen3.5-0.8B |
| VAE | Qwen-Image-2.1 con decodificador reentrenado (texture-fix), 16x espacial, fp32 |
| Scheduler | FlowMatchEulerDiscreteScheduler, shift estatico 5.0 (dynamic shifting desactivado) |
| Resolucion de salida | 1024 por defecto, sigue la relacion de aspecto de la imagen de condicion |
| Precision | fp16 en todo excepto el VAE |
| VRAM pico | ~17,5 GB residente; menos con `enable_model_cpu_offload()` |
| Tamano del repo | 6,0 GB |
| Descargas | 79 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo se construye sobre el transformer DiT de Qwen-Image-2.1, con 32 capas y 14,5 GB en fp16, al que se le incorpora un adaptador de fusion de texto de 158M parametros que vive dentro del propio DiT como bloque de text-fusion. El codificador de texto nativo, Qwen3-VL-8B (17,5 GB en fp16), se sustituye por Qwen3.5-0.8B (1,7 GB en fp16), re-guardado en fp16 con tokenizer y processor sin cambios. El adaptador se entreno para reproducir la salida del codificador nativo tanto desde texto plano como desde texto leido junto con las imagenes de referencia, alcanzando una similitud coseno de 0,95 en texto y 0,97 en las posiciones de vision de los prompts de edicion.

La revision del adaptador incluida es la v12: su tabla de posiciones de la rama de atencion cubre 2304 slots y se ajusto con la geometria real de inferencia (~2000 tokens de condicion a 1024 px), de modo que las imagenes de referencia conservan sus posiciones en lugar de caer en un relleno de ceros; la coseno de vision frente al codificador nativo paso de 0,93 a 0,97. El sampler usa un shift estatico de 5.0 en lugar del dynamic shifting original.

El VAE incluido no es el de Qwen-Image-2.1: es un decodificador reentrenado a partir de `madebyollin/texture-fix-vae-for-qwen-image-2.1`, entrenado durante 5300 pasos solo en el decodificador con una mezcla de perdidas lpips, mse, mae y edge, mas un termino extra que penaliza la diferencia pico a pico entre las medias de subreticula 2x2 de la reconstruccion y del objetivo. El codificador es bit-identico, por lo que el espacio latente no cambia. En reconstruccion sobre 32 imagenes reservadas a 512 px, este VAE obtiene PSNR 33,397, LPIPS 0,05291 y reticula 0,000 frente al original (33,073 / 0,05316 / 2,631). En generacion a 768x1280 con 50 pasos y semilla fija, la reticula baja de 1,78 / 1,70 / 2,59 a 0,09 / 0,25 / 0,17 segun el prompt.

## Capacidades

- Generacion de texto a imagen (text-to-image) con resolucion de salida configurable, 1024 px por defecto.
- Edicion de imagen con una o varias imagenes de condicion: la primera es el objetivo de edicion y las siguientes son referencias, referenciables en el prompt mediante etiquetas de imagen (`<image1>`, `<image2>`, etc.).
- Edicion de personajes y escenas: sustitucion de identidad manteniendo pose, ropa y escena de la imagen objetivo, o traslado de color e iluminacion desde una tercera referencia.
- Generacion con transparencia (RGBA) en el mismo pipeline.
- Soporte de multiples imagenes de condicion (se documentan ejemplos con una, dos y tres imagenes).
- Capacidades de edicion basadas en instrucciones en lenguaje natural, incluyendo referencias cruzadas entre imagenes.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de imagen, no un modelo de lenguaje conversacional.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Edicion de producto en catalogo: sustituir el fondo de una fotografia manteniendo el sujeto intacto, usando la imagen original como `<image1>` y un prompt que describa el nuevo entorno; el modelo conserva pose y detalles del producto.
- Intercambio de identidad en retratos: reemplazar a una persona de una escena por otra de referencia, manteniendo pose, ropa y escena de la imagen objetivo y copiando la identidad desde `<image2>`, util para pruebas de vestuario o previsualizacion de reparto.
- Composicion con multiples referencias: combinar la composicion de `<image1>`, la persona de `<image2>` y el color e iluminacion de `<image3>` en una sola generacion, adecuado para direccion de arte y moodboards.
- Generacion de assets con transparencia: producir imagenes RGBA para interfaces, sprites o material de marketing sin necesidad de recorte posterior, gracias al canal alfa integrado en el pipeline.
- Prototipado rapido de conceptos visuales: generar imagenes a 1024 px con 30 pasos para iterar sobre ideas de diseno antes de encargar produccion final.
- Restauracion de detalle en imagenes generadas: usar el VAE texture-fix incluido para eliminar la reticula de 2 px que deja el decodificador original, util en flujos donde se amplian o imprimen las salidas.
- Despliegue en entornos con VRAM limitada: la variante GGUF Q5_K del transformer (4,52 GiB) permite mantenerlo residente en una tarjeta de 16 GB con un pico de 8,9 GB, evitando el offload en cada paso.

## Benchmarks y rendimiento

Los unicos datos cuantitativos publicados en la model card son los del VAE y la similitud del codificador de texto, no benchmarks estandar de generacion (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo).

| Metrica | Original Qwen-Image-2.1 | texture-fix | Este VAE |
|---|---:|---:|---:|
| PSNR (reconstruccion, 32 imagenes, 512) | 33,073 | 32,840 | 33,397 |
| LPIPS (reconstruccion) | 0,05316 | 0,05388 | 0,05291 |
| Reticula (/255, reconstruccion) | 2,631 | 0,125 | 0,000 |

| Metrica | Original | Este VAE |
|---|---:|---:|
| Reticula en generacion 768x1280, 50 pasos (3 prompts) | 1,78 / 1,70 / 2,59 | 0,09 / 0,25 / 0,17 |

| Metrica | Valor |
|---|---:|
| Similitud coseno texto vs codificador nativo | 0,95 |
| Similitud coseno vision vs codificador nativo (v12) | 0,97 (antes 0,93) |

No se han publicado resultados de benchmarks estandar de generacion de imagen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16 completo: ~17,5 GB residentes (14,5 GB del DiT mas VAE fp32 y el codificador de 1,7 GB); con `enable_model_cpu_offload()` baja, pero el DiT y el decodificador VAE fp32 no co-residen en 32 GB.
- Variante GGUF Q5_K del transformer: 13,55 GiB a 4,52 GiB, con pico de 8,9 GB, apta para tarjetas de 16 GB sin offload por paso; el bloque `text_fusion` queda sin cuantizar.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin offload; RTX 4090 (24 GB) para fp16 con offload o para la variante GGUF; RTX 4080/4070 Ti Super (16 GB) para la variante GGUF Q5_K.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con la variante GGUF, y en 24 GB con fp16 y offload.
- Opciones de despliegue: diffusers con `DiffusionPipeline.from_pretrained(..., custom_pipeline="pipeline", trust_remote_code=True)`; llama.cpp/Ollama no aplican directamente al pipeline completo, pero el transformer GGUF de recoilme esta pensado para flujos de bajo VRAM.
- Latencia y throughput: no disponibles en la informacion proporcionada; los ejemplos de la model card usan 30 pasos a 1024 px y 50 pasos a 768x1280.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen Image Edit (este repo, SDNQ uint4 f16) | 3.971.855.366 | condiciones de ~2000 tokens a 1024 px | qwen-research | Hugging Face, diffusers |
| Qwen-Image-2.1 (nativo) | no disponible | codificador Qwen3-VL-8B, 17,5 GB fp16 | qwen-research | Hugging Face |
| zen-image-edit (AiArtLab, fp16) | no disponible | mismo pipeline, codificador Qwen3.5-0.8B + adaptador 158M | qwen-research | Hugging Face |
| zen-image-edit-gguf (recoilme) | transformer Q5_K 4,52 GiB | mismo pipeline, enfocado a 16 GB de VRAM | qwen-research | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de edicion de imagen en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `qwen-research`: restringe el uso comercial; es necesario revisar el enlace de licencia antes de cualquier despliegue en produccion.
- El VAE incluido no es el original de Qwen-Image-2.1; aunque el codificador es bit-identico y el espacio latente no cambia, conviene validar la salida si se mezcla con pesos del VAE original.
- El adaptador de texto sustituye al codificador nativo con coseno 0,95 en texto y 0,97 en vision: no es una reproduccion exacta, por lo que pueden aparecer diferencias en prompts complejos o con muchas referencias.
- La tabla de posiciones del adaptador cubre 2304 slots; condiciones que excedan esa geometria pueden degradar la fidelidad de las referencias.
- La variante SDNQ uint4 introduce cuantizacion en los pesos; no se publican metricas de degradacion para esta variante concreta.
- No se documentan sesgos conocidos, idiomas soportados ni tasas de alucinacion visual en la informacion disponible.
- El pipeline requiere `trust_remote_code=True` y un `custom_pipeline`, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de usarlo en produccion.
- El modelo esta orientado a generacion y edicion de imagen; no es adecuado para tareas de texto, razonamiento o codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GuiAworld/zen-image-edit-SDNQ-uint4-f16
- Modelo base Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Pipeline original zen-image-edit: https://huggingface.co/AiArtLab/zen-image-edit
- Licencia qwen-research: https://huggingface.co/AiArtLab/zen-image-edit/blob/main/LICENSE
- Variante GGUF de bajo VRAM: https://huggingface.co/recoilme/zen-image-edit-gguf
- VAE texture-fix: https://huggingface.co/madebyollin/texture-fix-vae-for-qwen-image-2.1
