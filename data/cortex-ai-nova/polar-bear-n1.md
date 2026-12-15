# cortex-ai-nova/Polar-Bear-N1

## Resumen

Polar-Bear-N1 es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-E4B-it, publicado por el usuario cortex-ai-nova bajo licencia Apache 2.0. Su propósito es muy específico: dada una fotografía de un animal o de una figurita de animal, el modelo identifica la especie y genera tres datos curiosos sobre ella en ruso. El pipeline declarado en el Hub es `any-to-any`, lo que refleja que acepta entradas de imagen y produce texto.

El modelo cuenta con aproximadamente 7.996 millones de parámetros según los metadatos del Hub y un tamaño de repositorio de 16 GB en formato safetensors. Está entrenado sobre dos conjuntos de datos de imágenes de animales (Cipher-AI/Animal-Caption y Rapidata/Other-Animals-10) complementados con fotografías de iNaturalist, Oxford-IIIT Pet y figuritas generadas con SDXL-Turbo. El modelo base Gemma-4-E4B-it aporta la arquitectura y las capacidades multimodales subyacentes.

Es relevante como ejemplo de especialización vertical de un modelo multimodal abierto: en lugar de un asistente generalista, se ha optimizado para una tarea concreta de clasificación visual y generación de texto en ruso, con una licencia permisiva que facilita su reutilización. El autor ha publicado además una versión posterior, Polar-Bear-N2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivado de google/gemma-4-E4B-it) |
| Parametros totales | 7.996.156.490 (~8.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; el modelo base Gemma admite cuantizacion, pero no se detalla para este fine-tune) |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-E4B-it, un transformer multimodal de aproximadamente 8.000 millones de parámetros que procesa tanto imágenes como texto. El ajuste fino se realizó, según las etiquetas de la model card, con la herramienta Unsloth, lo que sugiere un entrenamiento eficiente en memoria sobre el modelo base.

Los datos de entrenamiento combinan fotografías de animales procedentes de iNaturalist (con licencias CC0, CC-BY y CC-BY-SA, con atribución en `credits.jsonl`), Oxford-IIIT Pet, Cipher-AI/Animal-Caption y Rapidata/Other-Animals-10 (GPL-2.0). Para la categoría de figuritas se emplearon imágenes generadas con stabilityai/sdxl-turbo y fotografías personales del autor. Los textos de los datos curiosos se derivaron de artículos de Wikipedia (CC BY-SA 4.0) y fueron reescritos por un modelo. No se especifica el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Identificación de especies animales a partir de una imagen.
- Generación de tres datos curiosos sobre el animal identificado, en ruso.
- Reconocimiento de figuritas de animales (no solo animales reales).
- Procesamiento multimodal imagen-texto (pipeline `any-to-any`).
- Generación de texto en ruso e inglés.
- Capacidades heredadas del modelo base Gemma-4-E4B-it (razonamiento, código, matemáticas, tool calling, agentes) no están documentadas específicamente para este fine-tune y deben considerarse no garantizadas tras el ajuste.

## Casos de uso

- Aplicación educativa infantil: el modelo recibe la foto de un animal tomada por un niño y devuelve el nombre de la especie y tres curiosidades en ruso, sirviendo como herramienta de aprendizaje interactivo.
- Identificación de fauna en aplicaciones móviles: integrado en una app de campo para naturalistas y excursionistas que fotografían animales y quieren una ficha rápida en ruso.
- Catalogación de colecciones de figuritas: el modelo reconoce figuritas de animales y genera descripciones, útil para inventariar colecciones o crear fichas de producto.
- Generación de contenido para redes sociales o blogs de naturaleza: el modelo produce pies de foto con datos curiosos a partir de imágenes, acelerando la creación de contenido divulgativo en ruso.
- Asistente para zoológicos y museos: consultas rápidas sobre las especies expuestas a partir de fotografías, con respuesta en ruso para visitantes.
- Juguetería o comercio electrónico: generación automática de descripciones de productos basados en figuritas de animales, a partir de la imagen del artículo.
- Prototipado de asistentes multimodales especializados: como referencia para desarrolladores que quieran ver cómo se especializa un modelo multimodal abierto en un dominio concreto con datos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~8.000 millones de parámetros, en precisión completa (fp16/bf16) se requerirían aproximadamente 16 GB de VRAM; en cuantización de 4 bits, del orden de 5-6 GB, aunque el repositorio solo distribuye safetensors.
- GPU recomendadas: no especificadas por el autor. Para el modelo base de este tamaño son habituales A100, H100, L40S o RTX 4090 para fp16; GPUs consumer con 8-12 GB podrían ejecutarlo en cuantización de 4 bits si se convierte a GGUF.
- Cabe en GPU consumer: probablemente sí en cuantización de 4 bits (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no está documentado.
- Opciones de despliegue: no documentadas para este fine-tune. El modelo base Gemma-4-E4B-it es compatible con frameworks como vLLM, TGI, llama.cpp u Ollama, pero no se confirma para este ajuste.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Polar-Bear-N1 | ~8.000 M | no disponible | Apache 2.0 | Identificacion de animales y curiosidades en ruso |
| google/gemma-4-E4B-it | ~8.000 M | no disponible | Gemma (terminos propios) | Asistente multimodal generalista |
| Polar-Bear-N2 | no disponible | no disponible | no disponible | Version posterior del mismo proyecto |

La comparativa con alternativas específicas de clasificación de fauna o generación de fichas de animales no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una tarea muy acotada (animales y figuritas de animales); su rendimiento fuera de ese dominio no está documentado y probablemente sea inferior al del modelo base.
- El idioma principal de salida es el ruso; el inglés figura como idioma soportado, pero no se detalla su calidad.
- Riesgo de alucinación en los datos curiosos generados: al provenir de textos reescritos por un modelo a partir de Wikipedia, pueden contener imprecisiones.
- Los datos de entrenamiento incluyen conjuntos con licencias variadas (GPL-2.0 en Rapidata/Other-Animals-10, CC-BY-SA en iNaturalist y Wikipedia); aunque la licencia del modelo es Apache 2.0, conviene revisar las obligaciones de atribución de los datos subyacentes en usos derivados.
- No hay información sobre sesgos, evaluación de seguridad ni comportamiento en producción.
- El autor ha marcado una versión nueva (Polar-Bear-N2), lo que sugiere que N1 puede considerarse obsoleta.
- No se documentan longitudes de contexto, cuantizaciones soportadas ni requisitos de hardware específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/Polar-Bear-N1
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Versión posterior: https://huggingface.co/cortex-ai-nova/Polar-Bear-N2
- Dataset Cipher-AI/Animal-Caption: https://huggingface.co/datasets/Cipher-AI/Animal-Caption
- Dataset Rapidata/Other-Animals-10: https://huggingface.co/datasets/Rapidata/Other-Animals-10
