# mradermacher/cloudmini-3.0-base-i1-GGUF

## Resumen

`mradermacher/cloudmini-3.0-base-i1-GGUF` es una recopilación de cuantizaciones en formato GGUF, generadas con método imatrix (i1), del modelo base `waddie/cloudmini-3.0-base`. El autor de las cuantizaciones es mradermacher, un conocido publicador de versiones GGUF de modelos open source para su uso con llama.cpp y derivados. El modelo subyacente tiene 7.463.013.674 parámetros (aproximadamente 7,5 mil millones) y está etiquetado como modelo de visión, con soporte conversacional y licencia Apache 2.0.

La relevancia de esta publicación radica en que ofrece más de veinte variantes de cuantización (desde IQ1_S de 3,4 GB hasta Q6_K de 6,3 GB), lo que permite ejecutar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo. Además, el modelo base ha sido sometido a un proceso de "abliteration" o decensurado (etiquetas `heretic`, `uncensored`, `decensored`, `abliterated`), lo que elimina total o parcialmente los mecanismos de rechazo del modelo original. Los datasets citados en la model card (`mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca`) son típicos de este tipo de ajustes.

El modelo está orientado a un único idioma (inglés) y su uso principal es la inferencia local de un modelo conversacional de tamaño medio con capacidades de visión, sin las restricciones de seguridad habituales de los modelos alineados.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 7,46B parámetros según metadatos del Hub; no se detalla en la model card) |
| Parámetros totales | 7.463.013.674 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (método imatrix i1) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (con enlace adicional a la licencia de Gemma 4 en la model card) |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original está en formato transformers/safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base `waddie/cloudmini-3.0-base`: no se especifica si es un transformer denso estándar, híbrido o con atención lineal, ni el número de capas, cabezas de atención o dimensión oculta. Los metadatos del Hub indican 7.463.013.674 parámetros totales, lo que sitúa al modelo en la categoría de 7B-8B. La model card menciona explícitamente que se trata de un modelo de visión ("This is a vision model"), por lo que probablemente incorpora un codificador visual, aunque no se detalla su naturaleza ni su tamaño.

En cuanto al entrenamiento, la model card únicamente lista dos datasets: `mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca`. Estos datasets son característicos de los procesos de "abliteration" o decensurado, en los que se ajusta el modelo para eliminar comportamientos de rechazo. No se indica el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO. Las etiquetas `heretic`, `uncensored`, `decensored`, `abliterated` y `reproducible` confirman que el modelo ha sido modificado para reducir sus mecanismos de seguridad. La cuantización se realizó con el método imatrix (i1), que utiliza una matriz de importancia para preservar mejor la calidad en cuantizaciones agresivas.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno (etiqueta `conversational`).
- Capacidades de visión: la model card indica explícitamente que es un modelo de visión; los archivos mmproj (proyector multimodal) estarían en el repositorio estático `mradermacher/cloudmini-3.0-base-GGUF`.
- Modelo decensurado/abliterated: no aplica los mecanismos de rechazo típicos de los modelos alineados, lo que permite generar contenido que otros modelos rechazarían.
- No se documentan capacidades específicas de tool calling, function calling, agentes o razonamiento multi-paso en la información disponible.
- No se documentan capacidades de matemáticas avanzadas, generación de código ni modo de razonamiento (thinking mode) en la información disponible.
- Soporte multilingüe limitado al inglés según el campo `language`.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones IQ4_XS (5,1 GB) o Q4_K_M (5,4 GB) permiten ejecutar el modelo en GPUs con 6-8 GB de VRAM, como una RTX 3060 o RTX 4060, usando llama.cpp u Ollama, lo que facilita el despliegue sin infraestructura cloud.
- Experimentación con modelos sin censura: investigadores que estudian el comportamiento de modelos abliterated pueden usar estas cuantizaciones para comparar respuestas frente a versiones alineadas, gracias a la reproducibilidad declarada en las etiquetas.
- Procesamiento de imágenes en local: al ser un modelo de visión, puede emplearse para tareas de descripción de imágenes o respuesta a preguntas visuales (VQA) en entornos con requisitos de privacidad, siempre que se descarguen los archivos mmproj del repositorio estático.
- Evaluación de cuantizaciones: el archivo imatrix (0,1 GB) y las múltiples variantes permiten a desarrolladores medir el impacto de la cuantización en la perplejidad y la calidad de salida, comparando IQ frente a Q_K.
- Integración en pipelines con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que el modelo puede servirse mediante APIs compatibles con OpenAI, útil para prototipos de asistentes conversacionales en inglés.
- Despliegue en entornos con VRAM limitada: las variantes IQ2_XXS (3,6 GB) o IQ3_XXS (4,1 GB) permiten ejecutar el modelo en GPUs de 4 GB, aunque con pérdida de calidad, para tareas de generación de texto de baja exigencia.
- Base para fine-tuning posterior: al estar bajo licencia Apache 2.0, el modelo puede servir como punto de partida para ajustes específicos en inglés, aunque la calidad de las cuantizaciones GGUF no es ideal para reentrenamiento (sería preferible el modelo base en safetensors).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): desde ~3,4 GB (IQ1_S) hasta ~6,3 GB (Q6_K), más overhead de contexto y del proyector visual si se usa visión.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, una RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; para cuantizaciones IQ2/IQ3, GPUs de 4-6 GB como GTX 1660 o RTX 3050.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 6 GB o más de VRAM usando cuantizaciones Q4; en GPUs de 4 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con APIs tipo OpenAI. No se menciona vLLM ni TGI (estos suelen requerir safetensors, no GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cloudmini-3.0-base-i1-GGUF (este) | 7,46B | no disponible | Apache 2.0 | GGUF | Decensurado, visión, inglés |
| waddie/cloudmini-3.0-base | 7,46B | no disponible | Apache 2.0 | safetensors | Modelo base original |
| mradermacher/cloudmini-3.0-base-GGUF | 7,46B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas (no imatrix) |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada; los únicos modelos relacionados son el base original y la variante de cuantizaciones estáticas del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al ser un modelo entrenado principalmente en inglés y sometido a abliteration, puede presentar sesgos lingüísticos y de contenido no evaluados.
- Riesgo de alucinación: no se han publicado evaluaciones; los modelos de 7B suelen tener una tasa de alucinación notable en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card enlaza adicionalmente a la licencia de Gemma 4 (`https://ai.google.dev/gemma/docs/gemma_4_license`), lo que introduce ambigüedad sobre los términos reales de uso; conviene revisar ambos documentos antes de un despliegue comercial.
- El modelo está decensurado/abliterated: no es adecuado para aplicaciones orientadas al público general sin filtros adicionales, ya que puede generar contenido sensible.
- Las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card advierte "for the desperate" o "very low quality" en varias de ellas.
- Los archivos mmproj para visión no están en este repositorio, sino en el repositorio estático; hay que descargarlos por separado para usar las capacidades visuales.
- El tamaño del repositorio (111 GB) implica que descargar todas las variantes es inviable en la mayoría de entornos; conviene seleccionar una única cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/cloudmini-3.0-base-i1-GGUF
- Modelo base: https://huggingface.co/waddie/cloudmini-3.0-base
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/cloudmini-3.0-base-GGUF
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#cloudmini-3.0-base-i1-GGUF
- Licencia Gemma 4 (enlazada en la model card): https://ai.google.dev/gemma/docs/gemma_4_license
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
