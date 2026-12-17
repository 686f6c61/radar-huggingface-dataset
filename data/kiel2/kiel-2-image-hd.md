# kiel2/Kiel-2-Image-HD

## Resumen

Kiel-2-Image-HD es un LoRA de Stable Diffusion XL (SDXL) entrenado a medida por KielTech para generación de personajes con acabado cinematográfico y alta definición. Se distribuye como adaptador PEFT sobre `stabilityai/stable-diffusion-xl-base-1.0` y soporta tanto text-to-image como image-to-image, con resolución de entrenamiento estándar de SDXL (1024×1024). Su propuesta diferencial son texturas de piel detalladas, iluminación dramática y consistencia estilística en la representación de un personaje concreto.

El repositorio publica tres formatos de pesos: el LoRA en safetensors (`pytorch_lora_weights.safetensors`), un checkpoint fusionado completo en fp16 (`model_merged_fp16.safetensors`) y una cuantización de 4 bits en GGUF (`model_Q4_K_M.gguf`) pensada para inferencia local con herramientas como ComfyUI. El tamaño total del repositorio es de 31,4 GB, coherente con incluir el checkpoint fusionado además del adaptador.

Es relevante para equipos que necesitan un modelo de personaje reutilizable y ligero (LoRA de decenas de MB frente a un checkpoint SDXL completo de ~6,9 GB en fp16) que pueda combinarse o mezclarse con otros adaptadores, y que además ofrezca una ruta de despliegue cuantizada para GPUs de consumo. La licencia es CreativeML OpenRAIL-M, con las restricciones de uso asociadas a ese marco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (SDXL, U-Net + dual text encoder CLIP ViT-L y OpenCLIP ViT-bigG) sobre base `stabilityai/stable-diffusion-xl-base-1.0` |
| Parametros totales | No disponible de forma desglosada; el modelo es un LoRA sobre SDXL Base 1.0 (checkpoint base de ~2,6B parámetros en U-Net) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión; la ventana relevante es la longitud máxima de prompt del tokenizador de SDXL, 77 tokens por chunk) |
| Tipos de cuantizacion | fp16 (checkpoint fusionado), LoRA en safetensors (fp16/bf16 según carga) y GGUF Q4_K_M (4 bits) |
| Idiomas soportados | No disponible (los prompts se procesan con los text encoders de SDXL, predominantemente inglés) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (LoRA PEFT y checkpoint fusionado fp16) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre SDXL Base 1.0, un modelo de difusión latente que opera en el espacio latente de un autoencoder VAE y utiliza dos codificadores de texto (CLIP ViT-L/14 y OpenCLIP ViT-bigG/14) con mecanismo de atención cruzada. El LoRA se inyecta en las capas de atención del U-Net (y presumiblemente en los text encoders, aunque la model card no detalla qué módulos se adaptaron), lo que permite cargarlo dinámicamente con `load_lora_weights` y aplicar una escala (`cross_attention_kwargs={"scale": ...}`) en tiempo de inferencia.

La resolución de entrenamiento declarada es la estándar de SDXL, 1024×1024. No se especifican en la información disponible el número de imágenes de entrenamiento, el número de pasos, la composición del dataset, el uso de regularización, ni si hubo técnicas como DreamBooth, captions automáticos o fine-tuning con refuerzo. Tampoco se documenta el uso de decodificación especulativa ni optimizaciones de atención (xformers, SDPA), aunque son compatibles con el pipeline estándar de Diffusers. El objetivo declarado del entrenamiento es un personaje concreto ("custom-character") con estética cinematográfica y texturas de piel realistas.

## Capacidades

- Generación de imágenes text-to-image a 1024×1024 con estética cinematográfica y foco en retrato y personaje.
- Image-to-image con control de fuerza de transformación (`strength`) para refinar, reestilizar o ambientar una imagen de entrada.
- Consistencia de personaje: el LoRA está entrenado para reproducir un personaje concreto con rasgos estables entre generaciones.
- Control de la intensidad del adaptador mediante escala de atención cruzada (valor de referencia en la model card: 0,75).
- Soporte de prompt negativo para mitigar artefactos (piel plástica, rostros deformes, desenfoque).
- Compatible con el ecosistema Diffusers (`StableDiffusionXLPipeline`, `StableDiffusionXLImg2ImgPipeline`).
- Compatible con ComfyUI y otras herramientas que consuman LoRA safetensors o GGUF cuantizado.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje; no es un modelo multimodal de texto.

## Casos de uso

- Ilustración de personajes para cómic o narrativa visual: el LoRA mantiene los rasgos del personaje entre viñetas, de modo que se puede generar un conjunto coherente de escenas variando prompt y composición sin reentrenar.
- Retratos cinematográficos para portadas y key art: la combinación de iluminación dramática y textura de piel detallada está orientada a piezas de alta resolución a 1024×1024, adecuadas para impresión o cabeceras web.
- Iteración de arte conceptual en image-to-image: a partir de un boceto o render 3D, se aplica `strength` entre 0,6 y 0,8 para conservar la composición y adoptar el estilo del LoRA, acelerando la exploración de variantes.
- Integración en pipelines de ComfyUI para estudios pequeños: el GGUF Q4_K_M reduce el consumo de VRAM y permite ejecutar el flujo en GPUs de consumo de 8-12 GB, con un nodo de carga de LoRA y sampler estándar.
- Mezcla de adaptadores para dirección de arte: al ser un LoRA PEFT, puede combinarse con otros LoRA de estilo o de iluminación cargando varios con pesos escalados, algo inviable con un checkpoint fusionado.
- Generación de avatares y retratos de marca: el personaje entrenado puede usarse como base para avatares consistentes en redes o fichas de producto, con prompts negativos que eviten artefactos faciales.
- Prototipado rápido de storyboards: con image-to-image sobre capturas de bloqueo o renders simples, se obtienen frames estilizados para presentar a clientes antes de la producción final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA en safetensors añade poco sobre el base SDXL; el pipeline SDXL en fp16 requiere aproximadamente 8-10 GB de VRAM con `enable_model_cpu_offload()` y alrededor de 6-8 GB si se usa el checkpoint fusionado en fp16 con optimizaciones de memoria (attention slicing, VAE tiling). El GGUF Q4_K_M reduce el peso del modelo a una fracción del fp16 y puede caber en GPUs de 6-8 GB según el backend.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) para generación rápida a 1024×1024 sin offload; RTX 3090/4080 (16-24 GB) como alternativa; A100/H100 solo si se sirve en lote o se integra en un servicio multi-cliente.
- GPU de consumo: sí, el LoRA es viable en RTX 3060 12 GB, RTX 4060 Ti 16 GB y, con el GGUF Q4_K_M y offload, en tarjetas de 8 GB. En 6 GB es posible con cuantización y resolución reducida, con latencias mayores.
- Opciones de despliegue: Diffusers (Python), ComfyUI (nodos LoRA y GGUF), Automatic1111/Forge mediante extensión LoRA, y backends GGUF compatibles con SDXL cuantizado. No aplica vLLM ni TGI, que son servidores de modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia general de SDXL, 25-35 pasos a 1024×1024 en una RTX 4090 suelen situarse en el orden de 3-6 segundos por imagen, pero no hay mediciones publicadas para este LoRA concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiel-2-Image-HD | LoRA + checkpoint fusionado + GGUF | SDXL Base 1.0 | 1024×1024 | CreativeML OpenRAIL-M | Hugging Face (kiel2/Kiel-2-Image-HD) |
| stabilityai/stable-diffusion-xl-base-1.0 | Checkpoint completo | SDXL | 1024×1024 | CreativeML OpenRAIL-M | Hugging Face (oficial) |
| stabilityai/stable-diffusion-xl-refiner-1.0 | Checkpoint completo (refiner) | SDXL | 1024×1024 | CreativeML OpenRAIL-M | Hugging Face (oficial) |
| LoRA de personaje generico en SDXL (p. ej. adaptadores DreamBooth publicos) | LoRA | SDXL Base 1.0 | 1024×1024 | Variable (a menudo OpenRAIL-M) | Hugging Face / Civitai |

Frente al checkpoint base de SDXL, Kiel-2-Image-HD no aporta capacidades nuevas de arquitectura ni de resolución, sino un sesgo estilístico y de personaje entrenado; su ventaja operativa es el tamaño reducido del adaptador y la posibilidad de mezclarlo con otros LoRA. Frente a otros LoRA de personaje, la diferencia está en el formato: este repositorio publica también un checkpoint fusionado fp16 y una cuantización GGUF Q4_K_M, lo que amplía las opciones de despliegue local. No hay datos públicos de benchmarks que permitan comparar calidad objetivamente.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un LoRA de personaje entrenado sobre un dataset no documentado, puede heredar sesgos de representación de SDXL Base 1.0 y del propio dataset (edad, etnia, género, estética). No se detalla la composición del dataset.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomía incorrecta (manos, ojos, dientes), artefactos en texto dentro de la imagen y detalles inconsistentes; la model card recomienda prompt negativo para mitigar piel plástica y rostros deformes.
- Limitaciones de contexto e idioma: los text encoders de SDXL están entrenados principalmente en inglés; prompts en castellano pueden degradar la fidelidad. La ventana de 77 tokens por chunk limita prompts largos y obliga a trocear o comprimir descripciones.
- Restricciones de licencia: CreativeML OpenRAIL-M permite uso comercial con las restricciones de uso del marco (prohibición de usos dañinos, difusión de desinformación, suplantación, etc.). Es obligatorio revisar los términos antes de desplegar en producción y, en particular, antes de generar imágenes de personas reales.
- Caveat de producción: el LoRA está orientado a un personaje concreto; usarlo fuera de ese dominio puede producir deriva estilística. La escala de atención cruzada (0,75 en los ejemplos) afecta mucho al resultado y conviene calibrarla por caso.
- El repositorio ocupa 31,4 GB por incluir checkpoint fusionado y safetensors además del LoRA; en entornos con poco almacenamiento conviene descargar solo el archivo necesario.
- No se documentan métricas de calidad, FID, CLIP score ni evaluaciones humanas; la elección frente a alternativas debe hacerse por prueba cualitativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiel2/Kiel-2-Image-HD
- Modelo base SDXL 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Documentación de Diffusers para SDXL: https://huggingface.co/docs/diffusers/main/en/api/pipelines/stable_diffusion/stable_diffusion_xl
- Documentación de LoRA en Diffusers: https://huggingface.co/docs/diffusers/main/en/training/lora
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
