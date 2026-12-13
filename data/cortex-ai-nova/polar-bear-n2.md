# cortex-ai-nova/Polar-Bear-N2

## Resumen

Polar-Bear-N2 es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-E4B-it, desarrollado por el equipo Everest bajo el sello Cortex-AI. Su propósito es muy concreto: dado un archivo de imagen que muestra un animal real o una figurita de animal, el modelo identifica la especie y genera tres datos curiosos sobre ella, principalmente en ruso. No se trata de un modelo de propósito general, sino de un especialista vertical orientado a la clasificación y descripción de animales en entornos de juguete o coleccionismo.

Técnicamente, el modelo conserva la arquitectura del Gemma 4 E4B instructivo de Google, con aproximadamente 8.000 millones de parámetros totales y pesos en formato safetensors. La versión N2 no modifica los pesos respecto a N1: el cambio consiste en un nuevo system prompt en ruso que se inyecta automáticamente mediante la plantilla de chat cuando el usuario no proporciona un mensaje de sistema propio. Este prompt restringe las respuestas al ruso y al kazajo y delimita la tarea al reconocimiento de animales y sus figuritas.

La relevancia de este modelo es acotada pero clara para nichos como aplicaciones educativas infantiles, catalogación de colecciones de figuritas o asistentes de museo. Su licencia Apache 2.0 y su tamaño moderado lo hacen desplegable en hardware de consumo, aunque su especialización extrema y la falta de benchmarks públicos limitan su adopción fuera de ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en google/gemma-4-E4B-it (vision-language) |
| Parametros totales | 7.996.156.490 (aproximadamente 8.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor menciona la etiqueta unsloth, que sugiere compatibilidad con cuantizaciones de 4 y 8 bits, pero no se detallan) |
| Idiomas soportados | en, ru (la model card restringe la salida a ruso y kazajo mediante system prompt) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo multimodal de la familia Gemma 4 que procesa entradas de imagen y texto. La arquitectura subyacente es un transformer con codificador visual, aunque la model card no detalla la configuración exacta de capas, cabezas de atención ni dimensiones ocultas. El ajuste fino se realizó sobre este modelo base con el framework Unsloth, según la etiqueta presente en el repositorio, lo que suele implicar un entrenamiento LoRA o QLoRA eficiente en memoria, aunque no se especifica el rango ni los hiperparámetros.

Los datos de entrenamiento combinan imágenes de animales reales procedentes de iNaturalist (con licencias CC0, CC-BY y CC-BY-SA, con atribución en credits.jsonl), Oxford-IIIT Pet, los conjuntos Cipher-AI/Animal-Caption y Rapidata/Other-Animals-10 (GPL-2.0), y figuritas generadas con stabilityai/sdxl-turbo junto con fotos personales del autor. Los textos de los tres datos curiosos se basan en artículos de Wikipedia (CC BY-SA 4.0) reescritos por el propio modelo. No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal de la versión N2 es la inyección automática de un system prompt mediante la plantilla de chat, sin reentrenamiento de pesos.

## Capacidades

- Reconocimiento de animales en imágenes: identifica la especie a partir de una foto de un animal real o de una figurita.
- Generación de tres datos curiosos sobre el animal identificado, redactados en ruso.
- Procesamiento multimodal any-to-any: acepta imagen y texto como entrada y produce texto como salida.
- Respuesta restringida por system prompt a ruso y kazajo, con instrucción explícita de ceñirse a la tarea de reconocimiento animal.
- Inyección automática de system prompt mediante chat_template cuando el usuario no define uno propio.
- Soporte de conversación multi-turno heredado del modelo base Gemma 4 E4B-it.
- Capacidades generales del modelo base (razonamiento, código, matemáticas) potencialmente presentes pero no garantizadas tras el ajuste fino especializado.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Aplicación educativa infantil: el modelo puede recibir la foto de un animal o de una figurita y devolver el nombre de la especie junto con tres curiosidades en ruso, lo que encaja en apps de aprendizaje para niños en edad preescolar.
- Catalogación de colecciones de figuritas: un coleccionista fotografía cada pieza y el modelo identifica el animal representado, facilitando la organización y el etiquetado de inventarios.
- Asistente de museo o exposición zoológica: instalado en un tótem interactivo, el visitante muestra una imagen o una figurita y recibe una breve explicación en ruso o kazajo, aprovechando la restricción idiomática del system prompt.
- Generación de contenido para redes sociales: creadores que publican fotos de animales pueden obtener descripciones breves y datos curiosos en ruso de forma automática, reduciendo el tiempo de redacción.
- Material didáctico para escuelas de idiomas: el modelo sirve para practicar ruso o kazajo a partir de estímulos visuales, ya que la respuesta está forzada a esos idiomas y el tema está acotado a animales.
- Prototipado rápido de clasificadores visuales especializados: desarrolladores que necesitan una línea base para una demo de reconocimiento de animales pueden desplegar este modelo con licencia Apache 2.0 y sustituirlo después por un clasificador dedicado.
- Asistente para tiendas de mascotas o jugueterías: atención al cliente que recibe una foto de un producto o animal y necesita una respuesta inmediata en ruso sobre la especie representada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp16 (aproximadamente 16 GB), se necesitan alrededor de 16-18 GB de VRAM; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no en mediciones publicadas.
- GPU recomendadas: A100 (40 GB o 80 GB) o H100 para fp16 sin cuantizar y despliegue concurrente; RTX 4090 (24 GB) para fp16 en una sola GPU; RTX 3090 (24 GB) también válida para fp16.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en fp16; en cuantización de 4 bits puede ejecutarse en GPUs con 8 GB de VRAM, como RTX 3070 o RTX 4060, y potencialmente en equipos con 6 GB si se usa llama.cpp con cuantización agresiva, aunque no hay confirmación del autor.
- Opciones de despliegue: al estar basado en Gemma y etiquetado con unsloth, es compatible con vLLM, TGI, llama.cpp y Ollama, siempre que se conviertan los pesos a los formatos correspondientes (GGUF para llama.cpp y Ollama). No se documentan recetas específicas en la model card.
- Latencia y throughput: no disponibles. Al ser un modelo de 8.000 millones de parámetros, se espera un throughput moderado en GPUs de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Polar-Bear-N2 | ~8.000 M | no disponible | Apache 2.0 | Reconocimiento de animales y figuritas, salida en ruso/kazajo | Hugging Face |
| google/gemma-4-E4B-it | ~8.000 M | no disponible | Gemma license (no Apache 2.0) | Multimodal generalista | Hugging Face |
| Qwen2.5-VL-7B-Instruct | ~7.000 M | 32.768 tokens (versión 7B) | Apache 2.0 | Multimodal generalista, visión y texto | Hugging Face |
| Llama-3.2-11B-Vision-Instruct | ~11.000 M | 128.000 tokens | Llama 3.2 Community License | Multimodal generalista, visión y texto | Hugging Face |

La comparación con Qwen2.5-VL-7B y Llama-3.2-11B-Vision es orientativa: ambos son modelos generalistas con licencias permisivas o semipermisivas, mientras que Polar-Bear-N2 es un especialista derivado de Gemma con licencia Apache 2.0, lo que facilita su uso comercial sin las restricciones de la licencia Gemma original. No se dispone de datos de rendimiento comparativo para Polar-Bear-N2.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste fino se centra en animales y figuritas, por lo que el modelo puede fallar o alucinar ante imágenes de otras categorías. La restricción idiomática a ruso y kazajo puede producir respuestas incoherentes si el usuario insiste en otro idioma.
- Riesgo de alucinación: al generar tres datos curiosos sobre la especie identificada, existe riesgo de inventar hechos o atribuir características incorrectas, especialmente en especies poco comunes o figuritas ambiguas.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; la salida está forzada a ruso y kazajo mediante system prompt, lo que puede entrar en conflicto con expectativas de usuarios en inglés u otros idiomas. La etiqueta de idiomas del repositorio incluye en y ru, pero el prompt restringe la salida.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen conjuntos con licencias GPL-2.0 (Rapidata/Other-Animals-10) y CC BY-SA 4.0 (textos de Wikipedia), lo que puede imponer obligaciones de atribución o copyleft sobre las salidas derivadas. Es responsabilidad del usuario verificar el cumplimiento.
- Caveat para producción: la versión N2 no modifica pesos respecto a N1, solo el system prompt; si el usuario proporciona su propio mensaje de sistema, la restricción idiomática y de tarea desaparece. El modelo no ha publicado benchmarks ni evaluaciones de robustez, por lo que su uso en producción requiere validación propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/Polar-Bear-N2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Versión anterior: https://huggingface.co/cortex-ai-nova/Polar-Bear-N1
- Dataset Cipher-AI/Animal-Caption: https://huggingface.co/datasets/Cipher-AI/Animal-Caption
- Dataset Rapidata/Other-Animals-10: https://huggingface.co/datasets/Rapidata/Other-Animals-10
- iNaturalist: https://www.inaturalist.org
- Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- stabilityai/sdxl-turbo: https://huggingface.co/stabilityai/sdxl-turbo
- Unsloth: https://github.com/unslothai/unsloth
