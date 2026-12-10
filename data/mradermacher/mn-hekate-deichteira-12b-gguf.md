# mradermacher/MN-Hekate-Deichteira-12B-GGUF

## Resumen

MN-Hekate-Deichteira-12B-GGUF es la versión cuantizada en formato GGUF del modelo MN-Hekate-Deichteira-12B, un merge de modelos creado con la herramienta mergekit y publicado por la comunidad mergekit-community. Esta variante concreta ha sido generada por mradermacher, un conocido creador de cuantizaciones estáticas para el ecosistema llama.cpp. El modelo cuenta con 12.247.813.120 parámetros totales, lo que lo sitúa en la categoría de modelos de aproximadamente 12B, un tamaño manejable para hardware de consumo de gama alta.

El propósito de esta publicación es exclusivamente la distribución de pesos cuantizados: no se trata de un modelo entrenado desde cero, sino de una conversión a GGUF del merge original. Al ser un merge de modelos, sus capacidades heredan las de los modelos que lo componen, aunque la model card no detalla qué modelos se combinaron ni con qué método. El idioma declarado es únicamente inglés.

La relevancia de esta ficha radica en que permite desplegar un modelo de 12B en entornos locales mediante llama.cpp u Ollama, con opciones de cuantización desde Q2_K (4,9 GB) hasta Q8_0 (13,1 GB). No obstante, la ausencia de benchmarks, de licencia explícita y de documentación sobre el proceso de merge limita seriamente su evaluación rigurosa para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de un merge con mergekit; detalles no disponibles) |
| Parametros totales | 12.247.813.120 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (tambien existen pesos originales en safetensors en el repo base) |

## Arquitectura y entrenamiento

La informacion disponible no permite describir la arquitectura interna mas alla de que se trata de un modelo transformer de aproximadamente 12B parametros. El modelo base, mergekit-community/MN-Hekate-Deichteira-12B, fue generado mediante mergekit, una herramienta de fusion de modelos que combina los pesos de dos o mas modelos existentes sin entrenamiento adicional. La model card no especifica que modelos se fusionaron, ni el metodo de merge empleado (por ejemplo, SLERP, TIES, DARE o passthrough), ni los hiperparametros utilizados.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas. La publicacion de mradermacher se limita a la conversion de los pesos originales a formato GGUF mediante herramientas del ecosistema llama.cpp, con cuantizaciones estaticas (no imatrix); el autor remite a una publicacion separada con cuantizaciones ponderadas/imatrix para mayor calidad.

## Capacidades

- Generacion de texto conversacional: los tags del repositorio incluyen "conversational", lo que sugiere un ajuste orientado a dialogo, aunque no se detalla el formato de plantilla.
- Razonamiento y generacion de texto general: capacidades heredadas del merge, sin documentacion especifica.
- Soporte de tool calling / function calling: no disponible; no se menciona en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingues: limitadas al ingles segun el campo de idioma declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; no se mencionan.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse mediante infraestructura de inferencia estandar.

## Casos de uso

- Prototipado local de asistentes conversacionales: gracias a las cuantizaciones Q4_K_M (7,6 GB) y Q5_K_M (8,8 GB), el modelo puede ejecutarse en una GPU de consumo con 8-12 GB de VRAM mediante llama.cpp u Ollama, lo que permite iterar sobre prompts y plantillas de dialogo sin coste de API.
- Experimentacion con merges de modelos: investigadores interesados en estudiar el comportamiento de modelos fusionados con mergekit pueden usar esta version GGUF para comparar cualitativamente el merge frente a sus modelos progenitores, aunque sin benchmarks publicados la comparacion sera unicamente subjetiva.
- Generacion de texto en ingles para tareas creativas: el tag "conversational" y el enfoque en ingles lo hacen util para borradores, lluvia de ideas y redaccion asistida en entornos de escritorio con hardware modesto.
- Despliegue en estaciones de trabajo sin GPU dedicada: la cuantizacion Q2_K (4,9 GB) permite inferencia en CPU con RAM suficiente, adecuada para pruebas de concepto y demos internas de baja concurrencia.
- Evaluacion comparativa de tecnicas de cuantizacion: al ofrecer once variantes desde Q2_K hasta Q8_0, el repositorio sirve para medir el impacto de la cuantizacion en perplejidad y calidad de salida sobre un mismo modelo base.
- Fine-tuning ligero sobre pesos cuantizados: con herramientas como PEFT sobre las versiones de mayor precision (Q8_0, 13,1 GB) o sobre los safetensors originales, se podria adaptar el modelo a dominios concretos en ingles, siempre que la licencia del modelo base lo permita (dato no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K ~5 GB; Q4_K_M ~8 GB; Q5_K_M ~9 GB; Q6_K ~10,5 GB; Q8_0 ~13,5 GB (incluyendo overhead de contexto y cache KV).
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para Q4_K_M/Q5_K_M; RTX 4080/4090 o A100/H100 para Q8_0 con contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB de VRAM para cuantizaciones Q4 y Q5; Q8_0 requiere 16 GB o mas para contextos amplios.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion, sin datos publicados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MN-Hekate-Deichteira-12B-GGUF | 12,2B | no disponible | no disponible | GGUF | Merge comunitario, solo ingles, sin benchmarks |
| Mistral-Nemo-12B (referencia de tamano) | 12B | 128K | Apache 2.0 | safetensors, GGUF | Modelo entrenado oficialmente, multilingue, benchmarks publicos |
| Gemma-2-9B (referencia de tamano) | 9B | 8K | Gemma Terms | safetensors, GGUF | Modelo oficial de Google, benchmarks publicos |

La comparativa se ofrece unicamente por tamano, ya que no existen datos de rendimiento del modelo evaluado. No es posible establecer comparaciones de calidad sin benchmarks publicados.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni ninguna otra metrica, lo que impide evaluar su calidad frente a alternativas.
- Licencia no disponible: no se especifica la licencia del modelo base ni de la cuantizacion, lo que supone un riesgo legal para uso comercial; es imprescindible contactar con el autor del merge original antes de cualquier despliegue productivo.
- Solo ingles: el campo de idioma declara unicamente "en"; el rendimiento en castellano u otros idiomas es impredecible y probablemente deficiente.
- Origen incierto del merge: al no documentarse los modelos progenitores ni el metodo de merge, no se pueden heredar garantias sobre sesgos, datos de entrenamiento o restricciones de los modelos originales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano y agravado por la falta de evaluacion; no debe usarse en dominios de alta precision sin validacion humana.
- Contexto desconocido: se desconoce la longitud de contexto soportada, lo que complica el diseno de aplicaciones con documentos largos.
- Cuantizaciones bajas (Q2_K, Q3_K_S): el propio autor advierte que Q3_K_M tiene "lower quality"; las cuantizaciones por debajo de Q4 degradan notablemente la calidad en modelos de 12B.
- Repositorio de bajas descargas (135) y un solo like: escasa validacion por parte de la comunidad, lo que reduce la confianza en su robustez.
- Fecha de actualizacion futura (2026-12-09): el metadato de actualizacion es posterior a la fecha actual, lo que sugiere posible re-publicacion o error en el registro; conviene verificar la integridad de los archivos.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/MN-Hekate-Deichteira-12B-GGUF
- Modelo base (mergekit-community): https://huggingface.co/mergekit-community/MN-Hekate-Deichteira-12B
- Cuantizaciones imatrix del mismo modelo: https://huggingface.co/mradermacher/MN-Hekate-Deichteira-12B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#MN-Hekate-Deichteira-12B-GGUF
- Repositorio de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
