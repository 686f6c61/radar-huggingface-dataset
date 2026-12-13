# mradermacher/gemma-4-31b-it-sparrow-i1-GGUF

## Resumen

gemma-4-31b-it-sparrow-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo scronkfinkle/gemma-4-31b-it-sparrow, publicada por el cuantizador mradermacher. El modelo subyacente es una variante de Gemma 4 de 31 mil millones de parametros (30.697.345.596 parametros reales segun safetensors) afinada para eliminar el alineamiento de seguridad y el comportamiento de rechazo, un proceso que la model card etiqueta como heretic, uncensored, decensored y abliterated. Esta coleccion emplea cuantizaciones con imatrix (prefijo i1), que asignan bits de forma no uniforme segun la importancia de cada tensor.

La relevancia de esta ficha reside en que agrupa en un unico repositorio el catalogo completo de cuantizaciones (desde IQ1_S de 7,3 GB hasta Q6_K de 25,3 GB), lo que permite desplegar un modelo de 31B en hardware consumer. El modelo base es multimodal (la model card indica que es un modelo de vision y remite a los ficheros mmproj del repositorio estatico) y esta pensado para generacion de texto conversacional en ingles.

La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los terminos especificos de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial. El repositorio acumula 6236 descargas y fue creado el 9 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repo | 334,8 GB |
| Modelo base | scronkfinkle/gemma-4-31b-it-sparrow |
| Multimodal | si (vision, segun model card) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google, con 30.697 millones de parametros. La model card de esta cuantizacion no documenta la arquitectura interna mas alla de la etiqueta transformers y el pipeline conversacional; no se detallan numero de capas, dimensiones de atencion ni tipo de atencion (global, local o hibrida). Tampoco se especifica la longitud de contexto nativa.

El rasgo definitorio del modelo es su proceso de modificacion: las etiquetas heretic, uncensored, decensored y abliterated indican que se ha aplicado una tecnica de ablacion de direcciones de rechazo sobre los pesos, orientada a suprimir respuestas evasivas y el alineamiento de seguridad del modelo original. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO posteriores a la ablacion. Las cuantizaciones de este repositorio se generaron con ficheros imatrix (incluido el imatrix.gguf de 0,1 GB para crear cuantizaciones propias), lo que mejora la calidad por bit frente a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Capacidades multimodales de vision (el autor indica que es un modelo de vision y remite a los ficheros mmproj del repositorio estatico).
- Comportamiento desalineado: responde sin los filtros de rechazo tipicos del modelo base, orientado a contenido sin censura.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Audio: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como referencia para estudiar como la ablacion de direcciones de rechazo afecta al comportamiento y a la calidad de las respuestas, comparandolo con el Gemma 4 original.
- Despliegue en hardware consumer: la cuantizacion i1-Q4_K_M (18,8 GB) permite ejecutar un modelo de 31B en una GPU con 24 GB de VRAM, algo inviable con los pesos en precision completa.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas sensibles que el modelo base rechazaria, usando la variante Q5_K_M (21,9 GB) para preservar calidad.
- Prototipado de asistentes conversacionales en ingles: con llama.cpp u Ollama, empleando i1-Q4_K_S (17,9 GB) como equilibrio entre tamano, velocidad y calidad.
- Analisis de imagenes en local: aprovechando la capacidad de vision con los ficheros mmproj del repositorio estatico, para tareas de descripcion o extraccion de informacion de capturas.
- Evaluacion de cuantizaciones: el fichero imatrix.gguf y el catalogo completo permiten medir la degradacion de perplejidad entre tipos de cuantizacion sobre el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de fichero mas overhead de contexto):
  - i1-IQ1_S (7,3 GB): ~8 GB de VRAM.
  - i1-IQ2_M (11,0 GB): ~12 GB de VRAM.
  - i1-IQ3_M (14,5 GB): ~16 GB de VRAM.
  - i1-Q4_K_M (18,8 GB): ~20-22 GB de VRAM.
  - i1-Q5_K_M (21,9 GB): ~24 GB de VRAM.
  - i1-Q6_K (25,3 GB): ~28 GB de VRAM.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para cuantizaciones Q4 y Q5; A100 40/80 GB o H100 para Q6_K y para mayor contexto.
- Cabe en GPU consumer: si, desde una RTX 3060 de 12 GB con IQ2 o IQ3, hasta una RTX 4090 con Q4_K_M o Q5_K_M. Las cuantizaciones IQ1 e IQ2 de menor tamano permiten incluso GPUs de 8 GB, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (endpoints_compatible segun las etiquetas). vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-31b-it-sparrow-i1-GGUF (este) | 30,7B | no disponible | apache-2.0 / Gemma 4 | GGUF imatrix | Variante abliterated, vision, solo ingles |
| gemma-4-31b-it-sparrow-GGUF (mradermacher) | 30,7B | no disponible | apache-2.0 / Gemma 4 | GGUF estatico | Mismo modelo base, cuantizaciones estaticas y ficheros mmproj |
| scronkfinkle/gemma-4-31b-it-sparrow | 30,7B | no disponible | apache-2.0 / Gemma 4 | safetensors | Modelo base sin cuantizar del que deriva esta coleccion |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- Modelo abliterated: la supresion del alineamiento de seguridad implica que puede generar contenido danino, ilegal o inexacto sin filtros; no es apto para produccion orientada al publico sin capas de moderacion externas.
- Sesgos conocidos: no documentados, pero hereda los sesgos del Gemma 4 original y los de su dataset de entrenamiento.
- Riesgo de alucinacion: no cuantificado; el proceso de ablacion puede degradar la coherencia y aumentar la fabulacion.
- Limitacion de idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no disponible; conviene verificarla en el modelo base antes de disenar aplicaciones con contexto largo.
- Licencia: aunque la etiqueta indica apache-2.0, el enlace apunta a los terminos de Gemma 4 de Google, que pueden imponer restricciones de uso comercial; verificar antes de desplegar.
- Las cuantizaciones IQ1 e IQ2 (7-11 GB) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- El repositorio ocupa 334,8 GB; descargar solo las variantes necesarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/gemma-4-31b-it-sparrow-i1-GGUF
- Modelo base: https://huggingface.co/scronkfinkle/gemma-4-31b-it-sparrow
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/gemma-4-31b-it-sparrow-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-31b-it-sparrow-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
