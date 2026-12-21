# ExclusiveMovies/blip2-opt-2.7b

## Resumen

BLIP-2 con OPT-2.7b es un modelo multimodal vision-lenguaje desarrollado por Salesforce Research que combina un codificador de imagen tipo CLIP, un Querying Transformer (Q-Former) y el modelo de lenguaje OPT-2.7b de Meta. Resuelve tareas de generacion condicionada por imagen, como image captioning, visual question answering (VQA) y conversacion multimodal, conectando el espacio de representacion visual con el espacio textual mediante embeddings de consulta.

La relevancia de este checkpoint radica en su enfoque de entrenamiento eficiente: el codificador de imagen y el LLM permanecen congelados, y solo se entrena el Q-Former, lo que reduce drasticamente el coste computacional frente a entrenar un modelo multimodal de extremo a extremo. El modelo tiene aproximadamente 3.744 millones de parametros totales y un tamano de repositorio de 30,5 GB.

El repositorio `ExclusiveMovies/blip2-opt-2.7b` es un espejo no modificado de `Salesforce/blip2-opt-2.7b` en la revision `59a1ef6c1e5117b3f65523d1c6066825bcf315e3`, redistribuido bajo la licencia MIT declarada por la fuente original. No es un modelo entrenado por el autor del espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BLIP-2: codificador de imagen CLIP + Q-Former (Transformer tipo BERT) + LLM OPT-2.7b |
| Parametros totales | 3.744.761.856 (~3,74 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32, float16/bfloat16, int8, int4 (Bitsandbytes) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

BLIP-2 se compone de tres modulos: un codificador de imagen tipo CLIP, un Querying Transformer (Q-Former) y un modelo de lenguaje grande (en este caso OPT-2.7b). Los pesos del codificador de imagen y del LLM se inicializan desde checkpoints preentrenados y se mantienen congelados durante el entrenamiento, mientras que el Q-Former, un encoder Transformer tipo BERT, se entrena para mapear un conjunto de "query tokens" a embeddings de consulta que actuan como puente entre el espacio de embeddings del codificador visual y el del LLM.

El objetivo de entrenamiento es la prediccion del siguiente token de texto condicionada por los embeddings de consulta y el texto previo. Este diseno permite aprovechar modelos preentrenados de gran escala sin necesidad de reentrenarlos, reduciendo el coste de entrenamiento multimodal. El modelo fue presentado en el paper "BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models" (Li et al., arXiv:2301.12597) y liberado en el repositorio LAVIS de Salesforce.

## Capacidades

- Generacion de texto condicionada por imagen (image-to-text).
- Image captioning: descripcion automatica del contenido de una imagen.
- Visual question answering (VQA): respuesta a preguntas sobre una imagen.
- Conversacion multimodal: admite alimentar la imagen y el historial de conversacion como prompt.
- Generacion autoregresiva de texto con OPT-2.7b como backbone linguistico.
- Soporte de cuantizacion int8 e int4 mediante Bitsandbytes para reducir requisitos de memoria.
- Capacidades multilingues limitadas al ingles (idioma declarado: en).

## Casos de uso

- Descripcion automatica de imagenes en catalogos: el modelo puede generar captions para imagenes de producto en plataformas de comercio electronico, aprovechando su pipeline image-to-text para poblar metadatos textuales de forma masiva.
- Moderacion de contenido visual asistida: combinado con un clasificador posterior, puede generar descripciones de imagenes subidas por usuarios que alimenten sistemas de revision y deteccion de contenido inapropiado.
- Accesibilidad: generacion de texto alternativo (alt text) para imagenes en sitios web y aplicaciones, mejorando la accesibilidad para personas con discapacidad visual.
- Asistencia en tareas de inspeccion visual: respuesta a preguntas concretas sobre una imagen ("cuantos objetos hay", "que color tiene el vehiculo") en flujos de trabajo de documentacion o inventario.
- Prototipado de asistentes conversacionales multimodales: el modelo admite conversacion con imagen e historial como prompt, lo que permite construir demos de chat que razonan sobre imagenes.
- Investigacion academica en vision-lenguaje: como checkpoint de referencia para experimentos de VQA, captioning y evaluacion de tecnicas de adaptacion con encoders y LLM congelados.
- Generacion de descripciones para datasets: etiquetado semiautomatico de imagenes en pipelines de curacion de datos para entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia segun la model card: float32 14,43 GB; float16/bfloat16 7,21 GB; int8 3,61 GB; int4 1,8 GB.
- Memoria para entrenamiento con Adam (segun la model card): float32 57,72 GB; float16/bfloat16 28,86 GB; int8 14,43 GB; int4 7,21 GB.
- GPU recomendadas: no disponible de forma explicita; por los requisitos de VRAM, una GPU con 8-16 GB permite inferencia en float16, y con 2-4 GB en int4.
- Cabe en GPU de consumo: si, en configuraciones int8 o int4 con al menos 2-4 GB de VRAM; en float16 requiere aproximadamente 8 GB.
- Opciones de despliegue: la model card documenta uso con la libreria Transformers (`Blip2Processor`, `Blip2ForConditionalGeneration`) y cuantizacion con Bitsandbytes; no se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BLIP-2 OPT-2.7b (este) | ~3,74 mil millones | no disponible | MIT | Hugging Face (espejo de Salesforce) |
| BLIP-2 OPT-6.7b | no disponible en la informacion | no disponible | MIT (segun fuente) | Hugging Face (Salesforce) |
| BLIP-2 Flan-T5-XL | no disponible en la informacion | no disponible | MIT (segun fuente) | Hugging Face (Salesforce) |
| Modelos comparables adicionales | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo detalla el checkpoint OPT-2.7b; los datos de las variantes OPT-6.7b y Flan-T5-XL no estan presentes en el material disponible, por lo que no se pueden confirmar cifras concretas de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena con datasets de imagen-texto recopilados de internet (por ejemplo, LAION), por lo que puede replicar sesgos e inequidades presentes en esos datos.
- Alucinacion: hereda las limitaciones de OPT como LLM subyacente, incluyendo problemas de diversidad en la generacion y alucinacion.
- Contenido inapropiado: puede generar contenido inapropiado derivado de los datos de entrenamiento.
- Contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta especificada.
- Licencia: el espejo declara MIT, pero la model card indica que "this release is for research purposes only in support of an academic paper" y que no esta disenado ni evaluado para todos los usos downstream; conviene revisar las condiciones de la fuente original antes de uso comercial.
- Produccion: la model card advierte explicitamente de que el modelo no ha sido probado en aplicaciones del mundo real y no deberia desplegarse directamente sin evaluar previamente su seguridad y equidad en el contexto concreto de uso.
- El repositorio es un espejo no oficial; los pesos se verificaron por sha256 contra el Hub, pero la responsabilidad de mantenimiento recae en el autor del espejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/blip2-opt-2.7b
- Modelo original: https://huggingface.co/Salesforce/blip2-opt-2.7b
- Paper BLIP-2: https://arxiv.org/abs/2301.12597
- Repositorio LAVIS (proyecto BLIP-2): https://github.com/salesforce/LAVIS/tree/main/projects/blip2
- Documentacion de Transformers para BLIP-2: https://huggingface.co/docs/transformers/main/en/model_doc/blip-2
- OPT-2.7b: https://huggingface.co/facebook/opt-2.7b
- Blog de cuantizacion 4-bit con Bitsandbytes: https://huggingface.co/blog/4bit-transformers-bitsandbytes
- Dataset LAION-400: https://laion.ai/blog/laion-400-open-dataset/
