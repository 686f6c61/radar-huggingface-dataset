# mradermacher/gemma-4-E4B-it-SCA-heresy-GGUF

## Resumen

`mradermacher/gemma-4-E4B-it-SCA-heresy-GGUF` es una coleccion de cuantizaciones GGUF del modelo base `MuXodious/gemma-4-E4B-it-SCA-heresy`, una variante "abliterated" o "decensored" derivada de la familia Gemma 4 E4B instruction-tuned. El modelo original procede de Google DeepMind y ha sido modificado para eliminar los mecanismos de rechazo (refusals) tipicos del ajuste de seguridad, dando lugar a una version sin censura orientada a generacion libre de contenido.

La relevancia de esta ficha radica en que combina dos capas de trabajo de terceros: por un lado, el proceso de "abliteration" que altera los pesos del modelo original para suprimir la alineacion de seguridad; por otro, la conversion a formato GGUF realizada por mradermacher para permitir su ejecucion en entornos locales con llama.cpp, Ollama, LM Studio y similares. El repositorio incluye cuantizaciones desde Q2_K hasta f16, ademas de ficheros mmproj para el componente multimodal.

El modelo declara 7.463.013.674 parametros en los metadatos del Hub y un tamano total de repositorio de 76.4 GB, coherente con la suma de todas las cuantizaciones publicadas. Los idiomas declarados se limitan al ingles (`en`), y la licencia indicada es Apache 2.0, aunque la model card enlaza a la licencia oficial de Gemma 4, lo que introduce una discrepancia relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B instruction-tuned con modificacion abliterated); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con enlace a la licencia oficial de Gemma 4) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Por la nomenclatura (`gemma-4-E4B-it`), se trata de un modelo de la familia Gemma 4 de Google DeepMind en su variante instruction-tuned de aproximadamente 7.4 mil millones de parametros. El sufijo "E4B" sugiere una variante especifica de eficiencia de la familia, pero la model card no aporta detalles sobre dimensiones de capas, atencion o mecanismos de eficiencia.

El proceso de "heretic/abliterated/decensored" implica una modificacion post-entrenamiento de los pesos orientada a suprimir la direccion de rechazo aprendida durante el ajuste de alineacion (RLHF/DPO). Esto se realiza tipicamente identificando la direccion de activacion asociada a los refusals y proyectandola fuera de los pesos. La model card no documenta el metodo exacto, los datos de entrenamiento originales, el numero de tokens ni si hubo etapas adicionales de ajuste. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con el modelo ajustado para instrucciones (`-it`).
- Razonamiento y respuesta a prompts de uso general, aunque sin datos de benchmarks que cuantifiquen su rendimiento.
- Capacidad multimodal: la presencia de ficheros `mmproj` (Q8_0 y f16) indica soporte de entrada de imagenes en el modelo base, aunque la model card no detalla el alcance.
- Comportamiento "uncensored": el modelo ha sido modificado para reducir los rechazos ante solicitudes que el modelo original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio para analizar como la abliteration afecta a las capacidades y a la seguridad de un modelo instruction-tuned, comparando respuestas con el Gemma 4 original.
- Generacion creativa sin filtros: escritura de ficcion, guiones o contenido creativo donde el modelo original aplicaria rechazos, ejecutado localmente via GGUF en llama.cpp u Ollama.
- Evaluacion de robustez de salvaguardas: uso en entornos controlados de red teaming para probar la eficacia de filtros de salida en pipelines de produccion que dependen de modelos locales.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_S (5.3 GB) y Q4_K_M (5.4 GB) permiten ejecutar el modelo en GPUs consumer con 8 GB de VRAM o en CPU con suficiente RAM, gracias al formato GGUF.
- Procesamiento multimodal local: los ficheros mmproj permiten alimentar imagenes al modelo en entornos como llama.cpp con soporte multimodal, para tareas de descripcion o analisis de imagenes en ingles.
- Prototipado de asistentes conversacionales en ingles: integracion en aplicaciones de chat local mediante Ollama o LM Studio para pruebas de concepto sin dependencia de APIs externas.
- Analisis de diferencias entre modelos alineados y no alineados: comparacion sistematica de respuestas entre el Gemma 4 E4B-it original y esta variante para estudiar el impacto de la abliteration en calidad y coherencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4.5 GB, Q3_K_S ~4.7 GB, Q3_K_M ~4.9 GB, Q3_K_L ~5.1 GB, Q4_K_S ~5.3 GB, Q4_K_M ~5.4 GB, Q5_K_S ~5.7 GB, Q5_K_M ~5.8 GB, Q6_K ~6.3 GB, Q8_0 ~8.1 GB, f16 ~15.0 GB. A estas cifras hay que sumar el espacio de contexto KV cache y, si se usa multimodal, el fichero mmproj (0.7-1.1 GB).
- GPU recomendadas: para Q4_K_M y superiores, GPUs con 8-12 GB de VRAM como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070; para Q8_0 y f16, GPUs de 16-24 GB como RTX 4090, A100 o H100. Para cuantizaciones bajas (Q2_K-Q3_K), GPUs de 6-8 GB como RTX 3050 o RTX 4060.
- Cabe en GPU consumer: si, en cuantizaciones Q2_K a Q5_K_M en GPUs de 6-8 GB, y Q6_K/Q8_0 en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base tambien puede cargarse con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-E4B-it-SCA-heresy-GGUF | 7.46B | no disponible | apache-2.0 (enlace a Gemma 4) | GGUF | Variante abliterated de Gemma 4 E4B-it |
| MuXodious/gemma-4-E4B-it-SCA-heresy | 7.46B | no disponible | apache-2.0 | safetensors/transformers | Modelo base del que deriva esta cuantizacion |
| Gemma 4 E4B-it (original de Google) | ~7.4B (segun nomenclatura) | no disponible | Gemma 4 license | safetensors | Version alineada y con salvaguardas; no disponible en la informacion proporcionada como ficha concreta |

No se dispone de datos de rendimiento comparativo ni de otros modelos abliterated de la misma familia en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina o reduce los mecanismos de rechazo, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros. No es apto para aplicaciones de cara al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion: no hay benchmarks publicados que midan la fidelidad factual; la modificacion de pesos puede degradar la coherencia y la calidad respecto al modelo original.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero al derivar de un modelo entrenado principalmente en ingles y modificado sin documentacion de evaluacion, los sesgos del modelo original pueden persistir o amplificarse.
- Limitacion de idioma: el modelo declara unicamente ingles (`en`); el rendimiento en castellano no esta garantizado.
- Discrepancia de licencia: los metadatos indican `apache-2.0` pero la model card enlaza a la licencia oficial de Gemma 4, que puede imponer restricciones adicionales para uso comercial. Es necesario verificar la licencia aplicable antes de un despliegue comercial.
- El autor de la cuantizacion (mradermacher) no es el autor del modelo base; no hay garantia de que las cuantizaciones hayan sido validadas con evaluaciones de calidad.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de casos de uso con ventanas largas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-E4B-it-SCA-heresy-GGUF
- Modelo base: https://huggingface.co/MuXodious/gemma-4-E4B-it-SCA-heresy
- Pagina de descargas y vision general: https://hf.tst.eu/model#gemma-4-E4B-it-SCA-heresy-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
