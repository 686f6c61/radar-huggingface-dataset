# mradermacher/CTRL-26B-A3B-GGUF

## Resumen

CTRL-26B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Expedient AI, publicado bajo licencia Apache 2.0. Con 26.070.385.152 parametros totales y aproximadamente 3.000 millones de parametros activos por token (segun el sufijo A3B de su nombre), esta disenado para ofrecer un equilibrio entre capacidad de razonamiento y eficiencia computacional en inferencia. La ficha que nos ocupa es la version cuantizada en formato GGUF elaborada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo destaca por combinar varias caracteristicas tecnicas poco habituales en su rango: arquitectura MoE con capas recurrentes ("looped"), soporte de contexto largo, capacidades de vision (se incluyen ficheros mmproj para el codificador multimodal) y una variante de pesos en formato NVFP4. Esta orientado principalmente al idioma ingles y se distribuye con la etiqueta de conversacional, lo que sugiere un ajuste para dialogos multi-turno.

La relevancia actual de esta ficha radica en que pone a disposicion de la comunidad un modelo de 26B parametros con activacion dispersa en cuantizaciones que van desde 11 GB (Q2_K) hasta 27,9 GB (Q8_0), lo que lo hace viable en GPUs de consumo de gama alta y en configuraciones multi-GPU. El repositorio acumula mas de 3300 descargas, lo que indica un interes real por parte de la comunidad de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con capas recurrentes ("looped"), transformer |
| Parametros totales | 26.070.385.152 |
| Parametros activos | aproximadamente 3.000 millones (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible (etiquetado como "long-context" en la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; variantes i1 (imatrix) en repositorio separado; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta ficha); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible indica que CTRL-26B-A3B emplea una arquitectura Mixture of Experts con capas recurrentes ("looped"), una variante que reutiliza bloques del transformer en varias pasadas para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. El modelo cuenta con 26.070 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card tambien menciona soporte de vision, materializado en los ficheros mmproj incluidos en este repositorio GGUF, y una variante de pesos en NVFP4 en el modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste instruccional. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o mecanismos de atencion lineal mas alla de la mencion a contexto largo y capas recurrentes. Cualquier afirmacion adicional sobre el proceso de entrenamiento seria especulativa y no se incluye en esta ficha.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" de la model card.
- Razonamiento y respuesta a instrucciones en ingles, idioma principal declarado.
- Procesamiento de imagenes mediante el codificador multimodal incluido (ficheros mmproj Q8_0 y f16), lo que habilita tareas de vision-lenguaje.
- Manejo de contexto largo, segun la etiqueta "long-context" (longitud exacta no disponible).
- Arquitectura MoE con activacion dispersa, que reduce el coste de inferencia por token.
- No se confirma soporte de tool calling, function calling ni razonamiento agentico multi-paso en la informacion disponible.
- No se confirma modo de razonamiento explicito (thinking mode), soporte de audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Asistente conversacional local: con cuantizaciones Q4_K_M de 17,6 GB, el modelo puede desplegarse en una RTX 4090 o en configuraciones multi-GPU para mantener dialogos multi-turno en ingles con contexto largo, adecuado para prototipos de atencion al cliente sin dependencia de la nube.
- Analisis de documentos e imagenes: gracias al codificador multimodal (mmproj), puede emplearse para extraer informacion de capturas, diagramas o documentos escaneados combinando texto e imagen en la misma consulta.
- Procesamiento de contexto extenso: la etiqueta long-context sugiere su uso en resumen y extraccion de informacion sobre documentos largos, contratos o transcripciones, siempre que se valide empiricamente la ventana real soportada.
- Investigacion en arquitecturas MoE y recurrentes: el modelo sirve como banco de pruebas para estudiar el comportamiento de capas "looped" y activacion dispersa en tareas de generacion, comparando con MoE convencionales.
- Inferencia en hardware de consumo: las cuantizaciones Q2_K a Q4_K permiten ejecutar el modelo en GPUs de 12-24 GB mediante llama.cpp u Ollama, util para laboratorios con recursos limitados.
- Generacion de texto en pipelines offline: integrable en flujos batch de redaccion, clasificacion o parafraseo en ingles donde no se requiera latencia interactiva y se prefiera ejecucion local por privacidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes GGUF mas imatrix, lo que facilita estudios de degradacion de calidad frente a tamano, utiles para equipos que calibran despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 11,0 GB; Q3_K_S 12,7 GB; Q3_K_M 13,8 GB; Q3_K_L 14,3 GB; IQ4_XS 14,9 GB; Q4_K_S 16,2 GB; Q4_K_M 17,6 GB; Q5_K_S 18,7 GB; Q5_K_M 20,0 GB; Q6_K 23,6 GB; Q8_0 27,9 GB. Anadir aproximadamente 0,4-0,7 GB si se usa el codificador multimodal mmproj.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_S con margen; RTX 3090 (24 GB) para Q5_K_M; A100 40 GB o H100 para Q8_0 con contexto largo; configuraciones multi-GPU (2x RTX 4090 o 2x RTX 3090) para Q6_K y Q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB con Q2_K, de 16 GB con Q3_K_L o IQ4_XS, y de 24 GB con Q4_K_M, Q5_K_S y Q5_K_M. Para Q6_K y Q8_0 se recomienda 32 GB o mas de VRAM agregada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de suficiente VRAM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con aproximadamente 3.000 millones de parametros activos, se espera un throughput notablemente superior al de un modelo denso de 26B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| CTRL-26B-A3B (esta ficha) | 26,07 B | aprox. 3 B | no disponible (long-context) | Apache 2.0 | GGUF, safetensors |
| Mixtral 8x7B | 46,7 B | aprox. 12,9 B | 32 K | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | 14,3 B | aprox. 2,7 B | 32 K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7 B | aprox. 2,4 B | 32 K | DeepSeek License | safetensors |

La comparativa se limita a parametros, contexto y licencia, ya que no se dispone de resultados de benchmarks del modelo que permitan contrastar rendimiento. CTRL-26B-A3B se situa en un punto intermedio entre Qwen1.5-MoE-A2.7B y Mixtral 8x7B en numero de parametros totales, con una proporcion de activacion similar a la de Qwen1.5-MoE. Su principal diferenciador frente a estas alternativas es la combinacion de vision, capas recurrentes y etiqueta long-context en un unico paquete Apache 2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado predominantemente en ingles, es probable que presente sesgos culturales y linguisticos de ese dominio.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir afirmaciones factualmente incorrectas, especialmente en tareas de conocimiento especializado.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud exacta de contexto no se especifica, por lo que la etiqueta "long-context" debe validarse empiricamente antes de confiar en ella en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; conviene revisar los terminos del modelo base expedient-ai/CTRL-26B-A3B por si anaden condiciones adicionales.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma apreciable segun las notas del autor; para produccion se recomienda Q4_K_M o superior. El rendimiento de las capas recurrentes y del modo vision en runtimes GGUF puede variar entre implementaciones, por lo que se aconseja validar en el runtime objetivo.
- La model card no documenta el proceso de entrenamiento ni evaluaciones de seguridad, lo que dificulta la auditoria del modelo para despliegues regulados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CTRL-26B-A3B-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-26B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/CTRL-26B-A3B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#CTRL-26B-A3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
