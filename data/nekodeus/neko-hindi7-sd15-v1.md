# Nekodeus/neko-hindi7-sd15-v1

## Resumen

`Nekodeus/neko-hindi7-sd15-v1` es un LoRA (Low-Rank Adaptation) de tipo character para Stable Diffusion 1.5, desarrollado por el usuario Nekodeus. Su proposito es fijar la identidad visual de un actor hindi concreto (identificado mediante el token de activacion `hindi7`) en la generacion de imagenes texto-a-imagen. No es un modelo base autonomo: es un adaptador que debe cargarse sobre `stable-diffusion-v1-5/stable-diffusion-v1-5` para funcionar.

El adaptador se entreno con 49 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of hindi7 person`). Forma parte del conjunto "Hindi Top-10" del autor, con dataset publico en `nekodeus/hindi-top10-v2` (subcarpeta `hindi7/`). Su relevancia es limitada pero concreta: permite generar retratos consistentes de una persona especifica sin reentrenar un modelo completo, algo util para estudios de personajes, prototipado visual o pipelines de generacion con identidad fija.

Al ser un LoRA de dimension 8 entrenado durante 1500 pasos a 512 px, su huella es minima y puede integrarse tanto en `diffusers` como en ComfyUI. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion 1.5 (UNet + text encoder, adaptadores de bajo rango) |
| Parametros totales | No disponible (LoRA con network dim/alpha 8; no se indica el numero exacto de parametros del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de prompt limitada por CLIP de SD1.5, 77 tokens) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en fp16; puede combinarse con cuantizaciones del modelo base) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`hindi7.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (dim 8, alpha 8) aplicado sobre el modelo base Stable Diffusion 1.5. El entrenamiento se realizo con la herramienta `kohya-ss` (`train_network.py`) en una GPU de Kaggle, de forma completamente offline y sin tokens. Los hiperparametros declarados son: resolucion 512 px, 1500 pasos, learning rate 1e-4, optimizador AdamW de 8 bits, batch size 2, precision fp16, gradient checkpointing y atencion SDPA.

El dataset consta de 49 imagenes curadas del actor, filtradas con verificacion facial mediante OpenCV y etiquetadas con un caption uniforme y generico (`a photo of hindi7 person`). El uso de un caption unico y corto concentra el aprendizaje en la identidad facial, pero tambien limita la diversidad de contextos y atributos asociados al token. No se menciona uso de RLHF, DPO ni tecnicas de refinamiento por preferencias, algo esperable en un LoRA de personaje.

## Capacidades

- Generacion texto-a-imagen de retratos y escenas que incluyan la identidad del actor hindi asociado al token `hindi7`.
- Condicionamiento por token de activacion: el prompt debe incluir `hindi7` para activar el adaptador.
- Compatible con el ecosistema Stable Diffusion 1.5: pipelines de `diffusers`, ComfyUI (nodo LoRA loader), y en general cualquier herramienta que cargue LoRA sobre SD1.5.
- Soporte de pesos en safetensors, cargables con `pipe.load_lora_weights(...)`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio.
- Capacidad multilingue no documentada; los ejemplos de la model card usan prompts en ingles.

## Casos de uso

- Generacion de retratos de personaje consistente: usar `hindi7 Hindi actor, portrait photo, studio lighting` para producir imagenes de la misma identidad en distintos encuadres y estilos, aprovechando que el LoRA fija los rasgos faciales.
- Prototipado de storyboards o casting visual: generar rapidamente variaciones del actor en escenas y vestuarios distintos antes de una produccion real.
- Integracion en ComfyUI para flujos de trabajo de personajes: cargar `hindi7.safetensors` en `models/loras/` y encadenar nodos de LoRA loader con control de peso para mezclar con otros adaptadores.
- Experimentacion academica con LoRA de bajo rango: el adaptador sirve como ejemplo reproducible de entrenamiento de personaje con 49 imagenes, resolucion 512 y 1500 pasos en hardware modesto (Kaggle).
- Pruebas de verificacion facial en pipelines de datos: dado que el dataset se filtro con OpenCV, el adaptador puede usarse para comparar la fidelidad de identidad generada frente a las imagenes de referencia del subconjunto `hindi7/`.
- Generacion de material visual para demos o pruebas de concepto de herramientas de difusion: al ser un LoRA ligero y con licencia Apache 2.0, es facil de redistribuir y probar en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base SD1.5, no del LoRA. Con SD1.5 en fp16 se requiere aproximadamente 4-6 GB de VRAM para generar a 512x512; el LoRA anade una huella minima (decenas de MB).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090). En entornos de servidor, A100 o H100 no son necesarias para SD1.5, aunque permiten mayor throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas; tambien en Apple Silicon via MPS.
- Opciones de despliegue: `diffusers` (pipeline `StableDiffusionPipeline` con `load_lora_weights`), ComfyUI (nodo LoRA loader), y en general cualquier frontend compatible con LoRA de SD1.5. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros del adaptador | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nekodeus/neko-hindi7-sd15-v1 | LoRA de personaje | SD 1.5 | dim/alpha 8 (numero exacto no disponible) | 512 px | Apache 2.0 | Hugging Face |
| Otros LoRA de personaje SD1.5 (p. ej. del mismo conjunto Hindi Top-10) | LoRA de personaje | SD 1.5 | no disponible | 512 px | no disponible | Hugging Face |
| DreamBooth completo sobre SD1.5 | Fine-tuning completo | SD 1.5 | ~860 M (UNet) | 512 px | Apache 2.0 (base) | Requiere entrenamiento propio |

No se dispone de datos de benchmarks ni de modelos comparables con metricas publicadas en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Es un LoRA de personaje, no un modelo autonomo: sin cargarlo sobre `stable-diffusion-v1-5/stable-diffusion-v1-5` no funciona.
- Entrenado con solo 49 imagenes y un caption uniforme (`a photo of hindi7 person`), lo que puede provocar sobreajuste a los encuadres y condiciones de las imagenes de entrenamiento y poca flexibilidad ante prompts muy distintos.
- Resolucion de entrenamiento 512 px: la calidad fuera de ese rango (por ejemplo, 1024 px) dependera del modelo base y de tecnicas de upscaling, no del LoRA.
- Riesgo de alucinacion visual y artefactos propios de SD1.5 (manos, texto en imagen, coherencia de fondo), no mitigado por el adaptador.
- Sesgos conocidos: no documentados en la model card; al tratarse de un personaje real, existe riesgo de uso indebido de la identidad de la persona representada. La licencia Apache 2.0 no exime de responsabilidades sobre derechos de imagen.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base SD1.5 tiene su propia licencia (CreativeML OpenRAIL-M) que impone restricciones adicionales de uso responsable.
- Idiomas: no se documenta soporte multilingue; los prompts de ejemplo estan en ingles y el text encoder de SD1.5 (CLIP) esta principalmente entrenado en ingles.
- El repositorio aparece con 0 descargas y 0 likes y tamano de repo 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o el repositorio es muy reciente; conviene verificar la disponibilidad real de `hindi7.safetensors` antes de usarlo en produccion.
- No se han publicado benchmarks ni evaluaciones cuantitativas de fidelidad de identidad.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi7-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento (referenciado en la model card): https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Repositorio de la herramienta de entrenamiento (kohya-ss): https://github.com/kohya-ss/sd-scripts
- Libreria diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
