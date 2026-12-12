# jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI5

## Resumen

qwen3.8-27b-Swift1.5-Uncensored-ATX-AI5 es una cuantizacion GGUF del modelo Swift 1.5 Qwen3.8-27B Uncensored, un derivado de Qwen3.8-27B de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) publicado por el usuario jakeatx. El archivo emplea el formato propietario AI+ de llamAmpere, con una mezcla de tipos de 5 y 6,5 bits y embeddings de tokens en 8 bits, lo que resulta en un peso de aproximadamente 5,5 bits por parametro y un tamano de 18,63 GiB (20.003.971.904 bytes).

El modelo base es una version "abliterated" o "uncensored" de Qwen3.8-27B, es decir, con las capas de rechazo reducidas mediante tecnicas de abliteration, segun el archivo ABLITERATION.json referenciado en la model card. La cuantizacion conserva la cabeza de borrador MTP (multi-token prediction), lo que permite decodificacion especulativa automatica en el runtime llamAmpere.

La relevancia de esta ficha radica en que el archivo esta disenado especificamente para ejecutarse en dos tarjetas graficas de 24 GB (por ejemplo, dos RTX 3090) mediante el reparto tensorial de llamAmpere, y requiere la version v0.8.2.3 o superior de dicho runtime, ya que no carga en llama.cpp estandar. El autor reporta una tasa de aceptacion esperada (EAR) del 99,05% frente a los pesos de 16 bits de origen, lo que lo situa en el umbral de "estadisticamente sin perdida" segun el criterio de Kaitchup.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8-27B; detalles de atencion no disponibles) |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens probados; en una sola tarjeta de 24 GB se limita a entre 8K y 32K; con dos tarjetas, mayor |
| Tipos de cuantizacion | AI+ de llamAmpere: mezcla de 5 bits y 6,5 bits, embeddings de tokens en 8 bits; aproximadamente 5,5 bits por parametro |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (18,63 GiB; SHA-256 5601ad1a868a9bf01d2d6fe9c22a4799efdd1dd31d087fc8b2322cbdaccd52eb) |

## Arquitectura y entrenamiento

El modelo subyacente es un derivado de Qwen3.8-27B, segun la model card, con aproximadamente 27,3 mil millones de parametros. La cuantizacion aqui presentada no entrena el modelo, sino que comprime los pesos de 16 bits de Swift 1.5 Qwen3.8-27B Uncensored (revision de origen 15165fce17cb716934a2b15e746d9c7b061d4a0f) en el formato AI+ de llamAmpere. Este formato combina tipos de 5 bits y 6,5 bits con embeddings de tokens en 8 bits, y conserva la cabeza de borrador MTP, que habilita decodificacion especulativa automatica en el runtime.

El autor no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO. La model card indica que el autor del modelo fuente (UkisAI) reporta validacion estructural pero no ha publicado mediciones de comportamiento ni de capacidades. La naturaleza "uncensored" o "abliterated" implica que se han reducido las capas de rechazo mediante tecnicas de abliteration, segun el archivo ABLITERATION.json mencionado. La innovacion tecnica destacable de esta ficha es la cuantizacion AI+ con EAR del 99,05% y KLD de 0,0021 frente a los pesos de 16 bits, con un desglose por dominio: codigo (KLD 0,0015, EAR 99,12%), tareas de agente (KLD 0,0019, EAR 98,96%) y preguntas sobre documentos (KLD 0,0028, EAR 99,05%).

## Capacidades

- Generacion de texto conversacional: el pipeline es text-generation y la model card lo etiqueta como "conversational".
- Razonamiento y codigo: la evaluacion de la cuantizacion incluye dominios de codigo, tareas de agente y preguntas sobre documentos, lo que sugiere capacidades en esas areas, aunque no se publican mediciones de capacidades del modelo base.
- Decodificacion especulativa: la cabeza de borrador MTP se activa automaticamente en llamAmpere, lo que puede acelerar la generacion.
- Formato sin censura: el modelo es una variante "abliterated" con rechazos reducidos, orientada a generar contenido que el modelo original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: la evaluacion incluye tareas de agente, pero no se detallan capacidades de agente en la model card.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible; no se mencionan en la model card.

## Casos de uso

- Despliegue en dos GPU de 24 GB: el archivo esta dimensionado para dos tarjetas (por ejemplo, dos RTX 3090) y el reparto tensorial de llamAmpere divide los pesos de forma uniforme, lo que permite servir el modelo en hardware de consumo de gama alta con contexto de hasta 32K tokens.
- Generacion de codigo en local: la cuantizacion mantiene un KLD de 0,0015 y un EAR de 99,12% en el dominio de codigo, por lo que es adecuada para asistentes de programacion en entornos con requisitos de privacidad, ejecutados en estaciones de trabajo con dos GPU.
- Investigacion sobre modelos sin censura: al ser una variante abliterated, sirve para estudiar comportamientos de rechazo, sesgos y alineacion en modelos de 27B, comparando respuestas con el modelo original.
- Procesamiento de documentos largos: con 32K tokens de contexto y un EAR de 99,05% en preguntas sobre documentos, puede emplearse para extraccion y resumen de documentos extensos en local.
- Tareas de agente con contexto medio: aunque el EAR en tareas de agente es ligeramente inferior (98,96%), el modelo puede integrarse en pipelines de agente que requieran llamadas a herramientas, siempre que se validen las capacidades del modelo base.
- Evaluacion de tecnicas de cuantizacion: el archivo incluye metricas detalladas (KLD, Top-1 match, EAR) frente a otras cuantizaciones, lo que lo convierte en un caso de estudio para comparar formatos AI+ con Q5_K_M, Q8_0 y UD-Q8_K_XL.
- Prototipado conversacional en local: con la API compatible con OpenAI de llama-server, se puede integrar en aplicaciones de chat sin depender de servicios en la nube, aunque con la limitacion de hardware descrita.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion, no benchmarks de capacidades (MMLU, HumanEval, GSM8K). Se presentan a continuacion los datos de KLD, Top-1 match y EAR sobre 16.200 posiciones de conversaciones reales de codigo, agente y documentos, con cache KV comprimida de 4 bits.

| Archivo | Tamano | KLD (menor mejor) | Top-1 match | EAR (mayor mejor) |
|---|---|---|---|---|
| Unsloth UD-Q8_K_XL (8 bits) | 31,5 GB | 0,00045 | 99,45% | 99,54% |
| Q8_0 estandar | 28,9 GB | 0,00057 | 99,41% | 99,49% |
| ATX-AI5 (este archivo) | 20,0 GB | 0,0021 | 99,03% | 99,05% |
| Q5_K_M estandar | 19,6 GB | 0,0060 | 97,96% | 98,25% |
| ATX-AI4 | 14,4 GB | 0,0078 | 97,74% | 98,00% |

Desglose por dominio de este archivo: codigo KLD 0,0015 y EAR 99,12%; tareas de agente KLD 0,0019 y EAR 98,96%; preguntas sobre documentos KLD 0,0028 y EAR 99,05%.

Comparacion con archivos populares de tamano similar, cada uno frente a su propio padre de 16 bits (guia aproximada, no comparacion directa):

| Archivo | Tamano | KLD | Top-1 match | EAR |
|---|---|---|---|---|
| Unsloth UD-Q5_K_XL | 21,0 GB | 0,0018 | 98,77% | 98,98% |
| Unsloth UD-Q4_K_XL | 17,7 GB | 0,0036 | 98,44% | 98,54% |
| ATX-AI5 (frente a Swift 1.5) | 20,0 GB | 0,0021 | 99,03% | 99,05% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 18,63 GiB; en una sola tarjeta de 24 GB, el contexto se limita a entre 8K y 32K tokens. El autor probo una sola RTX 3090 a 32K de contexto con un pico de memoria de aproximadamente 23,1 GB, incluida la cabeza de borrador.
- GPU recomendadas: dos RTX 3090 o 3090 Ti (24 GB cada una) para el reparto tensorial completo; una sola RTX 3090 funciona con contexto reducido. No se mencionan A100 ni H100 en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 3090 / 3090 Ti; no se confirma en tarjetas de 16 GB o menos.
- Opciones de despliegue: llamAmpere v0.8.2.3 o superior (obligatorio; no carga en llama.cpp estandar). El servidor llama-server expone una API compatible con OpenAI en http://127.0.0.1:8080.
- Latencia y throughput: no disponibles; el autor indica que no ha publicado cifras de velocidad. La cabeza MTP se activa automaticamente y puede contribuir a la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATX-AI5 (este archivo) | 27,3 mil millones | 32K probados | EAR 99,05%, KLD 0,0021 | swift-open-license-1.0 | GGUF en Hugging Face; requiere llamAmpere |
| ATX-AI4 (mismo autor) | 27,3 mil millones | no disponible | EAR 98,00%, KLD 0,0078 | swift-open-license-1.0 | GGUF en Hugging Face |
| Unsloth UD-Q5_K_XL (Qwen3.8-27B estandar) | 27,3 mil millones (aproximado) | no disponible | EAR 98,98%, KLD 0,0018 | no disponible | GGUF en Hugging Face |
| Q5_K_M estandar (misma base Swift) | 27,3 mil millones | no disponible | EAR 98,25%, KLD 0,0060 | swift-open-license-1.0 | GGUF |

La comparacion con Unsloth UD-Q5_K_XL no es directamente equivalente, ya que este ultimo se evalua frente al Qwen3.8-27B estandar y no frente a Swift 1.5. El autor no reclama superioridad sobre UD-Q5_K_XL, solo una calidad en el mismo rango.

## Limitaciones y advertencias

- Requiere llamAmpere v0.8.2.3 o superior; no es compatible con llama.cpp estandar, lo que limita la portabilidad y el ecosistema de herramientas disponible.
- La licencia swift-open-license-1.0 esta etiquetada como "other" en Hugging Face; no se detallan en la informacion proporcionada las restricciones para uso comercial, por lo que es necesario revisar el texto completo de la licencia antes de un despliegue en produccion.
- El modelo es una variante "uncensored" o "abliterated": se han reducido los rechazos, lo que implica un mayor riesgo de generar contenido inapropiado, danino o sesgado, y una menor adherencia a directrices de seguridad.
- El autor del modelo fuente no ha publicado mediciones de comportamiento ni de capacidades; solo se reporta validacion estructural, por lo que no hay evidencia publica de rendimiento en tareas concretas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; al ser un derivado sin datos de entrenamiento detallados, el riesgo es desconocido pero plausible.
- Limitaciones de contexto: en una sola GPU de 24 GB el contexto se reduce a entre 8K y 32K tokens; para contextos mayores se necesitan dos tarjetas.
- Idiomas soportados: no disponibles; no se puede confirmar un rendimiento multilingue adecuado.
- El archivo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La evaluacion de la cuantizacion se realizo con cache KV comprimida de 4 bits; el comportamiento con otros tipos de cache puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI5
- Modelo base (Swift 1.5 Qwen3.8-27B Uncensored): https://huggingface.co/d0xin/Swift-1.5-Qwen3.8-27B-Uncensored-BF16
- Modelo fuente original (UkisAI Swift 1.5): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Version ATX-AI4 del mismo autor: https://huggingface.co/jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI4
- Runtime llamAmpere (release v0.8.2.3): https://github.com/JakeATX/llamAmpere/releases/tag/v0.8.2.3
- Repositorio llamAmpere: https://github.com/JakeATX/llamAmpere
