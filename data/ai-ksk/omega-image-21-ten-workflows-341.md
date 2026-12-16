# AI-KSK/omega-image-21-ten-workflows-341

## Resumen

AI-KSK/omega-image-21-ten-workflows-341 no es un modelo de pesos, sino un repositorio de acompañamiento de la serie china AI-KSK (episodio 341) que empaqueta diez grafos de ComfyUI en formato JSON para trabajar con el build comunitario Image 2.1 Omni 90K, un modelo de edición de imagen derivado de Qwen-Image-2.1. El repositorio no incluye checkpoints ni pesos: los grafos referencian decenas de ficheros externos (checkpoint base, LoRA de aceleración, LoRA de outpaint, restauración y cambio de ropa, text encoder Qwen3-VL 8B, VAE, SAM 3.1 y ControlNet) que el usuario debe instalar en su propio árbol `models/` de ComfyUI.

El valor práctico del repositorio es la "cableadura": orden de nodos, ajustes de sampler y ruta de condicionamiento que produjeron los fotogramas del vídeo del episodio, con sufijos de versión en los nombres de fichero (R11, R12, R12.2) para detectar qué grafo está desactualizado. Se publica bajo Apache 2.0, con etiquetas en inglés y chino, y un tamaño de repositorio de 0,0 GB, coherente con que solo contiene JSON, imágenes de muestra y una portada.

Es relevante para quien quiera reproducir pipelines de edición de imagen en ComfyUI sin partir de un único workflow monolítico, y para equipos que necesiten comparar rondas de ajuste (generación en 4 pasos, fusión de diez referencias, eliminación precisa de objetos, outpainting guiado, fondo transparente y comparativas de muestreo) de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene pesos; los grafos apuntan a checkpoints de difusión de la familia Qwen-Image-2.1 y a un text encoder Qwen3-VL 8B) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como modelo; los grafos referencian variantes INT8-ConvRot, BF16, FP16 y FP32 de los checkpoints externos |
| Idiomas soportados | Ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica al repositorio (solo JSON de workflows e imagenes); los pesos referenciados son safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ni redistribuye ningún modelo. Los grafos de ComfyUI orquestan un stack de difusión para edición de imagen basado en Qwen-Image-2.1 (checkpoint paso 90000 en BF16 e INT8-ConvRot), con un text encoder multimodal Qwen3-VL de 8B parámetros (BF16 e INT8-ConvRot), un VAE BF16, un ControlNet union INT8, segmentación con SAM 3.1 multiplex FP16, estimación de pose con `sdpose_wholebody_fp16` y varios LoRA de la comunidad (aceleración turbo de 6 pasos con rango 128 de Viggle, consistencia, outpaint v1 y v2, restauración y cambio de outfit).

Las innovaciones que documenta el episodio son de flujo de trabajo, no de entrenamiento: separación en diez grafos independientes en lugar de un monolito, cuatro builds rastreados en paralelo (R11 para pases base, R12 para mejora de prompt, fusión de referencias y reparación de alta resolución, R12.2 para el pase de outpainting en layout compacto), generación acelerada en dos y cuatro pasos, fusión de diez referencias, eliminación precisa de objetos con checkpoints específicos (`remove_object` en 6 y 8 pasos), outpainting guiado, salida con fondo transparente y una ronda de comparativas de muestreo. No se dispone de datos sobre el dataset de entrenamiento ni sobre si los checkpoints subyacentes emplearon RLHF o DPO.

## Capacidades

- Generación de imagen texto-a-imagen y edición nativa de imagen mediante grafos de ComfyUI.
- Generación acelerada en dos y cuatro pasos (variantes turbo de 6 y 8 pasos referenciadas).
- Fusión de hasta diez imágenes de referencia en un mismo pase.
- Eliminación precisa de objetos con checkpoints dedicados (`p_q_image_2.1_remove_object_*`).
- Outpainting guiado con LoRA específicos (v1 y v2) y pase de layout compacto.
- Salida con fondo transparente.
- Restauración de imagen y reparación de alta resolución.
- Cambio de ropa (outfit swap) mediante LoRA dedicado.
- Control de estructura y pose mediante ControlNet union y estimación de pose wholebody.
- Segmentación con SAM 3.1 multiplex para máscaras de edición.
- Mejora de prompt y condicionamiento con text encoder Qwen3-VL 8B.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Reproducción de resultados del episodio 341: importar cada JSON en ComfyUI con los pesos en la versión exacta indicada y comparar el resultado con los cinco fotogramas de muestra incluidos, para validar que la reconstrucción coincide con lo grabado.
- Edición localizada de producto en catálogo: usar el pase profesional con máscara y referencia (`03_Professional_Edit_R11.json`) para rehacer una zona concreta de una foto manteniendo el resto intacto, aprovechando la segmentación SAM 3.1 para generar la máscara.
- Eliminación de objetos en fotografías de archivo: emplear los checkpoints `remove_object` de 6 u 8 pasos como pase aislado sin arrastrar el resto del pipeline, útil cuando solo se necesita limpiar elementos no deseados.
- Ampliación de encuadre para formatos de salida: aplicar el pase de outpainting (R12.2, layout compacto) para extender una imagen a relaciones de aspecto distintas sin regenerar el contenido central.
- Generación de recortes con fondo transparente: usar el pase correspondiente para producir assets listos para composición en diseño gráfico o interfaces.
- Prototipado rápido de variantes: el grafo de aceleración en dos o cuatro pasos permite iterar sobre prompts y referencias con menos pasos de muestreo antes de lanzar un pase de alta calidad.
- Auditoría de pipelines de terceros: al estar los grafos versionados y separados, un equipo puede revisar qué nodos, samplers y LoRA intervienen en cada etapa y sustituir solo la que le interese.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Los grafos referencian checkpoints en BF16, FP16, FP32 e INT8-ConvRot, lo que sugiere que la huella depende del build elegido; el text encoder Qwen3-VL de 8B en BF16 es el componente más pesado en solitario.
- GPU recomendadas: no disponible. No se indican modelos concretos (A100, H100, RTX 4090, etc.) en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con nodos personalizados de la comunidad; también se mencionan builds en RunningHub (P1, P5) para algunos pases.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AI-KSK/omega-image-21-ten-workflows-341 | Repositorio de workflows ComfyUI (sin pesos) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen-Image-2.1 (checkpoint base referenciado) | Modelo de difusión para imagen | No disponible | No disponible | No disponible | No disponible en la información | Comfy-Org en Hugging Face |
| Qwen-Image-2.1-viggle-turbo (LoRA referenciado) | LoRA de aceleración | No disponible | No disponible | No disponible | No disponible en la información | Viggle en Hugging Face |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin instalar los checkpoints, LoRA, VAE, text encoder y nodos personalizados externos, los grafos no son ejecutables.
- La model card advierte explícitamente de que la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta distinto; los sufijos R11, R12 y R12.2 indican que algunos grafos pueden estar desactualizados.
- AI-KSK no reclama autoría sobre ningún checkpoint, VAE, text encoder, LoRA ni nodo personalizado referenciado; las licencias de esos componentes son independientes de la Apache 2.0 del repositorio y deben verificarse antes de uso comercial.
- El repositorio se publica con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; no hay evidencia de validación por terceros.
- Los idiomas declarados son inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- No hay información sobre sesgos, tasas de alucinación visual ni límites de resolución de salida.
- El contenido de la model card está parcialmente truncado en la información proporcionada (la tabla de workflows se corta en el tercer pase), por lo que no se pueden detallar los diez grafos completos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/omega-image-21-ten-workflows-341
- Checkpoints base referenciados: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Segmentación referenciada: https://huggingface.co/Comfy-Org/sam3.1
- LoRA turbo referenciado: https://huggingface.co/Viggle/Qwen-Image-2.1-viggle-turbo
- LoRA de consistencia referenciado: https://huggingface.co/ausboss/Qwen-Image-2.1-Consistency-LoRA
- LoRA de outpainting referenciado: https://huggingface.co/ausboss/Qwen-Image-2.1-Outpaint-LoRA
- LoRA de restauración referenciado: https://huggingface.co/ausboss/Qwen-Image-2.1-Restore-LoRA
- Hub de la serie: AIKSK.cc (citado en la model card; no se proporciona URL completa)
- Serie original en Bilibili (citada en la model card; no se proporciona URL completa)
