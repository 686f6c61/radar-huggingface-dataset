# mradermacher/gemma-4-12B-it-faithful-i1-GGUF

## Resumen

`mradermacher/gemma-4-12B-it-faithful-i1-GGUF` es una coleccion de cuantizaciones GGUF con metodo imatrix (weighted/imatrix) del modelo `abacusai/Smaug-gemma-4-12B-it-faithful`, un modelo de la familia Gemma 4 de 11.907.350.576 parametros (aproximadamente 12B) afinado para tareas de resumen con enfasis en fidelidad y reduccion de alucinaciones. La ficha corresponde a la publicacion de cuantizaciones realizada por el usuario mradermacher, no al modelo original de abacusai.

El modelo base esta orientado a resumen extractivo y abstractivo con control de fidelidad (faithfulness), evaluado segun la etiqueta "dial" que aparece en los metadatos, y se distribuye bajo licencia Apache 2.0. La model card indica que se trata de un modelo con capacidades de vision, cuyos ficheros mmproj, si existen, se alojan en el repositorio de cuantizaciones estaticas (`mradermacher/gemma-4-12B-it-faithful-GGUF`) y no en este repositorio i1.

Es relevante ahora porque ofrece variantes GGUF desde 3,1 GB (i1-IQ1_S) hasta 9,9 GB (i1-Q6_K) que permiten ejecutar un modelo de ~12B en GPU de consumo, con la opcion de cuantizaciones imatrix que, segun la propia model card, mejoran la calidad frente a cuantizaciones estaticas de tamano equivalente. El repositorio acumula 9.983 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun etiquetas del repositorio); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (metadatos del Hub) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, ademas del fichero imatrix |
| Idiomas soportados | Ingles (`en`); no se listan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones de un modelo base en formato transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `abacusai/Smaug-gemma-4-12B-it-faithful`, mas alla de su pertenencia a la familia Gemma 4 y su tamano de 11.907.350.576 parametros. El pipeline declarado en el Hub es `summarization`, y las etiquetas del repositorio incluyen `summarization`, `faithfulness`, `hallucination` y `dial`, lo que sugiere un ajuste especifico para tareas de resumen orientadas a fidelidad y evaluacion tipo DIAL (Dialog Evaluation), aunque la model card compartida no aporta detalles sobre el dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

El trabajo de este repositorio consiste exclusivamente en la cuantizacion del modelo base con el metodo i1 (weighted/imatrix) de mradermacher, que utiliza un fichero imatrix de 0,1 GB para generar las distintas variantes. La cuantizacion produce ficheros GGUF de 3,1 GB (i1-IQ1_S) a 9,9 GB (i1-Q6_K), ordenados por tamano en la model card. El repositorio ocupa 140,4 GB en total porque agrupa todas las variantes. Se indica que, al tratarse de un modelo con vision, los ficheros `mmproj` correspondientes, si existen, se publican en el repositorio de cuantizaciones estaticas enlazado desde la model card.

## Capacidades

- Generacion de texto conversacional, con formato orientado a instrucciones (etiqueta `it` en el nombre y `conversational` en los tags del Hub).
- Resumen (summarization) como tarea principal declarada, con enfasis en fidelidad al texto fuente.
- Reduccion de alucinaciones, segun las etiquetas `faithfulness` y `hallucination` del repositorio.
- Capacidades de vision: la model card afirma explicitamente que es un modelo de vision, aunque los ficheros `mmproj` no estan en este repositorio i1 y se remiten al repositorio estatico.
- Compatibilidad con inferencia mediante endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling, function calling o modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo consta el ingles; no se documentan otros idiomas.

## Casos de uso

- Resumen de documentos largos con control de fidelidad: el modelo esta afinado para summarization con enfasis en faithfulness, lo que resulta util en generacion de resumenes de informes, actas o documentacion donde cualquier dato inventado es critico.
- Verificacion y reescritura fiel de contenidos: puede utilizarse en pipelines editoriales o legales para condensar textos sin introducir afirmaciones no presentes en la fuente, apoyandose en las etiquetas de faithfulness y hallucination.
- Resumen de articulos con imagen asociada: al tratarse de un modelo de vision (con mmproj del repositorio estatico), permite generar resumenes combinando texto y elementos visuales, como noticias o documentos escaneados.
- Evaluacion automatica de fidelidad en sistemas RAG: puede emplearse como componente de un enunciado de evaluacion que compare la respuesta generada con las fuentes recuperadas, aprovechando su orientacion a faithfulness y DIAL.
- Asistente conversacional de sobremesa en GPU de consumo: las cuantizaciones Q4_K_M (7,5 GB) o IQ4_XS (6,7 GB) permiten ejecutarlo en tarjetas como RTX 4090 o 4080 mediante llama.cpp u Ollama, para prototipos locales de atencion al usuario con respuestas ancladas a documentos.
- Procesado por lotes de resumenes en entornos sin GPU de datacenter: la variante Q4_K_S (7,1 GB) o Q5_K_M (8,6 GB) ofrece un equilibrio razonable tamano/calidad para servidores con una unica GPU de gama media.
- Integracion en pipelines de CI o herramientas de documentacion: dado su soporte GGUF y compatibilidad con endpoints, puede desplegarse mediante vLLM (con el modelo base en transformers) o llama.cpp para resumir changelogs, incidencias o documentacion tecnica de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni equivalentes para el modelo base ni para las cuantizaciones i1.

## Requisitos de hardware

- VRAM estimada para inferencia (sin contar overhead de contexto, que no se ha publicado): aproximadamente 3,1 GB para i1-IQ1_S; 4,5 GB para i1-IQ2_M; 5,6 GB para i1-IQ3_S; 6,7 GB para i1-IQ4_XS; 7,1 GB para i1-Q4_K_S; 7,5 GB para i1-Q4_K_M; 8,6 GB para i1-Q5_K_M; 9,9 GB para i1-Q6_K. Hay que sumar la memoria del contexto y, en su caso, del fichero mmproj de vision, ubicado en el repositorio estatico.
- GPU recomendadas: para las cuantizaciones Q4_K_M o superiores, GPUs con 10-12 GB de VRAM o mas, como RTX 4070 Ti Super, RTX 4080 y RTX 4090; en datacenter, A100 o H100 sin problemas, aunque el modelo es pequeno para estas GPU en terminos de aprovechamiento.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB (con cuantizaciones IQ3_S o Q4_K_S) hasta 12 GB (con Q5_K_M o Q6_K), siempre que se ajuste el contexto.
- Opciones de despliegue: llama.cpp, Ollama y otros runners GGUF; el modelo base admite transformers y, segun los tags, endpoints compatibles. No se ha documentado despliegue especifico en vLLM o TGI para la version GGUF.
- Latencia y throughput: no disponibles; dependen de la GPU, del tipo de cuantizacion (IQ frente a Q) y de la longitud de contexto, que no se ha publicado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de datos de contexto del modelo base ni de alternativas, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `mradermacher/gemma-4-12B-it-faithful-i1-GGUF` | 11,9B | No disponible | Apache 2.0 | GGUF (i1, imatrix) | Hugging Face, 9.983 descargas |
| `abacusai/Smaug-gemma-4-12B-it-faithful` (modelo base) | 11,9B | No disponible | Apache 2.0 | Transformers (safetensors, presumiblemente) | Hugging Face |
| `mradermacher/gemma-4-12B-it-faithful-GGUF` (cuantizaciones estaticas) | 11,9B | No disponible | Apache 2.0 | GGUF (estaticas) | Hugging Face |
| Otras cuantizaciones GGUF de modelos de 12B de la familia Gemma | No disponible | No disponible | Apache 2.0 en el caso de Gemma | GGUF | No disponible |

No se han identificado en la informacion proporcionada modelos comparables de terceros con datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; el entrenamiento en ingles puede introducir sesgos culturales y de idioma en el uso en castellano.
- Riesgo de alucinacion: el modelo esta afinado con enfasis en faithfulness y reduccion de alucinaciones, pero las cuantizaciones agresivas (Q2_K, IQ2_XXS, IQ1_S, IQ1_M) degradan notablemente la calidad, como advierte la propia model card en la tabla de variantes; las recomendaciones son IQ4_XS, Q4_K_S o superiores para uso practico.
- Limitaciones de contexto o idioma: no se publica la longitud de contexto; el unico idioma declarado es el ingles, por lo que el uso en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, siempre que se respeten las condiciones de atribucion y se incluya la licencia. No consta ninguna restriccion adicional en la model card.
- Caveat de produccion: el repositorio ocupa 140,4 GB; es necesario descargar solo la cuantizacion deseada y no el conjunto completo. El fichero imatrix solo es necesario si se van a crear cuantizaciones propias. Los ficheros `mmproj` para vision no estan en este repositorio i1, sino en el repositorio estatico, por lo que para inferencia multimodal hay que obtenerlos alli.
- Las advertencias de la model card sobre calidad de las cuantizaciones siguen la opinion del autor de la cuantizacion; no se acompanan de resultados de benchmarks propios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mradermacher/gemma-4-12B-it-faithful-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/gemma-4-12B-it-faithful-GGUF
- Pagina de descarga de cuantizaciones del autor: https://hf.tst.eu/model#gemma-4-12B-it-faithful-i1-GGUF
- README de referencia sobre archivos GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
