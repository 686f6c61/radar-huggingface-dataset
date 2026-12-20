# mradermacher/Iris-12B-v1.3.3-i1-GGUF

## Resumen

Iris-12B-v1.3.3-i1-GGUF es una coleccion de cuantizaciones GGUF con calibracion imatrix del modelo base Lambent/Iris-12B-v1.3.3, publicada por el usuario mradermacher. El modelo base es un transformer de 11.907.350.576 parametros (aproximadamente 12B) orientado a conversacion y con soporte declarado de vision, segun la model card del cuantizador. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

El interes de esta publicacion no esta en el modelo en si, sino en el catalogo de cuantizaciones: cubre desde 3,1 GB (i1-IQ1_S) hasta 9,9 GB (i1-Q6_K), lo que permite ejecutar un modelo de 12B en GPU de consumo y en CPU con llama.cpp. El repositorio incluye tambien el fichero imatrix empleado para generar las cuantizaciones, util para quien quiera producir sus propias variantes.

La relevancia practica es la de siempre en este tipo de repositorios: disponer de pesos GGUF listos para usar con llama.cpp, Ollama o cualquier runtime compatible, sin necesidad de cuantizar uno mismo. No hay informacion publicada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles); el modelo base se etiqueta como vision-language |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Lambent/Iris-12B-v1.3.3: no se indica si emplea atencion estandar, atencion lineal, GQA, ni el numero de capas o dimensiones de los estados ocultos. La model card del cuantizador solo declara que se trata de un modelo de vision ("This is a vision model"), que los ficheros mmproj correspondientes, si existen, se encuentran en el repositorio de cuantizaciones estaticas (mradermacher/Iris-12B-v1.3.3-GGUF), y que el modelo base esta orientado a conversacion.

Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica innovacion tecnica documentada en esta publicacion es el uso de calibracion imatrix (importancia de pesos por matriz) para generar las cuantizaciones, lo que segun el autor produce cuantizaciones de mayor calidad que las estaticas a igual tamano. El repositorio incluye el fichero imatrix de 0,1 GB para reproducir el proceso.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del modelo base.
- Capacidad multimodal (vision) declarada por el cuantizador, condicionada a disponer de los ficheros mmproj del repositorio estatico.
- Razonamiento y codigo: no disponible, no hay informacion publicada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama usando la cuantizacion i1-Q4_K_M (7,5 GB) en una GPU de consumo, ofreciendo respuestas conversacionales sin depender de API externa.
- Prototipado rapido en portatil: la variante i1-IQ3_M (5,8 GB) o i1-Q3_K_M (6,2 GB) permite cargar un modelo de 12B en GPUs de 8 GB o en CPU con RAM suficiente, adecuado para pruebas de concepto.
- Evaluacion de calidad de cuantizaciones: el repositorio incluye 24 variantes de cuantizacion y el fichero imatrix, lo que permite comparar perplejidad y calidad entre IQ1 e IQ6 en un mismo modelo y decidir el compromiso tamano/calidad para un despliegue concreto.
- Analisis de imagenes en local (si se usan los mmproj del repo estatico): el modelo base se declara como vision-language, por lo que puede emplearse para descripcion de imagenes o preguntas visuales en entornos sin conexion, siempre que se verifique la disponibilidad de los proyectores.
- Generacion de texto en pipelines offline: al ser GGUF y Apache 2.0, puede integrarse en herramientas de escritorio o scripts de procesamiento por lotes sin restricciones de licencia comercial.
- Banco de pruebas para comparar runtimes: las distintas cuantizaciones (Q4_0, Q4_K_S, Q4_K_M, IQ4_XS) permiten medir throughput y latencia en llama.cpp, Ollama o servidores compatibles con GGUF y elegir la configuracion optima para un hardware dado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto. Para i1-IQ1_S (3,1 GB) ~4 GB; i1-IQ2_M (4,5 GB) ~5,5 GB; i1-IQ3_M (5,8 GB) ~7 GB; i1-Q4_K_M (7,5 GB) ~8,5-9 GB; i1-Q5_K_M (8,6 GB) ~10 GB; i1-Q6_K (9,9 GB) ~11-12 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080/4090 16-24 GB para cuantizaciones Q4_K_M a Q6_K; A100/H100 para despliegues con contexto largo o multiples usuarios.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con cuantizaciones IQ2/IQ3, y en 12 GB con Q4_K_M o Q5_K_M. En CPU, las variantes IQ2 e IQ3 son viables con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con transformers o vLLM si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Iris-12B-v1.3.3-i1-GGUF | ~12B | No disponible | Apache 2.0 | GGUF (24 cuantizaciones) | Vision declarada; solo ingles |
| Lambent/Iris-12B-v1.3.3 (base) | ~12B | No disponible | Apache 2.0 | Transformers/safetensors | Modelo original sin cuantizar |
| mradermacher/Iris-12B-v1.3.3-GGUF | ~12B | No disponible | Apache 2.0 | GGUF estatico | Contiene los mmproj para vision |
| Otros modelos 12B GGUF (p. ej. Mistral/Llama de 12-13B) | ~12-13B | 4K-128K segun modelo | Apache 2.0 o licencia propia | GGUF | Comparativa no verificada con datos de esta ficha |

La comparativa con alternativas concretas no puede detallarse porque la informacion proporcionada no incluye benchmarks ni especificaciones de contexto del modelo base.

## Limitaciones y advertencias

- Solo ingles: los metadatos del Hub declaran unicamente el idioma en, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no hay datos de evaluacion; como cualquier modelo de 12B sin benchmarks publicados, debe validarse antes de uso en produccion.
- Capacidad de vision condicionada: el cuantizador indica que los mmproj estan en el repositorio estatico; sin ellos, la entrada multimodal no funcionara.
- Cuantizaciones de baja precision: IQ1_S, IQ1_M y Q2_K_S tienen calidad degradada segun las notas del propio autor ("for the desperate", "very low quality"); no son recomendables para tareas sensibles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la model card de Lambent/Iris-12B-v1.3.3.
- Fecha de creacion del repositorio (2026-07-29) y actualizacion (2026-12-19) sugieren un modelo reciente con poca validacion comunitaria: solo 1 like y 4245 descargas en el momento de la consulta.
- No hay informacion sobre longitud de contexto, tool calling ni modo de razonamiento; no asumir estas capacidades en integraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Iris-12B-v1.3.3-i1-GGUF
- Modelo base: https://huggingface.co/Lambent/Iris-12B-v1.3.3
- Cuantizaciones estaticas (y mmproj): https://huggingface.co/mradermacher/Iris-12B-v1.3.3-GGUF
- Vista general de descargas: https://hf.tst.eu/model#Iris-12B-v1.3.3-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos al cuantizador: https://huggingface.co/mradermacher/model_requests
