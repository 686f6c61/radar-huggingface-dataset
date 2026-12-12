# cortex-ai-nova/Polar-Bear-N1

## Resumen

Polar-Bear-N1 es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-E4B-it, desarrollado por el usuario cortex-ai-nova y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en una tarea muy concreta: recibir una fotografía de un animal o de una figurita de animal y responder en ruso identificando la especie y aportando tres datos curiosos sobre ella. Se trata, por tanto, de un modelo de nicho orientado a visión y generación de texto breve en ruso, no de un modelo de propósito general.

El modelo base, Gemma 4 E4B IT, es un modelo multimodal de Google con aproximadamente 8.000 millones de parámetros (7.996.156.490 según los pesos en safetensors), lo que sitúa a Polar-Bear-N1 en la categoría de modelos de tamaño medio aptos para inferencia en GPU de consumo con cuantización. El repositorio ocupa 16 GB y los pesos se distribuyen en formato safetensors.

La relevancia de esta ficha es limitada fuera de su nicho: se publicó en diciembre de 2026, no acumula descargas ni valoraciones y su model card está redactada íntegramente en ruso. Resulta útil como ejemplo de especialización mediante fine-tuning sobre un modelo base multimodal y como caso de estudio de adaptación a una tarea y un idioma concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de google/gemma-4-E4B-it); detalles exactos no disponibles |
| Parametros totales | 7.996.156.490 (aprox. 8.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | ruso (idioma de la tarea de fine-tuning); el resto de idiomas del modelo base no se detalla |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Polar-Bear-N1 es un fine-tuning del modelo google/gemma-4-E4B-it, por lo que conserva la arquitectura del modelo base: un transformer multimodal con codificador de visión y unos 8.000 millones de parámetros. La información disponible no detalla la arquitectura interna exacta de Gemma 4 E4B IT (número de capas, dimensión oculta, mecanismo de atención ni longitud de contexto), por lo que esos datos se marcan como no disponibles.

En cuanto a los datos de entrenamiento, la model card describe la composición del conjunto de datos de ajuste fino: fotografías de animales procedentes de iNaturalist (con licencias CC0, CC-BY y CC-BY-SA, con atribución en credits.jsonl), Oxford-IIIT Pet, Cipher-AI/Animal-Caption y Rapidata/Other-Animals-10 (GPL-2.0); imágenes de figuritas generadas con stabilityai/sdxl-turbo y fotografías personales del autor; y textos de datos curiosos redactados a partir de artículos de Wikipedia (CC BY-SA 4.0) y reescritos por una modelo. No se especifica el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La herramienta citada en las etiquetas (unsloth) sugiere el uso de fine-tuning eficiente en parámetros, aunque no se confirma en el texto.

## Capacidades

- Identificación de animales a partir de una imagen y generación de tres datos curiosos sobre la especie, en ruso.
- Reconocimiento de figuritas de animales (no solo fotografías de animales reales), gracias a los datos sintéticos y personales incluidos en el entrenamiento.
- Capacidades multimodales heredadas del modelo base Gemma 4 E4B IT (visión y texto), aunque el ajuste fino las especializa en la tarea descrita.
- Generación de texto en ruso como idioma principal de respuesta.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento (etiquetas think) específicas para este modelo.
- El resto de capacidades del modelo base (código, matemáticas, agentes) no se detallan ni se garantizan tras el ajuste fino.

## Casos de uso

- Identificación de fauna en aplicaciones educativas: el modelo puede recibir la foto de un animal y devolver su nombre y tres datos curiosos en ruso, lo que lo hace adecuado para apps de aprendizaje infantil o de divulgación naturalista en ruso.
- Catalogación de figuritas de animales: útil en inventarios de colecciones o tiendas de figuritas, donde basta una foto para etiquetar la pieza y obtener una descripción breve.
- Asistente de museos o exposiciones de historia natural: integrado en un quiosco interactivo, permite al visitante fotografiar una pieza y recibir información en ruso.
- Generación de contenido para redes sociales: creación rápida de pies de foto con datos curiosos sobre animales a partir de imágenes, en ruso.
- Accesibilidad: descripción de imágenes de animales para personas con discapacidad visual, con respuestas breves y estructuradas en ruso.
- Prototipado de pipelines de visión-lenguaje: sirve como ejemplo de fine-tuning de un modelo multimodal de 8.000 millones de parámetros para una tarea acotada, útil para experimentar con despliegue y cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de aproximadamente 8.000 millones de parámetros, se necesitan del orden de 16 GB en precisión FP16/BF16 (el repo ocupa 16 GB). Con cuantización a 8 bits se reduciría a unos 8-9 GB y a 4 bits a unos 4-5 GB, aunque no se publican variantes cuantizadas.
- GPU recomendadas: A100 o H100 para despliegue en producción con FP16; RTX 4090 (24 GB) para inferencia en FP16 en una sola GPU.
- GPU de consumo: cabe en RTX 4090 en FP16; en tarjetas de 8-12 GB requeriría cuantización, que no está publicada en el repo.
- Opciones de despliegue: vLLM, TGI o transformers para safetensors; llama.cpp u Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Polar-Bear-N1 | ~8.000 M | no disponible | Apache 2.0 | Hugging Face (repo propio) |
| google/gemma-4-E4B-it (base) | ~8.000 M | no disponible | licencia de Gemma (no confirmada en la informacion) | Hugging Face |
| Modelos de visión-lenguaje de ~8.000 M de propósito general | ~7.000-9.000 M | variable | variable | Hugging Face |

La comparación con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia fiable es el modelo base, del que Polar-Bear-N1 hereda tamaño y arquitectura pero al que especializa en una tarea y un idioma.

## Limitaciones y advertencias

- Modelo de nicho: solo se ha ajustado para identificar animales y figuritas y responder en ruso; su rendimiento fuera de esa tarea no está documentado y probablemente sea inferior al del modelo base.
- Riesgo de alucinación: los datos curiosos se generan a partir de textos reescritos por un modelo, por lo que pueden contener imprecisiones factuales.
- Sesgo de dominio: el conjunto de datos mezcla fuentes con licencias distintas (CC0, CC-BY, CC-BY-SA, GPL-2.0) y fotografías personales del autor, lo que puede introducir sesgos de cobertura de especies y de estilo de imagen.
- Limitaciones de idioma: la model card está en ruso y la tarea se define en ruso; no se garantiza un buen comportamiento en castellano u otros idiomas.
- Restricciones de licencia: aunque el repo declara Apache 2.0, el modelo base Gemma tiene sus propios términos de uso que conviene verificar antes de un uso comercial; además, parte de los datos de entrenamiento son GPL-2.0, lo que puede afectar a la redistribución.
- Sin datos de benchmarks, descargas ni valoraciones: no hay evidencia pública de calidad más allá de la descripción del autor.
- Contexto y cuantizaciones no documentados: dificulta planificar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/Polar-Bear-N1
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset iNaturalist: https://www.inaturalist.org
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Dataset Cipher-AI/Animal-Caption: https://huggingface.co/datasets/Cipher-AI/Animal-Caption
- Dataset Rapidata/Other-Animals-10: https://huggingface.co/datasets/Rapidata/Other-Animals-10
- Modelo de generación de imágenes stabilityai/sdxl-turbo: https://huggingface.co/stabilityai/sdxl-turbo
