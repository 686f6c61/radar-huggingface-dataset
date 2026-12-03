# mradermacher/Inkling-2-Mini-i1-GGUF

## Resumen

Inkling-2-Mini-i1-GGUF es la distribucion en formato GGUF del modelo Inkling-2-Mini desarrollado por Thinking Machines, publicada por el usuario mradermacher. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura de mezcla de expertos (MoE) y 26.070.385.152 parametros totales, orientado a tareas conversacionales y de comprension de imagenes combinadas con texto. Esta version concreta no es un modelo nuevo, sino una recuantizacion optimizada del modelo base original, pensada para su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta publicacion radica en que pone al alcance de equipos con GPUs de gama alta consumer un modelo multimodal de 26 mil millones de parametros en cuantizaciones que van desde los 8,7 GB (IQ1_S) hasta los 23,6 GB (Q6_K). El uso de cuantizaciones con imatrix (marcadas con el prefijo i1) permite conservar mas calidad que las cuantizaciones estaticas equivalentes, lo que resulta especialmente util en los rangos bajos de bits por peso.

El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales, y declara soporte unicamente para el idioma ingles. La ficha se centra en la version GGUF; los datos de arquitectura interna, contexto y entrenamiento del modelo base no estan detallados en la informacion disponible y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal, image-text-to-text |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Tamano del repositorio | 311,6 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Cuantizador | mradermacher |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos (MoE) con capacidades multimodales de tipo image-text-to-text, segun las etiquetas declaradas en la model card. Esto implica que el modelo procesa simultaneamente entradas de imagen y texto y genera respuestas textuales. El numero total de parametros asciende a 26.070.385.152, aunque no se especifica cuantos de ellos estan activos por token, dato habitual en modelos MoE pero ausente en la informacion disponible.

La version aqui descrita es una recuantizacion con imatrix generada por mradermacher a partir del modelo original de Thinking Machines. El proceso de cuantizacion con imatrix utiliza una matriz de importancia calculada sobre un corpus de calibracion para asignar mas bits a los pesos mas relevantes, lo que mejora la calidad respecto a las cuantizaciones estaticas del mismo tamano. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes combinadas con texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Razonamiento multimodal: integracion de informacion visual y textual en una misma respuesta.
- Soporte de cuantizaciones de muy bajo bit (IQ1, IQ2) para entornos con recursos limitados.
- Compatibilidad con el ecosistema llama.cpp y herramientas derivadas (Ollama, LM Studio, etc.).
- Capacidades de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision avanzada o audio: solo vision confirmada; el resto no disponible.

## Casos de uso

- Descripcion automatica de imagenes en ingles: el modelo puede recibir una imagen y generar una descripcion textual detallada, util para sistemas de accesibilidad o catalogacion de contenido visual.
- Respuesta a preguntas sobre documentos escaneados: combinando OCR previo y entrada de imagen, el modelo puede responder preguntas sobre facturas, formularios o capturas de pantalla en ingles.
- Asistente conversacional multimodal en local: con la cuantizacion Q4_K_M (17,6 GB) puede desplegarse en una GPU consumer de 24 GB para mantener conversaciones que incluyan imagenes sin enviar datos a la nube.
- Moderacion de contenido visual: el modelo puede analizar imagenes y texto asociado para detectar contenido inapropiado en plataformas, ejecutandose en infraestructura propia gracias a la licencia Apache 2.0.
- Prototipado rapido de aplicaciones vision-lenguaje: las cuantizaciones IQ2 e IQ3 (entre 9,7 y 14,3 GB) permiten experimentar en GPUs de 12-16 GB antes de escalar a la version completa.
- Analisis de capturas de pantalla en herramientas de soporte tecnico: el modelo puede interpretar la imagen de una pantalla de error y generar una explicacion o pasos de resolucion en ingles.
- Investigacion en eficiencia de cuantizacion: la disponibilidad de 24 variantes de cuantizacion con imatrix permite estudiar el compromiso entre tamano y calidad en un modelo MoE multimodal de 26B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin overhead de contexto):
  - IQ1_S: ~8,7 GB
  - IQ2_M: ~10,8 GB
  - IQ3_S: ~12,7 GB
  - IQ4_XS: ~14,5 GB
  - Q4_K_M: ~17,6 GB
  - Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; RTX 4080/4070 Ti Super (16 GB) para Q4_K_S e IQ4_XS; RTX 4060 Ti 16 GB o RTX 3080 12 GB para IQ3_M e IQ3_S; A100/H100 para despliegues concurrentes con contexto largo.
- Cabe en GPU consumer: si, desde IQ1_S (8,7 GB) en GPUs de 12 GB, hasta Q6_K (23,6 GB) en GPUs de 24 GB. Las cuantizaciones IQ1 e IQ2 requieren al menos 10-12 GB de VRAM para dejar margen al contexto y al proyector multimodal.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Nota sobre vision: los ficheros mmproj necesarios para el procesamiento de imagenes se encuentran en el repositorio estatico https://huggingface.co/mradermacher/Inkling-2-Mini-GGUF, no en este repositorio i1.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas del modelo base que permitan una comparacion cuantitativa fiable con alternativas de la misma categoria. Se indica a continuacion una comparacion estructural basica.

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini (este, GGUF) | 26,07 B | MoE multimodal | no disponible | Apache 2.0 | GGUF |
| Modelo base Inkling-2-Mini | 26,07 B | MoE multimodal | no disponible | Apache 2.0 | safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de descripcion de imagenes con detalles finos o texto pequeno.
- Las cuantizaciones IQ1 e IQ2 (por debajo de 11 GB) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate". No se recomiendan para produccion.
- La cuantizacion Q2_K_S esta marcada por el autor como "very low quality".
- El repositorio i1 no incluye los ficheros mmproj para vision; deben descargarse del repositorio estatico, lo que anade un paso de configuracion.
- No se dispone de informacion sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Aunque la licencia Apache 2.0 permite uso comercial, el usuario debe verificar las condiciones del modelo base original en thinkingmachines/Inkling-2-Mini.
- El tamano del repositorio (311,6 GB) implica un coste de almacenamiento y ancho de banda considerable si se descargan varias cuantizaciones.
- No hay datos publicados de rendimiento (benchmarks) que permitan validar la calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face (esta version): https://huggingface.co/mradermacher/Inkling-2-Mini-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Inkling-2-Mini-i1-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
