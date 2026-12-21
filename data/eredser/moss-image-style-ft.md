# eredser/moss-image-style-ft

## Resumen

MOSS-Image-Base style fine-tune (amateur photo) es un ajuste fino completo del modelo de difusion DiT MOSS-Image-Base, desarrollado por el usuario eredser sobre el modelo base de OpenMOSS-Team. El modelo se especializa en la generacion de imagenes de estilo fotografico amateur, partiendo de una arquitectura de transformer de difusion (DiT) en la que se congelan el codificador de texto y el VAE durante el entrenamiento.

El ajuste se realizo con DiffSynth-Studio durante una epoca sobre 11.264 filas de captions, con una tasa de aprendizaje de 1e-5 y resolucion de 1 megapixel con agrupacion por aspect ratio (aspect bucketing). El repositorio ocupa 155,8 GB e incluye checkpoints en bf16 del DiT, con las mismas claves que el transformer del modelo base, lo que permite su carga directa en ComfyUI.

Su relevancia radica en que demuestra un flujo de trabajo reproducible de ajuste completo de un modelo DiT de generacion de imagenes con licencia Apache 2.0, ofreciendo ademas una variante cuantizada a INT8 (ConvRot) compatible con el ecosistema Comfy-Org. El modelo esta pensado para su uso con el flujo de trabajo de Comfy-Org MOSS-Image Base, que emplea el codificador de texto Qwen3.5 y el VAE de FLUX.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (transformer de difusion) con codificador de texto Qwen3.5 y VAE FLUX.2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, INT8 ConvRot |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del DiT de MOSS-Image-Base, un transformer de difusion para generacion de imagenes texto-a-imagen. Durante el entrenamiento se mantuvieron congelados tanto el codificador de texto (Qwen3.5) como el VAE (FLUX.2), actualizando unicamente los pesos del DiT. El proceso se llevo a cabo con DiffSynth-Studio, una epoca sobre 11.264 filas de captions, tasa de aprendizaje de 1e-5 y resolucion de 1 MP con aspect bucketing para preservar distintas relaciones de aspecto.

El objetivo del ajuste es trasladar el estilo del modelo base hacia imagenes con apariencia de fotografia amateur. Se publican dos variantes de pesos: checkpoints en bf16 con las mismas claves que el directorio `transformer/` del modelo base (cargables directamente en ComfyUI) y checkpoints cuantizados a INT8 mediante ConvRot, con el mismo layout que `moss_image_base_int8_convrot` de Comfy-Org. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen con estilo fotografico amateur.
- Ajuste de estilo sobre el modelo base MOSS-Image-Base, manteniendo la arquitectura DiT original.
- Compatibilidad directa con ComfyUI mediante los checkpoints bf16 (mismas claves que el transformer base).
- Variante cuantizada INT8 ConvRot para despliegue con menor huella de memoria, compatible con el layout de Comfy-Org MOSS-Image.
- Integracion con el flujo de trabajo Comfy-Org MOSS-Image Base (codificador de texto Qwen3.5, VAE FLUX.2).
- Soporte de resolucion de 1 MP con aspect bucketing (multiples relaciones de aspecto).
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues especificas.

## Casos de uso

- Generacion de imagenes con estetica de fotografia amateur: el modelo produce imagenes con apariencia de foto casual o domestica, adecuado para proyectos creativos, mockups o redes sociales que requieran un look menos pulido que el de modelos fotograficos profesionales.
- Prototipado rapido de conceptos visuales: al cargarse directamente en ComfyUI con los checkpoints bf16, permite iterar prompts y estilos en un flujo de trabajo estandar sin conversiones adicionales.
- Despliegue en entornos con VRAM limitada: la variante INT8 ConvRot reduce el consumo de memoria respecto a bf16, facilitando la inferencia en GPUs de gama media o consumer.
- Investigacion sobre ajuste fino de DiT: el repositorio sirve como referencia reproducible de un full fine-tune con DiffSynth-Studio, incluyendo hiperparametros (1 epoca, 11.264 filas, lr 1e-5, 1 MP) y estructura de checkpoints.
- Integracion en pipelines de generacion de imagenes con Comfy-Org: al compartir layout con `moss_image_base_int8_convrot`, puede sustituir al modelo base en flujos existentes sin reconfigurar el grafo.
- Experimentacion con estilos fotograficos personalizados: la metodologia documentada (congelar text encoder y VAE, entrenar solo el DiT) sirve de plantilla para ajustar el modelo a otros estilos o dominios con datasets de captions propios.
- Generacion de variaciones de aspecto multiple: el aspect bucketing a 1 MP permite producir imagenes en distintas proporciones (cuadrado, vertical, horizontal) dentro del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 155,8 GB, lo que sugiere checkpoints de gran tamano; la variante INT8 ConvRot reduce la huella respecto a bf16.
- GPU recomendadas: no disponible. Por el tamano del modelo y la naturaleza DiT de 1 MP, se requiere una GPU con suficiente VRAM para cargar el transformer; no se especifican modelos concretos.
- Cabe en consumer GPU: no confirmado. La variante INT8 podria facilitar el despliegue en GPUs consumer de gama alta, pero no hay datos de VRAM minima publicados.
- Opciones de despliegue: ComfyUI (carga directa de los checkpoints bf16), flujo de trabajo Comfy-Org MOSS-Image Base, y variante INT8 ConvRot compatible con el layout de Comfy-Org. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusion de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eredser/moss-image-style-ft | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas, 2 likes) |
| OpenMOSS-Team/MOSS-Image-Base | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo base) |
| Comfy-Org/MOSS-Image (int8_convrot) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face / Comfy-Org |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un ajuste de estilo sobre un modelo base, hereda los sesgos del modelo base y del dataset de captions utilizado.
- Riesgo de alucinacion: aplicable a la generacion de imagenes (artefactos, composiciones irreales); no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el codificador de texto es Qwen3.5, pero no se documenta el soporte multilingue efectivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias del modelo base (OpenMOSS-Team/MOSS-Image-Base), del codificador Qwen3.5 y del VAE FLUX.2, que pueden imponer condiciones adicionales.
- Caveats para produccion: el modelo tiene 0 descargas y 2 likes, sin validacion comunitaria; no hay benchmarks publicados; el repositorio de 155,8 GB implica requisitos de almacenamiento y ancho de banda considerables; la dependencia de un flujo de trabajo especifico (Comfy-Org MOSS-Image Base) limita la portabilidad fuera de ComfyUI.

## Enlaces

- Hugging Face: https://huggingface.co/eredser/moss-image-style-ft
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Referencia de cuantizacion Comfy-Org: https://huggingface.co/Comfy-Org/MOSS-Image (mencionado en la model card)
- DiffSynth-Studio: no se proporciona enlace en la informacion disponible.
