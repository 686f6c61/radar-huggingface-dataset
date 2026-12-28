# appmana/Qwen-Image-INT8-ConvRot

## Resumen
`appmana/Qwen-Image-INT8-ConvRot` es una conversión cuantizada a INT8 de Qwen-Image 1.0, el modelo de generación de imágenes texto-a-imagen desarrollado por Qwen (Alibaba). El autor, username `appmana`, parte de los ficheros oficiales de Comfy-Org (el safetensors BF16 de 20,5 GB) y aplica cuantización TensorWise INT8 junto con ConvRot, manteniendo el resto de capas en BF16.

El resultado es un checkpoint de aproximadamente 20,6 GB pensado específicamente para ser usado de forma nativa en ComfyUI, con el formato, los tags y la estructura de tensores que ese entorno espera. La relevancia práctica es inmediata para quien ya trabaja con el flujo de Qwen-Image en ComfyUI: se reduce el peso de los linear layer más costosos del transformer sin romper la compatibilidad del grafo.

No se trata de un modelo nuevo ni de un fine-tuning del pipeline completo, sino de un artefacto derivado (`base_model: Qwen/Qwen-Image`) publicado a finales de diciembre de 2026, con licencia Apache 2.0 y sin métricas de calidad publicadas.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión tipo text-to-image (familia Qwen-Image) |
| Parametros totales | no disponible (el repo pesa 20,6 GB en INT8/BF16 mixto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (pipeline text-to-image) |
| Tipos de cuantizacion | INT8 TensorWise con ConvRot (group size 256), escalas FP32 por canal de salida; capas restantes en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (int8_tensorwise, convrot: true, convrot_groupsize: 256) |

Detalles adicionales del fichero publicados por el autor:

| Parametro | Valor |
|---|---|
| Fichero | `diffusion_models/qwen_image_int8_convrot.safetensors` |
| Tamano del fichero | 20.555.642.248 bytes |
| SHA-256 | `93afa6ffaef04983322459bf77badf2dfbe6a07679068a402fbc9ea00a60c01e` |
| Capas cuantizadas | 839 (`transformer_blocks.*` en atención, MLP y modulación) |
| Capas mantenidas en BF16 | `transformer_blocks.0.img_mod.1`, normas, `img_in`, `txt_in`, `time_text_embed`, `proj_out` |
| Tensores en salida | 3.611 |

## Arquitectura y entrenamiento
El modelo es una conversión cuantizada del checkpoint BF16 de Qwen-Image 1.0 distribuido por Comfy-Org en `split_files/diffusion_models/qwen_image_bf16.safetensors`. La arquitectura subyacente corresponde al modelo de difusión text-to-image de Qwen, compuesto por bloques `transformer_blocks` con mecanismos de atención, capas MLP y módulos de modulación, además de entradas de imagen (`img_in`), de texto (`txt_in`), de embedding temporal (`time_text_embed`) y una proyección de salida (`proj_out`).

Lo específico de este artefacto es el esquema de cuantización: se aplica INT8 TensorWise con ConvRot y tamaño de grupo 256 sobre 839 capas lineales, con escalas FP32 por canal de salida. Se excluyen de la cuantización `transformer_blocks.0.img_mod.1`, las normas, `img_in`, `txt_in`, `time_text_embed` y `proj_out`, que permanecen en BF16 para preservar la fidelidad de la señal en los puntos más sensibles. No se documenta ningún reentrenamiento, destilación ni proceso de ajuste: el autor lo describe como una conversión directa. Tampoco hay información sobre datos de entrenamiento del modelo base, número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades
- Generación de imágenes a partir de texto en un pipeline `text-to-image`.
- Integración nativa en flujos de ComfyUI (el repo está etiquetado como `comfyui` y sigue la disposición `diffusion_models/`).
- Reducción del espacio en disco frente al checkpoint BF16 original de Comfy-Org (20,5 GB) gracias a la cuantización INT8 de las capas lineales principales.
- Compatible con el checkpoint BF16 oficial: mismo modelo base (`Qwen/Qwen-Image`), por lo que comparte prompting, conditioning y nodos del grafo.
- El autor no documenta capacidades adicionales como tool calling, agentes, edición de imagen, inpainting o control por imagen.

## Casos de uso
- Generación de ilustraciones en flujos ComfyUI: se coloca el safetensors en `models/diffusion_models` y se emite por el nodo de muestreo habitual. El modelo es el mismo Qwen-Image del autor original, por lo que el prompting y los estándares de quality tokens se conservan.
- Reducción de huella en disco en estaciones de trabajo: el fichero INT8 pesa 20,5 GB frente al BF16 de Comfy-Org, útil cuando interesa alojar otros checkpoints en el mismo volumen.
- Despliegue en entornos con memoria limitada: al mantener en INT8 las 839 capas lineales de `transformer_blocks`, se reduce el ancho de banda de memoria del bloque principal frente a BF16.
- Reproducción y trazabilidad de pipelines de generación de imagen: el SHA-256 publicado permite verificar el fichero exacto en CI y en reproducción de experimentos.
- Prototipado rápido de aplicaciones de generación de imagen en ComfyUI: el formato `int8_tensorwise` está soportado por el grafo del stock de ComfyUI, sin nodos adicionales.
- Base para comparativas de cuantización: el repo sirve de referencia para medir el impacto de INT8 + ConvRot sobre la fidelidad visual respecto al checkpoint BF16, manteniendo el mismo modelo de difusión de Qwen.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de calidad visual, FID, CLIP score ni comparativas frente al BF16 original.

## Requisitos de hardware
- Tamaño del fichero: 20,5 GB (20.555.642.248 bytes) en INT8/BF16 mixto.
- VRAM estimada: no disponible; el autor no publica mediciones. Como referencia del propio formato, caben expectativas de igualar o ligeramente superar la corrección del BF16 original, pero no hay datos oficiales.
- GPU recomendadas: no disponibles. La memoria del checkpoint corresponde a varias decenas de GB en disco, por lo que tarjetas profesionales (A100, H100, L40S) son el escenario natural; no hay confirmación de ejecución en GPUs consumer de 24 GB.
- Compatibilidad con GPUs consumer: no disponible.
- Despliegue: ComfyUI, que es el objetivo declarado del repo. No se mencionan vLLM, TGI, llama.cpp u Ollama (no aplicables a un modelo de difusión como este).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| appmana/Qwen-Image-INT8-ConvRot | no disponible (checkpoint 20,5 GB) | no disponible | no disponible | Apache 2.0 | HF, 0 descargas, 0 likes |
| Qwen/Qwen-Image (base) | no disponible | no disponible | no disponible | Apache 2.0 | HF (modelo original de Qwen) |
| Comfy-Org/Qwen-Image_ComfyUI (BF16) | no disponible | no disponible | no disponible | Apache 2.0 | HF (checkpoint de origen ComfyUI) |

Con los datos aportados, la única diferencia cuantificable es la cuantización INT8 de 839 capas lineales y la colocación del fichero en el layout de `diffusion_models/` de ComfyUI. No hay datos de calidad ni de rendimiento comparativos.

## Limitaciones y advertencias
- Es una conversión cuantizada, no un modelo nuevo: la calidad final depende de Qwen-Image y del protocolo de cuantización INT8 + ConvRot; no hay validation frente al BF16 original.
- Uso de ConvRot con `convrot_groupsize: 256`: requiere que el cargador de ComfyUI entienda estas características; los nodos que no lo hacen pueden fallar o desactivar la cuantización.
- Capas excluidas de la cuantización (`img_mod.1`, normas, `img_in`, `txt_in`, `time_text_embed`, `proj_out`) permanecen en BF16, por lo que el ahorro es parcial (20,6 GB en contraste con el BF16 original de ~20,5 GB, sin caída drástica de peso).
- Al ser un artefacto derivado, la autoría real del modelo corresponde a Qwen; para citar el modelo conviene referenciar el repositorio original.
- Reputación y tracción del repo: 0 descargas y 0 likes en el momento de la consulta. No hay garantía de mantenimiento ni reportes de terceros que confirmen un comportamiento estable en producción.
- Sesgos, riesgo de alucinación visual y limitaciones lingüísticas del modelo base: no documentados aquí; deben consultarse los del Qwen-Image original.
- Licencia Apache 2.0 en el repo derivado, condicionada a cumplir las obligaciones del modelo original; conviene revisar la licencia del repo base Qwen/Qwen-Image.

## Enlaces
- Hugging Face: https://huggingface.co/appmana/Qwen-Image-INT8-ConvRot
- Modelo base: https://huggingface.co/Qwen/Qwen-Image
- Ficheros ComfyUI de referencia: https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/tree/main/split_files/diffusion_models
- Repositorio ComfyUI: https://github.com/comfyanonymous/ComfyUI
