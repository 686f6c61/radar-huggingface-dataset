# bschooled/LTX-2.5-22B-distilled-runtime

## Resumen

LTX-2.5 22B distilled runtime es un subconjunto redistribuido del modelo Lightricks/LTX-2.5, un sistema generativo multimodal de texto/imagen a vídeo con audio. Lo publica el usuario bschooled (no es un lanzamiento oficial de Lightricks) empaquetado para la linea de video de MageFlow. El objetivo es claro: reducir el peso del repositorio de 299 GB a 58 GB eliminando los transformadores en bf16, el modelo dev, el LoRA destilado y el codificador de texto en bf16, y sustituyendo dos artefactos por versiones cuantizadas.

La pieza central es el transformador destilado de 22 000 millones de parametros, almacenado en FP8 (23,5 GB) o en NVFP4 (18,7 GB), junto a un codificador de texto Gemma 4 12B en FP8 (15,4 GB), dos VAE de video (uno convolucional rapido y otro DiffVAE de mayor calidad), un VAE de audio con vocoder, upscalers latentes x2 espacial y temporal, y una cabeza de duracion para longitud automatica de clip.

Su relevancia practica esta en que permite ejecutar un pipeline de video con audio de dos etapas en GPUs de consumo: el autor reporta un pico de unos 8,3-8,4 GiB de memoria de dispositivo en una RTX 5080 Laptop de 16 GB con offload a disco, para clips de 768×512, 768×768 y 1280×704 de 121 a 241 fotogramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion para video con audio: transformador destilado (LTX-2.5) + codificador de texto Gemma 4 12B + VAE de video (convolucional y DiffVAE) + VAE de audio con vocoder + upscalers latentes |
| Parametros totales | 22 000 millones en el transformador destilado; 12 000 millones en el codificador de texto Gemma 4 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) para transformador y codificador de texto; NVFP4 pre-cuantizado para GPUs Blackwell; bf16 en VAE, upscalers y cabeza de duracion |
| Idiomas soportados | no disponible |
| Licencia | LTX-2.x Community License Agreement (con Attachment A) |
| Formato de pesos | safetensors (FP8, NVFP4 y bf16) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: es una redistribucion con dos conversiones de precision sobre el commit upstream `69ecadd4932572caf956135d41cbcdbd697aa442` de Lightricks/LTX-2.5. El transformador destilado de 22B se convierte a FP8 almacenando como `float8_e4m3fn` las proyecciones lineales que la politica `fp8-cast` de ltx-pipelines ya rebajaba en carga (q/k/v/out de atencion y proyecciones feed-forward dentro de `transformer_blocks`, pesos y sesgos). El resto de tensores queda intacto. Con `--quantization fp8-cast`, un clip 768×512×121 con la misma semilla resulto bit-identico al generado desde el bf16 upstream, y ningun valor excedio el rango FP8.

El codificador de texto Gemma 4 12B se almacena en FP8 con una escala escalar float32 por tensor (`<name>.weight_scale`, absmax/448) en las proyecciones de atencion y MLP de las 48 capas decoder; embeddings, normas y cabezas de proyeccion LTX permanecen en bf16. En carga, la escala se pliega de vuelta a un peso bf16, de modo que las matematicas en runtime son bf16. Sobre 8 prompts, los embeddings de video del codificador mostraron similitud coseno ≥ 0,99983 y error L2 relativo ≤ 1,8 % frente al codificador bf16 (audio: ≤ 4,1 %). El plegado no lo aplica ltx-pipelines por si solo: hay que anadir las operaciones de `ltx_core.quantization.fp8_cast.fp8_cast_prequant_fold_stage()` a las SDOps de Gemma que devuelve `get_gemma_ops()`.

El pipeline es de dos etapas con destilacion, e incluye upscalers latentes x2 espacial y temporal, una cabeza de duracion para longitud automatica de clip y decodificacion de audio mediante VAE y vocoder dedicados. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video), que es el pipeline declarado en Hugging Face.
- Generacion conjunta de video y audio (text-to-audio-video).
- Pipeline destilado de dos etapas con upscaling latente espacial x2 y temporal x2 (aumento de resolucion y de tasa de fotogramas).
- Control automatico de la duracion del clip mediante la cabeza de duracion (`duration-head`).
- Dos decodificadores de video alternativos: convolucional (mas rapido y ligero) y DiffVAE (mayor calidad).
- Ejecucion con cuantizacion FP8 en cualquier GPU CUDA y NVFP4 en GPUs Blackwell.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Prototipado de video generativo en estacion de trabajo: con el transformador FP8 y `--offload disk` se puede generar un clip 768×512 de 121 fotogramas en una GPU de 16 GB, lo que permite iterar sobre prompts sin acceso a un cluster.
- Image-to-video para animar storyboards: partiendo de un fotograma clave se genera el movimiento y, con el upscaler temporal x2, se duplica la tasa de fotogramas para un resultado mas fluido.
- Generacion de clips con audio sincronizado: el pipeline text-to-audio-video produce pista de audio mediante el VAE de audio y vocoder, util para bocetos de anuncios o contenido para redes.
- Aumento de resolucion de material generado: los upscalers latentes espacial x2 permiten partir de una generacion 768×512 y escalar a 1280×704 sin regenerar desde cero.
- Integracion en pipelines de automatizacion tipo MageFlow: el worker de video de MageFlow ya aplica el plegado de escalas del codificador de texto, de modo que el repositorio encaja directamente en ese flujo.
- Despliegue en GPUs Blackwell con NVFP4: el archivo pre-cuantizado de 18,7 GB reduce el uso de memoria frente a FP8 y aprovecha el soporte nativo de FP4 de esas tarjetas.
- Experimentacion e investigacion reproducible: `manifest.json` incluye sha256, tamano y ruta upstream de cada archivo, y `tools/convert_fp8.py` reproduce las dos conversiones desde el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento medidos por el autor son de memoria: en una RTX 5080 Laptop GPU (16 GB) con `--offload disk`, el pipeline destilado de dos etapas alcanzo un pico de aproximadamente 8,3-8,4 GiB de memoria de dispositivo para clips de 768×512, 768×768 y 1280×704 de 121 a 241 fotogramas, con ambos transformadores y ambos decodificadores de video cargados. Se trata de una muestra pequena (una GPU, unos pocos prompts y semillas); no se probaron otras GPUs ni configuraciones.

## Requisitos de hardware

- VRAM estimada: unos 8,3-8,4 GiB de pico en el escenario probado (RTX 5080 Laptop, 16 GB, con offload a disco). Sin offload no se documenta el consumo.
- GPU recomendadas: cualquier GPU CUDA para el archivo FP8; GPUs Blackwell para el archivo NVFP4.
- Cabe en GPU de consumo: si, segun la prueba del autor en una RTX 5080 Laptop de 16 GB con offload a disco.
- Almacenamiento: el repositorio completo ocupa 62,1 GB; conviene disponer de ese espacio mas margen para el offload a disco.
- Opciones de despliegue: `ltx-pipelines` con `--quantization fp8-cast` (FP8) o `--quantization nvfp4-prequant` (NVFP4), e integracion en MageFlow. No se documentan en la informacion disponible soporte de vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un pipeline de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bschooled/LTX-2.5-22B-distilled-runtime (este) | 22B (transformador) + 12B (text encoder) | no disponible | FP8, NVFP4, bf16 | LTX-2.x Community License | Hugging Face, 62,1 GB |
| Lightricks/LTX-2.5 (upstream) | 22B (transformador) + 12B (text encoder) | no disponible | bf16 | LTX-2.x Community License | Hugging Face, 299 GB |
| Otros modelos de video open source de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base upstream: este runtime reduce el tamano de 299 GB a 58 GB (62,1 GB de repositorio) manteniendo, segun el autor, resultados bit-identicos en el transformador FP8 y alta fidelidad en los embeddings del codificador de texto.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Lightricks; es una redistribucion de terceros (bschooled). La validacion se limita a una GPU, unos pocos prompts y semillas.
- El plegado de escalas del codificador de texto no lo hace ltx-pipelines automaticamente: si no se anaden las operaciones de `fp8_cast_prequant_fold_stage()` a las SDOps de Gemma, el codificador no funcionara correctamente.
- El archivo NVFP4 solo es utilizable en GPUs Blackwell; en otras arquitecturas hay que usar el FP8.
- El escenario de memoria medido depende del offload a disco; sin el, el consumo de VRAM no esta documentado y podria exceder los 16 GB.
- Licencia restrictiva: entidades con ingresos anuales de 10 000 000 USD o mas necesitan una licencia de pago separada de Lightricks antes de usar LTX-2.x o cualquier derivado, incluidos estos archivos. Aplican la Seccion 4 y el Attachment A completos, con todas las restricciones de uso y politicas de uso aceptable.
- No se documentan sesgos conocidos, riesgo de alucinacion, limitaciones de contexto ni de idioma en la informacion disponible.
- Al ser un modelo generativo de video, los resultados pueden presentar artefactos visuales o de audio; no se aportan metricas de calidad objetivas.
- Los idiomas soportados no estan disponibles, lo que impide garantizar cobertura multilingue en los prompts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bschooled/LTX-2.5-22B-distilled-runtime
- Modelo base upstream: https://huggingface.co/Lightricks/LTX-2.5
- Repositorio MageFlow (linea de video): https://github.com/bschooled/caeleste-image-generation
- Licencia completa: LICENSE dentro del repositorio del modelo
- Aviso de cambios: NOTICE dentro del repositorio del modelo
- Manifiesto de archivos: manifest.json dentro del repositorio del modelo
- Script de conversion: tools/convert_fp8.py dentro del repositorio del modelo
