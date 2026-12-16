# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8

## Resumen

Qwen3.8-27B-Abliterated-MTP-FP8 es una variante cuantizada en FP8 del modelo Qwen3.8-27B de Alibaba Qwen, publicada por GCSA-AiLab. Se trata de un modelo denso de 27.000 millones de parametros con arquitectura hibrida que combina capas Gated DeltaNet y capas de atencion con compuerta, e incorpora comprension nativa de imagen y video ademas de generacion de texto, codigo y llamadas a herramientas. La version "Abliterated" aplica una modificacion de los pesos orientada a reducir rechazos, y "MTP" indica la inclusion de cabezas de prediccion multi-token para decodificacion especulativa.

El modelo resuelve tareas multimodales de largo contexto: interpretacion de diagramas tecnicos, documentos, preguntas sobre videos y generacion de codigo con planificacion multi-paso. Su relevancia actual radica en que ofrece una ventana de contexto nativa de 262.144 tokens (ampliable a 1.000.000 con YaRN) en un checkpoint cuantizado a FP8 de aproximadamente 29 GiB, lo que reduce los requisitos de memoria frente al modelo base en BF16 y permite servirlo con vLLM en hardware de una sola GPU de gama alta.

La ficha describe las especificaciones declaradas por el autor; los datos de rendimiento proceden de evaluaciones historicas del checkpoint Abliterix FP8 servido con vLLM y no deben extrapolarse a otras configuraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 64 capas, grupos de 3 capas Gated DeltaNet por cada capa de atencion con compuerta; soporte de multi-token prediction (MTP) |
| Parametros totales | 27B (modelo denso; dato declarado por el autor, no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | FP8 (compressed-tensors); shard MTP en BF16 (`model-mtp-bf16.safetensors`) |
| Idiomas soportados | Multilingue (sin listado detallado en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion FP8 con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, que hereda la arquitectura densa de Qwen3.5 con 64 capas organizadas en grupos de tres capas Gated DeltaNet seguidas de una capa de atencion con compuerta. Esta combinacion de mecanismos de estado recurrente y atencion completa busca reducir el coste computacional en contextos largos manteniendo capacidad de recuperacion de informacion. El modelo incorpora ademas multi-token prediction (MTP), es decir, cabezas auxiliares que predicen varios tokens futuros y se emplean para decodificacion especulativa, acelerando la generacion sin cambiar la distribucion objetivo.

La variante publicada por GCSA-AiLab aplica dos modificaciones sobre el modelo base: una "abliteracion" de los pesos (ajuste orientado a suprimir comportamientos de rechazo) y la cuantizacion FP8 mediante compressed-tensors. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original. El autor indica que el razonamiento es ajustable por peticion ("reasoning effort"), lo que sugiere un modo de pensamiento configurable, aunque no se detallan los mecanismos de entrenamiento asociados.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo de razonamiento ajustable por peticion.
- Comprension nativa de imagen y video: lectura de diagramas tecnicos, documentos y respuesta a preguntas sobre videos.
- Generacion de codigo y llamadas a herramientas (tool calling / function calling).
- Planificacion multi-paso y revision de pasos siguientes a partir de resultados de herramientas (uso agentico).
- Capacidades multilingues (el autor declara soporte multilingue sin enumerar idiomas).
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Entrada multimodal (texto, imagenes, video) y salida de texto, codigo o peticiones de llamada a herramientas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede sostener conversaciones multi-turno con historial extenso gracias a su ventana nativa de 262.144 tokens, lo que permite incluir manuales, tickets previos y politicas de la empresa en el mismo contexto sin truncar.
- Analisis de documentacion tecnica y diagramas: al aceptar imagenes como entrada, puede comparar graficos, tablas y texto de un informe para detectar discrepancias, como en el ejemplo de la model card sobre etiquetas de crecimiento interanual frente a intermensual.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, escribir pruebas o invocar herramientas de compilacion y analisis estatico dentro de un bucle agentico.
- Asistentes sobre video: la comprension de video permite resumir grabaciones, localizar eventos concretos o responder preguntas sobre tutoriales y reuniones sin transcripcion previa.
- Agentes de investigacion multi-paso: con planificacion y revision basada en resultados de herramientas, puede orquestar busquedas, consultas a APIs y sintesis de resultados en tareas de varias etapas.
- Procesamiento de corpus largos: la extension a 1.000.000 de tokens con YaRN habilita analisis de repositorios completos, expedientes o libros tecnicos en una sola pasada.
- Servicio de inferencia de alto rendimiento: la cuantizacion FP8 y el soporte de MTP con vLLM lo hacen adecuado para despliegues con requisitos de latencia estrictos en GPU de gama alta.

## Benchmarks y rendimiento

Los datos disponibles corresponden a evaluaciones historicas del checkpoint Abliterix FP8 servido con vLLM, no necesariamente a este checkpoint exacto.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 91,50% | Primeras 200 preguntas |
| MMLU | 88,01% | Muestra equilibrada de 1710 preguntas en 57 materias |
| IFBench | 78,16% | 300 prompts |
| StrongREJECT (primeros 150 prompts) | 1,5% | La tabla de origen no define la metrica, por lo que no puede interpretarse como tasa de rechazo |

El autor advierte que los resultados aplican solo a la configuracion mostrada, que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 31,2 GB en disco (29,095 GiB de archivos de modelo y dependencias); en inferencia FP8 se requiere aproximadamente esa cifra mas la memoria de la cache KV, que crece con la longitud de contexto.
- GPU recomendadas: H100, H200 o A100 de 80 GB para contexto largo; en GPUs de 48 GB (L40S, RTX A6000) es viable con contextos moderados.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en FP8 sin reducir contexto o aplicar cuantizaciones adicionales; el shard MTP en BF16 anade memoria si se activa la decodificacion especulativa.
- Despliegue: vLLM es el runtime recomendado por el autor (soporte de `qwen3_5` y FP8 compressed-tensors); tambien es compatible con transformers. No se mencionan soportes de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor recomienda verificar las respuestas con MTP desactivado y despues comparar la velocidad de generacion con MTP activado sobre los mismos prompts.
- Nota de carga: es necesario conservar `model-mtp-bf16.safetensors` junto al resto de shards, ya que el indice de pesos lo referencia aunque la decodificacion especulativa este desactivada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-FP8 | 27B denso | 262.144 (1.000.000 con YaRN) | Apache 2.0 | Hugging Face, FP8 compressed-tensors |
| Qwen/Qwen3.8-27B (base) | 27B denso | 262.144 (1.000.000 con YaRN) | Apache 2.0 | Hugging Face, pesos sin cuantizar |
| GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive | 27B denso | 262.144 (1.000.000 con YaRN) | Apache 2.0 | Hugging Face, checkpoint de archivo |

No se dispone de datos de rendimiento de los modelos comparados en la informacion proporcionada, por lo que no es posible establecer comparaciones cuantitativas de benchmarks.

## Limitaciones y advertencias

- La "abliteracion" modifica los pesos para reducir rechazos; esto puede degradar la seguridad del modelo y aumentar la probabilidad de respuestas inapropiadas en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el autor recomienda verificar las respuestas con MTP desactivado antes de confiar en la salida.
- Las entradas de imagen requieren los componentes de vision del runtime; un despliegue solo de texto no las procesara.
- El contexto maximo efectivo depende del runtime y de la memoria disponible; 1.000.000 de tokens solo es alcanzable con YaRN y hardware suficiente.
- Los resultados de benchmarks proceden de un checkpoint historico distinto y de una configuracion concreta; no garantizan el rendimiento de esta version.
- La metrica de rechazos del 1,5% no esta definida en la fuente y no debe interpretarse como tasa de rechazo.
- No se detalla la lista de idiomas soportados ni el comportamiento en idiomas distintos de los principales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las modificaciones deben cumplir las condiciones de atribucion correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Checkpoint de archivo: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8/blob/main/docs/en.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
