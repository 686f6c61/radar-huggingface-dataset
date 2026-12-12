# javawock7618/comfy-MiniMax-H3-workflows

## Resumen

Este repositorio no contiene un modelo de IA, sino una coleccion de workflows de ComfyUI para el modelo de generacion de video MiniMax-H3. Lo publica el usuario javawock7618 bajo el identificador `comfy-MiniMax-H3-workflows` y su proposito es ofrecer configuraciones listas para usar que combinan inferencia INT8, atencion sparse nativa, tecnicas de aceleracion (Spectrum, DMAD, Pika H3 Flex Turbo LoRA) y etapas de refinado sobre el modelo base MiniMax-H3 alojado en la organizacion Comfy-Org.

El paquete cubre tareas muy distintas dentro del pipeline de video generativo: generacion first-last-frame (FLF) e image-to-video (I2V), reference-to-video (R2V), transiciones entre dos videos (Bridge), edicion de video integral con SAM 3.1, refinado de caras y manos, sintesis de voz (TTS) y extension de contexto para generar clips de mas de 15 segundos. Cada workflow se distribuye como archivo JSON que se carga directamente en ComfyUI y referencia nodos personalizados de distintos repositorios externos.

La relevancia actual del repositorio radica en que documenta una via practica para ejecutar MiniMax-H3 en local con VRAM limitada, aplicando cuantizacion INT8 y una pila de optimizaciones de atencion y muestreo. No obstante, la informacion disponible no detalla parametros del modelo base, contexto nativo ni datos de entrenamiento, por lo que las especificaciones que figuran a continuacion se refieren al conjunto de workflows y a lo que la model card declara explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene workflows de ComfyUI para el modelo base MiniMax-H3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los workflows de Context Chain Ref2VA permiten clips de mas de 15 segundos en un solo chunk) |
| Tipos de cuantizacion | INT8 (pesos MiniMax-H3); el repositorio no detalla otras variantes |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no aplica al repositorio; los workflows son archivos JSON de ComfyUI y las LoRA referenciadas se distribuyen en `.safetensors` |
| Pipeline declarado | image-to-video |
| Libreria | minimax-h3 |
| Descargas / likes | 0 descargas / 177 likes |
| Fecha de creacion | 2026-08-06 |
| Fecha de actualizacion | 2026-12-05 |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: agrupa diez workflows de ComfyUI que orquestan el modelo base MiniMax-H3 (alojado en `Comfy-Org/MiniMax-H3`) junto con nodos personalizados y adaptadores externos. La arquitectura subyacente del modelo base no se describe en la informacion proporcionada, mas alla de que emplea atencion sparse: el repositorio menciona Block Sparse Attention nativa de ComfyUI y Veda Sparse Attention como optimizacion opcional, ambas aplicadas en los flujos I2V y R2V.

La pila de aceleracion combina tres mecanismos. Spectrum (repositorio `xmarre/ComfyUI-Spectrum-MiniMax-H3`) aporta optimizacion adicional del muestreo. DMAD (Distribution Matching as Adversarial Distillation, `Yzmblog/DMAD`) proporciona adaptadores LoRA destilados por pasos en configuraciones de 4 y 8 pasos. Pika H3 Flex Turbo LoRA fusiona adaptadores de movimiento y estilo con destilacion few-step en un unico archivo, con variantes de 2 pasos (borrador), 4 pasos (rapido), 8 pasos (HD) y `lite` de rango 32 para FL2VA y Ref2VA. La model card advierte de que no deben apilarse LoRA de aceleracion conflictivas y que los pasos, schedules y fuerzas requieren ajuste manual.

## Capacidades

- Generacion de video first-last-frame (FLF) e image-to-video (I2V) con etapas de Extend, ControlNet Union V2V y Latent Upscaler.
- Generacion de video guiada por referencias (R2V), con soporte opcional de Reference LoRA.
- Generacion de transiciones entre dos videos (workflow Bridge, en variante nativa y con `ComfyUI-H3-Bridge`).
- Refinado de video: cara y manos, con seleccion de region, rango y sujeto en escenas con varias personas.
- Edicion de video integral: recorte tipo filmstrip, enmascarado nativo en tiempo real con SAM 3.1, `vfx_lora` (`vfx_edit`), Context Windows nativos, Latent Upscale en segunda pasada, VideoDeflicker y reensamblado del video completo.
- Generacion de voz (TTS) en modo solo audio.
- Videos de formato largo mediante Context Chain Ref2VA, con mas de 15 segundos en un solo chunk.
- Control estructural mediante ControlNet Union con preprocesadores OpenPose, Canny y Depth.
- Integracion con `llama.cpp` y `comfyui-llamacpp` (referencias incluidas en el repositorio).
- Mecanismo Group Bypass y nodo Switchboard para activar o desactivar etapas del grafo sin reescribir el workflow.

## Casos de uso

- Prototipado rapido de video generativo en local: el workflow FLF con la variante de 2 pasos de Pika H3 Flex Turbo LoRA permite iterar borradores con muy pocos pasos de muestreo antes de lanzar una pasada de mayor calidad.
- Produccion de clips con calidad final en estaciones de trabajo con VRAM ajustada: la combinacion de pesos INT8, Block Sparse Attention nativa y Veda Sparse Attention reduce el consumo de memoria frente a configuraciones de mayor precision.
- Creacion de transiciones entre planos para montaje: el workflow Bridge genera el intermedio entre el video A y el video B, util para insertar transiciones coherentes en secuencias ya rodadas o generadas.
- Postproduccion y VFX: el workflow All-in-One Video Edit con SAM 3.1 permite aislar sujetos, aplicar `vfx_lora` y reensamblar el metraje con VideoDeflicker para evitar parpadeo entre fotogramas.
- Correccion de defectos en primeros planos: el workflow Refiner con seleccion de region y sujeto resulta adecuado para retocar caras y manos en escenas con varias personas sin regenerar el clip completo.
- Guionizacion con personajes recurrentes: R2V con Reference LoRA mantiene la identidad visual del sujeto de referencia a lo largo del clip, util para series cortas o contenido de marca.
- Narracion y doblaje automatizado: el workflow TTS genera audio de voz independiente que puede sincronizarse con el video en una etapa posterior.
- Secuencias de mas de 15 segundos: Context Chain Ref2VA encadena ventanas de contexto para producir tomas largas en un solo chunk, evitando el corte entre clips.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas de calidad, latencia ni throughput; solo indica de forma cualitativa que la velocidad y la calidad dependen de la GPU, el backend de atencion, la configuracion de muestreo y las optimizaciones activadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica. La model card solo afirma que los pesos INT8 reducen los requisitos de memoria frente a pesos de mayor precision y que resultan adecuados para sistemas con VRAM limitada.
- GPU recomendadas: no disponible. No se especifica ninguna GPU concreta (A100, H100, RTX 4090 u otras).
- Compatibilidad con GPU de consumo: no confirmada explicitamente; la reduccion de memoria por INT8 y la atencion sparse sugieren que el objetivo es ampliar el rango de GPUs compatibles, pero no se aportan cifras.
- Opciones de despliegue: ComfyUI como entorno principal, con nodos personalizados de los repositorios `ComfyUI-jvXnodes`, `ComfyUI-H3-Context-Chain`, `ComfyUI-H3-Refiner`, `ComfyUI-H3-Edit`, `ComfyUI-H3-Bridge` y `ComfyUI-Spectrum-MiniMax-H3`. Se mencionan referencias de integracion con `llama.cpp` y `comfyui-llamacpp`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de parametros, contexto ni rendimiento del modelo base MiniMax-H3, ni de alternativas de generacion de video comparables, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El repositorio no es un modelo: es una coleccion de workflows JSON que dependen de multiples nodos personalizados externos. La rotura de cualquiera de esos repositorios o de sus APIs puede invalidar los flujos.
- La licencia no esta declarada. Antes de usar los workflows o el modelo base en produccion comercial es imprescindible verificar la licencia de `Comfy-Org/MiniMax-H3` y de cada LoRA y nodo referenciado.
- La model card advierte de que no deben apilarse LoRA de aceleracion conflictivas; combinarlas sin control puede degradar la calidad audiovisual.
- Los resultados dependen fuertemente de la GPU, el backend de atencion, el sampler, el scheduler y los valores de shift de flujo y audio; no hay una configuracion unica validada.
- No se documentan sesgos, limitaciones de idioma ni tasas de alucinacion del modelo base.
- El repositorio registra 0 descargas y 177 likes, lo que sugiere que la adopcion practica es muy baja pese al interes mostrado; conviene tratar los flujos como material de referencia y no como pipelines validados en produccion.
- Los nombres de archivo de los workflows incluyen marcadores de fecha (`YYMM.x`) que no se concretan, lo que dificulta el control de versiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/javawock7618/comfy-MiniMax-H3-workflows
- Modelo base MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Spectrum para MiniMax-H3: https://github.com/xmarre/ComfyUI-Spectrum-MiniMax-H3
- DMAD (repositorio): https://github.com/Yzmblog/DMAD
- DMAD (Hugging Face): https://huggingface.co/ZhengmingYu/DMAD
- Pika H3 Flex Turbo LoRA: https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA
- Veda Sparse Attention para MiniMax-H3 R2V: https://huggingface.co/Veda-Sparse/Minimax-H3-R2V
