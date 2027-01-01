# mradermacher/Nezou-2.0-35B-A3B-i1-GGUF

## Resumen

Nezou-2.0-35B-A3B-i1-GGUF es una recopilación de cuantizaciones en formato GGUF generada por mradermacher a partir del modelo base dancingfrog/Nezou-2.0-35B-A3B. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según refleja el sufijo A3B del nombre. El modelo base incorpora capacidades multimodales de visión y lenguaje, modo conversacional y razonamiento, y ha sido sometido a un proceso de abliteration (eliminación de rechazos) que da lugar a una variante etiquetada como "cyber".

El paquete resultante es relevante para desarrolladores que necesitan ejecutar un modelo MoE de gran tamaño en hardware relativamente modesto: los ficheros abarcan desde 20,1 GB (i1-IQ1_S) hasta 51,8 GB (i1-Q6_K), lo que permite desplegar el modelo en GPU de consumo con cuantizaciones agresivas o en estaciones de trabajo con cuantizaciones Q4_K_M y superiores. La cuantización emplea el método i1 con matriz de importancia (imatrix), orientado a preservar la calidad frente a las cuantizaciones estáticas del repositorio paralelo.

La ficha describe el repositorio de cuantizaciones, no el modelo original: los datos de arquitectura, entrenamiento y benchmarks pertenecen al modelo base dancingfrog/Nezou-2.0-35B-A3B, del que este repositorio deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), multimodal vision-language; base qwen4_moe segun tags |
| Parametros totales | 56.376.690.560 (metadatos del Hub, pesos completos); 35B segun el nombre del modelo |
| Parametros activos | Aproximadamente 3B (sufijo A3B del nombre; no se detalla en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; estaticas en repositorio separado |
| Idiomas soportados | Ingles (campo language: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture of Experts de tipo transformer con capacidades de vision-language, según los tags del repositorio (moe, multimodal, vision-language, qwen4_moe). El nombre indica 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque los metadatos del Hub reportan 56.376.690.560 parametros de pesos completos, una discrepancia que no se aclara en la model card. El modelo ha sido sometido a abliteration, una tecnica de edicion de pesos que elimina direcciones de rechazo para reducir las negativas del modelo a peticiones sensibles; el tag "cyber" sugiere un ajuste orientado a tareas de seguridad o ciberseguridad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas del modelo base. La cuantizacion i1 de mradermacher emplea una matriz de importancia (imatrix) generada a partir de datos de calibracion, con el objetivo de minimizar la perdida de perplexidad en cuantizaciones de baja precision; el repositorio incluye el fichero imatrix (0,5 GB) para que terceros puedan generar sus propias cuantizaciones. Los ficheros mmproj necesarios para la parte de vision se encuentran en el repositorio de cuantizaciones estaticas (mradermacher/Nezou-2.0-35B-A3B-GGUF), no en este.

## Capacidades

- Generacion de texto conversacional y modo de razonamiento (tags conversational, reasoning).
- Capacidades multimodales de vision y lenguaje (vision-language); requiere el fichero mmproj del repositorio estatico para procesar imagenes.
- Arquitectura MoE con computo activo reducido (aproximadamente 3B parametros activos), lo que reduce el coste por token frente a un modelo denso de 35B.
- Modo de razonamiento tipo thinking; la model card no detalla las etiquetas concretas utilizadas.
- Modelo abliterado: menor tendencia a rechazar peticiones, orientado a uso tecnico y de ciberseguridad.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no disponible informacion sobre otros idiomas.

## Casos de uso

- Analisis de imagenes con descripcion conversacional: mediante el fichero mmproj del repositorio estatico, el modelo puede recibir imagenes y mantener conversaciones sobre su contenido, aprovechando la combinacion de vision y MoE de bajo coste activo.
- Asistencia tecnica en ciberseguridad: las variantes abliteradas y el tag "cyber" hacen al modelo adecuado para tareas de analisis de vulnerabilidades, redaccion de informes tecnicos o explicacion de conceptos de seguridad sin rechazos por contenido sensible, siempre dentro de un marco legal y etico.
- Despliegue local en GPU de consumo: las cuantizaciones Q4_K_M (36,7 GB) e IQ4_XS (31,6 GB) permiten ejecutar el modelo en una RTX 4090 o similar con offloading parcial, o en una estacion con 48 GB de VRAM, gracias a que solo unos 3B parametros estan activos.
- Prototipado de asistentes conversacionales en ingles: el modo conversacional y de razonamiento permite construir chatbots de proposito general con contexto gestionado por el servidor de inferencia.
- Generacion de codigo y razonamiento tecnico: aunque no hay benchmarks publicados, el modo reasoning y la arquitectura MoE lo hacen utilizable en pipelines de asistencia a programacion, con la cautela de validar la calidad por ausencia de datos.
- Investigacion sobre abliteration y seguridad de modelos: el repositorio y su modelo base son un caso de estudio para medir el efecto de la eliminacion de rechazos en la calidad y la seguridad de un MoE multimodal.
- Generacion de cuantizaciones propias: el fichero imatrix incluido permite a equipos con capacidad de computo generar cuantizaciones personalizadas con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantizaciones no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas de perplexidad para estas cuantizaciones i1. Los unicos datos de calidad son las notas cualitativas del propio autor en la tabla de cuantizaciones (por ejemplo, "optimal size/speed/quality" para Q4_K_S, "fast, recommended" para Q4_K_M, "very low quality" para Q2_K_S).

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache ni vision): aproximadamente 20-23 GB para IQ1/IQ2, 26-31 GB para IQ3, 31-37 GB para IQ4/Q4, 41-42 GB para Q5 y 52 GB para Q6_K.
- Con KV cache y margen de sistema, anadir entre 4 y 16 GB segun la longitud de contexto; el contexto maximo no esta documentado.
- GPU recomendadas: H100 80 GB o A100 80 GB para Q5/Q6_K sin compromisos; A6000 48 GB o dos RTX 4090 para Q4_K_M; RTX 4090 24 GB solo con cuantizaciones IQ2 o IQ3 y offloading a RAM.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizaciones IQ1/IQ2/IQ3 (20-28 GB), probablemente con offloading parcial; en GPUs de 16 GB no cabe en VRAM pero puede ejecutarse con llama.cpp y offloading a RAM, a costa de velocidad.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, soporte de imatrix e i-quants), Ollama, LM Studio, koboldcpp; vLLM y TGI pueden servir el modelo base en safetensors, no los GGUF.
- La parte de vision requiere cargar el fichero mmproj del repositorio estatico junto con el GGUF; no esta en este repositorio.
- Latencia y throughput estimados: no disponibles. Con aproximadamente 3B parametros activos por token, el throughput deberia ser sustancialmente mayor que el de un modelo denso de 35B, pero no hay mediciones publicadas en la informacion proporcionada.
- Tamano del repositorio completo: 687,6 GB, por lo que conviene descargar solo el fichero de cuantizacion deseado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La tabla siguiente recoge unicamente lo que puede deducirse de los metadatos disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nezou-2.0-35B-A3B-i1-GGUF (este repo) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF (i1 con imatrix) | Repositorio publico, 47.460 descargas |
| Nezou-2.0-35B-A3B-GGUF (estaticas) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF estatico y mmproj | Repositorio de mradermacher |
| dancingfrog/Nezou-2.0-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | safetensors | Repositorio publico |

No se identifican en la informacion proporcionada alternativas concretas de la misma categoria (MoE multimodal abliterado de ~35B) con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos publicados de MMLU, HumanEval ni otros, por lo que la calidad real de las cuantizaciones i1 respecto al modelo base no esta cuantificada.
- El proceso de abliteration reduce los rechazos del modelo, lo que incrementa el riesgo de generar contenido danino o inapropiado; para produccion conviene anadir filtros externos y politicas de uso.
- La etiqueta "cyber" sugiere un ajuste hacia contenido de seguridad ofensiva; su uso debe revisarse frente a la legislacion aplicable y las politicas de la organizacion.
- Riesgo de alucinacion propio de los modelos de lenguaje; no se dispone de evaluaciones de fidelidad o verdad.
- Solo se declara ingles como idioma; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Las cuantizaciones IQ1 e IQ2 (20-24 GB) degradan notablemente la calidad segun las propias notas del autor ("for the desperate", "very low quality"); no son recomendables para tareas exigentes.
- La model card no documenta la longitud de contexto, lo que impide planificar despliegues con ventanas largas.
- El repositorio completo ocupa 687,6 GB; descargas masivas sin seleccion de fichero pueden ser costosas en almacenamiento y ancho de banda.
- La parte de vision requiere ficheros mmproj externos (en el repositorio estatico); desplegar solo este repositorio deja el modelo sin capacidad visual.
- Discrepancia entre el nombre (35B) y los metadatos del Hub (56.376.690.560 parametros), no aclarada por el autor.
- Licencia Apache 2.0: permite uso comercial, pero debe revisarse la licencia y las condiciones del modelo base dancingfrog/Nezou-2.0-35B-A3B, asi como las obligaciones de atribucion.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/mradermacher/Nezou-2.0-35B-A3B-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Nezou-2.0-35B-A3B-GGUF
- Modelo base: https://huggingface.co/dancingfrog/Nezou-2.0-35B-A3B
- Pagina resumen del autor para este modelo: https://hf.tst.eu/model#Nezou-2.0-35B-A3B-i1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de ejemplo sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- nethype GmbH (patrocinador del trabajo de cuantizacion): https://www.nethype.de/
- Perfil de @nicoboss: https://huggingface.co/nicoboss
