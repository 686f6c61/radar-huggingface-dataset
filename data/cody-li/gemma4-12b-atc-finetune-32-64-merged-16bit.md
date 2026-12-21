# cody-li/gemma4-12b-atc-finetune-32-64-merged-16bit

## Resumen

`cody-li/gemma4-12b-atc-finetune-32-64-merged-16bit` es un ajuste fino (fine-tuning) del modelo base `unsloth/gemma-4-12B-it`, publicado en Hugging Face por el usuario cody-li. Se trata de un modelo multimodal de tipo image-text-to-text, con arquitectura `gemma4_unified`, orientado a conversacion y generacion de texto a partir de entradas de imagen y texto. El checkpoint se ha fusionado (merged) y exportado en precision de 16 bits, con un total de 11.959.730.224 parametros.

El modelo se ha entrenado con Unsloth y la libreria TRL de Hugging Face, lo que segun el autor permite un entrenamiento aproximadamente 2x mas rapido. El repositorio ocupa 24,0 GB y esta etiquetado con licencia Apache 2.0, lo que facilita su uso comercial y su redistribucion.

Su relevancia radica en que ofrece una variante afinada de Gemma 4 de 12B con capacidades de vision y lenguaje, lista para despliegue en pipelines de inferencia compatibles con transformers y text-generation-inference (TGI). El nombre del checkpoint sugiere un ajuste sobre un conjunto de datos "ATC" con configuracion 32-64, aunque no se detalla en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer multimodal, segun tags del Hub) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en 16 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-12B-it`, un modelo multimodal de la familia Gemma 4 con arquitectura `gemma4_unified` que procesa entradas de imagen y texto y genera texto. El checkpoint publicado es un merge en 16 bits del modelo afinado, con 11.959.730.224 parametros totales.

El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "atc-finetune-32-64" del nombre del repositorio sugiere un ajuste sobre un dataset o configuracion denominada ATC con parametros 32-64, pero no hay documentacion que lo confirme.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Aplicable a tareas de vision-lenguaje, como descripcion de imagenes o respuesta a preguntas sobre imagenes.
- Compatible con text-generation-inference y transformers.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (thinking mode, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones en las que el usuario adjunta imagenes (capturas, fotos de productos) y el modelo responde en texto, aprovechando el pipeline image-text-to-text.
- Analisis de documentos con imagenes: extraccion de informacion de capturas o documentos escaneados combinando entrada visual y textual, adecuado para tareas de soporte interno.
- Generacion de descripciones de producto: a partir de imagenes de catalogo, el modelo puede generar textos descriptivos en ingles para fichas de e-commerce.
- Asistente de accesibilidad: descripcion de imagenes para usuarios con discapacidad visual, integrado en aplicaciones que reciben imagenes y devuelven texto.
- Prototipado de aplicaciones de vision-lenguaje: al estar en 16 bits y ser compatible con TGI y transformers, sirve para validar pipelines de inferencia antes de pasar a produccion.
- Investigacion en fine-tuning multimodal: al derivar de Gemma 4 12B y haberse entrenado con Unsloth y TRL, es un punto de partida reproducible para experimentos de ajuste fino sobre tareas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 24 GB solo para los pesos (11.959.730.224 parametros x 2 bytes), mas memoria adicional para el contexto y las activaciones.
- GPU recomendadas: A100 40GB/80GB, H100, o GPUs consumer de gama alta con al menos 24 GB de VRAM (por ejemplo, RTX 3090 o RTX 4090) para cuantizaciones de 8 bits o inferiores.
- Cabe en GPU consumer: si, en RTX 3090/4090 con cuantizacion a 8 bits o 4 bits; en 16 bits completo requiere mas de 24 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI); no se mencionan soportes explicitos para vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cody-li/gemma4-12b-atc-finetune-32-64-merged-16bit | ~12B | no disponible | Apache 2.0 | Hugging Face |
| unsloth/gemma-4-12B-it (base) | ~12B | no disponible | no disponible en la informacion | Hugging Face |
| Otros modelos de 12B de la familia Gemma 4 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo esta etiquetado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos conocidos: no se documentan en la informacion proporcionada, pero al heredar del modelo base Gemma 4 puede presentar los sesgos de su dataset original.
- Riesgo de alucinacion: no se han publicado evaluaciones; se recomienda validar en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/gemma-4-12B-it`, cuya licencia no se detalla en la informacion disponible.
- Contexto: no se especifica la longitud de contexto, lo que limita la planificacion de aplicaciones con ventanas largas.
- Documentacion escasa: la model card no incluye detalles del dataset de ajuste ni de los hiperparametros, lo que dificulta reproducir el entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-12b-atc-finetune-32-64-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-12B-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://huggingface.co/docs/trl
