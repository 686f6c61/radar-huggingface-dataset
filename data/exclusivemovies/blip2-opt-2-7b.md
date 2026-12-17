# ExclusiveMovies/blip2-opt-2.7b

## Resumen

BLIP-2 con OPT-2.7b es un modelo multimodal vision-lenguaje desarrollado originalmente por Salesforce Research (Li et al., 2023) que combina un codificador de imagen tipo CLIP, un Querying Transformer (Q-Former) y el modelo de lenguaje OPT-2.7b de Meta como decodificador de texto. El repositorio analizado (`ExclusiveMovies/blip2-opt-2.7b`) es una réplica del checkpoint `Salesforce/blip2-opt-2.7b` publicada por un usuario tercero, con 3.744.761.856 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 30,5 GB.

El modelo resuelve tareas de generación condicionada por imagen: subtitulado automático (image captioning), respuesta visual a preguntas (VQA) y conversaciones multi-turno con la imagen como contexto. Su relevancia radica en que demuestra que congelando un codificador visual preentrenado y un LLM preentrenado, y entrenando únicamente el Q-Former como puente entre ambos espacios de embeddings, se obtienen capacidades multimodales competitivas con un coste de entrenamiento muy inferior al de un modelo entrenado de extremo a extremo.

La arquitectura es un transformer multimodal con congelación de componentes, contexto de texto heredado de OPT-2.7b (2048 tokens), licencia MIT y pesos en formato safetensors/PyTorch. El checkpoint es "pre-trained only", es decir, no ha pasado por ajuste fino específico de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: codificador de imagen tipo CLIP + Q-Former (encoder tipo BERT) + LLM OPT-2.7b congelado |
| Parametros totales | 3.744.761.856 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (heredada de OPT-2.7b; no disponible en la model card) |
| Tipos de cuantizacion | float32, float16/bfloat16, int8, int4 (Bitsandbytes) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

BLIP-2 se compone de tres bloques: un codificador de imagen tipo CLIP, un Querying Transformer (Q-Former) y un LLM (en esta variante, OPT-2.7b). Los pesos del codificador visual y del LLM se inicializan desde checkpoints preentrenados y se mantienen congelados durante el entrenamiento; solo se entrena el Q-Former, un encoder tipo BERT que mapea un conjunto de "query tokens" a query embeddings que actuan de puente entre el espacio de embeddings de la imagen y el del LLM. El objetivo de entrenamiento es la predicción del siguiente token de texto condicionada por los query embeddings y el texto previo.

El modelo se ajusta sobre conjuntos de datos imagen-texto recogidos de internet (la model card menciona LAION como ejemplo). No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO. La innovación técnica principal es el Q-Former como mecanismo de alineación ligero que evita reentrenar el LLM y el codificador visual, reduciendo drásticamente el coste computacional frente a un entrenamiento multimodal completo.

## Capacidades

- Generación de texto condicionada por imagen (image-to-text).
- Subtitulado automático de imágenes (image captioning).
- Respuesta visual a preguntas (VQA) en un solo turno.
- Conversaciones multi-turno con la imagen como contexto persistente, alimentando la imagen y el historial previo como prompt.
- Generación condicional de texto libre a partir de imagen y texto opcional.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- No se declara soporte de tool calling, function calling, agentes, modo thinking, audio ni visión de vídeo en la información disponible.

## Casos de uso

- Subtitulado automático de imágenes en catálogos de producto: el modelo genera descripciones textuales a partir de la imagen, útil para indexar inventarios y mejorar la búsqueda semántica en comercio electrónico.
- Respuesta visual a preguntas en asistentes de accesibilidad: un usuario invidente envía una foto y formula preguntas ("¿cuántos perros hay en la imagen?"), y el modelo responde en inglés a partir del contenido visual.
- Moderación de contenido asistida: generar descripciones de imágenes subidas por usuarios para revisión posterior por clasificadores de texto o revisores humanos.
- Etiquetado y anotación de datasets: preanotar pares imagen-texto en pipelines de curación de datos para entrenar modelos multimodales posteriores.
- Documentación automática de material fotográfico en archivos y bibliotecas: generación de metadatos descriptivos a partir de imágenes para sistemas de gestión documental.
- Prototipado de interfaces conversacionales con imagen: construir demos de chat multi-turno donde el usuario adjunta una imagen y mantiene una conversación sobre ella, aprovechando la ventana de 2048 tokens.
- Investigación académica en visión-lenguaje: servir como línea base reproducible para comparar técnicas de alineación multimodal o de cuantización (int8/int4 con Bitsandbytes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según la tabla de la model card): 14,43 GB en float32; 7,21 GB en float16/bfloat16; 3,61 GB en int8; 1,8 GB en int4.
- Capa o grupo residual más grande: 490,94 MB en float32; 245,47 MB en float16/bfloat16; 122,73 MB en int8; 61,37 MB en int4.
- Entrenamiento con Adam: 57,72 GB en float32; 28,86 GB en float16/bfloat16; 14,43 GB en int8; 7,21 GB en int4.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño de pesos, una GPU con 8-16 GB de VRAM (por ejemplo, RTX 3060/4070/4090) puede ejecutar el modelo en float16 o cuantizado; A100/H100 son adecuadas para entrenamiento o lotes grandes.
- Cabe en GPU de consumo en float16 (7,21 GB) y con holgura en int8/int4 (3,61 GB / 1,8 GB).
- Opciones de despliegue: Transformers con `device_map="auto"` y `accelerate`; cuantización con Bitsandbytes (int8/int4). No se mencionan en la información disponible integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BLIP-2 OPT-2.7b (este checkpoint) | 3.744.761.856 | 2048 tokens (heredado de OPT-2.7b) | MIT | Hugging Face (réplica de terceros) |
| BLIP-2 OPT-2.7b original (Salesforce) | Mismo checkpoint base | 2048 tokens | MIT (según la model card) | Hugging Face, repositorio oficial |
| BLIP-2 OPT-6.7b | No disponible en la información | No disponible | MIT | Hugging Face |
| BLIP-2 Flan-T5-XL | No disponible en la información | No disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos en la información proporcionada para cuantificar diferencias de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Hereda los sesgos y limitaciones de OPT, incluidos problemas de diversidad de generación, alucinación y sesgos de seguridad documentados por Meta.
- Entrenado sobre datos imagen-texto de internet (por ejemplo, LAION), por lo que puede reproducir sesgos o generar contenido inapropiado presente en esos datos.
- La model card advierte explícitamente de que el modelo no ha sido probado en aplicaciones reales y no debe desplegarse directamente en producción sin evaluación previa de seguridad y equidad.
- Licencia MIT en el repositorio, pero la model card original declara que la publicación es solo para fines de investigación en apoyo a un artículo académico; conviene revisar la compatibilidad de ambos términos antes de uso comercial.
- Soporte de idioma limitado al inglés.
- Es un checkpoint "pre-trained only": no ha recibido ajuste fino de instrucciones, por lo que su comportamiento en formato conversacional puede ser inconsistente.
- El repositorio analizado es una réplica de terceros (`ExclusiveMovies/blip2-opt-2.7b`) con 0 descargas y 0 likes; se recomienda verificar la integridad de los pesos frente al checkpoint oficial de Salesforce antes de usarlo.
- El tamaño del repositorio (30,5 GB) es notablemente superior al de los pesos en float16 (7,21 GB), lo que sugiere la presencia de múltiples formatos o copias de pesos; conviene revisar el contenido antes de descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/blip2-opt-2.7b
- Checkpoint oficial de referencia: https://huggingface.co/Salesforce/blip2-opt-2.7b
- Modelo de lenguaje base OPT-2.7b: https://huggingface.co/facebook/opt-2.7b
- Paper BLIP-2: https://arxiv.org/abs/2301.12597
- Repositorio LAVIS (Salesforce): https://github.com/salesforce/LAVIS/tree/main/projects/blip2
- Documentación de Transformers para BLIP-2: https://huggingface.co/docs/transformers/main/en/model_doc/blip-2
- Blog sobre inferencia 4-bit con Bitsandbytes: https://huggingface.co/blog/4bit-transformers-bitsandbytes
- Dataset LAION-400: https://laion.ai/blog/laion-400-open-dataset/
