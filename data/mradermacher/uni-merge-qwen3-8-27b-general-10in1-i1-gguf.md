# mradermacher/Uni-Merge-Qwen3.8-27B-General-10in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.8-27B-General-10in1 es un modelo multimodal de 27.320.697.856 parámetros (unos 27,3B) derivado de la familia Qwen3.8 y publicado por el usuario de Hugging Face inclusionAI. Se trata del resultado de un proceso de fusión de modelos (model merging) que combina diez variantes especializadas en un único checkpoint "general-10in1", orientado a cubrir razonamiento, código, matemáticas, agentes, interacción con interfaces gráficas (GUI), OCR y uso de herramientas. Los metadatos del repositorio etiquetan además el modelo como LLM, MLLM y VLM, es decir, con capacidad de procesamiento visual, y lo asocian con las técnicas de fusión Uni-Merge, CalibFlow y TR-CalibFlow descritas en el paper arXiv:2612.38977.

La ficha que nos ocupa es la cuantización GGUF publicada por mradermacher, que ofrece versiones con y sin imatrix en un rango amplio de niveles de cuantización, desde i1-IQ1_M (8,4 GB) hasta i1-Q6_K (22,6 GB), pasando por i1-Q4_K_M (17,1 GB). El repositorio ocupa 186,6 GB en total y se distribuye bajo licencia Apache 2.0, con soporte declarado para inglés, chino y multilingüe.

Su relevancia práctica radica en que permite ejecutar un modelo de 27B multimodal en hardware de consumo mediante cuantizaciones de 4 bits o inferiores, algo inviable con el checkpoint original en precisión completa. Al tratarse de un modelo recién creado (1 de enero de 2027), aún no cuenta con descargas ni valoraciones, y no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la familia Qwen3.8 con soporte multimodal; etiquetado como multimodal, llm y mllm) |
| Parametros totales | 27.320.697.856 (aprox. 27,3B) |
| Parametros activos | no disponible (no indicado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix, i1-IQ1_M, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_M, i1-Q3_K_M, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_K_M, i1-Q6_K (tambi\u00e9n disponibles quants est\u00e1ticos en repositorio aparte) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (conversión hf; tensor quantised) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna más allá de las etiquetas de la model card, que describen el modelo como multimodal y de la familia Qwen3.8. Los tags indican que la variante base de includeAI se obtuvo mediante técnicas de fusión de modelos (merge, model-merging, Uni-Merge), con calibración asociada a CalibFlow y TR-CalibFlow, y que existe un paper con identificador arXiv:2612.38977. El nombre "General-10in1" sugiere la fusión de diez modelos especializados en un único generalista, pero la model card no detalla la composición del conjunto de fusión, el número de tokens de entrenamiento, el uso de RLHF o DPO, ni innovaciones técnicas concretas como decodificación especulativa o atención lineal.

La cuantización publicada es una conversión a GGUF con cuantización de tensores ("output_tensor_quantised: 1", "convert_type: hf") y uso de imatrix para las variantes "i1", que el autor describe como cuantizaciones ponderadas con imatrix del modelo base. Los archivos mmproj, que se usan habitualmente para los componentes visuales en GGUF, no se incluyen en este repositorio: la model card remite al repositorio de quants estáticos para localizarlos.

## Capacidades

- Generación de texto y razonamiento multironda, con etiquetas de pensamiento si el modelo base las habilita (la model card no lo concreta).
- Programación (coding) y resolución de problemas matemáticos.
- Capacidades multimodales: el modelo se etiqueta como multimodal, mllm y vlm, lo que sugiere entrada de imagen además de texto; los archivos mmproj necesarios se distribuyen en el repositorio de quants estáticos.
- Reconocimiento óptico de caracteres (OCR).
- Interacción con interfaces gráficas (GUI) y control de entorno mediante agentes.
- Uso de herramientas (tool-use / function calling) y agentes con razonamiento de varios pasos.
- Multilingüe con soporte declarado para inglés y chino.
- Capacidad conversacional (tag "conversational").

## Casos de uso

- Automatización de tareas de escritorio o navegador: el modelo puede interpretar capturas de pantalla y generar acciones sobre interfaces gráficas gracias a sus capacidades de GUI y visión, integrándose en pipelines de RPA donde un modelo como este evita la programación de selectores manuales.
- Extracción estructurada de documentos: con OCR y multimodal, puede digitalizar facturas, formularios o documentos escaneados y devolver campos en JSON, usando la cuantización Q4_K_M para ahorrar memoria en servidores modestos.
- Asistente de programación local: el tag de coding y tool-use lo hace apto para autocompletar y revisar código en entornos sin salida a Internet, desplegado con llama.cpp sobre una GPU de consumo.
- Agente para operaciones de terminal y CI/CD: gracias al soporte de tool calling, puede encadenar llamadas a herramientas para construir, probar y desplegar en un pipeline de integración continua, verificando los resultados antes de continuar.
- Atención al cliente en inglés y chino: la combinación conversacional y multilingüe permite desplegarlo en un servicio de chat que atienda usuarios en ambos idiomas con un único modelo fusionado.
- Tutor matemático y de razonamiento paso a paso: los tags de math y reasoning lo sitúan como opción para generar explicaciones detalladas de problemas y comprobar soluciones, con la ventaja de poder ejecutarse en local.
- Investigación sobre fusión de modelos: dado que la variante base proviene de un proceso Uni-Merge, la cuantización sirve como referencia práctica para estudiar cómo se degradan capacidades especializadas tras cuantificación agresiva (Q2, IQ3) en un modelo multi-especialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de la cuantización únicamente menciona gráficas comparativas genéricas de calidad frente a tamaño entre tipos de cuantización (proporcionadas por terceros: ikawrakow y Artefact2), sin resultados numéricos del modelo sobre MMLU, HumanEval, GSM8K u otras pruebas.

## Requisitos de hardware

- VRAM estimada: aproximadamente entre 8,5 GB y 23 GB para los pesos en cuantización GGUF, según variante (i1-IQ1_M 8,4 GB, i1-IQ4_K_M 17,1 GB, i1-Q6_K 22,6 GB); hay que sumar memoria para el contexto KV y, si se usa visión, los archivos mmproj del repositorio estático.
- GPU recomendadas: A100 40/80 GB u H100 para precisiones altas y contextos largos; RTX 4090 (24 GB) para i1-Q4_K_M o i1-Q4_K_S con margen; RTX 3090 (24 GB) igualmente admisible; GPUs de 12-16 GB pueden usar i1-IQ3_M o i1-Q4_K_S con contexto reducido.
- ¿Cabe en GPU de consumo? Sí, en cuantizaciones i1-Q4_K_M o inferiores en tarjetas de 16-24 GB, y en i1-IQ2_M o i1-IQ3_M en tarjetas de 10-12 GB.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, koboldcpp); los quants están pensados para llama.cpp. vLLM o TGI no se mencionan como compatibles en la model card (no disponible). Los endpoints de Hugging Face están marcados como compatibles ("endpoints_compatible").
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Como referencia, la variante estática (sin imatrix) del mismo modelo está publicada por el mismo autor en mradermacher/Uni-Merge-Qwen3.8-27B-General-10in1-GGUF, con idéntico tamaño de parámetros y licencia, pero con cuantizaciones estáticas y archivos mmproj incluidos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Uni-Merge-Qwen3.8-27B-General-10in1-i1-GGUF | 27,3B | no disponible | Apache 2.0 | Hugging Face (mradermacher) |
| Uni-Merge-Qwen3.8-27B-General-10in1-GGUF (estático) | 27,3B | no disponible | Apache 2.0 | Hugging Face (mradermacher) |
| inclusi\u00f3nAI/Uni-Merge-Qwen3.8-27B-General-10in1 (base) | 27,3B | no disponible | Apache 2.0 | Hugging Face (inclusionAI) |

## Limitaciones y advertencias

- Se trata de un modelo recién publicado, sin descargas ni validaciones de la comunidad: el rendimiento real no está verificado.
- Las cuantizaciones de baja precisión (i1-IQ1_M, i1-Q2_K_S) están marcadas por el autor como "very low quality" o "mostly desperate", con riesgo elevado de degradación.
- Al ser una fusión de diez variantes, pueden aparecer interferencias entre habilidades especializadas no detectables sin evaluación.
- No hay datos de sesgos demostrados, pero un modelo entrenado con datos en inglés y chino hereda los sesgos de esas fuentes y suele ser menos competente en otras lenguas.
- No se describen la longitud de contexto efectiva ni el comportamiento del razonamiento en cadenas largas.
- Los archivos mmproj (visión) no están en este repositorio; quien necesite capacidades visuales deberá acudir al repositorio de quants estáticos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la variante base y de los modelos fusionados para confirmar compatibilidad.
- No se garantiza compatibilidad con motores que no sean llama.cpp/Ollama/LM Studio.
- El tamaño del repo (186,6 GB) hace inviable clonar el conjunto completo; conviene descargar solo el archivo de la cuantización deseada.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/mradermacher/Uni-Merge-Qwen3.8-27B-General-10in1-i1-GGUF
- Repositorio de quants estáticos (incluye mmproj): https://huggingface.co/mradermacher/Uni-Merge-Qwen3.8-27B-General-10in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.8-27B-General-10in1
- Paper de referencia (tag arXiv): https://arxiv.org/abs/2612.38977
- Página de resumen y descargas del autor: https://hf.tst.eu/model#Uni-Merge-Qwen3.8-27B-General-10in1-i1-GGUF
- Peticiones y preguntas del cuantizador: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
