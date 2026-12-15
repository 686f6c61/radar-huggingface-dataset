# Nekodeus/neko-hindi5-sd15-v1

## Resumen

`Nekodeus/neko-hindi5-sd15-v1` es un LoRA (Low-Rank Adaptation) de tipo character para Stable Diffusion 1.5, desarrollado por el usuario Nekodeus, que permite generar imagenes fotorrealistas del actor indio Amitabh Bachchan mediante el token disparador `hindi5`. No es un modelo de lenguaje ni un modelo de difusion completo: es un adaptador de bajo rango que se carga sobre el checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5` para especializarlo en un unico concepto visual.

El adaptador se entrena con 38 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of hindi5 person`), como parte del conjunto "Hindi Top-10" del autor. El entrenamiento se realizo en una GPU de Kaggle, de forma completamente offline, con 1500 pasos a 512 px, dimension y alpha de red de 8, learning rate de 1e-4 y optimizador AdamW de 8 bits.

Su relevancia es limitada y muy especifica: sirve como ejemplo reproducible de un pipeline de entrenamiento de LoRA de personaje con herramientas open source (kohya-ss `train_network.py`, diffusers, ComfyUI) y como componente para proyectos de generacion de imagenes con identidad consistente. El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado del repo es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | no disponible (dimension de red 8, alpha 8; numero exacto de parametros del adaptador no publicado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; el limite practico es la ventana de 77 tokens del text encoder CLIP de SD 1.5) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el checkpoint base admite fp16/fp32 y cuantizaciones de terceros) |
| Idiomas soportados | no disponibles (los prompts se escriben en ingles; el modelo base SD 1.5 esta orientado a prompts en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`hindi5.safetensors`), compatible con diffusers y ComfyUI |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo (network dim 8, alpha 8) acoplado a las capas de atencion del UNet de Stable Diffusion 1.5. El checkpoint base es `stable-diffusion-v1-5/stable-diffusion-v1-5`, un modelo de difusion latente con UNet, VAE y text encoder CLIP, con resolucion nativa de 512 x 512 pixeles. El LoRA no modifica la arquitectura del modelo base: introduce matrices de bajo rango entrenables que se suman a los pesos originales en tiempo de inferencia.

El entrenamiento se realizo con `train_network.py` de kohya-ss durante 1500 pasos, a 512 px, con learning rate de 1e-4, batch de 2, optimizador AdamW de 8 bits, precision fp16, gradient checkpointing y atencion sdpa, en una GPU de Kaggle y sin acceso a red. El dataset consta de 38 imagenes de Amitabh Bachchan verificadas con OpenCV y etiquetadas con el caption uniforme `a photo of hindi5 person`; forma parte del conjunto publico `nekodeus/hindi-top10-v2` (subcarpeta `hindi5/`). No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a un modelo de difusion.

## Capacidades

- Generacion de imagenes text-to-image (512 x 512) condicionada por prompt en ingles, heredada de Stable Diffusion 1.5.
- Especializacion en la identidad visual de Amitabh Bachchan mediante el token disparador `hindi5`.
- Control de estilo y composicion mediante prompts descriptivos (por ejemplo, `portrait photo, studio lighting`).
- Integracion con el ecosistema diffusers (`load_lora_weights`) y con ComfyUI (nodo LoRA loader).
- Compatibilidad con el resto de capacidades del modelo base SD 1.5: img2img, inpainting y control mediante adaptadores adicionales, siempre que se carguen sobre el mismo checkpoint.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de codigo: no es un modelo de lenguaje.
- Capacidades multilingues: no disponibles; el text encoder CLIP de SD 1.5 esta entrenado principalmente en ingles y el autor no documenta soporte para otros idiomas.

## Casos de uso

- Generacion de retratos de personaje consistente: usar el prompt `hindi5 Amitabh Bachchan, portrait photo, studio lighting` para producir variaciones de retrato con la misma identidad facial, aprovechando que el LoRA fue entrenado con 38 imagenes verificadas con OpenCV.
- Prototipado de arte conceptual para producciones audiovisuales: generar bocetos de personaje basados en la figura del actor para explorar vestuario, iluminacion y encuadre antes de la produccion real.
- Creacion de avatares y material promocional: integrar el LoRA en un pipeline de diffusers para generar imagenes de perfil o carteles con identidad fija y resolucion 512 x 512.
- Educacion y demostracion tecnica: servir como caso reproducible de entrenamiento de LoRA de personaje con kohya-ss, AdamW 8-bit y gradient checkpointing en una GPU de Kaggle, util para talleres de fine-tuning.
- Investigacion sobre sesgos y representacion: analizar como un LoRA entrenado con 38 imagenes de una celebridad india reproduce rasgos faciales, iluminacion y vestimenta, y comparar con otros LoRA del conjunto `hindi-top10-v2`.
- Composicion en ComfyUI: cargar `hindi5.safetensors` en `models/loras/` y combinarlo con nodos de ControlNet o img2img para controlar pose y composicion manteniendo la identidad del personaje.
- Generacion de datasets sinteticos: producir imagenes etiquetadas con el token `hindi5` para aumentar datos de entrenamiento de clasificadores faciales o de reconocimiento de personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas cuantitativas (FID, CLIP score, similitud facial) ni comparaciones con otros LoRA.

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA en si ocupa unos pocos MB (repo reportado de 0.0 GB, adaptador de dimension 8), pero requiere cargar el checkpoint base SD 1.5 completo. En fp16, SD 1.5 necesita aproximadamente 4-6 GB de VRAM para generar a 512 x 512.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas. El entrenamiento original se realizo en una GPU de Kaggle (tipicamente P100 o T4).
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores; en GPUs de 4 GB puede requerir precision reducida o `enable_model_cpu_offload`.
- Opciones de despliegue: diffusers (`StableDiffusionPipeline` + `load_lora_weights`), ComfyUI (nodo LoRA loader), Automatic1111/Forge (extension LoRA) y cualquier runtime que cargue safetensors de SD 1.5.
- Latencia y throughput estimados: no disponibles; dependen de la GPU y del scheduler. En una RTX 4090, SD 1.5 a 512 x 512 con 20-30 pasos suele generar una imagen en 1-3 segundos, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nekodeus/neko-hindi5-sd15-v1 | LoRA de personaje sobre SD 1.5 | no disponible (dim 8) | 512 x 512, 77 tokens CLIP | sin benchmarks publicados | apache-2.0 | Hugging Face (0 descargas) |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | Modelo base text-to-image | ~860 M (UNet) + VAE + CLIP | 512 x 512, 77 tokens CLIP | benchmarks publicos de SD 1.5 (FID, CLIP score) | CreativeML OpenRAIL-M | Hugging Face |
| Otros LoRA del conjunto nekodeus/hindi-top10-v2 | LoRA de personaje sobre SD 1.5 | no disponible | 512 x 512 | sin benchmarks publicados | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoria (LoRA de personaje para SD 1.5) no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el checkpoint base SD 1.5 y el conjunto de datos `nekodeus/hindi-top10-v2`.

## Limitaciones y advertencias

- Sesgos conocidos: el LoRA se entrena con solo 38 imagenes de una celebridad concreta; puede reproducir sesgos de edad, genero, iluminacion y vestimenta presentes en ese dataset y fallar en poses o expresiones no cubiertas.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar rasgos faciales inconsistentes, artefactos en manos y ojos, y resultados que no se corresponden con la identidad real del actor.
- Limitaciones de contexto y resolucion: SD 1.5 tiene una ventana de 77 tokens en CLIP y resolucion nativa de 512 x 512; prompts largos o resoluciones mayores requieren tecnicas adicionales (prompt weighting, upscalers) y pueden degradar la calidad.
- Limitaciones de idioma: los prompts deben escribirse en ingles; no hay soporte documentado para hindi ni castellano.
- Restricciones de licencia: el adaptador se publica bajo apache-2.0, pero el checkpoint base SD 1.5 usa CreativeML OpenRAIL-M, con restricciones de uso; ademas, la generacion de imagenes de una persona real plantea cuestiones de derechos de imagen y privacidad que el autor no aborda.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad ni benchmarks; el tamano reportado del repo es de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el reporte es incompleto. Verificar la presencia real de `hindi5.safetensors` antes de integrarlo en un pipeline.
- El caption de entrenamiento es un stub uniforme (`a photo of hindi5 person`), lo que limita el control fino sobre atributos como vestuario o expresion.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi5-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2 (subcarpeta `hindi5/`)
- Repositorio de entrenamiento kohya-ss: https://github.com/kohya-ss/sd-scripts
- Libreria diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
