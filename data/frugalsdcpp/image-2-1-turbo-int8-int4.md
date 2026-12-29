# FrugalSDCPP/Image-2.1-Turbo-INT8-INT4

## Resumen

Image-2.1-Turbo-INT8-INT4 es una cuantización no oficial del modelo de difusión Qwen/Qwen-Image-2.1-Turbo, publicada por el usuario FrugalSDCPP para su uso con la herramienta stable-diffusion.cpp (FrugalSDCPP). El modelo base es un transformador de difusión texto-a-imagen de Qwen que permite generación de imágenes, edición guiada por texto y composición de dos imágenes en una, con un modo rápido de 8 pasos.

La relevancia de esta ficha radica en que reduce drásticamente los requisitos de memoria del original (14,23 GB en bf16) hasta 3,67 GB en int4, lo que permite ejecutar generación y edición de imágenes en tarjetas gráficas con 2-8 GB de VRAM o en equipos con poca memoria RAM. Los pesos se derivan directamente de los originales en bf16, no de copias ya comprimidas (fp8 u otras).

El formato es compatible con el layout `comfy_quant` de ComfyUI (convrot), aunque el autor solo lo ha verificado en FrugalSDCPP. La licencia es Qwen Research, restringida a investigación y evaluación, sin uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (texto-a-imagen) basado en el modelo base Qwen/Qwen-Image-2.1-Turbo; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible (resolucion de salida hasta 2048x2048) |
| Tipos de cuantizacion | int4 (archivo publicado: `image_2.1_turbo_fsdcpp_int4.safetensors`) y, segun el autor, int8 y mixta fabricables desde bf16 con FrugalSDCPP |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License Agreement (solo investigacion y evaluacion, sin uso comercial) |
| Formato de pesos | safetensors (layout `comfy_quant` / convrot), compatible con stable-diffusion.cpp de FrugalSDCPP |

## Arquitectura y entrenamiento

El repositorio no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Se sabe que Qwen/Qwen-Image-2.1-Turbo es un modelo de difusion texto-a-imagen del proyecto Qwen, con un modo turbo de 8 pasos de inferencia, CFG 1, sampler euler y resolución máxima de 2048x2048. El repositorio publica pesos cuantizados a int4 derivados directamente de los pesos originales en bf16 (14,23 GB), no de copias intermedias fp8 u otras ya comprimidas. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas específicas más allá de la cuantización.

La cuantización int4 reduce el tamaño del archivo a 3,67 GB, lo que permite ejecutar el modelo en GPUs de 2-8 GB. El autor advierte de un defecto conocido: a corta distancia se observa un patrón de cuadrícula fino en musgo y pelaje, no visible al tamaño normal. El repositorio indica que el modelo requiere un text encoder de FrugalSDCPP (qwen3vl_8b_fsdcpp_int4 o int8) y un VAE específico (qwen_image_2.1_vae_bf16.safetensors, 0,68 GB); el VAE de la versión anterior de Qwen-Image no es compatible.

## Capacidades

- Generación de texto a imagen con hasta 2048x2048 de resolución.
- Modo turbo de 8 pasos (CFG 1, sampler euler).
- Edición de imágenes mediante instrucciones en texto (edición guiada por palabras).
- Composición de dos imágenes en una sola.
- Generación de imágenes con fondo transparente.
- Compatible con el layout `comfy_quant` (convrot) de ComfyUI, aunque solo verificado en FrugalSDCPP.
- No se han documentado capacidades de tool calling, agentes, visión de entrada ni audio en la información proporcionada.

## Casos de uso

- Generación de imágenes en equipos con poca VRAM: el archivo int4 de 3,67 GB permite ejecutar el modelo en GPUs de 2-8 GB (por ejemplo, GT 1030 de 2 GB o RTX 5060 de 8 GB), algo inviable con los 14,23 GB del bf16 original. El autor reporta 11 segundos para una imagen de 512x512 (incluyendo carga del modelo) en una RTX 5060 de 8 GB.
- Edicion de imagenes en produccion de contenidos: el modelo permite modificar imágenes existentes mediante instrucciones de texto; el autor reporta 16 segundos para editar una imagen de 1024x1024 en una RTX 5060. Adecuado para flujos de trabajo de edición rápida en prototipos.
- Composicion de dos imagenes: útil para combinar escenas o personajes; el autor reporta 23 segundos para unir dos imágenes de 1024x1024 en una RTX 5060.
- Generacion de imagenes con fondo transparente: aplicable a creación de assets, stickers o elementos gráficos que requieren transparencia.
- Investigación y evaluación académica: la licencia Qwen Research permite uso exclusivamente para investigación y evaluación, por lo que el modelo encaja en entornos de estudio de modelos de difusión cuantizados.
- Prototipado de pipelines de generación de imágenes en stable-diffusion.cpp: el repositorio está diseñado para la herramienta FrugalSDCPP (Windows/Linux, versión 0.3.0 o superior), lo que facilita pruebas locales de inferencia con modelos de difusión cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni métricas de calidad de imagen) en la información disponible. Solo se ofrecen tiempos de inferencia del autor:

| Equipo | Tarea | Tiempo |
|---|---|---|
| GeForce RTX 5060 8 GB, Core i3-12100F, 64 GB RAM | 512x512, con carga del modelo | 11 s |
| GeForce RTX 5060 8 GB, Core i3-12100F, 64 GB RAM | 1024x1024, modelo ya cargado | 11 s |
| GeForce RTX 5060 8 GB, Core i3-12100F, 64 GB RAM | Edición de una imagen, 1024x1024 | 16 s |
| GeForce RTX 5060 8 GB, Core i3-12100F, 64 GB RAM | Dos imágenes en una, 1024x1024 | 23 s |
| GeForce GT 1030 2 GB, Core i3-12100F, 64 GB RAM | 512x512, con carga del modelo | 141 s |

## Requisitos de hardware

- VRAM estimada: el archivo int4 ocupa 3,67 GB; el autor lo recomienda para tarjetas gráficas con 2-8 GB de memoria o equipos con poca RAM.
- GPU recomendadas: GeForce RTX 5060 de 8 GB (tiempos reportados de 11 s para 512x512 y 1024x1024); GeForce GT 1030 de 2 GB (141 s para 512x512, incluyendo carga del modelo). No se han reportado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 2-8 GB como GT 1030 y RTX 5060.
- Opciones de despliegue: stable-diffusion.cpp mediante la herramienta FrugalSDCPP (Windows/Linux, versión 0.3.0 o superior); compatible con el layout `comfy_quant` de ComfyUI, aunque solo verificado en FrugalSDCPP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los tiempos del autor indican 11 s por imagen de 512x512 con carga incluida y 11 s por imagen de 1024x1024 con el modelo ya cargado en una RTX 5060 de 8 GB. No se proporciona throughput (imágenes por segundo) más allá de estos datos.

## Comparativa con modelos similares

| Modelo | Formato / tamaño | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Image-2.1-Turbo-INT8-INT4 (este) | int4, 3,67 GB | hasta 2048x2048 | Qwen Research (solo investigación) | Hugging Face, no oficial |
| Qwen/Qwen-Image-2.1-Turbo (bf16 original) | bf16, 14,23 GB | hasta 2048x2048 | Qwen Research (según el repositorio) | Hugging Face, oficial |
| Qwen-Image (versión anterior) | no disponible | no disponible | no disponible | Hugging Face; VAE no compatible con este modelo |

No se dispone de datos comparativos de rendimiento (benchmarks de calidad de imagen) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research: solo permite uso no comercial (investigación o evaluación); para uso comercial es necesario solicitar una licencia separada a los autores. Al redistribuir el archivo deben incluirse `LICENSE` y `NOTICE`.
- Cuantización no oficial: el repositorio no es una publicación oficial de los autores del modelo base y no está respaldado por ellos. Los pesos han sido modificados (bf16 a int4).
- Defecto conocido: en int4, a corta distancia se aprecia un patrón de cuadrícula fino en musgo y pelaje, no visible al tamaño normal. Los detalles pequeños pueden diferir del original.
- Compatibilidad limitada: el layout `comfy_quant` (convrot) solo se ha verificado en FrugalSDCPP; no se garantiza su funcionamiento en otras herramientas.
- Dependencias específicas: requiere un text encoder de FrugalSDCPP (qwen3vl_8b_fsdcpp_int4 o int8) y el VAE qwen_image_2.1_vae_bf16.safetensors; el VAE de la versión anterior de Qwen-Image no es compatible.
- Repositorio en construcción: en el momento de la consulta, la model card indica que los archivos se estaban subiendo y que int8 e int4 aparecerían progresivamente en "Files and versions"; el tamaño del repo figura como 0.0 GB.
- Sesgos y riesgo de alucinación: no se dispone de información sobre sesgos del modelo base ni sobre evaluación de alucinación visual.
- Idiomas soportados: no disponible; no se documenta el soporte multilingüe de las instrucciones de texto.
- Garantía: el archivo se proporciona "tal cual", sin garantía de ningún tipo, con las limitaciones de responsabilidad de la licencia aplicables también a los autores originales.

## Enlaces

- Hugging Face: https://huggingface.co/FrugalSDCPP/Image-2.1-Turbo-INT8-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Pesos bf16 originales (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/tree/main/diffusion_models
- VAE: https://huggingface.co/Comfy-Org/Qwen-Image-2.1/tree/main/vae
- Text encoders de FrugalSDCPP: https://huggingface.co/FrugalSDCPP/Text-Encoders-INT8-INT4
- Herramienta FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
- Licencia: https://huggingface.co/FrugalSDCPP/Image-2.1-Turbo-INT8-INT4/blob/main/LICENSE
