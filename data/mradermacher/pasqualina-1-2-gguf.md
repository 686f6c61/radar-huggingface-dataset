# mradermacher/pasqualina-1.2-GGUF

## Resumen

Pasqualina 1.2 es un modelo de correccion gramatical (GEC, por sus siglas en ingles) y edicion minima de parrafos, desarrollado por el usuario marinarosa y distribuido en este repositorio como cuantizaciones GGUF estaticas generadas por mradermacher. El modelo base, `marinarosa/pasqualina-1.2`, esta orientado a la correccion de texto escrito por hablantes de portugues brasileiro como L1 en ingles (L2) y a la edicion de parrafos completos con ediciones minimas, segun las etiquetas de la model card.

Con 1.080.632.832 parametros, se trata de un modelo pequeno (entorno a 1,08 mil millones de parametros) construido sobre la familia MiniCPM, con soporte de ingles y portugues y licencia Apache 2.0, lo que permite uso comercial. La relevancia de esta ficha reside en que mradermacher publica el modelo cuantizado en GGUF (desde Q2_K hasta f16), lo que permite ejecutar correccion gramatical y edicion de parrafos en local sobre hardware modesto, sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en MiniCPM (familia indicada en las etiquetas de la model card; el detalle de capas y dimensiones no esta disponible) |
| Parametros totales | 1.080.632.832 (segun metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 (GGUF estaticos) |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); el modelo base se distribuye para la libreria transformers |

## Arquitectura y entrenamiento

Las etiquetas de la model card indican que el modelo base pertenece a la familia MiniCPM y que se ha trabajado con tecnicas de interpolacion de pesos y Wise-FT (weight interpolation y fine-tuning con regularizacion de pesos), ademas de token-loss-masking, tecnicas habituales en ajuste fino orientado a tareas de edicion minima donde se evita penalizar los tokens no modificados. La tarea se etiqueta como correccion gramatical y edicion de parrafos con edicion minima, dirigida a hablantes de portugues brasileiro como lengua materna escribiendo en ingles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales mas alla de las tecnicas de ajuste mencionadas. Esta ficha GGUF es unicamente una conversion cuantizada del modelo base: mradermacher no ha publicado variantes ponderadas o con imatrix para estos pesos.

## Capacidades

- Correccion gramatical (GEC) en ingles, orientada a textos de hablantes de portugues brasileiro como L1.
- Edicion minima de texto: el modelo esta entrenado para proponer ediciones minimas sobre el texto original, alineado con la etiqueta "minimal-edit".
- Edicion de parrafos completos ("paragraph-editing"), no solo de frases aisladas.
- Soporte de portugues (pt) y portugues brasileiro (pt-BR), segun las etiquetas del repositorio.
- Interfaz conversacional compatible con transformers (etiqueta "conversational").
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Correccion de redaccion para no nativos: el modelo puede revisar textos en ingles escritos por hablantes de portugues brasileiro y devolver ediciones minimas, reduciendo cambios innecesarios respecto al original.
- Procesado de resenas y opiniones en e-commerce: integrado en un pipeline que recibe resenas de usuarios lusofonos en ingles y aplica correccion gramatical antes de almacenarlas o moderarlas.
- Preprocesado de corpus para investigacion en NLP: uso como paso de normalizacion gramatical en datasets en ingles procedentes de escritores L2, con ediciones conservadoras para no alterar el contenido original.
- Edicion de articulos y publicaciones: correccion de parrafos completos en herramientas editoriales, aprovechando la capacidad de edicion minima para no reescribir el estilo del autor.
- Despliegue en local para privacidad de datos: al ser GGUF de 1,08B de parametros, puede ejecutarse con llama.cpp en portatiles o equipos de escritorio sin enviar texto confidencial a servicios en la nube.
- Correccion en tiempo real en editores de texto: con cuantizaciones Q4_K_S o Q4_K_M (0,8 GB) puede integrarse en plugins de editores o navegadores con baja huella de memoria.
- Apoyo a la ensenanza de ingles: plataformas de aprendizaje pueden mostrar sugerencias de edicion minima sobre los ejercicios de alumnos lusofonos, senalando errores gramaticales sin reescribir toda la respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB (Q2_K, Q3_K_S), 0,7-0,8 GB (Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M), 0,9-1,0 GB (Q5_K_S, Q5_K_M, Q6_K), 1,3 GB (Q8_0) y unos 2,3 GB en f16, segun los tamanos de fichero publicados.
- GPU recomendadas para mayor throughput: A100, H100 o similares; sin embargo, al tratarse de un modelo de 1,08B parametros, la GPU dedicada no es imprescindible.
- Cabe en GPU de consumo: si, en tarjetas con 2 GB o mas de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4060, RTX 4090) en practicamente todas las cuantizaciones; la Q4_K_M de 0,8 GB cabe incluso en iGPU de portatiles con memoria unificada.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, llama-cpp-python); el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Pasqualina 1.2 (GGUF) | 1,08B | No disponible | en, pt | Apache 2.0 | GGUF | Especializado en GEC y edicion minima para hablantes pt-BR |
| Modelo base marinarosa/pasqualina-1.2 | 1,08B | No disponible | en, pt | Apache 2.0 | transformers | Fuente de la cuantizacion; mismas caracteristicas |
| Otros modelos GEC de ~1B en GGUF | No disponible | No disponible | No disponible | No disponible | GGUF | No se dispone de datos empiricos para comparar en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar orientado a hablantes de portugues brasileiro como L1, su comportamiento con otros perfiles linguisticos no esta documentado.
- Riesgo de alucinacion: no disponible; en tareas de edicion minima el riesgo principal es introducir cambios no solicitados o reescrituras, pero no se han publicado evaluaciones.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion proporcionada, por lo que no se recomienda asumir ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y las obligaciones habituales de la licencia; el modelo lleva la etiqueta "commercial".
- Advertencia sobre cuantizaciones: las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad en tareas de edicion fino; se recomienda Q4_K_M o superior para produccion.
- Advertencia de uso: esta ficha corresponde a una cuantizacion estatica generada por un tercero (mradermacher); verificar el comportamiento frente al modelo base antes de usarlo en produccion.
- El modelo no esta disenado como asistente generalista; las etiquetas indican un proposito especifico de correccion gramatical y edicion de parrafos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/pasqualina-1.2-GGUF
- Modelo base: https://huggingface.co/marinarosa/pasqualina-1.2
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#pasqualina-1.2-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
