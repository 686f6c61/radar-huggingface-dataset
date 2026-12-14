# kentskooking/MiniMax-H3-AnimateDiff-LoRAs

## Resumen

MiniMax-H3-AnimateDiff-LoRAs es una colección de adaptadores LoRA desarrollada por el usuario kentskooking para el modelo base MiniMaxAI/MiniMax-H3, un modelo de generación de vídeo a partir de imágenes (image-to-video). Los LoRA añaden a H3 un estilo de movimiento "morphing" surrealista característico de AnimateDiff, preservando al mismo tiempo el realismo fotográfico nativo del modelo base (textura de piel, iluminación y sensación de cámara). El repositorio se publicó en noviembre de 2026 y se actualizó en diciembre del mismo año, acumulando más de 1.200 descargas.

El paquete incluye dos generaciones de adaptadores: la V2, orientada a texto-a-vídeo, imagen-a-vídeo y flujo multi-imagen con un único fichero de rango 12, y la V1, compuesta por dos LoRA de rango 16 pensados para interpolación entre primer y último fotograma (FLF) y para bucles de movimiento a partir de una sola imagen. Todos los pesos se distribuyen en formato safetensors y el repositorio ocupa 0,7 GB.

La relevancia de esta ficha radica en que documenta una técnica de personalización de un modelo de vídeo relativamente reciente, con un kit de entrenamiento completo publicado aparte (código, dataset de 27 clips y 17 checkpoints de progresión), lo que facilita la reproducibilidad y la experimentación por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el transformer de difusión MiniMax H3; V2 adapta solo capas de atención (attn.qkv_proj, attn.out_proj), V1 adapta atención y MLP (attn.qkv_proj, attn.out_proj, mlp.fc1, mlp.fc2) |
| Parametros totales | no disponible (depende del modelo base H3; el repo de LoRA ocupa 0,7 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | no especificados para los LoRA; el modelo base H3 admite checkpoints INT8 ConvRot y NVFP4 segun la model card |
| Idiomas soportados | no disponible (modelo de vídeo; los prompts de texto dependen del codificador de texto de H3) |
| Licencia | MIT para los pesos LoRA; el uso con H3 queda sujeto a la MiniMax H3 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los LoRA se entrenaron con Ostris AI Toolkit sobre MiniMax H3 FL2VA con el codificador de texto congelado. La V2 (AnimateDiff V2 768) emplea adaptadores de rango 12 entrenados únicamente sobre las proyecciones de atención de los 50 bloques principales del transformer (0–49), lo que da 100 capas adaptadas y excluye mlp.fc1/mlp.fc2 y los dos bloques token_refiner. Su entrenamiento combinó 1.750 pasos a 512p y 1.000 pasos a 768p con acumulación de gradiente 2, muestreo de banda de sigma alto-a-medio (0% por debajo de 0,60), máscara Soft-TAP/partial-RoPE pre-plegada, pérdida Parseval de paso de banda temporal y EMA de 0,99. Además usó un absorbedor de apariencia congelado desechable en la fase 1.

La V1 incluye dos adaptadores de rango 16: General AnimateDiff FLF 768 (2.500 pasos) y Single AnimateDiff Loop 768 (2.000 pasos). Ambos adaptan cuatro proyecciones por bloque en los 50 bloques principales y en los dos bloques token_refiner, totalizando 208 capas adaptadas por LoRA. La V2 está diseñada para preservar el realismo fotográfico del modelo base y evitar el aspecto "encerado" o plástico típico de otros estilos de movimiento. El kit de entrenamiento completo (parches de ai-toolkit, dataset de 27 clips, tres fases documentadas y 17 checkpoints) se publica en el repositorio MiniMax-H3-AnimateDiff-V2-Source.

## Capacidades

- Generación de vídeo a partir de texto (T2V) con movimiento surrealista de estilo AnimateDiff.
- Generación de vídeo a partir de una imagen (I2V) con morphing suave entre fotogramas.
- Interpolación entre primer y último fotograma (FLF2V) con la LoRA V1 General AnimateDiff FLF.
- Creación de bucles de movimiento continuo a partir de una sola imagen con la LoRA V1 Single AnimateDiff Loop.
- Flujo multi-imagen continuo (hasta 8 imágenes encadenadas) con la V2.
- Compatibilidad con muestreo Turbo de 8 pasos y con el modo base de 20 pasos.
- Integración con ComfyUI mediante workflows listos para arrastrar y soltar.
- Soporte de prompts automáticos por parejas de fotogramas mediante Gemini (grupo opcional en el workflow Auto_Prompt).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de vídeo).

## Casos de uso

- Prototipado rápido de vídeo generativo en ComfyUI: cargar el workflow H3_Multi_Image_Flow.json y generar clips con la V2 a fuerza 0,75–0,80 para obtener morphing suave sin perder el realismo de piel y luz del modelo base.
- Interpolación de fotogramas en postproducción: usar la LoRA V1 FLF con un primer y un último fotograma para rellenar transiciones en montajes, ajustando la fuerza entre 1,0 y 2,0 según la intensidad de movimiento deseada.
- Creación de bucles para contenido en redes sociales: la LoRA V1 Single AnimateDiff Loop permite generar vídeos en bucle a partir de una única imagen, útil para GIFs, banners animados o fondos de vídeo.
- Efectos visuales surrealistas en publicidad: la V2 está entrenada para morphing estilizado, adecuada para transiciones creativas entre productos o escenas manteniendo textura fotográfica.
- Investigación en personalización de modelos de vídeo: el kit de entrenamiento publicado (dataset de 27 clips, parches de ai-toolkit, 17 checkpoints) sirve como base reproducible para estudiar el ajuste fino de LoRA en difusión de vídeo.
- Generación automática de secuencias multi-imagen con prompts: el workflow Auto_Prompt con Gemini permite encadenar hasta 8 imágenes con prompts por pareja, útil para storyboards animados o demos de producto.
- Experimentación con cuantizaciones INT8 ConvRot o NVFP4: la LoRA V2 incluye el nodo H3ExperimentsBypassLoRA para evitar la pérdida por recuantización en los pesos finos de atención al desplegar sobre checkpoints comprimidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para los LoRA; depende del checkpoint del modelo base H3 (no se documenta en la información proporcionada).
- GPU recomendadas: no disponibles en la información proporcionada; el modelo base H3 y los workflows de ComfyUI suelen requerir GPUs de gama alta, pero no se confirman modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: ComfyUI (con el nodo H3ExperimentsBypassLoRA del paquete ComfyUI-MiniMaxH3-Experiments v0.2.0+), disponible en ComfyUI Manager como comfyui-minimaxh3-experiments; también se mencionan nodos opcionales KJNodes Fast Preview y SageAttention.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-AnimateDiff-LoRAs (este) | LoRA para vídeo I2V/T2V sobre H3 | no disponible (0,7 GB repo) | no aplica | MIT (LoRA) + H3 Community License | Hugging Face, ComfyUI |
| LoRA AnimateDiff estándar para SD 1.5 | LoRA para vídeo sobre SD 1.5 | no disponible | no aplica | varía (habitualmente CreativeML OpenRAIL-M) | Hugging Face, Civitai |
| LoRA de movimiento para modelos de vídeo propietarios | Adaptadores de estilo | no disponible | no aplica | normalmente no redistribuible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia MIT cubre únicamente los pesos LoRA; el uso con los checkpoints de MiniMax H3 sigue sujeto a la MiniMax H3 Community License Agreement, que puede imponer restricciones adicionales al uso comercial.
- La V2 puede "sobrecocinar" el movimiento con presets agresivos como T2V - Max Surreal; se recomienda usar T2V - Safest o I2V - Safe Surreal.
- La LoRA V1 Single AnimateDiff Loop puede teñir la escena de rosa si se usa el trigger pinkmorph; conviene dejar el prompt vacío para preservar colores.
- El trigger de la V2 requiere incluir "AnimateDiff, " con coma y espacio al inicio del prompt para obtener la fuerza completa; omitirlo reduce el efecto.
- Al cargar sobre checkpoints INT8 ConvRot o NVFP4 es necesario usar H3ExperimentsBypassLoRA en lugar de LoraLoaderModelOnly para evitar pérdida por recuantización.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplica a un modelo de vídeo, aunque pueden aparecer artefactos visuales no deseados).
- No hay información sobre idiomas soportados en los prompts ni sobre límites de longitud de prompt.
- Los requisitos de hardware y el rendimiento real no están documentados; el despliegue depende del modelo base H3, cuyo consumo de VRAM no se detalla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Kit de entrenamiento y checkpoints: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-V2-Source
- Repositorio del nodo ComfyUI: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment
- Workflows de ejemplo: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment/tree/main/example_workflows
- Ostris AI Toolkit: https://github.com/ostris/ai-toolkit
