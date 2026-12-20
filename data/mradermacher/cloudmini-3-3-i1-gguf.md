# mradermacher/cloudmini-3.3-i1-GGUF

## Resumen

cloudmini-3.3-i1-GGUF es la coleccion de cuantizaciones GGUF en formato imatrix del modelo waddie/cloudmini-3.3, publicada por el cuantizador mradermacher. El modelo base es un modelo multimodal de la familia Gemma 4 (etiqueta `gemma4`), orientado a conversacion y con soporte declarado de tool calling, con 7.463.013.674 parametros en los metadatos del Hub. La ficha describe exclusivamente el repositorio cuantizado: la arquitectura, el entrenamiento y las capacidades del modelo original no estan documentados en la informacion disponible.

El interes practico de este repositorio es que ofrece un rango muy amplio de niveles de cuantizacion (desde IQ1_S de 3,4 GB hasta Q6_K de 6,3 GB), lo que permite ejecutar un modelo multimodal de ~7,5 mil millones de parametros en hardware de consumo, desde GPUs de 8 GB hasta estaciones con 16-24 GB de VRAM. La distribucion incluye un fichero imatrix (0,1 GB) para generar cuantizaciones propias y sigue la convencion habitual de mradermacher de separar los cuants estaticos en un repositorio hermano.

El modelo esta publicado bajo licencia Gemma, lo que condiciona su uso comercial a los terminos de dicha licencia. El repositorio acumula 3.689 descargas y no tiene likes registrados. Se desconoce la fecha de publicacion del modelo base; el repositorio cuantizado se creo y actualizo el 16 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia: gemma4; multimodal) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; mas fichero imatrix |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base en safetensors/transformers |
| Tamano del repositorio | 111,0 GB |
| Modelo base | waddie/cloudmini-3.3 |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base waddie/cloudmini-3.3: la model card del repositorio cuantizado no incluye detalles sobre tipo de transformer, atencion, capas, cabezas ni mecanismo multimodal. La unica referencia tecnica es la etiqueta `gemma4`, que situa el modelo en la familia Gemma 4, y la etiqueta `multimodal`, que confirma que el modelo procesa mas de una modalidad (el autor indica que es un "vision model" y que los ficheros mmproj, si existen, estan en el repositorio de cuants estaticos).

Tampoco hay datos sobre el entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) o innovaciones tecnicas. Las cuantizaciones de este repositorio se generaron con el metodo imatrix de mradermacher, que usa un fichero de importancia de pesos (imatrix) para reducir la perdida de calidad en cuantizaciones de baja precision; el autor recomienda los cuants IQ sobre los no-IQ de tamano similar y senala que i1-Q4_K_M es la opcion recomendada por velocidad y calidad, mientras que i1-Q4_K_S es la de mejor relacion tamano/velocidad/calidad.

## Capacidades

- Generacion de texto conversacional, segun las etiquetas `conversational` y `transformers`.
- Capacidad multimodal con vision: el autor la declara explicitamente ("This is a vision model"), aunque los ficheros mmproj no estan en este repositorio sino en el de cuants estaticos.
- Soporte de tool calling / function calling, segun la etiqueta `tool-calling`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Idiomas: ingles (`en`) segun la model card; no se documentan otros idiomas.
- Razonamiento, matematicas, agentes multi-paso o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama en un equipo de consumo usando i1-Q4_K_M (5,4 GB) y gestionar conversaciones multi-turno; la etiqueta `conversational` y el formato GGUF lo hacen adecuado para prototipos offline sin dependencia de la nube.
- Automatizacion con tool calling: la etiqueta `tool-calling` indica soporte para invocar funciones; puede integrarse en un pipeline de agentes que consulte APIs o bases de datos, siempre que el framework de inferencia (llama.cpp, Ollama) exponga el formato de herramientas del modelo.
- Analisis de imagenes en local: al ser un modelo de vision, puede usarse para describir imagenes, extraer texto de capturas o clasificar contenido visual, cargando el fichero mmproj del repositorio estatico junto con el GGUF cuantizado.
- Evaluacion de cuantizaciones: el repositorio incluye 24 niveles de cuantizacion y un fichero imatrix, lo que permite a investigadores medir el impacto de la precision en tareas de vision y tool calling con un mismo modelo y comparar IQ frente a Q clasicos.
- Generacion de cuantizaciones propias: el fichero `cloudmini-3.3.imatrix.gguf` (0,1 GB) permite a desarrolladores crear cuantizaciones a medida con llama.cpp para un presupuesto de memoria concreto.
- Despliegue en entornos con VRAM limitada: con i1-IQ2_M (3,9 GB) o i1-IQ3_S (4,7 GB) el modelo cabe en GPUs de 6-8 GB, util para demos en portatiles o edge devices con el modelo en ingles y tareas sencillas.
- Servicio de inferencia compatible con endpoints: la etiqueta `endpoints_compatible` sugiere que puede exponerse detras de una API compatible con el formato de endpoints de Hugging Face, util para integrarlo en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni mmproj): entre 3,4 GB (i1-IQ1_S) y 6,3 GB (i1-Q6_K); las opciones recomendadas son i1-Q4_K_M con 5,4 GB e i1-Q4_K_S con 5,3 GB.
- GPU recomendadas: no hay datos especificos del autor; por tamano de pesos, el modelo cabe en GPUs de consumo de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) con cuants Q4 y margen para contexto, y con holgura en 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4080) o 24 GB (RTX 4090). En GPUs de datacenter (A100, H100) es viable pero desaprovecha la capacidad.
- Cabe en GPU de consumo: si, desde 8 GB con cuantizaciones Q4; con cuants IQ2/IQ3 puede caber en 6 GB, a costa de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio se etiqueta como `transformers` y `endpoints_compatible`, pero no se documentan instrucciones especificas para vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables en la informacion proporcionada. La unica comparacion posible es estructural, frente a otras cuantizaciones del mismo modelo:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cloudmini-3.3-i1-GGUF (este) | 7.463.013.674 | no disponible | gemma | GGUF imatrix | 24 cuants, 3,4-6,3 GB |
| cloudmini-3.3-GGUF (estatico) | 7.463.013.674 | no disponible | gemma | GGUF estatico | Incluye mmproj para vision |
| waddie/cloudmini-3.3 (base) | 7.463.013.674 | no disponible | gemma | safetensors/transformers | Modelo original |

No se identifican en la informacion disponible modelos de terceros comparables en parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentacion del modelo base.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto e idioma: solo se declara ingles (`en`); la longitud de contexto no esta documentada, por lo que no debe asumirse una ventana larga.
- Restricciones de licencia: licencia Gemma; el uso comercial y la redistribucion estan sujetos a los terminos de dicha licencia, que deben revisarse antes de desplegar en produccion.
- Cuantizaciones de baja precision: el propio autor advierte que i1-IQ1_S es "for the desperate", i1-IQ1_M "mostly desperate", i1-Q2_K_S "very low quality" e i1-Q2_K "IQ3_XXS probably better"; no se recomiendan para produccion.
- Vision: los ficheros mmproj no estan en este repositorio, sino en el de cuants estaticos; sin ellos no funciona la modalidad de imagen.
- Informacion incompleta: la model card no documenta arquitectura, contexto, datos de entrenamiento ni evaluaciones, lo que impide validar el rendimiento antes de adoptarlo.
- El repositorio ocupa 111 GB en total; descargar todos los cuants no es necesario, basta con el fichero elegido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/cloudmini-3.3-i1-GGUF
- Modelo base: https://huggingface.co/waddie/cloudmini-3.3
- Cuants estaticos (incluye mmproj): https://huggingface.co/mradermacher/cloudmini-3.3-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#cloudmini-3.3-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
