# lamshiu/moss-image-style-ft

## Resumen

MOSS-Image-Base style fine-tune (amateur photo) es un ajuste fino completo del DiT de MOSS-Image-Base, un modelo de generacion de imagenes texto-a-imagen desarrollado originalmente por OpenMOSS-Team. El autor del repositorio, lamshiu, ha especializado el modelo base mediante un full fine-tune orientado a un estilo fotografico concreto (foto amateur), manteniendo congelados el codificador de texto y el VAE.

El modelo se entrena con DiffSynth-Studio durante 1 epoca sobre 11.264 filas de captions, con una tasa de aprendizaje de 1e-5 y resolucion de 1 megapixel con aspect bucketing. Se distribuye en dos variantes: pesos bf16 del DiT con las mismas claves que el transformer del modelo base (compatibles directamente con ComfyUI) y una version cuantizada INT8 ConvRot con el mismo layout que el modelo oficial de Comfy-Org.

Su relevancia radica en que demuestra un flujo de trabajo reproducible de especializacion estilistica sobre un DiT moderno, ofreciendo pesos listos para usar en el ecosistema ComfyUI sin necesidad de reentrenar el codificador de texto ni el VAE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) sobre MOSS-Image-Base |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, INT8 ConvRot |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un full fine-tune del DiT de MOSS-Image-Base. Durante el entrenamiento se mantuvieron congelados el codificador de texto y el VAE, actualizando unicamente los pesos del transformer de difusion. El proceso se realizo con DiffSynth-Studio, durante 1 epoca sobre un conjunto de 11.264 filas de captions, con una tasa de aprendizaje de 1e-5 y resolucion de 1 megapixel con aspect bucketing.

El objetivo del ajuste es especializar el modelo base en un estilo fotografico amateur. Los checkpoints se almacenan como `checkpoints/step-N.safetensors` en precision bf16, con las mismas claves que el `transformer/` del modelo base, por lo que se pueden cargar directamente en ComfyUI. Ademas, se ofrece una variante cuantizada INT8 ConvRot (`int8_convrot/step-N_int8_convrot.safetensors`) con el mismo layout que `moss_image_base_int8_convrot` de Comfy-Org/MOSS-Image.

## Capacidades

- Generacion de imagenes texto-a-imagen con estilo fotografico amateur.
- Compatibilidad directa con el flujo de trabajo de ComfyUI para MOSS-Image Base (codificador de texto Qwen3.5 y VAE FLUX.2).
- Carga directa de los checkpoints bf16 en ComfyUI sin conversion de claves.
- Variante cuantizada INT8 ConvRot para reducir requisitos de memoria.
- No se documentan capacidades de edicion de imagen, inpainting, vision, tool calling ni agentes.

## Casos de uso

- Generacion de imagenes con estetica de foto amateur: el modelo esta especializado en este estilo, por lo que es adecuado para proyectos que requieran imagenes con apariencia de fotografia casual (redes sociales, mockups, contenido editorial).
- Integracion en pipelines de ComfyUI: al compartir claves con el transformer del modelo base y usar el flujo de trabajo oficial de MOSS-Image Base, se puede sustituir el checkpoint bf16 directamente sin reconfigurar el grafo.
- Prototipado de estilos fotograficos: sirve como punto de partida para experimentar con variaciones de estilo mediante nuevos fine-tunes sobre esta base.
- Despliegue con recursos limitados: la variante INT8 ConvRot permite ejecutar el modelo en entornos con menos VRAM que la version bf16, manteniendo el mismo layout que el modelo oficial cuantizado de Comfy-Org.
- Investigacion sobre especializacion estilistica de DiT: el repositorio documenta hiperparametros (1 epoca, 11.264 captions, lr 1e-5, 1 MP con aspect bucketing) que sirven como referencia reproducible para otros ajustes.
- Generacion de contenido visual para medios: la estetica amateur encaja en contextos donde se busca naturalidad y no una apariencia pulida de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 109,0 GB, lo que sugiere pesos de gran tamano; la variante INT8 ConvRot reduce el consumo respecto a bf16.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la existencia de una variante INT8 ConvRot sugiere que el modelo puede requerir hardware de gama alta en bf16.
- Opciones de despliegue: ComfyUI con el flujo de trabajo de MOSS-Image Base (codificador de texto Qwen3.5, VAE FLUX.2); DiffSynth-Studio para entrenamiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lamshiu/moss-image-style-ft | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| OpenMOSS-Team/MOSS-Image-Base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Comfy-Org/MOSS-Image (INT8 ConvRot) | no disponible | no disponible | no disponible | no disponible | Comfy-Org |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo de difusion, el riesgo se manifiesta como artefactos o contenido incoherente, no documentado en la model card.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el entrenamiento se realizo sobre 11.264 filas de captions cuyo idioma no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base OpenMOSS-Team/MOSS-Image-Base, que no aparece documentada en la informacion proporcionada.
- Caveats para produccion: el modelo es un fine-tune estilistico de un unico autor con 0 descargas y 2 likes; no hay benchmarks publicados ni evaluacion de calidad. El tamano del repositorio (109,0 GB) implica requisitos de almacenamiento y posiblemente de VRAM elevados. La variante INT8 ConvRot depende del layout de Comfy-Org/MOSS-Image, por lo que su compatibilidad con otras herramientas no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/lamshiu/moss-image-style-ft
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Referencia de cuantizacion: https://huggingface.co/Comfy-Org/MOSS-Image
