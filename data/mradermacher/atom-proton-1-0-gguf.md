# mradermacher/atom-proton-1.0-GGUF

## Resumen

`mradermacher/atom-proton-1.0-GGUF` es la distribucion en formato GGUF de una familia de cuantizaciones estaticas del modelo `CrowtherLabs/atom-proton-1.2`, un modelo vision-language con capacidades de razonamiento desarrollado por CrowtherLabs. El repositorio lo mantiene mradermacher, conocido por publicar versiones cuantizadas listas para su uso en llama.cpp y entornos de inferencia local.

El modelo base cuenta con 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y esta orientado a tareas de vision-lenguaje y razonamiento en ingles. Su relevancia practica radica en que las cuantizaciones GGUF permiten ejecutar un modelo de este tamano en hardware de consumo y servidores con VRAM limitada, con opciones desde Q2_K (11,0 GB) hasta Q8_0 (29,1 GB), ademas de los ficheros mmproj necesarios para el procesamiento multimodal.

La licencia Apache 2.0 del modelo base facilita su uso comercial y su integracion en productos, siempre que se respeten las condiciones de atribucion de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-language; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 27.320.697.856 (aprox. 27,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16; versiones i1 (imatrix) en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `CrowtherLabs/atom-proton-1.2`. Los metadatos y etiquetas indican que se trata de un modelo vision-language con capacidades de razonamiento, compatible con la libreria transformers y con pipeline conversacional. El recuento de parametros (27,3 B) corresponde a los pesos completos registrados en el Hub.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El repositorio de mradermacher es exclusivamente de cuantizacion: los ficheros GGUF se generan a partir del modelo base mediante conversion desde el formato transformers y cuantizacion estatica, con soporte multimodal mediante los ficheros mmproj (proyeccion multimodal) en Q8_0 y f16.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de vision-lenguaje: el modelo acepta entradas de imagen combinadas con texto, gracias a los ficheros mmproj incluidos en el repositorio.
- Razonamiento: el modelo esta etiquetado como "reasoning", lo que indica capacidades de razonamiento multi-paso.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede procesar capturas de pantalla, diagramas o documentos escaneados junto con instrucciones en texto, usando los ficheros mmproj para la parte visual. Es adecuado para extraccion de informacion de facturas, formularios o graficos en entornos donde no se quiere depender de APIs externas.
- Asistente conversacional local en ingles: con cuantizaciones Q4_K_M (16,9 GB) o Q5_K_M (19,6 GB) se puede desplegar un asistente multi-turno en una estacion de trabajo con GPU de 24 GB, manteniendo los datos en local.
- Razonamiento sobre imagenes tecnicas: para tareas de interpretacion de diagramas de arquitectura, esquemas electricos o graficos de datos, el modelo combina la entrada visual con razonamiento en varios pasos.
- Prototipado de aplicaciones vision-language: los desarrolladores pueden integrar el modelo via llama.cpp o servidores compatibles con GGUF para validar flujos multimodales antes de pasar a un despliegue con el modelo base en transformers.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un rango completo de cuantizaciones (de Q2_K a Q8_0) que permite medir el compromiso entre calidad y memoria en un caso de uso concreto antes de fijar una configuracion de produccion.
- Despliegue en entornos con VRAM limitada: la cuantizacion Q3_K_M (13,6 GB) o IQ4_XS (15,5 GB) permite ejecutar el modelo en GPUs de 16 GB, algo inviable con los pesos completos de 27,3 B en precision alta.
- Generacion de descripciones y respuestas sobre contenido visual en pipelines de accesibilidad: el modelo puede describir imagenes y responder preguntas sobre ellas en ingles, integrado en un flujo de procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero de pesos, sin contar overhead de contexto ni buffers):
  - Q2_K: 11,0 GB
  - Q3_K_S: 12,4 GB
  - Q3_K_M: 13,6 GB
  - Q3_K_L: 14,7 GB
  - IQ4_XS: 15,5 GB
  - Q4_K_S: 15,9 GB
  - Q4_K_M: 16,9 GB
  - Q5_K_S: 19,1 GB
  - Q5_K_M: 19,6 GB
  - Q6_K: 22,5 GB
  - Q8_0: 29,1 GB
  - Ficheros mmproj: 0,7 GB (Q8_0) y 1,0 GB (f16), adicionales al modelo de texto.
- GPU recomendadas: para Q4_K_M o Q5_K_M, GPUs de 24 GB como RTX 4090 o A5000; para Q8_0, GPUs de 32 GB o superiores (A100 40 GB, H100). Para cuantizaciones Q3 o Q2, GPUs de 16 GB como RTX 4080 o RTX 4060 Ti 16 GB.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M segun la VRAM disponible; Q6_K y Q8_0 requieren GPUs de gama profesional o de 24 GB o mas con margen para el contexto.
- Opciones de despliegue: llama.cpp, Ollama, y servidores basados en llama.cpp compatibles con GGUF; el modelo base tambien es compatible con transformers. No se indica compatibilidad con vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `CrowtherLabs/atom-proton-1.2` es la alternativa directa en formato transformers, con los mismos 27,3 B de parametros pero sin cuantizar; este repositorio GGUF ofrece las mismas capacidades en un formato optimizado para inferencia local.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/atom-proton-1.0-GGUF | 27,3 B | no disponible | apache-2.0 | GGUF (multiples cuantizaciones) | Hugging Face |
| CrowtherLabs/atom-proton-1.2 (base) | 27,3 B | no disponible | apache-2.0 | transformers | Hugging Face |
| mradermacher/atom-proton-1.0-i1-GGUF | 27,3 B | no disponible | apache-2.0 | GGUF (imatrix) | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan analisis de sesgo en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; como todo modelo de lenguaje, existe riesgo de generar contenido incorrecto, especialmente en tareas de razonamiento o interpretacion de imagenes.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun los metadatos; no se indica la longitud de contexto maxima, lo que impide planificar cargas de contexto largas con garantias.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y distribucion de avisos de licencia; conviene revisar las obligaciones de la licencia al redistribuir los pesos cuantizados.
- Caveats para produccion: las cuantizaciones por debajo de Q4 pueden degradar la calidad, especialmente en tareas de razonamiento y vision; el modelo card advierte que Q3_K_M es de calidad inferior. El repositorio ocupa 190,8 GB en total, por lo que conviene descargar solo la cuantizacion necesaria. La parte multimodal requiere cargar adicionalmente el fichero mmproj correspondiente. No hay informacion sobre tool calling ni soporte de agentes, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/atom-proton-1.0-GGUF
- Modelo base: https://huggingface.co/CrowtherLabs/atom-proton-1.2
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/atom-proton-1.0-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#atom-proton-1.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
