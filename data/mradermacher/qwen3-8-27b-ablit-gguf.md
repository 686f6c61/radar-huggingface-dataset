# mradermacher/Qwen3.8-27B-ablit-GGUF

## Resumen

Qwen3.8-27B-ablit-GGUF es la version cuantizada en formato GGUF del modelo peelsa/Qwen3.8-27B-ablit, un derivado de la familia Qwen 3.8 de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) al que se ha aplicado una ablacion direccional para eliminar los mecanismos de rechazo (refusal). El autor de la cuantizacion es mradermacher, que publica los pesos convertidos y cuantizados en distintos niveles de precision para su uso con llama.cpp y herramientas compatibles.

El modelo base pertenece a la familia Qwen 3.8 (etiquetada como qwen3_5 en las etiquetas del repositorio) y se distribuye bajo licencia Apache 2.0. La relevancia de esta publicacion radica en que ofrece una version cuantizada de un modelo de 27B con las restricciones de rechazo eliminadas, lo que permite ejecutarlo en hardware de consumo con cuantizaciones Q4_K_M (17,1 GB) o Q5_K_M (19,8 GB) y obtener respuestas sin negativas ante solicitudes que el modelo original rechazaria.

La informacion disponible no detalla la arquitectura interna, la longitud de contexto ni el proceso de entrenamiento del modelo base; estos datos se marcan como no disponibles. El repositorio incluye tambien ficheros mmproj (suplementos multimodales, Q8_0 de 0,7 GB y f16 de 1,0 GB), lo que indica que el modelo base es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.8; detalles internos no disponibles) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q2_K (11,4 GB), Q3_K_S (12,4 GB), Q3_K_M (13,8 GB), Q3_K_L (15,1 GB), IQ4_XS (15,8 GB), Q4_K_S (16,0 GB), Q4_K_M (17,1 GB), Q5_K_S (19,1 GB), Q5_K_M (19,8 GB), Q6_K (22,6 GB), Q8_0 (29,2 GB); variantes i1 (weighted/imatrix) en repo separado |
| Idiomas soportados | Ingles (segun la model card); no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y suplementos multimodales mmproj (Q8_0 y f16) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B-ablit, un modelo de 27.320.697.856 parametros de la familia Qwen 3.8 (referida en las etiquetas como qwen3_5). La model card no proporciona detalles sobre la arquitectura interna (numero de capas, dimensiones, atencion, etc.) ni sobre los datos de entrenamiento, el numero de tokens o si se emplearon tecnicas de RLHF o DPO; esta informacion se considera no disponible.

La innovacion destacable de esta variante es la ablacion direccional aplicada por peelsa para eliminar los mecanismos de rechazo (refusal-removed, abliterated). La cuantizacion de mradermacher se realiza con quantize_version 2 y output_tensor_quantised 1, convirtiendo el checkpoint de transformers a GGUF. Ademas, la presencia de ficheros mmproj indica capacidad multimodal en el modelo base, aunque no se especifica si la ablacion afecta a la rama de vision.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Capacidad multimodal inferida por los suplementos mmproj publicados, aunque no se detalla el alcance exacto (vision, audio, etc.).
- Respuestas sin mecanismos de rechazo (refusal-removed) gracias a la ablacion direccional aplicada al modelo base.
- Soporte de tool calling y funcion calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo se declara ingles; no disponible para otros idiomas.
- Modo thinking u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Generacion de texto en local sin censura: el modelo puede responder a solicitudes que el Qwen 3.8 original rechazaria, util en investigacion sobre seguridad o evaluacion de limites de alineamiento, desplegandose con llama.cpp y la cuantizacion Q4_K_M de 17,1 GB.
- Investigacion academica sobre alineamiento: permite comparar el comportamiento del modelo original frente a la version abliterated para estudiar los mecanismos de rechazo y su localizacion en los pesos.
- Prototipado de asistentes conversacionales en hardware de consumo: con la cuantizacion Q4_K_S (16,0 GB) o Q4_K_M (17,1 GB) se puede ejecutar un modelo de 27B en GPUs de gama alta de consumo.
- Aplicaciones multimodales: los ficheros mmproj (Q8_0 de 0,7 GB o f16 de 1,0 GB) permiten acompanar los pesos GGUF para tareas con entradas multimodales, aunque el alcance exacto de la modalidad no esta detallado.
- Despliegue en entornos con restricciones de red o privacidad: al ser pesos GGUF ejecutables localmente, no requiere envio de datos a la nube, lo que resulta adecuado para procesamiento de datos sensibles.
- Evaluacion comparativa de cuantizaciones: el repositorio proporciona 12 niveles de cuantizacion desde Q2_K hasta Q8_0, lo que permite medir el equilibrio entre tamano, velocidad y calidad para elegir el punto operativo idoneo.
- Integracion en pipelines de generacion de texto con endpoints compatibles: la etiqueta endpoints_compatible indica compatibilidad con APIs de inferencia estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos; anadir margen para KV cache segun contexto):
  - Q2_K: 11,4 GB
  - Q3_K_S: 12,4 GB
  - Q3_K_M: 13,8 GB
  - Q3_K_L: 15,1 GB
  - IQ4_XS: 15,8 GB
  - Q4_K_S: 16,0 GB (recomendada "fast, recommended")
  - Q4_K_M: 17,1 GB (recomendada "fast, recommended")
  - Q5_K_S: 19,1 GB
  - Q5_K_M: 19,8 GB
  - Q6_K: 22,6 GB
  - Q8_0: 29,2 GB
  - Suplementos multimodales: mmproj Q8_0 0,7 GB / mmproj f16 1,0 GB
- GPU recomendadas: no se especifican en la informacion; por tamano de pesos, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs consumer de 24 GB (por ejemplo RTX 4090) y las cuantizaciones bajas en GPUs de 16 GB, siempre que el margen para KV cache lo permita.
- Cabe en consumer GPU: parcialmente; las cuantizaciones Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M y superiores requieren aproximadamente 16-20 GB solo para pesos, por lo que encajan en GPUs de 24 GB, no en GPUs de 16 GB o menos sin desbordar a memoria del sistema.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y herramientas derivadas; no se indica soporte explicito de vLLM, Ollama o TGI en la informacion.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-ablit-GGUF (este) | 27,3B | No disponible | Apache 2.0 | GGUF | Hugging Face, 2.609 descargas |
| peelsa/Qwen3.8-27B-ablit | 27,3B | No disponible | No disponible en la informacion | Checkpoint transformers | Hugging Face (modelo base) |
| mradermacher/Qwen3.8-27B-ablit-i1-GGUF | 27,3B | No disponible | Apache 2.0 | GGUF (i1/imatrix) | Hugging Face |

No se dispone de datos de rendimiento para comparar con otras alternativas de igual tamano; la informacion disponible solo permite comparar el modelo con sus variantes (base y cuantizaciones i1) del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion; al tratarse de un derivado abliterated, es previsible que la eliminacion de rechazos afecte a la seguridad y a la calidad de las respuestas en temas sensibles, aunque no hay datos publicados que lo cuantifiquen.
- Riesgo de alucinacion: no disponible; se recomienda evaluar antes de usar en produccion.
- Limitaciones de contexto o idioma: el idioma declarado es solo ingles; la longitud de contexto no esta disponible en la informacion, por lo que no puede confirmarse para flujos de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; debe revisarse que la licencia del modelo base (peelsa/Qwen3.8-27B-ablit) no imponga restricciones adicionales, ya que su licencia no figura en la informacion disponible.
- Caveat para produccion: la etiqueta "refusal-removed" y la ablacion direccional implican que el modelo puede no negarse a solicitudes peligrosas o inapropiadas; es imprescindible implementar salvaguardas externas si se despliega en produccion.
- La cuantizacion Q3_K_M se marca en la model card como "lower quality"; las cuantizaciones Q2_K y Q3_K_S reducen notablemente la calidad.
- No se confirma la compatibilidad con vLLM u otros servidores que no consumen GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-ablit-GGUF
- Pagina de resumen y lista de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-ablit-GGUF
- Cuantizaciones i1 (weighted/imatrix): https://huggingface.co/mradermacher/Qwen3.8-27B-ablit-i1-GGUF
- Modelo base: https://huggingface.co/peelsa/Qwen3.8-27B-ablit
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Sitio del autor/empresa: https://www.nethype.de/
