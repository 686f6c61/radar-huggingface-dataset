# developershutt/byte-pii

## Resumen

byte-pii es un modelo de deteccion de informacion personal identificable (PII) desarrollado por el usuario developershutt y publicado en Hugging Face bajo licencia Apache 2.0. Su particularidad es que prescinde del tokenizador: opera directamente sobre bytes UTF-8 en crudo, aprende por si mismo donde empiezan las unidades de significado y etiqueta cada byte con uno de los 55 tipos de PII definidos en el dataset Nemotron-PII. Esto elimina los desalineamientos tipicos entre subtokens y caracteres que afectan a los modelos basados en tokenizadores BPE.

El modelo parte de jhu-clsp/mmBERT-small, un encoder multilingue, y cuenta con 52.329.904 parametros (209 MB en float32), lo que le permite ejecutarse en CPU. Soporta siete idiomas (ingles, frances, espanol, aleman, italiano, portugues y neerlandes) y procesa ventanas de 5.730 bytes (aproximadamente 1.536 subtokens), con solapamiento para documentos mas largos.

Es relevante ahora porque aborda un problema de produccion muy concreto: la desidentificacion de textos en pipelines de datos, cumplimiento normativo (RGPD) y anonimizacion previa a entrenamiento de modelos. Su enfoque byte-level garantiza offsets exactos al caracter en cualquier escritura, algo critico cuando se redactan datos sensibles y no se puede permitir un desfase de un solo caracter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida byte-level: embeddings de n-gramas de bytes + 3 bloques convolucionales + cabecera de fronteras + 22 capas de mmBERT-small sobre unidades + 2 bloques convolucionales + etiquetado por byte (BIO, 111 etiquetas) |
| Parametros totales | 52.329.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 5.730 bytes por ventana (aprox. 1.536 subtokens); ventanas solapadas para documentos mas largos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr, es, de, it, pt, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (arquitectura PyTorch personalizada, requiere `infer.py`) |

## Arquitectura y entrenamiento

La arquitectura es un diseno hibrido byte-level que sustituye el tokenizador por un front end de bytes. Primero, embeddings de n-gramas de bytes y tres bloques convolucionales procesan el texto UTF-8 en crudo; una cabecera de fronteras decide donde empieza cada unidad de significado. Los bytes se agrupan en unidades mediante pooling (media y maximo) y esas unidades pasan por 22 capas de mmBERT-small. Despues, el contexto de cada unidad se redistribuye a sus bytes, dos bloques convolucionales adicionales generan una etiqueta por byte (esquema BIO con 111 etiquetas) y una decodificacion Viterbi restringida (I-x solo tras B-x o I-x) produce spans de caracteres. Las unidades aprendidas son aproximadamente 1,5 veces mas largas que los tokens de mmBERT, de modo que una ventana de 5.730 bytes equivale a unas 1.000 unidades, muy por debajo de las 8.192 posiciones del encoder. Ademas, se aplica una regla de marcado que fuerza un inicio de unidad donde el texto cambia entre caracteres de marcado (`<>"'{}[]=,;()|` y backtick) y otros caracteres, lo que mantiene comillas y etiquetas fuera de los valores en JSON, XML, HTML y SQL.

El entrenamiento parte de un front end de bytes entrenado sin etiquetas sobre texto de Wikipedia en 110 idiomas para imitar el tokenizador y la tabla de embeddings de mmBERT-small, y despues adaptado. Los pesos finales son un model soup (promedio de pesos) de tres modelos fine-tuned que comparten punto de partida: 0,45 x semilla 1 + 0,45 x semilla 2 + 0,10 x un modelo anterior. El promedio de dos semillas supero a la media de sus semillas en 12 de 14 medidas de benchmark, y la contribucion del 10% del modelo anterior anade robustez en textos cortos. Los datos de entrenamiento incluyen nvidia/Nemotron-PII, Wismut/nym-pii-multilingual-data y wikimedia/wikipedia.

## Capacidades

- Deteccion de PII con 55 tipos de etiqueta agrupados en: personas, atributos sensibles, contacto, ubicacion, tiempo, organizaciones, identificadores gubernamentales y civiles, medicos, financieros y digitales.
- Etiquetado a nivel de byte con offsets exactos al caracter (codigos de punto de Python, `end` exclusivo) en cualquier escritura, sin desalineamiento de subtokens.
- Redaccion y anonimizacion: la CLI `infer.py` ofrece `--redact` para sustituir spans por marcadores como `[first_name]` o `[email]`.
- Procesamiento por lotes: `predict` acepta una lista de textos y agrupa todas sus ventanas para maximizar el throughput.
- Procesamiento de documentos largos mediante ventanas solapadas que se reensamblan.
- Capacidades multilingues en siete idiomas europeos.
- Sin prompts ni listas de etiquetas en inferencia: el conjunto de etiquetas es fijo y nada se envia a servicios externos.
- Integracion en pipelines JSONL: `python infer.py --jsonl in.jsonl --field text --out out.jsonl` anade el campo `spans` a cada registro.
- Convenciones aprendidas: nombres y apellidos como spans separados, titulos ("Dr.", "Mme") fuera del nombre, edad con unidad ("45 years"), numeros de seguridad social como `ssn`, un tipo por span.
- No dispone de tool calling, function calling, agentes, vision, audio ni modo de razonamiento; es un modelo de clasificacion de tokens.

## Casos de uso

- Desidentificacion previa al entrenamiento de modelos: pasar corpus de texto por `infer.py --redact` para eliminar nombres, correos, telefonos e identificadores antes de que los datos entren en un pipeline de preentrenamiento o fine-tuning, reduciendo el riesgo de memorizacion de PII.
- Cumplimiento del RGPD en pipelines de datos: procesar lotes JSONL con `--jsonl` para anadir spans de PII a cada registro y alimentar un sistema de auditoria o de borrado selectivo, con offsets exactos que permiten localizar y eliminar el dato en el texto original.
- Anonimizacion de registros medicos: el conjunto de etiquetas incluye `medical_record_number`, `health_plan_beneficiary_number`, `date_of_birth` y `age`, lo que permite redactar historiales antes de compartirlos con terceros o usarlos en investigacion.
- Saneado de logs y trazas de aplicaciones: deteccion de `email`, `phone_number`, `ipv4`, `ipv6`, `api_key`, `password`, `http_cookie` y `customer_id` en lineas de log antes de enviarlas a un sistema de observabilidad o a un proveedor externo.
- Preparacion de datos para atencion al cliente: redactar conversaciones multi-turno antes de analitica o de reutilizarlas como datos de entrenamiento, aprovechando el procesamiento por lotes y la ventana de 5.730 bytes con solapamiento.
- Cumplimiento en el sector financiero: deteccion de `account_number`, `bank_routing_number`, `credit_debit_card`, `cvv`, `pin` y `swift_bic` en comunicaciones y documentos antes de archivarlos o compartirlos con reguladores.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en CPU con 209 MB en float32 y no enviar nada a servicios externos, encaja en entornos on-premise o air-gapped donde no se permite llamar a APIs de terceros.
- Procesamiento de formularios y documentos estructurados: la regla de marcado mantiene comillas y etiquetas fuera de los valores en JSON, XML, HTML y SQL, lo que facilita extraer y redactar campos en datos semiestructurados.

## Benchmarks y rendimiento

La model card indica que el modelo se evaluo junto a fastino/gliner2-privacy-filter-PII-multi bajo los mismos protocolos en las partes de tuning de 12 benchmarks publicos. En 35 celdas benchmark-idioma, byte-pii esta claramente por delante en 23 y empatado en 12 (el intervalo de confianza pareado del 95% incluye cero); no esta por detras en ninguna. La model card no publica los valores numericos por benchmark en la informacion disponible, salvo la metrica MEDDOCAN AGE de 0,84 mencionada en la seccion de entrenamiento.

| Benchmark | Resultado | Comparacion |
|---|---|---|
| 12 benchmarks publicos (35 celdas benchmark-idioma) | por delante en 23, empate en 12, por detras en 0 | frente a fastino/gliner2-privacy-filter-PII-multi |
| MEDDOCAN AGE | 0,84 | no disponible |

No se han publicado en la informacion disponible los valores numericos desglosados por benchmark (MMLU, HumanEval, GSM8K u otros no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada: 209 MB en float32; el modelo usa GPU si esta disponible y, si no, CPU.
- GPU recomendadas: cualquier GPU con al menos unos cientos de MB libres; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU consumer actual (RTX 4090, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: el modelo es una arquitectura PyTorch personalizada y se carga con el `infer.py` del repositorio, no con `transformers.AutoModel`. La CLI admite `--device cpu --threads 4`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Dependencias: `torch`, `transformers>=4.48`, `safetensors`, `numpy`, `huggingface_hub`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que `predict` agrupa las ventanas de varios textos para mejorar el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byte-pii | 52,3 M | 5.730 bytes por ventana | Byte-level sin tokenizador, 55 etiquetas | Apache 2.0 | Hugging Face |
| fastino/gliner2-privacy-filter-PII-multi | no disponible | no disponible | Deteccion de PII multilingue | no disponible | Hugging Face |
| jhu-clsp/mmBERT-small (modelo base) | no disponible | no disponible | Encoder multilingue con tokenizador | no disponible | Hugging Face |

En la comparacion directa publicada por el autor frente a fastino/gliner2-privacy-filter-PII-multi, byte-pii queda por delante en 23 de 35 celdas benchmark-idioma, empata en 12 y no queda por detras en ninguna. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de etiquetas es fijo (55 tipos de Nemotron-PII); no se pueden anadir tipos nuevos en inferencia sin reentrenar.
- Solo cubre siete idiomas europeos (en, fr, es, de, it, pt, nl); el rendimiento en otras lenguas o escrituras no esta documentado.
- La ventana es de 5.730 bytes; los documentos mas largos se procesan por ventanas solapadas, lo que puede introducir errores en fronteras si una entidad queda partida entre ventanas.
- Riesgo de alucinacion y de falsos positivos/negativos inherente a un modelo de clasificacion; la model card no publica tasas de error por tipo de entidad.
- No se documentan sesgos conocidos del modelo; al entrenarse sobre Nemotron-PII, nym-pii-multilingual-data y Wikipedia, puede heredar sesgos de esas fuentes.
- Requiere cargar el modelo con el `infer.py` del repositorio; no es compatible con `transformers.AutoModel`, lo que complica su integracion en stacks estandar.
- No se documentan opciones de cuantizacion ni soporte para servidores de inferencia habituales (vLLM, TGI, llama.cpp, Ollama).
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento normativo (RGPD) del tratamiento de los datos detectados.
- El modelo tiene 41 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/developershutt/byte-pii
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset nym-pii-multilingual-data: https://huggingface.co/datasets/Wismut/nym-pii-multilingual-data
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Paper de model soups: https://arxiv.org/abs/2203.05482
- Modelo comparado: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
