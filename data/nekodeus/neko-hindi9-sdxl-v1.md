# Nekodeus/neko-hindi9-sdxl-v1

## Resumen

Nekodeus/neko-hindi9-sdxl-v1 es un adaptador LoRA para generación de imágenes text-to-image construido sobre Stability AI SDXL Base 1.0. Lo desarrolla el usuario Nekodeus y su propósito es fijar la identidad visual de un actor hindi concreto (referido en la model card como "Hindi actor") para que aparezca de forma consistente cuando se invoca el token disparador `hindi9` en el prompt. Se trata, por tanto, de un LoRA de personaje, no de un modelo fundacional.

El adaptador se entrena con 36 imágenes curadas y verificadas facialmente con OpenCV, etiquetadas con una leyenda uniforme ("a photo of hindi9 person"), y forma parte de un conjunto mayor denominado Hindi Top-10. El entrenamiento se realizó en una GPU de Kaggle de forma totalmente offline, con 1500 pasos, resolución de 1024 px y un rango de red (dim/alpha) de 16 sobre el UNet.

Su relevancia es acotada: sirve para experimentación con personalización de personajes en SDXL, para reproducir retratos de una identidad concreta en flujos de trabajo con diffusers o ComfyUI, y como ejemplo de pipeline de entrenamiento LoRA ligero y de bajo coste. Al tener 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de adopción pública ni de validación por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet de SDXL Base 1.0; pipeline text-to-image basado en difusión latente |
| Parametros totales | no disponible (adaptador LoRA; tamano del repo 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; condicionamiento por prompt de texto) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite fp16/fp32) |
| Idiomas soportados | no disponible (los prompts se procesan con el text encoder de SDXL, predominantemente inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`hindi9.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado exclusivamente al UNet de SDXL Base 1.0, con dimensión de red y alpha de 16 y rango 16. El entrenamiento se realizó con kohya-ss `sdxl_train_network.py`, a resolución 1024 px con bucketing entre 256 y 2048, 1500 pasos, learning rate 1e-4, optimizador Adafactor con batch 1, precisión fp16, gradient checkpointing y atención sdpa. Todo el proceso se ejecutó en una GPU de Kaggle, de forma offline y sin tokens.

El dataset consta de 36 imágenes del actor, verificadas facialmente con OpenCV y etiquetadas con una leyenda uniforme y genérica ("a photo of hindi9 person"), sin captions descriptivos detallados. Esta elección de captioning simplifica el entrenamiento pero limita la capacidad de control fino sobre atributos (pose, ropa, iluminación) mediante el texto. No se documenta el uso de regularización, de imágenes de clase negativa ni de etapas de RLHF/DPO, algo esperable en un LoRA de personaje.

## Capacidades

- Generación de imágenes text-to-image de retratos y escenas del personaje "Hindi actor" a 1024 px mediante el token `hindi9`.
- Personalización de identidad consistente: el token disparador asocia la apariencia facial del sujeto a las imágenes generadas.
- Integración con el ecosistema diffusers mediante `load_lora_weights` y con ComfyUI mediante nodo LoRA loader.
- Composición con otros LoRAs y con el modelo base SDXL para control de estilo, siempre que se respete el token `hindi9`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen, no un LLM.
- Capacidades multilingües no documentadas; el text encoder de SDXL funciona mejor con prompts en inglés.

## Casos de uso

- Prototipado de personajes para cómic o storyboard: usar `hindi9` junto con descripciones de escena para generar viñetas coherentes con una identidad fija a lo largo de una secuencia.
- Pruebas de concepto en publicidad: generar retratos de estudio ("portrait photo, studio lighting") para maquetas de campaña antes de contratar fotografía real.
- Investigación en personalización de difusión: emplear este LoRA como caso de estudio de entrenamiento de bajo coste (36 imágenes, 1500 pasos, Kaggle) para comparar metodologías de captioning.
- Generación de avatares y material de perfil: producir variaciones de retrato del personaje con distintas iluminaciones y encuadres para pruebas de UI.
- Docencia y demos de diffusers/ComfyUI: ilustrar el flujo completo de carga de un LoRA de personaje y el efecto del token disparador en el resultado.
- Creación de datasets sintéticos controlados: generar imágenes etiquetadas de una identidad concreta para experimentos de reconocimiento facial o de consistencia de personaje, con las cautelas éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, similitud facial) ni comparaciones con otros LoRAs.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa unos 0,2 GB; el coste real lo determina SDXL Base 1.0, que en fp16 requiere aproximadamente 8-10 GB para generar a 1024 px, y algo menos con optimizaciones de memoria (attention slicing, VAE tiling).
- GPU recomendadas: NVIDIA A100 o H100 para lotes grandes y throughput alto; RTX 4090, 3090 o 4080 para uso individual cómodo a 1024 px.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 con optimizaciones; en 6 GB puede requerir fp16 con offload o resolución reducida.
- Opciones de despliegue: diffusers (StableDiffusionXLPipeline + load_lora_weights), ComfyUI (nodo LoRA loader), Automatic1111/Forge y otras interfaces compatibles con LoRA SDXL. llama.cpp, Ollama y TGI no aplican a modelos de difusión.
- Latencia y throughput: no disponibles; dependen de la GPU, del scheduler y del número de pasos (no documentados en la model card).

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-hindi9-sdxl-v1 | LoRA de personaje | SDXL Base 1.0 | 1024 px (bucketed 256-2048) | apache-2.0 | Hugging Face, 0 descargas |
| Otros LoRAs de personaje SDXL de la comunidad | LoRA de personaje | SDXL Base 1.0 | 1024 px | variable (muchos apache-2.0 o creativos) | Hugging Face / Civitai |
| stabilityai/stable-diffusion-xl-base-1.0 | Modelo fundacional | — | 1024 px | CreativeML Open RAIL++-M | Hugging Face |
| stabilityai/stable-diffusion-xl-refiner-1.0 | Modelo de refinado | SDXL | 1024 px | CreativeML Open RAIL++-M | Hugging Face |

No se dispone de datos de rendimiento comparado (similitud facial, FID, preferencia humana) para situar este LoRA frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Dataset muy pequeño (36 imágenes) y captioning genérico: el LoRA puede sobreajustar la identidad y generalizar mal a poses, ángulos o iluminaciones no vistas.
- Sin validación pública: 0 descargas y 0 likes; no hay evidencia de calidad ni de reproducibilidad más allá de las muestras incluidas en el repo.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar rasgos faciales inconsistentes, artefactos en manos y texto, y derivas de identidad en composiciones complejas.
- El token `hindi9` es obligatorio; sin él, el efecto del LoRA es impredecible.
- Idiomas no documentados: los prompts en castellano pueden degradar la fidelidad; se recomienda prompt en inglés.
- Restricciones de licencia: el adaptador declara apache-2.0, pero el modelo base SDXL se distribuye bajo CreativeML Open RAIL++-M, cuyas restricciones de uso (incluido uso comercial y prohibición de ciertos usos) siguen aplicando al resultado combinado. Verificar la compatibilidad antes de uso comercial.
- Consideraciones éticas y legales: se trata de la identidad de una persona real; la generación de imágenes de personas identificables sin consentimiento puede infringir derechos de imagen y normativa de protección de datos. No se documenta consentimiento del sujeto.
- Fecha de creación futura (2026-12-11) en los metadatos: tratar los datos temporales con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-hindi9-sdxl-v1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Dataset público de entrenamiento (referenciado en la model card): https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Repositorio de entrenamiento kohya-ss/sd-scripts: https://github.com/kohya-ss/sd-scripts
- Librería diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
