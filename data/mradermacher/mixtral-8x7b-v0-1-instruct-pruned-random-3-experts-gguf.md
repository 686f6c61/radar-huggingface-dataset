# mradermacher/Mixtral-8x7B-v0.1-instruct-pruned-random-3-experts-GGUF

## Resumen

Mixtral-8x7B-v0.1-instruct-pruned-random-3-experts-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo Na0s/Mixtral-8x7B-v0.1-instruct-pruned-random-3-experts, una variante podada del conocido Mixtral 8x7B de Mistral AI en la que se han eliminado tres de los ocho expertos de cada capa MoE de forma aleatoria. El resultado es un modelo MoE de aproximadamente 29.790.965.760 parametros totales (frente a los ~46.700 millones del Mixtral original), lo que reduce el peso en disco y los requisitos de memoria a cambio de una perdida de calidad que no esta cuantificada en la informacion disponible.

El modelo esta orientado a conversacion en ingles (tag `conversational`, idioma `en`) y se distribuye exclusivamente en formato GGUF para su uso con motores como llama.cpp, Ollama o servidores compatibles con endpoints. La relevancia de esta ficha radica en que permite ejecutar una arquitectura MoE de gran tamano en hardware mas modesto que el Mixtral completo, aunque con caveats importantes sobre licencia, calidad y soporte.

No se dispone de informacion sobre la licencia del modelo base ni del modelo podado, ni de datos de entrenamiento, benchmarks o contexto maximo en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixtral 8x7B podado a 5 expertos por capa, segun el nombre del modelo) |
| Parametros totales | 29.790.965.760 |
| Parametros activos | no disponible (en Mixtral original son ~12,9B con top-2 de 8 expertos; no se especifica el routing tras la poda) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 240,4 GB con todos los ficheros) |

## Arquitectura y entrenamiento

El modelo subyacente es una variante podada de Mixtral 8x7B v0.1, un transformer de tipo Mixture-of-Experts con 8 expertos por capa y routing top-2 en su version original. La variante `pruned-random-3-experts` elimina tres expertos por capa de manera aleatoria, reduciendo el numero total de parametros de ~46,7B a ~29,79B. No se dispone de informacion sobre el criterio exacto de poda, el impacto en el routing o si se realizo algun ajuste fino posterior a la poda.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO) ni innovaciones tecnicas adicionales. El sufijo `instruct` en el nombre sugiere que el modelo base fue ajustado para seguir instrucciones, pero no se documenta el procedimiento. mradermacher unicamente ha generado las cuantizaciones estaticas GGUF; no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion segun la model card.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del ajuste instruct del modelo base.
- Razonamiento y generacion de codigo: capacidades esperables de la familia Mixtral, aunque no verificadas tras la poda.
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el tag `language: en`.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado local de asistentes conversacionales en ingles: las cuantizaciones Q4_K_M (18,1 GB) permiten ejecutar el modelo en una GPU consumer de 24 GB como la RTX 4090, facilitando pruebas de chatbot sin infraestructura cloud.
- Evaluacion de tecnicas de poda de MoE: el modelo sirve como caso de estudio para medir el impacto de eliminar expertos aleatoriamente frente al Mixtral completo en tareas de generacion.
- Despliegue en entornos con VRAM limitada: frente a los ~26 GB en Q4 del Mixtral original, esta variante cabe en GPUs de 16-24 GB con cuantizaciones Q3/Q4, util para laboratorios con hardware restringido.
- Generacion de codigo asistida en local: con Q5_K_M (21,2 GB) o Q6_K (24,5 GB) se obtiene mayor fidelidad para autocompletado y explicacion de codigo en ingles, siempre que la calidad tras la poda sea aceptable.
- Investigacion academica sobre degradacion de modelos: permite comparar curvas de perplejidad entre cuantizaciones (Q2_K a Q8_0) y entre el modelo podado y el original.
- Fine-tuning ligero o LoRA sobre el modelo podado: al reducir el numero de parametros, el coste de adaptacion disminuye, aunque no hay garantias de que la licencia lo permita (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF): desde ~11 GB en Q2_K hasta ~32 GB en Q8_0; Q4_K_M ocupa 18,1 GB y Q5_K_M 21,2 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_S; A100 40 GB o H100 para Q6_K/Q8_0 con contexto amplio; GPUs de 16 GB pueden usar Q3_K_M (14,4 GB) o IQ4_XS (16,2 GB) con margen ajustado.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con cuantizaciones Q3 o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con endpoints (el tag `endpoints_compatible` esta presente), y cualquier runtime que soporte GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mixtral-8x7B-v0.1-instruct-pruned-random-3-experts (GGUF) | 29,79B | no disponible | no disponible | no disponible | GGUF en HF |
| Mixtral-8x7B-Instruct-v0.1 (original) | ~46,7B | 32K (segun documentacion publica de Mistral) | ampliamente evaluado | Apache 2.0 (segun Mistral) | safetensors y GGUF |
| Mistral-7B-Instruct-v0.2 | ~7,2B | 32K (segun Mistral) | inferior en tareas complejas | Apache 2.0 | safetensors y GGUF |

La comparativa con el Mixtral original es la mas relevante: la variante podada reduce ~36% de parametros totales, pero no hay datos que cuantifiquen la perdida de calidad. Frente a un modelo denso de 7B, la variante podada conserva mayor capacidad potencial pero exige mucha mas VRAM.

## Limitaciones y advertencias

- La poda aleatoria de tres expertos por capa puede degradar significativamente la calidad respecto al Mixtral original; no hay evaluaciones publicadas que lo confirmen o desmientan.
- Licencia no disponible: no se puede asumir uso comercial sin verificar la licencia del modelo base y del modelo podado.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion inherente a modelos de este tamano y a la posible degradacion por poda.
- No hay cuantizaciones imatrix/ponderadas de mradermacher para este modelo, lo que limita la calidad en cuantizaciones bajas (Q2_K, Q3).
- El repo ocupa 240,4 GB por incluir todas las cuantizaciones; descargar solo el fichero deseado.
- No hay informacion sobre contexto maximo, tool calling ni modo agente; no apto para pipelines que dependan de esas capacidades sin validacion previa.
- Modelo con 0 likes y 266 descargas: ecosistema minimo, sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Mixtral-8x7B-v0.1-instruct-pruned-random-3-experts-GGUF
- Modelo base: https://huggingface.co/Na0s/Mixtral-8x7B-v0.1-instruct-pruned-random-3-experts
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Mixtral-8x7B-v0.1-instruct-pruned-random-3-experts-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
