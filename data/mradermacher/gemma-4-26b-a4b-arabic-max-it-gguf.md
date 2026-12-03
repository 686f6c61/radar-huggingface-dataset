# mradermacher/Gemma-4-26B-A4B-Arabic-Max-It-GGUF

## Resumen

Gemma-4-26B-A4B-Arabic-Max-It-GGUF es la distribucion en formato GGUF del modelo noman-asif/Gemma-4-26B-A4B-Arabic-Max-It, un ajuste fino de la familia Gemma 4 orientado especificamente al idioma arabe y al dialecto saudita. El modelo original ha sido entrenado con tecnicas de QLoRA y DPO sobre dos conjuntos de datos propios: Arabic-Reasoning-Instruct-30k y Arabic-Preference-DPO-6k. El resultado es un modelo conversacional que incorpora razonamiento explicito (chain-of-thought) en arabe y mantiene competencias en ingles.

La arquitectura subyacente es de tipo Mixture of Experts (MoE), con 25.233.142.046 parametros totales y una designacion "A4B" que indica aproximadamente 4.000 millones de parametros activos por token. Esta publicacion la realiza mradermacher, un conocido cuantizador de la comunidad de Hugging Face, que genera versiones estaticas en GGUF para facilitar el despliegue en llama.cpp y entornos de inferencia local. El repositorio incluye tambien suplementos multimodales (mmproj) en Q8_0 y f16, lo que sugiere capacidades de vision heredadas del modelo base.

El interes actual de esta ficha radica en que combina tres elementos poco frecuentes en un mismo paquete: un modelo MoE de gran tamano, especializacion en arabe con datos de razonamiento y preferencias, y disponibilidad en cuantizaciones que van desde Q2_K (10,7 GB) hasta Q8_0 (27,0 GB), lo que permite desplegarlo desde estaciones de trabajo con GPU de consumo hasta servidores con aceleradores profesionales. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; designacion "A4B" (aprox. 4B parametros activos) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | Aproximadamente 4.000 millones (segun designacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, identificado como Gemma 4 y con 25.233.142.046 parametros totales. La nomenclatura "A4B" indica que, aunque el modelo completo contiene unos 25.000 millones de parametros, solo aproximadamente 4.000 millones se activan por token durante la inferencia, lo que reduce el coste computacional respecto a un modelo denso equivalente. El ajuste fino se realizo sobre el modelo Gemma-4-26B-A4B mediante QLoRA, seguido de una fase de optimizacion de preferencias con DPO (Direct Preference Optimization) usando el dataset Arabic-Preference-DPO-6k. La fase de instruccion y razonamiento empleo Arabic-Reasoning-Instruct-30k, un conjunto de 30.000 ejemplos orientado a generar cadenas de pensamiento en arabe.

La model card del repositorio no detalla el numero total de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas adicionales como decodificacion especulativa o atencion lineal. La presencia de archivos mmproj en el repositorio GGUF indica que el modelo conserva la torre de vision del Gemma 4 original, aunque la model card no describe el entrenamiento multimodal ni el rendimiento en tareas visuales. Los tags incluyen "vllm", lo que sugiere compatibilidad con el motor de inferencia vLLM para el modelo base en safetensors, y "saudi-dialect", que indica un enfasis en el arabe coloquial de Arabia Saudi mas alla del arabe estandar moderno.

## Capacidades

- Generacion de texto conversacional en arabe estandar y dialecto saudita, con capacidad de responder en ingles.
- Razonamiento explicito mediante cadenas de pensamiento (chain-of-thought) en arabe, entrenado especificamente para ello con el dataset Arabic-Reasoning-Instruct-30k.
- Optimizacion de preferencias con DPO, orientada a respuestas mas alineadas con expectativas humanas en contextos arabes.
- Capacidades multimodales heredadas del modelo base, evidenciadas por los archivos mmproj incluidos (vision, aunque no documentada en la model card).
- Soporte de conversacion multi-turno (tag "conversational").
- Compatibilidad con vLLM para el modelo base en safetensors, segun los tags del repositorio.
- No se documenta soporte explicito de tool calling, function calling ni capacidades de agente en la informacion disponible.

## Casos de uso

- Atencion al cliente en dialecto saudita: el modelo puede gestionar conversaciones multi-turno con usuarios que emplean arabe coloquial de Arabia Saudi, un registro que los modelos genericos suelen tratar deficientemente. Su entrenamiento con datos de preferencias lo hace adecuado para respuestas alineadas con expectativas culturales locales.
- Asistentes de razonamiento en arabe: gracias al entrenamiento con cadenas de pensamiento, puede emplearse en tareas que requieren explicar pasos intermedios (resolucion de problemas, analisis de casos) en arabe, por ejemplo en plataformas educativas o de soporte tecnico.
- Procesamiento de documentos y consultas en arabe: integrado en pipelines de recuperacion aumentada (RAG) para responder preguntas sobre corpus en arabe, con la ventaja de que las cuantizaciones Q4_K_S y Q4_K_M (15,6 y 16,9 GB) caben en GPUs de consumo de gama alta.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q2_K (10,7 GB) y Q3_K_S (12,3 GB) permiten ejecutar el modelo en equipos con 12-16 GB de VRAM, lo que facilita prototipado y pruebas sin infraestructura de servidor.
- Traduccion y adaptacion de contenido arabe-ingles: el modelo maneja ambos idiomas y puede emplearse para localizar contenido manteniendo el registro dialectal saudita cuando sea necesario.
- Investigacion en alineacion y preferencias para arabe: el uso de DPO sobre un dataset de 6.000 preferencias lo convierte en un punto de partida util para estudiar tecnicas de alineacion en lenguas de bajos recursos o con variacion dialectal.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 cuantizaciones distintas del mismo modelo, lo que permite medir el impacto de la compresion en calidad y latencia sobre una misma tarea en arabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~10,7 GB; Q3_K_S ~12,3 GB; Q3_K_M ~13,4 GB; Q3_K_L ~13,9 GB; IQ4_XS ~14,2 GB; Q4_K_S ~15,6 GB; Q4_K_M ~16,9 GB; Q5_K_S ~18,1 GB; Q5_K_M ~19,2 GB; Q6_K ~22,7 GB; Q8_0 ~27,0 GB. A estas cifras hay que sumar el suplemento multimodal si se usa vision (0,9 GB para mmproj-Q8_0, 1,3 GB para mmproj-f16) y el overhead de contexto.
- GPUs recomendadas: para Q8_0 y Q6_K, una RTX 4090 (24 GB) o A100/H100; para Q4_K_M y Q5_K_M, una RTX 4090 o RTX 3090 (24 GB) con margen; para Q2_K y Q3_K_S, GPUs de 12-16 GB como RTX 4070 Ti, RTX 4080 o RTX A4000.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y modelos con 16 GB o mas segun la cuantizacion. Las cuantizaciones Q2_K y Q3_K_S son las mas adecuadas para GPUs de 12 GB.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) para los archivos GGUF; vLLM para el modelo base en safetensors segun los tags del repositorio; transformers como libreria declarada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Arabic-Max-It (este) | 25.233.142.046 | ~4B (A4B) | no disponible | Apache 2.0 | GGUF y safetensors |
| Gemma 4 26B A4B base | no disponible en la informacion | ~4B (A4B) | no disponible | Apache 2.0 (heredada) | safetensors |
| Alternativas arabes de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas arabes de tamano similar en la informacion proporcionada. La comparativa se limita a la relacion con su modelo base, del que hereda arquitectura, licencia y capacidades multimodales, anadiendo el ajuste en arabe y dialecto saudita.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con datos de dialecto saudita, puede presentar sesgo hacia ese registro frente a otras variantes del arabe (magrebi, egipcio, levantino).
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir contenido facticamente incorrecto, especialmente en tareas de razonamiento largo en arabe.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el soporte se limita a arabe e ingles, sin cobertura documentada de otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener terminos adicionales que conviene verificar en el repositorio original de noman-asif.
- Caveat para produccion: las cuantizaciones Q2_K y Q3_K_M degradan la calidad (la propia model card marca Q3_K_M como "lower quality"); para produccion se recomienda Q4_K_M o superior. Las cuantizaciones ponderadas/imatrix estan en un repositorio separado (sufijo -i1) y pueden ofrecer mejor relacion calidad-tamano.
- La model card no documenta el rendimiento multimodal ni el contexto maximo, por lo que no se recomienda asumir capacidades de vision en produccion sin validacion previa.
- El repositorio tiene pocas descargas (2064) y un solo like, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-26B-A4B-Arabic-Max-It-GGUF
- Modelo base: https://huggingface.co/noman-asif/Gemma-4-26B-A4B-Arabic-Max-It
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Gemma-4-26B-A4B-Arabic-Max-It-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Gemma-4-26B-A4B-Arabic-Max-It-GGUF
- Dataset de instruccion y razonamiento: https://huggingface.co/datasets/noman-asif/Arabic-Reasoning-Instruct-30k
- Dataset de preferencias DPO: https://huggingface.co/datasets/noman-asif/Arabic-Preference-DPO-6k
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes del cuantizador: https://huggingface.co/mradermacher/model_requests
