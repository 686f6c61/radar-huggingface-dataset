# mradermacher/Wicked-Irrlicht-Untied-26B-A4B-i1-GGUF

## Resumen

Wicked-Irrlicht-Untied-26B-A4B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base armstrong64/Wicked-Irrlicht-Untied-26B-A4B, un merge de tipo MoE (etiquetado como gemma4 y untied-head) orientado a escritura creativa y conversacion en ingles. El modelo base combina 25.971.339.550 parametros totales con aproximadamente 4.000 millones de parametros activos por token (sufijo A4B), lo que lo situa en la categoria de modelos dispersos de gran capacidad pero coste de inferencia reducido.

El repositorio ofrece cuantizaciones con imatrix (prefijo i1) en un rango muy amplio de tipos, desde IQ1_S (8,6 GB) hasta Q6_K (23,3 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPU de consumo con 12 GB de VRAM hasta estaciones de trabajo con 24 GB o mas. La relevancia actual radica en que permite ejecutar localmente un modelo de 26B con activacion de 4B mediante llama.cpp u Ollama, manteniendo un equilibrio razonable entre calidad y requisitos de memoria.

La informacion disponible es limitada: no se publican datos de licencia, contexto, composicion del dataset de entrenamiento ni resultados de benchmarks, por lo que esta ficha se centra en lo verificable a partir de los metadatos del Hub y de la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta gemma4, untied-head); detalles internos no disponibles |
| Parametros totales | 25.971.339.550 |
| Parametros activos | Aproximadamente 4.000 millones (sufijo A4B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Ingles (segun la model card del modelo base) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un merge construido con mergekit (etiquetas mergekit y merge), lo que indica que no se ha entrenado desde cero sino que combina pesos de modelos existentes. La etiqueta gemma4 sugiere una arquitectura de la familia Gemma, y el sufijo A4B junto con la etiqueta untied-head apuntan a un modelo de mezcla de expertos (MoE) con cabezas de salida no atadas (untied embeddings). No se dispone de informacion sobre el numero de expertos, la dimension del modelo, el numero de capas ni la longitud de contexto nativa.

Tampoco se han publicado datos sobre el dataset de entrenamiento, el numero de tokens procesados, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Las cuantizaciones i1 emplean un fichero imatrix (0,2 GB) generado para mejorar la calidad de las cuantizaciones de baja precision, una tecnica habitual en el ecosistema llama.cpp que pondera la importancia de cada tensor durante la cuantizacion. El cuantizador indica que este es un modelo de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico de cuantizaciones.

## Capacidades

- Generacion de texto en ingles, con enfasis declarado en escritura creativa y conversacion (tags creative-writing y conversational).
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible; el modelo base no documenta estas capacidades.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card del modelo base.
- Capacidad de vision: la model card del cuantizador menciona que es un modelo de vision y remite a los ficheros mmproj del repositorio estatico, aunque no se detallan las capacidades visuales concretas.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Escritura creativa y generacion de ficcion: el modelo esta etiquetado como creative-writing y es un merge orientado a este dominio; puede usarse para generar relatos, dialogos y continuaciones narrativas en ingles con un coste de inferencia bajo gracias a sus aproximadamente 4B parametros activos.
- Asistente conversacional local en ingles: con cuantizaciones Q4_K_M (17,3 GB) o Q5_K_M (19,7 GB) puede ejecutarse en una GPU de 24 GB y mantener conversaciones multi-turno, aunque la longitud de contexto no esta documentada y debe verificarse antes de desplegar.
- Prototipado de aplicaciones de texto en equipos de desarrollo sin GPU de datacenter: las cuantizaciones IQ3_S (12,6 GB) o Q4_K_S (16,0 GB) caben en GPU de consumo de 16-24 GB, lo que permite iterar sobre prompts y evaluar calidad antes de escalar.
- Generacion de contenido editorial en ingles: el modelo puede asistir en redaccion de articulos, guiones o material de marketing, con la advertencia de que no hay benchmarks que respalden la calidad frente a alternativas.
- Experimentacion con tecnicas de merge y cuantizacion: el repositorio incluye el fichero imatrix y una amplia gama de cuantizaciones, lo que lo convierte en un caso de estudio util para investigadores que quieran comparar el impacto de distintos niveles de cuantizacion en un MoE de 26B.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ2_M (10,8 GB) o IQ3_XXS (11,7 GB) permiten ejecutar el modelo en GPU de 12 GB, sacrificando calidad, para tareas de generacion de texto no criticas.
- Evaluacion de modelos de vision en local: si se descargan los ficheros mmproj del repositorio estatico, podria emplearse para tareas de descripcion de imagenes o analisis visual, aunque no hay documentacion que confirme el alcance de estas capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 9 GB (i1-IQ1_M, 9,0 GB) y 24 GB (i1-Q6_K, 23,3 GB), dependiendo de la cuantizacion y del contexto utilizado. Para una calidad razonable se recomienda i1-Q4_K_M (17,3 GB) o i1-Q5_K_M (19,7 GB).
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) para cuantizaciones Q4_K_M a Q6_K; RTX 4080 o 4070 Ti (16 GB) para Q4_K_S (16,0 GB); RTX 3060 12 GB para cuantizaciones IQ3_S (12,6 GB) o IQ2_M (10,8 GB); A100 o H100 para despliegues de mayor concurrencia o contexto extendido.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores con cuantizaciones IQ2/IQ3, y en tarjetas de 24 GB con cuantizaciones Q4_K_M o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los pesos originales en safetensors del modelo base pueden servirse con vLLM o TGI si la arquitectura MoE esta soportada por esas herramientas.
- Latencia y throughput estimados: no disponibles. Al tratarse de un MoE con aproximadamente 4B parametros activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de MoE de ~26B totales con ~4B activos, similar en concepto a otros modelos dispersos de la familia Gemma o Mixtral, pero no se pueden establecer comparaciones cuantitativas sin datos de rendimiento.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Irrlicht-Untied-26B-A4B-i1-GGUF | 25,97B | ~4B | No disponible | No disponible | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base armstrong64/Wicked-Irrlicht-Untied-26B-A4B antes de cualquier despliegue en produccion.
- Modelo de merge sin documentacion de entrenamiento: al ser un merge construido con mergekit, no hay garantia de coherencia en dominios distintos de la escritura creativa, y el comportamiento en tareas de razonamiento o codigo es incierto.
- Solo ingles: la model card declara unicamente el idioma ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas que requieran ventanas largas sin verificar experimentalmente el contexto soportado.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion; en un modelo de merge orientado a ficcion, este riesgo puede ser especialmente relevante en tareas factuales.
- Cuantizaciones de muy baja precision: las variantes IQ1 e IQ2 (8,6-10,8 GB) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality".
- Capacidades de vision no verificadas: aunque la model card menciona que es un modelo de vision, no se detallan los ficheros mmproj ni se confirma su disponibilidad en el repositorio estatico.
- Sin soporte documentado de tool calling ni agentes: no se recomienda su uso en pipelines que dependan de function calling sin validacion previa.
- Repositorio de gran tamano (309 GB): la descarga completa de todas las cuantizaciones es inviable en la mayoria de entornos; debe seleccionarse una unica variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Wicked-Irrlicht-Untied-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/armstrong64/Wicked-Irrlicht-Untied-26B-A4B
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Wicked-Irrlicht-Untied-26B-A4B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Wicked-Irrlicht-Untied-26B-A4B-i1-GGUF
- Fichero imatrix: https://huggingface.co/mradermacher/Wicked-Irrlicht-Untied-26B-A4B-i1-GGUF/resolve/main/Wicked-Irrlicht-Untied-26B-A4B.imatrix.gguf
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
