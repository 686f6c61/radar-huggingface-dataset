# atmodelbuilder/LTX-2.5-Distilled-GGUF

## Resumen

LTX-2.5-Distilled-GGUF es una version cuantizada en formato GGUF del transformer destilado de LTX-2.5, un modelo generativo de video y audio desarrollado por Lightricks. La publica el usuario atmodelbuilder en Hugging Face y esta pensada para ejecucion local en hardware con memoria limitada, manteniendo la fidelidad visual del modelo base original.

El modelo base LTX-2.5 especializa en generacion sincronizada de video y audio de alta fidelidad a partir de texto, imagen y video. La variante destilada captura gran parte de las capacidades del modelo completo (21.004 millones de parametros de imagen/video en los pesos) en un paquete mas rapido y ligero. La distribucion GGUF permite cargar los pesos con motores compatibles con la arquitectura DiT de LTX-2.5, como llama.cpp o nodos GGUF de ComfyUI.

Es relevante porque habilita flujos de generacion text-to-video, image-to-video, video-to-video y audio-to-video en estaciones de trabajo con 12-24 GB de VRAM segun el nivel de cuantizacion elegido, sin depender de pesos bf16 completos. El repositorio ofrece siete cuantizaciones (de Q3_K_S a Q8_0) y dos workflows de ComfyUI listos para usar (T2V e I2V).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) destilado, con arquitectura de componentes separados (text encoder Gemma 4 12B, VAE de video y audio) |
| Parametros totales | 21.004.025.600 (pesos de imagen/video segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q3_K_S (12.6 GB), Q3_K_M (12.9 GB), Q4_K_S (15.3 GB), Q4_K_M (15.7 GB), Q5_K_M (18.1 GB), Q6_K (18.6 GB), Q8_0 (23.6 GB) |
| Idiomas soportados | en, de, es, fr, ja, ko, zh, it, pt |
| Licencia | ltx-2-community-license-agreement (others) |
| Formato de pesos | GGUF (pesos cuantizados); componentes auxiliares en safetensors ([gemma4-12b-with-proj-ltx-2.5-bf16.safetensors] de 26.3 GB e INT8 de 15.4 GB, VAE de video de 1.47 GB y 1.45 GB, VAE de audio de 365 MB) |

## Arquitectura y entrenamiento

El repositorio contiene un Diffusion Transformer (DiT) destilado derivado de Lightricks/LTX-2.5 y cuantizado a GGUF. LTX-2.5 opera con arquitectura de componentes separados: un text encoder Gemma 4 de 12B, un VAE de video (versiones DiffVAE y convolucional) y un VAE/vocoder de audio. Los GGUF solo incluyen el transformer; el resto de componentes debe descargarse del repositorio oficial de Lightricks.

Segun la model card, la version destilada recoge buena parte de las capacidades del modelo completo de 22B en un paquete mas pequeno y rapido. Los datos de entrenamiento, el numero de tokens, la composicion del dataset y los metodos de alineacion (RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card menciona dos innovaciones del modelo base: generacion multi-shot nativa (escenas conectadas en una sola pasada manteniendo identidad de personaje, entorno, iluminacion, voz y estilo visual) y renderizado con fidelidad de difusion (asignacion dinamica de computo segun la complejidad de la escena). Tambien recomienda upscalers latentes oficiales de Stage 2 (espacial x2, 996 MB, y temporal x2, 262 MB) para maximizar la fidelidad y suavidad del movimiento.

## Capacidades

- Generacion de video text-to-video (T2V) con prompts de texto y condicionamiento de audio.
- Generacion de video image-to-video (I2V): animacion de una imagen inicial guiada por prompt de movimiento y camera tracking.
- Video-to-video y audio-to-video (segun tags del Hub).
- Generacion de audio sincronizado con el video mediante VAE/vocoder de audio dedicado.
- Generacion multi-shot nativa: escenas conectadas en una sola pasada con coherencia de personaje, entorno, iluminacion, voz y estilo visual.
- Renderizado con asignacion dinamica de computo segun complejidad de escena.
- Upscaling latente espacial x2 y temporal x2 (interpolacion x2 de fps) mediante modelos auxiliares oficiales.
- Soporte multilingue en prompts: en, de, es, fr, ja, ko, zh, it, pt.
- Tool calling, agentes, razonamiento y capacidades de VLMs: no disponibles; no aplica, es un modelo de generacion de video/audio.

## Casos de uso

- Prototipado rapido de video en local: con la cuantizacion Q4_K_M (15.7 GB) se puede generar video desde texto en una GPU de 24 GB sin depender de pesos bf16 completos, lo que agiliza la iteracion de prompts.
- Animacion de imagenes fijas para previsualizacion de producto o retrato: el workflow I2V incluido anima una imagen inicial guiada por prompt de movimiento y camera tracking, util para demos comerciales antes de una produccion real.
- Generacion de clips con audio sincronizado: el VAE de audio de 365 MB y el vocoder permiten generar video con sonido sincronizado, aplicable a anuncios cortos, intros o piezas de social media.
- Creacion de escenas multi-shot para narrativa breve: la generacion multi-shot nativa mantiene identidad de personaje, entorno e iluminacion entre cortes, lo que reduce el trabajo de consistencia manual en storyboards.
- Iteracion de diseno audiovisual con upscaling latente: combinando el GGUF Q5_K_M o Q6_K con los upscalers espacial x2 y temporal x2 se obtiene salida de mayor resolucion y fps (por ejemplo, 24 a 48 fps) para revisiones de calidad.
- Fine-tuning y experimentacion local: al ser un formato GGUF ejecutable con llama.cpp o ComfyUI, sirve como base para pruebas academicas o pipelines de investigacion sobre generacion de video/audio sin grandes infraestructuras.
- Produccion de contenido multilingue: los prompts admiten nueve idiomas, adecuado para equipos que trabajan en varios mercados y generan variantes de una misma pieza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el transformer segun cuantizacion: ~12.6-12.9 GB (Q3), ~15.3-15.7 GB (Q4), ~18.1-18.6 GB (Q5/Q6), ~23.6 GB (Q8_0).
- Memoria adicional obligatoria para componentes auxiliares: text encoder Gemma 4 12B (26.3 GB en bf16 o 15.4 GB en INT8 optimizado para ComfyUI), VAE de video (1.47 GB o 1.45 GB) y VAE de audio (365 MB). El pico total de memoria depende de como el motor cargue/descargue componentes.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del repositorio (116.9 GB) se requiere hardware tipo workstation o GPU con suficiente VRAM para el transformer mas el text encoder.
- Consumo en GPU consumer: cabe en GPUs de 24 GB (RTX 3090/4090) solo en las cuantizaciones bajas y gestionando la carga secuencial de componentes; no esta confirmado en la informacion disponible.
- Opciones de despliegue: llama.cpp o nodos GGUF compatibles con la arquitectura DiT de LTX-2.5 en ComfyUI; la model card solo menciona estos motores.
- Workflows incluidos: video_ltx2_5_t2v_GGUF.json (T2V) y video_ltx2_5_i2v_GGUF.json (I2V).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-Distilled-GGUF (este) | 21.004 M (pesos imagen/video) | no disponible | no disponible | ltx-2-community-license-agreement | Hugging Face, GGUF cuantizado |
| Lightricks/LTX-2.5 (base) | 22B (segun model card) | no disponible | no disponible | ltx-2-community-license-agreement | Hugging Face, bf16 safetensors |
| Otros modelos de generacion de video/audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: aplica a la generacion visual y de audio; la model card no detalla tasas ni evaluaciones. El prompt adherence puede degradarse con cuantizaciones bajas (Q3); la propia card indica que Q3_K_M tiene la mayor perdida de cuantizacion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible. Los prompts admiten nueve idiomas, pero no se documenta la calidad por idioma.
- Restricciones de licencia: la licencia es ltx-2-community-license-agreement; debe revisarse su texto en el enlace oficial antes de uso comercial, ya que puede imponer condiciones de atribucion o uso.
- Caveat importante de arquitectura: los GGUF solo contienen el transformer; sin los text encoders y VAEs oficiales de Lightricks el modelo no funciona. El repositorio cuesta 116.9 GB en total.
- Compatibilidad del motor: es necesario que el motor de inferencia (llama.cpp o loader GGUF de ComfyUI) soporte la arquitectura DiT de LTX-2.5; cargas en motores genericos pueden fallar.
- Calidad y estabilidad: el modelo es destilado, por lo que puede diferir del base completo en fidelidad; los dos upscalers latentes son recomendados para maxima calidad.
- Formatos de pesos: los archivos GGUF no estan necesariamente soportados por todos los pipelines de entrenamiento o fine-tuning.
- Repositorio recien creado (0 descargas, 0 likes): no hay senales de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/atmodelbuilder/LTX-2.5-Distilled-GGUF
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Text encoders: https://huggingface.co/Lightricks/LTX-2.5/tree/main/text_encoders
- VAEs: https://huggingface.co/Lightricks/LTX-2.5/tree/main/vae
- Upscalers latentes: https://huggingface.co/Lightricks/LTX-2.5/tree/main/latent_upscale_models
- Upscaler espacial x2: https://huggingface.co/Lightricks/LTX-2.5/resolve/main/latent_upscale_models/ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors
- Upscaler temporal x2: https://huggingface.co/Lightricks/LTX-2.5/resolve/main/latent_upscale_models/ltx-2.5-latent-temporal-upscaler-x2-bf16-1.0.safetensors
- Workflow T2V: https://huggingface.co/Abiray/LTX-2.5-Distilled-GGUF/blob/main/video_ltx2_5_t2v_GGUF.json
- Workflow I2V: https://huggingface.co/Abiray/LTX-2.5-Distilled-GGUF/blob/main/video_ltx2_5_i2v_GGUF.json
- Licencia: https://github.com/Lightricks/LTX-2/blob/main/LICENSE.md
