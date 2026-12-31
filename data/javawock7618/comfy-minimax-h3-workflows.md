# javawock7618/comfy-MiniMax-H3-workflows

## Resumen

Este repositorio de Hugging Face no contiene pesos de un modelo, sino una colección de workflows de ComfyUI optimizados para MiniMax-H3, un modelo de generación de vídeo (image-to-video) cuyo pipeline asociado en el Hub es `image-to-video`. Lo publica el usuario javawock7618 y agrupa diez flujos de trabajo en formato JSON que cubren generación first-last-frame (FLF/I2V), reference-to-video (R2V), transiciones entre vídeos (Bridge), refinado de cara y manos (Refiner, Face Refine), edición de vídeo integral (All-in-One Video Edit), cadenas de contexto para vídeo largo (Context Chain Ref2VA) y generación de voz (TTS).

El interés de la colección radica en que documenta un conjunto de optimizaciones aplicables a la inferencia local de MiniMax-H3: cuantización INT8 de los pesos, Block Sparse Attention nativa de ComfyUI, Veda Sparse Attention opcional, Spectrum, DMAD (LoRA destilados de 4 y 8 pasos) y Pika H3 Flex Turbo LoRA (variantes de 2, 4 y 8 pasos, incluida una `lite` de rango 32). Estas técnicas persiguen reducir los requisitos de VRAM y el número de pasos de muestreo para hacer viable la generación de vídeo y audio sincronizado en hardware local.

La ficha describe el repositorio tal y como lo presenta su model card. La arquitectura interna del modelo base, el número de parámetros y la longitud de contexto no se detallan en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio aloja workflows de ComfyUI, no pesos; el modelo base es MiniMax-H3) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (pesos MiniMax-H3 INT8 referenciados en los workflows) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible en este repositorio; los workflows son archivos JSON de ComfyUI y los LoRA referenciados se distribuyen en `.safetensors` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo MiniMax-H3 subyacente. Lo que sí detalla es la pila de componentes de inferencia y aceleración que emplean los workflows: Block Sparse Attention nativa de ComfyUI (sin nodos personalizados adicionales), Veda Sparse Attention como optimización opcional presente en los flujos I2V y R2V, Spectrum (repositorio `ComfyUI-Spectrum-MiniMax-H3`), DMAD (adaptadores LoRA destilados por pasos, con configuraciones de 4 y 8 pasos) y Pika H3 Flex Turbo LoRA, que fusiona adaptadores de movimiento y estilo con destilación de pocos pasos en un único archivo LoRA (variantes de 2 pasos draft, 4 pasos fast, 8 pasos HD y `lite` de rango 32 para FL2VA y Ref2VA).

Los flujos también integran componentes de control y edición: ControlNet Union V2V con mapas de openpose, canny y depth, Latent Upscaler, Extend nativo, `vfx_lora` (`vfx_edit`), máscaras en tiempo real con SAM 3.1, VideoDeflicker y splice-back de vídeo completo, además de un nodo de refinado con selección de región, rango temporal y sujeto objetivo en escenas con varias personas. No hay datos sobre el dataset de entrenamiento, el número de tokens ni el uso de RLHF o DPO para el modelo base.

## Capacidades

- Generación de vídeo image-to-video con condición first-last-frame (FLF) y extensión nativa del plano (`Extend`).
- Generación de vídeo guiada por referencias (Reference-to-Video, R2V) con LoRA de referencia opcional.
- Generación de transiciones entre dos vídeos dados (flujo Bridge, en dos variantes: base y con el paquete `ComfyUI-H3-Bridge`).
- Refinado facial y de manos con selección de región, rango y sujeto objetivo en escenas con varias personas.
- Edición de vídeo todo-en-uno: recorte por filmstrip, enmascarado en tiempo real con SAM 3.1, `vfx_lora` (`vfx_edit`), Context Windows nativo, upscaling latente en segunda pasada, VideoDeflicker y reinserción del clip en el vídeo completo.
- Generación de vídeo largo (más de 15 segundos en un solo bloque) mediante Context Windows y Context Chain Ref2VA.
- Control condicional mediante ControlNet Union V2V con señalización de openpose, canny y depth.
- Generación de voz (TTS) en modo solo audio con `ComfyUI-H3-TTS`.
- Aceleración por destilación en pocos pasos con DMAD y Pika H3 Flex Turbo LoRA.
- Integración con `llama.cpp` y `comfyui-llamacpp` como referencias en los flujos.

## Casos de uso

- Generación de cortometrajes cortos en local: el flujo FLF/I2V con Extend y Latent Upscaler permite encadenar planos a partir de imágenes de primer y último fotograma y reescalar el resultado en una segunda pasada, útil en prototipado publicitario donde no hay presupuesto de render en la nube.
- Transiciones entre planos preexistentes: el flujo Bridge se usa para interpolar un vídeo de enlace entre el clip A y el clip B a partir de material ya rodado, por ejemplo al rehacer la continuidad de un montaje.
- Consistencia de personaje en series de clips: R2V con LoRA de referencia y ControlNet Union permite mantener la identidad de un personaje entre planos usando mapas de openpose y depth para guiar la pose.
- Posproducción VFX: el flujo All-in-One Video Edit aplica `vfx_lora`, máscaras SAM 3.1 y VideoDeflicker sobre material existente y reinserta el resultado en el vídeo completo, útil para retoques localizados sin salir de ComfyUI.
- Doblaje y narración: el flujo TTS genera audio de voz independiente, que puede sincronizarse posteriormente con el vídeo producido por los flujos I2V/R2V.
- Vídeo largo para piezas de más de 15 segundos: Context Chain Ref2VA evita el troceado manual del plano y la costura posterior entre fragmentos.
- Generación rápida de borradores: la variante de 2 pasos de Pika H3 Flex Turbo LoRA permite iterar sobre encuadres y composiciones con muy pocos pasos antes de lanzar la versión de 4 u 8 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no aporta métricas numéricas de FVD, CLIP, latencia ni calidad de audio para ninguna de las configuraciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica. La model card indica que los pesos INT8 "reducen los requisitos de memoria" respecto a mayor precisión y resultan "adecuados para sistemas con VRAM limitada", sin especificar cifras.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no se indica; la única referencia es el uso de pesos INT8 como medida para reducir memoria.
- Opciones de despliegue: ComfyUI con pesos MiniMax-H3 INT8, Block Sparse Attention nativa y los nodos personalizados citados (`ComfyUI-H3-Context-Chain`, `ComfyUI-jvXnodes`, `ComfyUI-H3-Refiner`, `ComfyUI-H3-Edit`, `ComfyUI-H3-Bridge`, `ComfyUI-H3-TTS`, `ComfyUI-Spectrum-MiniMax-H3`); integración con `llama.cpp` y `comfyui-llamacpp` como referencias.
- Latencia y throughput: no disponibles. La model card advierte que "la velocidad real de generación y la calidad del resultado dependen de la GPU, el backend de atención, la configuración de muestreo y las optimizaciones habilitadas".

## Comparativa con modelos similares

| Aspecto | Este repositorio | Comfy-Org/MiniMax-H3 (modelo base) | Pika H3 Flex Turbo LoRA |
|---|---|---|---|
| Tipo de artefacto | Workflows JSON de ComfyUI | Pesos del modelo | Adaptador LoRA |
| Función | Orquestación, optimización y edición | Generación de vídeo/audio | Destilación de pocos pasos (2/4/8) |
| Cuantización | INT8 aplicable | no disponible | `.safetensors` |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad | Repositorio Hugging Face de javawock7618 | Repositorio Hugging Face de Comfy-Org | Repositorio Hugging Face de Pika-Labs |

Otros flujos comparables de la colección: el flujo Bridge base frente a la variante `ComfyUI-H3-Bridge`, y el flujo Refiner frente a Face Refine (este último limitado a refinamiento facial).

## Limitaciones y advertencias

- No es un modelo: los archivos son workflows de ComfyUI y su funcionamiento depende de nodos personalizados externos (`jvXnodes`, `ComfyUI-H3-*`, `Spectrum`), cuyas versiones pueden desincronizarse.
- Licencia no disponible: el repositorio no declara licencia, lo que impide determinar las condiciones de uso comercial de los flujos. Tampoco se especifica la del modelo base MiniMax-H3 ni la de los LoRA de terceros (DMAD, Pika H3 Flex Turbo LoRA), por lo que deben revisarse por separado.
- Los ajustes de pasos, schedules y fuerzas de LoRA "pueden necesitar ajuste" para equilibrar velocidad y calidad, según la propia model card.
- Se advierte de no apilar LoRA de aceleración conflictivos entre sí.
- Uso de GPU y backend de atención influye directamente en velocidad y calidad del resultado; no hay garantías de rendimiento equivalentes entre configuraciones.
- Disponibilidad y sesgos: no hay información sobre sesgos, riesgos de alucinación ni cobertura idiomática del modelo base.
- No se publican benchmarks, de modo que cualquier afirmación de calidad frente a alternativas carece de respaldo numérico en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/javawock7618/comfy-MiniMax-H3-workflows
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3
- Pika H3 Flex Turbo LoRA: https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA
- DMAD (Hugging Face): https://huggingface.co/ZhengmingYu/DMAD
- DMAD (código): https://github.com/Yzmblog/DMAD
- Spectrum para MiniMax-H3: https://github.com/xmarre/ComfyUI-Spectrum-MiniMax-H3
