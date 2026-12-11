# citavyn/Citavyn-Ent-G4-26B-A4B-GGUF

## Resumen

Citavyn-Ent-G4-26B-A4B-GGUF es un derivado ajustado por dominio del modelo google/gemma-4-26B-A4B-it, publicado por el usuario citavyn. Se distribuye unicamente como binario GGUF cuantizado en Q4_K_M, pensado para su uso con Ollama o llama.cpp. El modelo esta especializado en RAG empresarial con respuestas fundamentadas (grounded), consultas SQL de solo lectura, tool calling y flujos de cumplimiento normativo de ambito nigeriano y global.

Arquitectonicamente hereda la estructura del modelo base: un transformer de tipo Mixture of Experts (MoE) con 25.233.142.046 parametros totales y aproximadamente 4.000 millones de parametros activos por token (de ahi el sufijo A4B). El ajuste se realizo sobre un dataset propio denominado Citavyn Pilot v1 (train_pilot_v1.jsonl), y el autor afirma que el modelo supero las seis puertas de promocion de su capa de modelo (Citavyn Model-Layer promotion gates).

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo muy reciente (publicado en diciembre de 2026), con cero descargas y cero likes en el momento de la consulta, lo que implica que no existe validacion independiente de sus capacidades. Su interes radica en el nicho de gobernanza empresarial y en que conserva la licencia Apache 2.0 del modelo base, lo que facilita su adopcion comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), heredada de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.233.142.046 (25,2 B) |
| Parametros activos | Aproximadamente 4 B (sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica disponible en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (binario cuantizado para Ollama / llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con capas de mezcla de expertos (MoE) que activa aproximadamente 4.000 millones de parametros por token sobre un total de 25.200 millones. Esta configuracion busca un equilibrio entre capacidad y coste de inferencia: el coste computacional por token se aproxima al de un modelo denso de 4 B, mientras que la memoria necesaria para almacenar los pesos corresponde a un modelo de 25 B. El modelo base es una variante instruct (sufijo -it) del Gemma 4, aunque no se dispone de detalles sobre su composicion de datos de preentrenamiento ni sobre las tecnicas de alineacion (RLHF, DPO) empleadas por Google.

El ajuste de Citavyn se realizo sobre el dataset Citavyn Pilot v1 (train_pilot_v1.jsonl, con SHA-256 6261e7262d31...), orientado a RAG empresarial fundamentado, SQL de solo lectura, tool calling y flujos de cumplimiento. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, la tecnica de ajuste (SFT, LoRA, DPO) ni los hiperparametros. El autor menciona que el modelo supero seis puertas de promocion internas, pero no publica los criterios ni los resultados de dichas evaluaciones. La unica innovacion tecnica documentada es la cuantizacion Q4_K_M, que reduce el peso del repositorio a 16,8 GB.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base instruct.
- RAG empresarial con respuestas fundamentadas (grounded): el ajuste busca reducir alucinaciones apoyandose en contexto recuperado.
- Generacion de consultas SQL de solo lectura, segun el autor.
- Tool calling / function calling, segun el autor.
- Flujos de cumplimiento normativo de ambito nigeriano y global, segun el autor.
- Razonamiento multi-paso orientado a agentes, por herencia del modelo base instruct (no verificado de forma independiente).
- Capacidades multilingues limitadas al ingles segun la model card, aunque el modelo base podria tener competencias adicionales no documentadas aqui.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada con base documental: el modelo puede gestionar conversaciones multi-turno apoyandose en contexto recuperado de una base de conocimiento, gracias a su ajuste especifico en RAG fundamentado. Adecuado para dominios donde la trazabilidad de la respuesta es critica.
- Asistente interno de consultas SQL: dado un esquema de base de datos, el modelo genera consultas de solo lectura para que analistas no tecnicos obtengan datos sin escribir SQL manualmente. El ajuste explicito en SQL de solo lectura reduce el riesgo de operaciones destructivas.
- Cumplimiento normativo y gobernanza: clasificacion y respuesta a cuestionarios regulatorios en el contexto nigeriano y global, usando el modelo como primer filtro antes de la revision humana.
- Despliegue en infraestructura limitada: al ser un MoE con 4 B de parametros activos y estar cuantizado en Q4_K_M (16,8 GB), puede ejecutarse en una unica GPU de consumo de gama alta o incluso en CPU con llama.cpp, lo que lo hace viable para pilotos empresariales sin presupuesto de GPU de datacenter.
- Automatizacion de flujos con tool calling: integracion en pipelines de agentes que invocan APIs internas (consulta de estado de pedidos, gestion de tickets) mediante function calling.
- Procesamiento de documentos regulatorios en ingles: resumen y extraccion de obligaciones a partir de textos normativos, con el modo grounded para citar la fuente.
- Prototipado rapido con Ollama: al publicarse como GGUF compatible con Ollama y llama.cpp, permite levantar un endpoint local en minutos para validar casos de uso antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona haber superado seis puertas de promocion internas, pero no publica los criterios, las metricas ni los resultados numericos. Tampoco se dispone de datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17-18 GB con la cuantizacion Q4_K_M publicada (16,8 GB de pesos mas overhead de contexto y cache KV).
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar el modelo completo en VRAM. Para mayor throughput, A100 40 GB o H100.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM. En tarjetas de 16 GB no cabe la cuantizacion Q4_K_M completa sin offloading parcial a CPU.
- Opciones de despliegue: Ollama y llama.cpp son los soportados de forma nativa por el formato GGUF. vLLM y TGI no consumen GGUF de forma directa en su configuracion habitual, por lo que requeririan conversion a safetensors (no disponible en este repo).
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 4 B activos, el throughput por token deberia aproximarse al de un modelo denso de 4 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Citavyn-Ent-G4-26B-A4B-GGUF | 25,2 B | ~4 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Solo GGUF |
| google/gemma-4-26B-A4B-it | 25,2 B | ~4 B | no disponible | Gemma (terminos propios) | safetensors | Modelo base original |
| Modelos MoE de ~25 B de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el modelo base google/gemma-4-26B-A4B-it: mismo tamano y misma arquitectura MoE, pero el base usa la licencia Gemma de Google (con restricciones de uso comercial), mientras que este derivado se distribuye bajo Apache 2.0. La contrapartida es que Citavyn solo ofrece el binario GGUF cuantizado, sin pesos completos en safetensors, lo que limita el reentrenamiento y el despliegue en servidores de alto rendimiento.

## Limitaciones y advertencias

- Validacion inexistente: cero descargas y cero likes en el momento de la consulta; no hay evaluaciones independientes que confirmen las capacidades declaradas por el autor.
- Sesgos conocidos: no documentados. Al estar ajustado sobre un dataset propietario (Citavyn Pilot v1) de composicion desconocida, existe riesgo de sesgos especificos del dominio y de la region (Nigeria) no evaluados.
- Riesgo de alucinacion: el ajuste busca reducirla en modo grounded, pero no hay metricas publicadas de fidelidad a la fuente. En consultas fuera del dominio de entrenamiento, el comportamiento es el del modelo base, con el riesgo de alucinacion habitual.
- Limitacion de idioma: la model card declara solo ingles. El uso en castellano no esta soportado oficialmente y su rendimiento seria impredecible.
- Limitaciones de contexto: no se publica la longitud de contexto soportada, lo que impide dimensionar el uso en RAG con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben conservar los avisos de copyright del modelo base (Google) y del derivado. Verificar la compatibilidad entre la licencia Gemma del modelo base y la redistribucion Apache 2.0 de este derivado.
- Solo formato GGUF Q4_K_M: no hay safetensors ni otras cuantizaciones, lo que impide el despliegue en vLLM o TGI con precision completa y limita el fine-tuning posterior.
- Fecha de publicacion futura (diciembre de 2026): verificar la vigencia y el estado del repositorio antes de usarlo en produccion.
- Caveat de produccion: las afirmaciones sobre SQL de solo lectura y cumplimiento normativo no estan respaldadas por evaluaciones publicas; auditar el comportamiento antes de exponerlo a bases de datos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/citavyn/Citavyn-Ent-G4-26B-A4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
