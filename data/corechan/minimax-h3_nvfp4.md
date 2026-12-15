# corechan/MiniMax-H3_nvfp4

## Resumen

MiniMax-H3_nvfp4 es una cuantizacion en formato NVFP4 (FP4 de NVIDIA) del modelo MiniMax-H3, desarrollado originalmente por MiniMax. El repositorio lo publica el usuario corechan como trabajo derivado, con el objetivo de reducir la huella de memoria del modelo manteniendo la calidad original tanto como sea posible. La cuantizacion se aplica a las capas lineales y se distribuye en la libreria diffusers.

El modelo original MiniMax-H3 es un sistema multimodal orientado a generacion de texto y generacion de video a partir de texto (text-to-video), segun las etiquetas del repositorio. Esta version cuantizada ocupa 39,8 GB en el repositorio y esta pensada para despliegues con GPU NVIDIA que soporten FP4.

La relevancia de esta ficha radica en que la licencia del modelo impone restricciones muy severas: excluye explicitamente Estados Unidos, la Union Europea, el Reino Unido y Corea del Sur, y limita el uso comercial gratuito a entidades con ingresos anuales inferiores a 20 millones de dolares. Para desarrolladores en Espana (UE), el modelo no es utilizable sin autorizacion expresa de MiniMax.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniMax-H3; tags indican text-generation y text-to-video) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (NVIDIA FP4), aplicada a capas lineales; menciona bitsandbytes en tags |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License (license: other) |
| Formato de pesos | no disponible (repo de 39,8 GB, libreria diffusers) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base MiniMax-H3 en la documentacion proporcionada: no se especifica si es un transformer denso, un MoE, un modelo hibrido o si combina modulos de difusion para la parte de video. Los tags del repositorio apuntan a un modelo multimodal con capacidades de generacion de texto y de video a partir de texto, y la libreria declarada es diffusers, lo que sugiere componentes de difusion para la generacion visual.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion tecnica concreta sobre esta version es el proceso de cuantizacion: conversion a NVFP4 de las capas lineales para reducir el consumo de memoria, sin detallar el metodo de calibracion ni la perdida de calidad medida.

## Capacidades

- Generacion de texto, segun el pipeline declarado (text-generation).
- Generacion de video a partir de texto (text-to-video, video-generation), segun los tags del repositorio.
- Cuantizacion NVFP4 para reducir el uso de memoria en inferencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de video a partir de texto en entornos de investigacion: el modelo puede producir clips de video a partir de descripciones textuales, util para prototipado creativo y estudios de generacion visual, siempre que el uso se realice fuera de las regiones excluidas por la licencia.
- Prototipado de pipelines multimodales con diffusers: al estar empaquetado en la libreria diffusers, se puede integrar en flujos de trabajo existentes de generacion de imagen y video para experimentar con la cuantizacion NVFP4.
- Evaluacion de tecnicas de cuantizacion FP4: este repositorio sirve como caso de estudio para medir el impacto de NVFP4 en la calidad de un modelo generativo grande, comparando con el modelo base MiniMax-H3.
- Despliegue en GPU NVIDIA con soporte FP4: entornos con hardware Blackwell o compatible pueden aprovechar la reduccion de memoria para servir el modelo con menor huella de VRAM que la version original.
- Investigacion academica sobre generacion de video: grupos de investigacion en regiones no excluidas pueden usar el modelo para estudios comparativos de generacion text-to-video.
- Generacion de texto asistida en aplicaciones internas: si el modelo base mantiene capacidades de text-generation, puede emplearse en tareas de generacion textual dentro de entornos con ingresos por debajo del umbral de 20 millones de dolares.
- Nota: para cualquier uso en Espana o la UE, es imprescindible obtener autorizacion expresa de MiniMax, ya que la licencia excluye explicitamente ese territorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 39,8 GB, lo que da una cota inferior aproximada del espacio de almacenamiento de pesos. La VRAM necesaria dependera de la arquitectura y del overhead de activaciones, no documentados.
- GPU recomendadas: no disponible. La cuantizacion NVFP4 requiere hardware NVIDIA con soporte nativo de FP4 (generacion Blackwell) para aprovechar el formato; en GPUs anteriores la compatibilidad dependera de la implementacion.
- Cabe en consumer GPU: no disponible; con 39,8 GB de pesos, no cabe en GPUs de consumo con 24 GB o menos sin tecnicas adicionales de offloading.
- Opciones de despliegue: diffusers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| corechan/MiniMax-H3_nvfp4 | no disponible | no disponible | MiniMax H3 Community License (excluye UE, EE. UU., Reino Unido y Corea del Sur) | Hugging Face, repo de 39,8 GB |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | MiniMax H3 Community License | Hugging Face |
| Alternativas text-to-video de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos alternativos concretos de la misma categoria. La informacion proporcionada solo incluye el modelo base y esta version cuantizada.

## Limitaciones y advertencias

- Restriccion territorial grave: la licencia excluye explicitamente Estados Unidos, la Union Europea, el Reino Unido y Corea del Sur. Cualquier uso, visualizacion o distribucion en Espana requiere autorizacion separada de MiniMax.
- Umbral comercial: el uso comercial gratuito solo se permite a entidades con ingresos anuales inferiores a 20 millones de dolares; por encima, se necesita licencia escrita de MiniMax.
- Prohibicion de mejora cruzada: no se puede usar el modelo ni sus salidas para entrenar, alinear o mejorar otros modelos de IA distintos de MiniMax-H3 o derivados directos.
- Obligacion de atribucion: los productos comerciales deben mostrar credito a MiniMax.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo generativo de video y texto, es esperable que produzca contenido plausible pero incorrecto.
- Sesgos conocidos: no disponible.
- Degradacion por cuantizacion: el autor indica que la cuantizacion busca preservar la calidad "tanto como sea posible", pero no se aportan metricas de la perdida real frente al modelo base.
- El autor del repositorio no esta afiliado a MiniMax y el modelo se ofrece "tal cual"; el usuario es responsable de cumplir la licencia original.
- Idiomas soportados y limitaciones de contexto: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/corechan/MiniMax-H3_nvfp4
- Modelo base MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia (archivo en el repo): https://huggingface.co/corechan/MiniMax-H3_NVFP4/resolve/main/LICENSE
- Acuerdo de licencia comunitaria (referencia indicada en la model card): https://huggingface.co
