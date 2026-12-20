# mradermacher/DarkLily-12B-GGUF

## Resumen

DarkLily-12B-GGUF es la version cuantizada en formato GGUF del modelo DarkLily-12B, publicada por el usuario mradermacher a partir del repositorio original de yamatazen. Se trata de una conversion estatica (static quants) pensada para ejecutar el modelo de 12.000 millones de parametros en entornos de inferencia local mediante llama.cpp y derivados, sin necesidad de GPU de gran capacidad.

El repositorio no incluye model card descriptiva, licencia, idiomas ni informacion sobre arquitectura o entrenamiento; la unica informacion tecnica disponible proviene de los metadatos de conversion, que indican el conjunto de cuantizaciones generadas y que el modelo se convirtio desde pesos en formato Hugging Face (convert_type: hf) con la version 2 del esquema de cuantizacion de mradermacher.

Su relevancia es practica: permite descargar variantes GGUF de distinto tamano (desde Q2_K hasta x-f16) de un modelo de 12B para desplegarlo en hardware consumer, aunque la ausencia de documentacion limita la evaluacion rigurosa de sus capacidades y condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 12B, presumiblemente transformer; no confirmado) |
| Parametros totales | 12B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); origen convertido desde safetensors/formato HF (convert_type: hf) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base DarkLily-12B en los datos disponibles. El nombre sugiere un modelo denso de 12.000 millones de parametros, pero no se confirma si emplea atencion estandar, atencion lineal, arquitectura hibrida o mezcla de expertos. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: mradermacher ha generado cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1) a partir de los pesos originales en formato Hugging Face, cubriendo el rango habitual de llama.cpp desde 2 bits (Q2_K) hasta 16 bits (x-f16), incluyendo la variante IQ4_XS de cuantizacion entera con mezcla de importancia.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de 12B, aunque no verificada por el autor.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: el modelo puede ejecutarse con llama.cpp u Ollama en equipos con GPU consumer de 8-24 GB usando cuantizaciones Q4_K_M o Q5_K_M, lo que permite prototipar asistentes de texto sin depender de la nube.
- Despliegue en servidores sin GPU dedicada: las variantes Q2_K y Q3_K permiten ejecutar el modelo en CPU con RAM suficiente (aproximadamente 6-10 GB), adecuado para entornos de pruebas o desarrollo.
- Evaluacion comparativa de cuantizaciones: al ofrecer 12 variantes del mismo modelo, el repositorio sirve para medir el impacto de la cuantizacion en calidad y velocidad antes de fijar una version para produccion.
- Integracion en pipelines de generacion de texto offline: util para entornos con requisitos de privacidad donde no se permite enviar datos a APIs externas, siempre que se valide la licencia del modelo base.
- Base para fine-tuning o adaptadores: la variante x-f16 puede servir como referencia de precision completa para experimentos de destilacion o comparacion de perdida frente a cuantizaciones menores.
- Chatbots de proposito general en prototipos: con una ventana de contexto desconocida, se puede usar en conversaciones cortas de soporte o generacion de borradores, verificando previamente el comportamiento real del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (12B parametros): aproximadamente 24 GB en x-f16, 12-14 GB en Q8_0, 8-9 GB en Q5_K_M, 7-8 GB en Q4_K_M, 5-6 GB en Q3_K_M y 4-5 GB en Q2_K (estimaciones orientativas segun el tamano de los ficheros GGUF; no confirmadas por el autor).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o x-f16; RTX 3090/4080 (16-24 GB) para Q5_K_M y Q6_K; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4_K_M; GPUs de 8 GB solo con cuantizaciones Q3 o Q2.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con cuantizaciones Q4_K_M o inferiores; en 12-16 GB con Q5_K_M y Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; vLLM y TGI no consumen GGUF de forma nativa sin conversion previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base DarkLily-12B ni de su licencia, por lo que no es posible establecer una comparativa rigurosa con alternativas de 12B. A modo orientativo, los modelos GGUF de 12-14B mas habituales en el ecosistema local son Mistral NeMo 12B, Gemma 2 9B y Qwen2.5 14B, pero la comparacion de parametros, contexto, rendimiento y licencia con DarkLily-12B no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|
| DarkLily-12B-GGUF | 12B | no disponible | no disponible | si (este repositorio) |
| Mistral NeMo 12B | 12B | 128K | Apache 2.0 | si |
| Gemma 2 9B | 9B | 8K | Gemma Terms | si |
| Qwen2.5 14B | 14B | 128K | Apache 2.0 (mayoria de variantes) | si |

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, idiomas ni comportamiento esperado; cualquier uso en produccion requiere evaluacion propia.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar el repositorio original (yamatazen/DarkLily-12B) antes de desplegarlo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 12B; sin benchmarks ni evaluaciones publicadas no se puede acotar su fiabilidad.
- Contexto desconocido: no se puede planificar el uso en tareas que requieran ventanas largas sin verificar la configuracion del modelo base.
- Cuantizaciones agresivas: Q2_K y Q3_K degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion por terceros.
- Fecha de creacion y actualizacion muy recientes (2026-12-20): el repositorio puede estar incompleto o sujeto a cambios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/DarkLily-12B-GGUF
- Modelo base: https://huggingface.co/yamatazen/DarkLily-12B
