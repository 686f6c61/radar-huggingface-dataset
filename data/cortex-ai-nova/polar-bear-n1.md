# cortex-ai-nova/Polar-Bear-N1

## Resumen

Polar-Bear-N1 es un modelo multimodal any-to-any derivado de google/gemma-4-E4B-it mediante fine-tuning, desarrollado por cortex-ai-nova. Su tarea principal es recibir una imagen (foto de un animal o de una figurilla) junto con una instrucción de texto y generar una respuesta en ruso que identifica el animal y proporciona tres datos curiosos sobre él. El modelo combina capacidades de visión y generación de texto en una única arquitectura Gemma4ForConditionalGeneration.

Con aproximadamente 8.000 millones de parámetros en pesos completos (7.996.156.490 según los metadatos del Hub) y un repositorio de unos 16 GB en BF16, el modelo está pensado para inferencia multimodal en aplicaciones de nicho relacionado con animales y figurillas. Se entrenó sobre conjuntos como Cipher-AI/Animal-Caption y Rapidata/Other-Animals-10, y se publica bajo licencia Apache-2.0.

Es relevante ahora porque demuestra el patrón de especialización de modelos fundacionales multimodales mediante fine-tuning ligero con herramientas como Unsloth, aunque el propio autor advierte de que el modelo no ofrece garantías de clasificación y puede alucinar hechos. Existe una versión posterior, cortex-ai-nova/Polar-Bear-N2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (multimodal, visión + texto) |
| Parámetros totales | 7.996.156.490 (~8B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (9 shards), config.json, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-E4B-it, una arquitectura multimodal que combina un codificador visual con un decoder de lenguaje, implementada en la configuración como Gemma4ForConditionalGeneration. No se dispone de detalles sobre el número de capas, dimensión de embeddings ni mecanismo de atención más allá de lo que indica el modelo base, que no se ha detallado en la información disponible.

El proceso de fine-tuning se realizó sobre dos datasets principales: Cipher-AI/Animal-Caption y Rapidata/Other-Animals-10. Para las imágenes de animales se usaron fuentes como iNaturalist (con licencias CC0/CC-BY/CC-BY-SA y créditos en credits.jsonl), Oxford-IIIT Pet y los citados datasets. Las imágenes de figurillas se generaron con stabilityai/sdxl-turbo y fotos personales del autor. Los textos de los hechos curiosos se basaron en artículos de Wikipedia (CC BY-SA 4.0) reescritos por el propio modelo. No se informa de número de tokens de entrenamiento, de si se empleó RLHF/DPO ni de innovaciones técnicas específicas del fine-tuning más allá del uso de Unsloth.

## Capacidades

- Generación de texto multimodal a partir de imagen y prompt de texto.
- Identificación de animales a partir de fotografías o de figurillas.
- Generación de tres datos curiosos sobre el animal identificado, en ruso.
- Capacidad multilingüe limitada a inglés y ruso según los metadatos.
- Soporte any-to-any como pipeline declarado.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión en vídeo, audio ni modo thinking.
- Generación de texto condicionada a un chat template (chat_template.jinja), con posibilidad de variar la formulación y el número de hechos según el prompt y la configuración de generación.

## Casos de uso

- Aplicaciones educativas infantiles en ruso: el modelo puede recibir la foto de un peluche o figurilla y devolver el nombre del animal y tres curiosidades, útil en apps de aprendizaje interactivo.
- Asistentes de tienda o catálogo para juguetería: identificación de figurillas de animales a partir de una foto enviada por el usuario, con generación de texto descriptivo para fichas de producto.
- Chatbots de zoológicos o círculos de naturaleza: dar respuesta rápida a partir de una imagen enviada por el visitante, generando tres datos divulgativos en ruso.
- Clasificación asistida en proyectos de ciencia ciudadana no crítica: como primera aproximación a la identificación de especies en imágenes de iNaturalist, siempre con verificación humana posterior.
- Generación de contenido para redes sociales: a partir de una foto de animal, producir automáticamente una breve descripción con tres hechos curiosos que sirva como borrador de post en ruso.
- Componente de demostración de pipelines multimodales: ejemplo real de fine-tuning de Gemma 4 con Unsloth para desarrollar prototipos any-to-any con objetivos acotados.
- Reconocimiento de marcas o personajes representados como figurillas en fotos de colecciones personales, como apoyo a la catalogación manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor indica explícitamente que la card no incluye métricas, composición de conjunto de test ni detalles del procedimiento de fine-tuning, y recomienda evaluar el modelo manualmente por especie y por tipo de imagen.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con ~8B parámetros en BF16, se requieren del orden de 16 GB de VRAM para cargar los pesos sin cuantizar más el coste del codificador visual y de las activaciones; en cuantizaciones de 8 o 4 bits el requisito baja, pero no consta que el autor publique versiones cuantizadas.
- GPU recomendadas: no disponible. Por tamaño, encajan GPU de gama alta con al menos 16-24 GB de VRAM (por ejemplo, A100 40/80 GB, H100, RTX 4090 de 24 GB). No se han publicado pruebas en hardware concreto.
- Cabe en consumer GPU: previsiblemente en RTX 4090 (24 GB) y GPUs con VRAM comparable en BF16, siempre que el runtime soporte Gemma 4 y su procesador multimodal; no disponible en GPUs por debajo de 12 GB sin cuantización.
- Opciones de despliegue: no se detallan en la model card. El repo contiene 9 shards safetensors, config.json y chat_template.jinja, y la carga se plantea vía un runtime compatible con Gemma 4 multmodal. No se listan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Polar-Bear-N1 | ~8B | no disponible | apache-2.0 | Fine-tune multimodal de Gemma 4 para animales y figurillas en ruso |
| google/gemma-4-E4B-it | no disponible | no disponible | términos de Google (no disponibles en la información) | Modelo base generalista; se debe consultar la licencia de Gemma 4 para uso comercial |
| cortex-ai-nova/Polar-Bear-N2 | no disponible | no disponible | no disponible | Versión posterior del mismo autor, referenciada en new_version |

No se dispone de benchmarks que permitan comparar el rendimiento entre estos modelos con datos cuantitativos.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede confundir especies parecidas, especialmente en imágenes borrosas, parcialmente ocultas o estilizadas.
- Riesgo alto de alucinación de hechos: el propio modelo puede generar datos curiosos incorrectos con tono seguro; se recomienda verificar siempre contra fuentes fiables.
- No está recomendado para identificación científica ni como base única de decisiones veterinarias o sobre manejo de animales peligrosos.
- Idioma limitado a inglés y ruso; en particular, el uso previsto es respondiendo en ruso.
- La salida es generación de texto, no clasificación garantizada: el número de hechos y la formulación dependen del prompt y de los parámetros de muestreo.
- Licencia declarada Apache-2.0 en los metadatos, pero la base google/gemma-4-E4B-it puede tener sus propios términos de uso que deben revisarse antes de un uso comercial.
- Los datasets de origen incluyen imágenes con licencias mixtas (CC0, CC-BY, CC-BY-SA, GPL-2.0 en Rapidata) y textos derivados de Wikipedia bajo CC BY-SA 4.0: hay que respetar la atribución y condiciones de cada fuente.
- No hay métricas publicadas ni detalle del procedimiento de entrenamiento, lo que dificulta reproducir el comportamiento.
- Existe una versión posterior (Polar-Bear-N2) que probablemente sustituye a esta; verificar antes de desplegar como modelo principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/Polar-Bear-N1
- Modelo base: google/gemma-4-E4B-it (referenciado en la model card; no se proporciona URL directa en la información)
- Versión posterior: cortex-ai-nova/Polar-Bear-N2 (referenciada en la model card)
- Datasets referenciados: Cipher-AI/Animal-Caption, Rapidata/Other-Animals-10
- Fuente de imagen para figurillas: stabilityai/sdxl-turbo
- No se proporcionan enlaces a papers, blogs o repos adicionales en la información disponible.
