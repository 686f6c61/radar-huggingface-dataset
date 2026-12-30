# beycanai/z-image-turbo-realism

## Resumen

Z-Image-Turbo Realism es un checkpoint fusionado de un solo archivo del modelo de difusion DiT Tongyi-MAI/Z-Image-Turbo, publicado por el usuario beycanai. Se trata de un merge de pesos que integra en el propio modelo base un LoRA de realismo (Realistic Snapshot – Z-Image Turbo, fuerza 0,50) y un LoRA de flow-DPO (F16/z-image-turbo-flow-dpo, fuerza 0,40), de modo que el usuario no necesita cargar adaptadores en inferencia.

El modelo resuelve un problema practico de despliegue en ComfyUI: en lugar de encadenar nodos LoRA sobre el UNET base, el repositorio distribuye un unico safetensors (BF16 o INT8 ConvRot) que produce imagenes fotorrealistas con la misma arquitectura, claves de tensor y formas que el modelo original. Cuenta con 6,15 mil millones de parametros y 453 tensores, y la fusion ha sido verificada tensor a tensor contra el base (180 de 453 tensores modificados, deriva relativa del 4,11 %).

Es relevante porque simplifica el flujo de trabajo en produccion (un solo archivo en lugar de tres) y porque incluye una variante INT8 ConvRot de aproximadamente 5,8 GiB que reduce a la mitad el espacio en disco y la VRAM frente al BF16 de unos 11,5 GiB, manteniendo el mismo nodo Load Diffusion Model de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de Z-Image-Turbo, bloques `layers.0-29` con `attention.qkv`, `attention.out`, `feed_forward.w1/w2/w3` y `adaLN_modulation`; refinerias `noise_refiner`, `context_refiner` |
| Parametros totales | 6.154.908.736 (6,15 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | BF16 y INT8 ConvRot (int8 tensorwise con escala F32 por fila, grupos ConvRot de 256) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (claves sin prefijo `model.diffusion_model.`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al DiT de Z-Image-Turbo de Tongyi-MAI: un transformador de difusion con 30 bloques principales, mecanismos de atencion con proyeccion QKV y salida, feed-forward tipo SwiGLU (`w1`/`w2`/`w3`), capas de modulacion `adaLN_modulation`, y subconjuntos de refinado de ruido y contexto (`noise_refiner`, `context_refiner`) junto con embebidos (`x_embedder`, `cap_embedder`, `t_embedder`) y capa final. Los tokens de relleno (pad tokens) tambien forman parte del grafo.

El entrenamiento original no se documenta en la informacion disponible; este repositorio no entrena desde cero, sino que fusiona dos adaptadores sobre el checkpoint base `z_image_turbo_bf16.safetensors`. La fusion se realizo con el nodo `LoraLoaderModelOnly` de ComfyUI (el LoRA de realismo) y una representacion Kronecker (LoKr) en el caso del flow-DPO, con fuerzas 0,50 y 0,40 respectivamente. El grafo completo del merge esta incrustado en las claves `__metadata__.workflow` y `.prompt` del propio safetensors. La verificacion posterior reconstruye los adaptadores y proyecta el delta sobre su base, confirmando una fuerza efectiva de 0,500 en los 120 modulos afectados por el LoRA de realismo, sin descartes ni reescalados silenciosos. Las capas no objetivo (`noise_refiner`, `context_refiner`, embebidos, normas, capa final y pad tokens) permanecen identicas bit a bit al modelo base.

La variante INT8 ConvRot reproduce exactamente la receta de Comfy-Org/z_image_turbo: 202 tensores cuantizados (170 en `attention`/`feed_forward` y 32 en `adaLN_modulation`) con grupos ConvRot de 256 y 251 tensores no cuantizados en F32; la regla de escala se recupero del modelo de referencia mediante busqueda de 80 ratios de recorte por fila y minimizacion del error cuadratico.

## Capacidades

- Generacion de imagenes texto a imagen con estetica fotorrealista (efecto del LoRA de realismo integrado).
- Mejor adherencia al prompt y preferencias humanas gracias al LoRA de flow-DPO fusionado.
- Integracion nativa en ComfyUI como nodo Load Diffusion Model (UNETLoader), sin cargadores LoRA adicionales.
- Compatibilidad con claves de tensor sin prefijo, lo que facilita su uso tambien en entrenadores externos como ostris/ai-toolkit.
- Soporte de dos precisiones: BF16 (maxima fidelidad) e INT8 ConvRot (menor huella en VRAM y disco).
- Idiomas de prompt: ingles (segun el campo `language`).
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades de audio; es un modelo puramente generativo de imagen.

## Casos de uso

- Generacion de imagenes fotorrealistas en pipelines de contenido editorial: el checkpoint produce retratos, escenas y productos realistas sin necesidad de encadenar LoRA de realismo ni de DPO en cada render, lo que reduce el grafo de ComfyUI y la documentacion de flujos.
- Prototipado rapido en ComfyUI para equipos de diseno: al haber un unico safetensors y un unico nodo, cualquier disenador puede cargar el modelo sin configurar adaptadores adicionales, acortando el tiempo de iteracion.
- Despliegue en GPU con VRAM limitada: la variante INT8 ConvRot (~5,8 GiB de pesos) permite cargar el modelo en GPUs de 12-16 GB con margen para el text encoder y el VAE, mientras que el BF16 (~11,5 GiB) queda reservado a GPUs de 16 GB o superiores.
- Integracion en pipelines automatizados de generacion de imagenes (servicios de contenido bajo demanda): el archivo unico encaja en flujos de construccion donde se reproduce una imagen de contenedor y se descarga un solo peso con hash sha256 verificado, simplificando la trazabilidad.
- Benchmarking y evaluacion de la mejora de realismo: al estar las fuerzas de los adaptadores documentadas y verificadas, los investigadores pueden usar este merge como referencia controlada al comparar diferentes combinaciones de LoRA de realismo y DPO sobre Z-Image-Turbo.
- Experimentacion en entrenadores alternativos: la ausencia de prefijo en las claves de tensor permite cargar el checkpoint en herramientas como ai-toolkit para hacer continuaciones de entrenamiento o ajustes finos sobre la base fusionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 11,5 GiB de pesos para la variante BF16 y alrededor de 5,8 GiB para la INT8 ConvRot, a los que hay que sumar el VAE, el codificador de texto y los buffers de atencion.
- GPU recomendadas: BF16 en A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) con holgura; INT8 ConvRot en RTX 3090/4090 y GPUs de 12-16 GB (por ejemplo RTX 4070 Ti Super, RTX 4080) con margen suficiente.
- Cabida en GPU de consumo: si, con la variante INT8 ConvRot en tarjetas de 12 GB o more; la BF16 entra en tarjetas de 16 GB o 24 GB con un margen aceptable.
- Opciones de despliegue: ComfyUI (nodo Load Diffusion Model / UNETLoader; la variante INT8 requiere soporte de comfy-kitchen para ConvRot), cargadores de safetensors estandar y entrenadores como ostris/ai-toolkit.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Licencia | Disponibilidad | Rendimiento frente a este |
|---|---|---|---|---|---|
| beycanai/z-image-turbo-realism (este) | 6,15 B | prompt en texto | Apache 2.0 | safetensors BF16 e INT8 ConvRot en HF | referencia |
| Tongyi-MAI/Z-Image-Turbo (base) | 6,15 B | prompt en texto | no disponible en esta ficha | checkpoint base en HF | misma arquitectura, sin realismo ni DPO fusionados |
| F16/z-image-turbo-flow-dpo | no disponible | prompt en texto | no disponible en esta ficha | LoRA/adapter en HF | adapter que este merge incorpora con fuerza 0,40 |
| Realistic Snapshot – Z-Image Turbo (Krea 2) | no disponible | prompt en texto | no disponible en esta ficha | modelo en Civitai | LoRA de realismo que este merge incorpora con fuerza 0,50 |

Los tres modelos comparables son componentes del mismo merge; no se dispone de comparaciones frente a otras familias de modelos de difusion.

## Limitaciones y advertencias

- Sesgos: no disponibles en la informacion proporcionada; al tratarse de un modelo sinterizado a partir de un base y dos adaptadores, hereda los sesgos de todos ellos.
- Riesgo de alucinacion visual: no documentado en la informacion proporcionada, pero inherente a cualquier modelo de difusion.
- Idiomas: el campo `language` solo indica ingles; los prompts en otros idiomas no estan soportados oficialmente.
- Licencia: Apache 2.0 en lo que respecta a este repositorio, pero las licencias de los adaptadores de origen (Realistic Snapshot en Civitai y F16/z-image-turbo-flow-dpo) no se detallan en la informacion disponible; conviene verificarlas antes de uso comercial.
- Precaucion para produccion: la variante INT8 ConvRot necesita una version de ComfyUI con soporte de comfy-kitchen para el formato ConvRot; sin ella, el checkpoint no se cargara.
- La regla de cuantizacion INT8 esta documentada con detalle por el autor, pero se trata de una receta recuperada por ingenieria inversa del modelo de Comfy-Org, no de una especificacion publica del fabricante.
- El repositorio ha recibido 6306 descargas y 1 like en la informacion disponible; el soporte de la comunidad es muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/beycanai/z-image-turbo-realism
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- LoRA de realismo (Civitai): https://civitai.com/models/2268008/realistic-snapshot-z-image-turbo-krea-2?modelVersionId=2617751
- LoRA de flow-DPO: https://huggingface.co/F16/z-image-turbo-flow-dpo
- Referencia de cuantizacion INT8: https://huggingface.co/Comfy-Org/z_image_turbo
- Variante INT8 ConvRot de supermind: https://huggingface.co/supermind/int8_convrot_models
