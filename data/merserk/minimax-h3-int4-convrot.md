# Merserk/MiniMax-H3-INT4-ConvRot

## Resumen

MiniMax-H3-INT4-ConvRot es una conversion cuantizada a INT4 del modelo de generacion de video MiniMax-H3 de MiniMaxAI, publicada por el usuario Merserk. El objetivo es reducir los requisitos de memoria del modelo original (BF16) para poder ejecutarlo localmente en ComfyUI, incluso en GPUs de 12 GB de VRAM con tecnicas de offloading. La cuantizacion emplea el metodo ConvRot aplicado a los pesos, y se distribuye en dos variantes funcionales: FL2VA (texto a video y generacion con primer/ultimo fotograma) y Ref2VA (generacion guiada por imagenes, videos y audio de referencia).

El paquete incluye checkpoints de difusion cuantizados, en versiones completa y podada (pruned), junto con un codificador de texto Qwen3-VL 32B tambien cuantizado a INT4. El repositorio ocupa 73,4 GB en total y acumula cerca de 139.000 descargas, lo que indica una adopcion notable entre usuarios de ComfyUI interesados en generacion de video local. La licencia aplicable es la MiniMax H3 Community License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion de video, segun pipeline image-text-to-video) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (metodo ConvRot) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base MiniMax-H3 ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El pipeline declarado es image-text-to-video, lo que indica un modelo generativo de video condicionado por texto e imagen.

La contribucion especifica de esta publicacion es la cuantizacion INT4 mediante ConvRot, una tecnica de rotacion de pesos orientada a reducir el error de cuantizacion en modelos de difusion. Se ofrecen dos checkpoints de difusion por variante funcional: FL2VA (texto a video, primer fotograma, ultimo fotograma o ambos) y Ref2VA (generacion guiada por imagenes, videos y audio de referencia). El codificador de texto asociado es Qwen3-VL 32B, tambien convertido a INT4. El autor advierte que la cuantizacion INT4 puede producir resultados distintos respecto al modelo original en BF16.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video condicionada por primer fotograma, ultimo fotograma o ambos (FL2VA).
- Generacion de video guiada por imagenes, videos y audio de referencia (Ref2VA).
- Codificacion de prompts multimodales mediante el codificador Qwen3-VL 32B en INT4.
- Integracion nativa con ComfyUI 0.30.0 o superior mediante la plantilla Video > MiniMax H3.
- Ejecucion local con offloading de modelo en GPUs de 12 GB de VRAM (checkpoints podados).
- Soporte de audio en el pipeline, segun la inclusion de VAEs oficiales de video y audio de MiniMax H3.

## Casos de uso

- Generacion de video local en equipos de consumo: con los checkpoints podados (11,3 GB) y offloading, el modelo puede ejecutarse en GPUs de 12 GB de VRAM, lo que permite prototipar video generativo sin acceso a infraestructura en la nube.
- Creacion de clips a partir de un primer y ultimo fotograma: la variante FL2VA permite interpolar visualmente entre dos imagenes fijas, util para animar storyboards o transiciones en produccion audiovisual.
- Video guiado por referencias: la variante Ref2VA permite condicionar la generacion con imagenes, videos o audio de referencia, adecuada para mantener consistencia de personaje o estilo entre planos.
- Integracion en flujos de trabajo de ComfyUI: al instalarse como nodos de difusion y codificador de texto, encaja en pipelines existentes de generacion de imagen y video para artistas tecnicos.
- Prototipado de anuncios y contenido para redes: la generacion texto a video permite iterar rapidamente variaciones creativas antes de pasar a produccion con modelos de mayor calidad.
- Investigacion sobre cuantizacion de modelos de difusion: el checkpoint sirve como referencia practica para evaluar el impacto de INT4 ConvRot frente al BF16 original en tareas de generacion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los checkpoints podados (11,3 GB) estan pensados para GPUs de 12 GB de VRAM con offloading; los checkpoints completos (17,9 GB) requieren mas memoria o un mayor grado de offloading.
- El codificador de texto Qwen3-VL 32B en INT4 ocupa 15,0 GB, por lo que su ejecucion simultanea exige offloading o VRAM adicional.
- RAM del sistema: el autor recomienda 32 GB o mas cuando se usa offloading en GPUs de 12 GB.
- Almacenamiento: se recomienda SSD NVMe rapido para el offloading; el repositorio completo ocupa 73,4 GB.
- GPUs recomendadas: no se especifican modelos concretos; el requisito minimo indicado es una GPU de 12 GB con offloading.
- Despliegue: ComfyUI 0.30.0 o superior, con los archivos ubicados en `ComfyUI/models/diffusion_models/`, `ComfyUI/models/text_encoders/` y `ComfyUI/models/vae/`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-INT4-ConvRot (este) | no disponible | no disponible | no disponible | MiniMax H3 Community License | Hugging Face, ComfyUI |
| MiniMaxAI/MiniMax-H3 (BF16 original) | no disponible | no disponible | no disponible | MiniMax H3 Community License | Hugging Face |
| Alternativas de generacion de video locales | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al modelo base MiniMax-H3 en BF16: esta version reduce el tamano de los checkpoints a 11,3 GB (podados) y 17,9 GB (completos) mediante INT4 ConvRot, a cambio de posibles diferencias de calidad respecto al original. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 puede degradar la calidad o alterar los resultados respecto al modelo BF16 original.
- Los checkpoints podados sacrifican capacidad del modelo a cambio de menor consumo de memoria; no equivalen al checkpoint completo.
- La licencia MiniMax H3 Community License impone restricciones que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva estandar.
- Se trata de conversiones comunitarias, no oficiales de MiniMaxAI, por lo que no hay garantia de soporte ni de compatibilidad futura.
- El uso en GPUs de 12 GB depende de offloading, con impacto en la latencia y necesidad de RAM y SSD rapido.
- No hay informacion disponible sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo.
- Requiere ComfyUI 0.30.0 o superior y los VAEs oficiales de video y audio de MiniMax H3, que no se incluyen en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Merserk/MiniMax-H3-INT4-ConvRot
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Guia de ComfyUI: https://docs.comfy.org/tutorials/video/minimax/minimax-h3
- Pagina en Civitai: https://civitai.com/models/2830162/minimax-h3-int4-convrot-or-12gb-vram
