# developershutt/byte-pii

## Resumen

byte-pii es un modelo de deteccion de informacion personal identificable (PII) desarrollado por el usuario de Hugging Face developershutt. A diferencia de los enfoques habituales de token classification, funciona sin tokenizador: lee directamente los bytes UTF-8 del texto, aprende por si mismo donde empiezan las unidades de significado y etiqueta cada byte con uno de los 55 tipos de PII definidos en el dataset Nemotron-PII. Esto elimina los desalineamientos tipicos entre subtokens y caracteres, un problema clasico al anonimizar textos con acentos, alfabetos no latinos o formatos estructurados.

El modelo parte de jhu-clsp/mmBERT-small, un encoder multilingue, y lo adapta con una arquitectura personalizada de dos etapas: una cabeza de fronteras que segmenta los bytes en unidades y un encoder mmBERT-small de 22 capas que clasifica cada unidad. Con 52,3 millones de parametros y 209 MB en float32, es lo bastante pequeno para ejecutarse en CPU, lo que lo hace atractivo para pipelines de desidentificacion en local sin enviar datos a terceros.

Es relevante ahora porque la deteccion de PII multilingue con offsets exactos es un requisito creciente en cumplimiento normativo (RGPD, HIPAA) y en el preprocesado de datos para entrenamiento de modelos. El modelo cubre siete idiomas (ingles, frances, espanol, aleman, italiano, portugues y neerlandes) y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida byte-level: embeddings de n-gramas de bytes + 3 bloques convolucionales + cabeza de fronteras + encoder mmBERT-small (22 capas) + 2 bloques convolucionales + decodificacion Viterbi restringida |
| Parametros totales | 52.329.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 5.730 bytes por ventana (aproximadamente 1.536 subtokens); documentos mas largos se procesan en ventanas solapadas y se reconstruyen |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr, es, de, it, pt, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (arquitectura PyTorch personalizada, requiere `infer.py` del repositorio) |

## Arquitectura y entrenamiento

La arquitectura es un diseno a medida que prescinde del tokenizador. Los bytes UTF-8 de entrada pasan por embeddings de n-gramas de bytes y tres bloques convolucionales; una cabeza de fronteras decide donde comienza cada unidad de significado (unidades aproximadamente 1,5 veces mas largas que los tokens de mmBERT, lo que deja una ventana de 5.730 bytes en torno a 1.000 unidades, muy por debajo de las 8.192 posiciones del encoder). Las unidades se agrupan mediante pooling (media y maximo) y se procesan con 22 capas de mmBERT-small, cuyo vocabulario y tabla de embeddings se han eliminado: el encoder solo ve vectores de unidades construidos a partir de bytes. La salida vuelve a los bytes mediante dos bloques convolucionales que asignan una etiqueta BIO por byte (111 etiquetas), seguida de decodificacion Viterbi restringida (I-x solo tras B-x o I-x) para producir spans de caracteres exactos.

El entrenamiento combina tres modelos fine-tuned que comparten un punto de partida, promediados como model soup (0,45 x semilla 1 + 0,45 x semilla 2 + 0,10 x un modelo anterior). El promedio de dos semillas supero a la media de sus semillas en 12 de 14 medidas de benchmark, y el 10% del modelo anterior aporta robustez en textos cortos. El front end de bytes se entreno sin etiquetas sobre texto de Wikipedia en 110 idiomas para sustituir al tokenizador de mmBERT-small, y despues se adapto a la tarea. Los datos supervisados provienen de nvidia/Nemotron-PII, Wismut/nym-pii-multilingual-data y Wikipedia. Incluye una regla de marcado que fuerza el inicio de unidad cuando el texto cambia entre caracteres de markup (`<>"'{}[]=,;()|` y backtick) y otros caracteres, lo que evita que comillas y etiquetas se incluyan en los valores en JSON, XML, HTML y SQL.

## Capacidades

- Deteccion de PII con 55 tipos agrupados en personas, atributos sensibles, contacto, ubicacion, tiempo, organizaciones, identificadores gubernamentales y civiles, medicos, financieros y digitales.
- Offsets exactos a nivel de caracter (indices de code points de Python, `end` exclusivo), sin desalineamientos de subtokens, en cualquier escritura.
- Multilingue en siete idiomas: ingles, frances, espanol, aleman, italiano, portugues y neerlandes.
- Procesamiento de documentos largos mediante ventanas solapadas de 5.730 bytes con reconstruccion de spans.
- Sin prompts ni listas de etiquetas en inferencia: conjunto fijo de 55 etiquetas, nada se envia a servicios externos.
- Regla de markup integrada para separar valores de comillas y etiquetas en JSON, XML, HTML y SQL.
- Convenciones aprendidas: nombres y apellidos como spans separados, titulos ("Dr.", "Mme") excluidos del nombre, edad con unidad ("45 years"), numeros de seguridad social como `ssn`, una unica etiqueta por span.
- Interfaz de linea de comandos con opciones de redaccion (`--redact`), procesamiento de ficheros (`--file`), JSONL (`--jsonl`) y control de dispositivo e hilos (`--device cpu --threads 4`).
- No soporta tool calling, function calling, agentes, vision ni audio: es un modelo de token classification puro.

## Casos de uso

- Anonimizacion de historiales clinicos: el modelo detecta nombres, fechas de nacimiento, numeros de colegiado, numeros de historia clinica y telefonos con offsets exactos, lo que permite sustituir cada valor por una etiqueta preservando el resto del texto para investigacion o comparticion bajo HIPAA o RGPD.
- Cumplimiento del RGPD en atencion al cliente: integrado en el preprocesado de tickets y correos, redacta correos electronicos, telefonos, direcciones e identificadores fiscales antes de que los textos lleguen a sistemas de analitica o modelos externos.
- Preprocesado de datasets para entrenamiento: limpia corpus multilingues de PII antes de publicarlos o de usarlos para fine-tuning, con la ventaja de que los offsets a nivel de byte funcionan igual en espanol, frances o neerlandes sin ajustes por idioma.
- Desidentificacion de registros estructurados: la regla de markup fuerza fronteras en comillas y etiquetas, de modo que al procesar JSON, XML, HTML o SQL los valores se separan correctamente de la sintaxis y se puede redactar solo el contenido sensible.
- Procesamiento por lotes en local: al ejecutarse en CPU con 209 MB en float32, puede desplegarse en entornos air-gapped o en el propio portatil del analista, sin enviar datos a APIs de terceros; la CLI admite JSONL de entrada y salida para pipelines masivos.
- Enmascarado en herramientas de soporte y CRM: el modelo puede ejecutarse como paso previo en el logging de conversaciones para eliminar telefonos, correos y numeros de tarjeta antes de almacenar transcripciones.
- Analisis de documentos legales y financieros: deteccion de numeros de cuenta, IBAN/SWIFT-BIC, numeros de tarjeta, CVV y PIN en contratos o extractos para auditorias de privacidad.
- Evaluacion comparativa de sistemas de anonimizacion: sirve como referencia byte-level frente a enfoques basados en tokenizador en pruebas internas de calidad de redaccion.

## Benchmarks y rendimiento

La model card indica que, en las partes de tuning de 12 benchmarks publicos, el modelo se comparo con fastino/gliner2-privacy-filter-PII-multi bajo los mismos protocolos. En 35 celdas de benchmark e idioma, byte-pii esta claramente por delante en 23 y empatado en 12 (un empate significa que el intervalo de confianza pareado del 95% incluye cero); no esta por detras en ninguna. La unica cifra concreta publicada es MEDDOCAN AGE = 0,84. No se han publicado en la informacion disponible los valores numericos completos de MMLU, HumanEval, GSM8K ni del resto de benchmarks, por lo que no se presenta tabla comparativa de metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: 209 MB en float32 para los pesos; con overhead de activaciones, menos de 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de VRAM; el modelo usa GPU si esta disponible y, si no, CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer actual (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPU.
- Despliegue: el modelo es una arquitectura PyTorch personalizada y se carga con `infer.py` del repositorio, no con `transformers.AutoModel`. Requiere `torch`, `transformers>=4.48`, `safetensors`, `numpy` y `huggingface_hub`. La CLI admite `--device cpu --threads N`.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card senala que `predict` agrupa las ventanas de una lista de textos para maximizar throughput, por lo que conviene pasar lotes grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Idiomas |
|---|---|---|---|---|---|
| byte-pii (developershutt) | 52,3 M | 5.730 bytes por ventana | Byte-level sin tokenizador, 55 etiquetas | Apache 2.0 | 7 |
| fastino/gliner2-privacy-filter-PII-multi | no disponible | no disponible | Basado en GLiNER2, deteccion zero-shot con etiquetas | no disponible | multi |
| Modelos NER multilingues tipo mmBERT-small fine-tuned | ~50 M | limitado por tokenizador | Token classification clasica con tokenizador | variable | variable |

La comparacion directa publicada en la model card es con fastino/gliner2-privacy-filter-PII-multi: byte-pii gana en 23 de 35 celdas de benchmark e idioma y empata en 12, sin perder en ninguna. No se dispone de datos numericos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conjunto de etiquetas fijo de 55 tipos: no admite etiquetas personalizadas ni deteccion zero-shot de categorias nuevas sin reentrenar.
- Cobertura limitada a siete idiomas; el rendimiento en otras lenguas o escrituras no esta documentado, aunque la arquitectura de bytes en principio las procesa.
- Riesgo de alucinacion de spans: como cualquier modelo de clasificacion, puede marcar falsos positivos (por ejemplo, un numero que parece telefono) o dejar pasar PII ofuscada, partida o en formatos no vistos.
- Ventana de 5.730 bytes: los documentos largos dependen de la reconstruccion de ventanas solapadas, lo que puede introducir errores en fronteras entre ventanas.
- La model card advierte que los numeros de evaluacion muestran solo lo que los benchmarks miden; el rendimiento en dominios especificos (clinico, legal, financiero) puede diferir.
- Requiere cargar el modelo con `infer.py` del repositorio, no con `transformers.AutoModel`; esto complica la integracion con frameworks de serving estandar como vLLM o TGI, que no estan soportados de forma nativa.
- No se han publicado datos sobre sesgos por idioma, genero o etnia en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no impone restricciones de campo de uso.
- El modelo solo detecta y devuelve spans; la sustitucion o redaccion final (con `--redact` o por codigo propio) es responsabilidad del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/developershutt/byte-pii
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Paper de model soups (referenciado en la model card): https://arxiv.org/abs/2203.05482
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Wismut/nym-pii-multilingual-data: https://huggingface.co/datasets/Wismut/nym-pii-multilingual-data
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Modelo comparado fastino/gliner2-privacy-filter-PII-multi: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
