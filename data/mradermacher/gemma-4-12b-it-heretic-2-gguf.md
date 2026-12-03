# mradermacher/gemma-4-12B-it-heretic-2-GGUF

## Resumen

Gemma-4-12B-it-heretic-2-GGUF es la version cuantizada en formato GGUF del modelo sh0ck0r/gemma-4-12B-it-heretic-2, un fine-tuning de la familia Gemma 4 de Google en su variante instruct de 12B parametros. El autor de la cuantizacion es mradermacher, un conocido empaquetador de modelos GGUF en el ecosistema open source. La particularidad del modelo base es que ha sido sometido a un proceso de "abliteration" o "decensoring": se han modificado los pesos para eliminar total o parcialmente los mecanismos de rechazo (refusal) que incorpora el modelo original, de ahi las etiquetas "heretic", "uncensored" y "abliterated".

El modelo resuelve el problema de quienes necesitan un Gemma 4 de 12B sin restricciones de rechazo para tareas de investigacion sobre alineacion, generacion creativa sin filtros o analisis de contenido sensible, manteniendo la arquitectura y capacidades del modelo original. Con 11.907.350.576 parametros (aproximadamente 11,9B) y un repositorio de 83,7 GB que incluye todas las cuantizaciones, esta pensado para despliegue local mediante llama.cpp y derivados.

Es relevante ahora porque la familia Gemma 4 es una de las referencias open source mas usadas, y las variantes "uncensored" generan mucho interes en la comunidad, aunque tambien plantean dudas legitimas sobre seguridad y uso responsable. La licencia declarada es Apache 2.0 en la model card, si bien el enlace de licencia apunta a los terminos de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), no disponible el detalle exacto |
| Parametros totales | 11.907.350.576 (aprox. 11,9B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en f16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con license_link a los terminos de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 de 12B en variante instruct, por lo que hereda la arquitectura transformer decoder-only de la familia Gemma 4 de Google. La model card del repositorio GGUF no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de post-entrenamiento (RLHF/DPO) del modelo original; esa informacion corresponderia a la model card de sh0ck0r/gemma-4-12B-it-heretic-2, no incluida en la informacion proporcionada.

La innovacion tecnica de esta variante es el proceso de "abliteration" aplicado por el autor del modelo base: una modificacion de pesos orientada a eliminar la direccion de rechazo aprendida durante el alignment, de forma que el modelo deja de negarse a responder a ciertas peticiones. El autor etiqueta el resultado como "reproducible". mradermacher se limita a generar cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1) a partir del modelo en formato Hugging Face, sin reentrenamiento adicional. El repositorio incluye ademas ficheros mmproj (f16 y Q8_0), lo que indica soporte multimodal en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, con el estilo instruct del Gemma 4 original.
- Razonamiento y respuesta a instrucciones sin los rechazos tipicos del modelo alineado (comportamiento "uncensored").
- Capacidades multimodales: la presencia de ficheros mmproj sugiere soporte de entrada de imagenes, aunque el detalle no se especifica en la informacion disponible.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema transformers/llama.cpp.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente ingles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un Gemma 4 de 12B cuando se eliminan los rechazos, comparandolo con la version original para analizar que direcciones de activacion codifican el comportamiento de negativa.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin las interrupciones del modelo alineado, aprovechando el estilo instruct de Gemma 4.
- Analisis de contenido sensible en entornos controlados: clasificacion o resumen de textos que el modelo original rechazaria, siempre en contextos de investigacion con las salvaguardas adecuadas.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (7,5 GB) y Q5_K_M (8,6 GB) permiten ejecutar el modelo en GPUs de consumo con 8-12 GB de VRAM mediante llama.cpp u Ollama.
- Prototipado rapido de aplicaciones conversacionales: el formato GGUF y la compatibilidad con endpoints facilitan montar un chatbot local en ingles para pruebas internas antes de decidir un modelo en produccion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion, lo que permite medir el impacto de la cuantizacion en la calidad del modelo (el propio autor enlaza graficos de perplejidad) y elegir el equilibrio tamano/calidad para un hardware concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,9 GB, Q3_K_M ~6,2 GB, IQ4_XS ~6,8 GB, Q4_K_M ~7,5 GB, Q5_K_M ~8,6 GB, Q6_K ~9,9 GB, Q8_0 ~12,8 GB (tamanos de fichero; la VRAM necesaria es algo mayor por el contexto y los buffers de llama.cpp).
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para las cuantizaciones altas y contextos largos; RTX 3090 o 4080 (16-24 GB) para Q6_K y Q8_0.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB con Q4_K_S/Q4_K_M hasta 12-16 GB con Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere tambien despliegue via endpoints compatibles con la API de transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-12B-it-heretic-2-GGUF | 11,9B | no disponible | apache-2.0 | GGUF | Variante abliterated de Gemma 4 12B, solo ingles |
| sh0ck0r/gemma-4-12B-it-heretic-2 | 11,9B | no disponible | apache-2.0 | safetensors (transformers) | Modelo base del que deriva esta cuantizacion |
| Gemma 4 12B it (original de Google) | 11,9B | no disponible | terminos Gemma | safetensors, GGUF | Version alineada con rechazos; referencia de calidad y seguridad |
| mradermacher/gemma-4-12B-it-heretic-2-i1-GGUF | 11,9B | no disponible | apache-2.0 | GGUF (imatrix) | Cuantizaciones ponderadas con imatrix del mismo modelo base |

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de seguridad, por lo que el modelo puede generar contenido danino, ilegal o sensible sin advertencia; no es apto para aplicaciones de cara al publico sin filtros externos.
- Riesgo elevado de alucinacion, como en cualquier LLM de este tamano, agravado por la perdida de calidad que puede introducir la cuantizacion en las variantes Q2_K y Q3.
- Idiomas: la model card declara solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada en la informacion disponible; conviene consultar la model card del modelo base.
- Licencia: aunque la etiqueta indica apache-2.0, el enlace apunta a los terminos de Gemma 4 de Google, que imponen restricciones de uso (incluida una politica de uso prohibido); verificar antes de cualquier uso comercial.
- Las cuantizaciones Q3_K_M y Q2_K estan marcadas por el propio autor como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene muy pocos likes (1) y no consta validacion independiente de la calidad del fine-tuning heretic frente al Gemma 4 original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-12B-it-heretic-2-GGUF
- Modelo base: https://huggingface.co/sh0ck0r/gemma-4-12B-it-heretic-2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/gemma-4-12B-it-heretic-2-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-12B-it-heretic-2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
