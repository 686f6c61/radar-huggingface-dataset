# houyuanchen/MT-Forcing

## Resumen
MT-Forcing es un editor de imagenes multi-turno desarrollado por houyuanchen (investigador individual) que aborda el problema de la deriva acumulativa en edicion iterativa de imagenes. A diferencia de los editores convencionales, que degradan la calidad tras pocas rondas de edicion, MT-Forcing se entrena sobre secuencias de sus propias salidas, de modo que aprende a preservar las ediciones anteriores y los detalles fuera de la region solicitada. El modelo se construye sobre la arquitectura SenseNova U1.5 8B MoT (Mixture of Transformers), con aproximadamente 17.530 millones de parametros totales en formato safetensors.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en BF16 (35,07 GB por checkpoint) y una variante empaquetada para ComfyUI. Incluye ademas un componente auxiliar, MT-Forcing-Prompt-Enhancer, basado en Qwen3_5, que expande instrucciones cortas en prompts de edicion detallados en ingles. Es relevante para desarrolladores que necesitan pipelines de edicion iterativa de imagen con consistencia entre rondas, algo que los modelos de edicion de un solo paso no garantizan.

La ficha se basa exclusivamente en la model card publicada y en los metadatos de Hugging Face; no se han publicado resultados cuantitativos de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseNova U1.5 8B MoT (Mixture of Transformers); modelo de difusion para edicion imagen-a-imagen |
| Parametros totales | 17.532.854.464 (~17,53 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en los checkpoints publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (el prompt enhancer genera prompts en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y variante ComfyUI) |

## Arquitectura y entrenamiento
MT-Forcing aplica su metodo de entrenamiento sobre SenseNova U1.5 8B MoT, una arquitectura de tipo Mixture of Transformers orientada a edicion de imagenes. El pipeline declarado es image-to-image y la libreria de referencia es diffusers, con soporte adicional para ComfyUI. El modelo base cuenta con unos 17,53 mil millones de parametros, y el repo aloja checkpoints en BF16 de aproximadamente 35 GB cada uno.

La innovacion central es el esquema de entrenamiento sobre secuencias de salidas propias. En cada turno, un modelo profesor aplica todas las instrucciones acumuladas hasta ese momento sobre la imagen original en una sola pasada, generando una referencia de calidad visual. El modelo estudiante tambien aprende de secuencias de edicion de referencia para conservar los cambios previos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades
- Edicion de imagenes multi-turno: aplica instrucciones sucesivas sobre una misma imagen manteniendo coherencia entre rondas.
- Preservacion de ediciones previas: el entrenamiento sobre secuencias propias reduce la perdida o alteracion de cambios anteriores.
- Preservacion de regiones no editadas: limita modificaciones fuera del area solicitada.
- Edicion guiada por imagen de entrada (image-to-image) con instrucciones en lenguaje natural.
- Expansion de prompts mediante MT-Forcing-Prompt-Enhancer, que convierte instrucciones cortas en descripciones detalladas en ingles.
- Soporte de orbitas de camara: el prompt enhancer contempla cambios de punto de vista manteniendo la escena estatica.
- Integracion con ComfyUI mediante checkpoint dedicado.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento explicito.

## Casos de uso
- Edicion iterativa de producto: un disenador ajusta color, texturas y detalles de un articulo en varias rondas sucesivas sin reiniciar el proceso, aprovechando la preservacion de ediciones previas.
- Retoque fotografico por pasos: aplicar cambios graduales (iluminacion, eliminacion de objetos, ajuste de fondo) manteniendo intactas las zonas no solicitadas.
- Prototipado de variaciones de diseno grafico: generar y refinar variantes de una imagen base con instrucciones encadenadas para explorar alternativas.
- Previsualizacion de cambios de perspectiva: usar el soporte de orbitas de camara para simular nuevos angulos de un objeto o escena estatica.
- Automatizacion en ComfyUI: integrar el checkpoint en flujos de trabajo de nodos para pipelines de edicion por lotes con varias rondas.
- Generacion de material para marketing: refinar imagenes de campana turno a turno con el prompt enhancer para obtener instrucciones precisas y consistentes.
- Investigacion en edicion de imagenes: reproducir el metodo MT-Forcing sobre el checkpoint publicado para experimentar con entrenamiento sobre salidas propias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: los checkpoints BF16 ocupan aproximadamente 35 GB, por lo que la inferencia requiere GPUs con al menos 40 GB de memoria para cargar el modelo completo sin cuantizar.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs profesionales con 48 GB o mas.
- GPU de consumo: no se garantiza su viabilidad en tarjetas de 24 GB (RTX 4090) con pesos BF16; no se documentan variantes cuantizadas que reduzcan el requisito.
- Despliegue: inferencia en Python 3.11.13 con CUDA (repositorio de inferencia oficial), diffusers y ComfyUI mediante el checkpoint especifico.
- El prompt enhancer (Qwen3_5) se ejecuta con transformers en bfloat16 sobre `cuda:0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de edicion de imagenes ni datos de rendimiento que permitan establecer una comparativa fundamentada.

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos; al ser un modelo de edicion de imagenes, puede heredar sesgos del dataset de entrenamiento del modelo base SenseNova U1.5.
- Riesgo de alucinacion visual: pueden introducirse detalles inexistentes en la imagen, especialmente en ediciones complejas o instrucciones ambiguas.
- Deriva residual: aunque el metodo esta disenado para reducirla, no se garantiza consistencia perfecta en secuencias muy largas de ediciones.
- Idiomas: no se especifican idiomas soportados; el prompt enhancer genera instrucciones en ingles, por lo que se recomienda operar en ese idioma.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base SenseNova U1.5 y del tokenizer extendido empleados.
- Requisitos de hardware elevados: los pesos BF16 de ~35 GB limitan el despliegue a GPUs de gama alta.
- Repositorio de gran tamano (229,8 GB), lo que implica descargas largas y necesidad de espacio en disco.
- Proyecto de autor individual con pocas descargas (832) y likes (4); madurez y soporte limitados.
- La fecha de publicacion del paper (arXiv 2610.25404) y del modelo (octubre de 2026) debe verificarse en la fuente original.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/houyuanchen/MT-Forcing
- Pesos (v0.1 BF16): https://huggingface.co/houyuanchen/MT-Forcing/resolve/main/model-v0.1.safetensors
- Checkpoint ComfyUI: https://huggingface.co/houyuanchen/MT-Forcing/resolve/main/SenseNova-U1.5-8B-MoT-MT-Forcing-BF16-v0.1-ComfyUI.safetensors
- Checkpoint Python anterior: https://huggingface.co/houyuanchen/MT-Forcing/resolve/main/model.safetensors
- Prompt enhancer: https://huggingface.co/houyuanchen/MT-Forcing/tree/main/MT-Forcing-Prompt-Enhancer
- Paper: https://arxiv.org/abs/2610.25404
- Repositorio GitHub: https://github.com/houyuanchen111/MT-Forcing
- Galeria del proyecto: https://houyuanchen111.github.io/mt-forcing.github.io/
- Guia de inferencia: https://github.com/houyuanchen111/MT-Forcing/blob/main/docs/INFERENCE.md
