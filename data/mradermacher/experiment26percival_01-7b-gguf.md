# mradermacher/Experiment26Percival_01-7B-GGUF

## Resumen

Experiment26Percival_01-7B-GGUF es una cuantizacion estatica en formato GGUF del modelo base automerger/Experiment26Percival_01-7B, un merge de 7.241.732.096 parametros generado con mergekit y la tecnica lazymergekit/automerger. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face que distribuye versiones listas para llama.cpp y otros runners compatibles. El modelo se publico el 30 de diciembre de 2024 y se actualizo por ultima vez el 12 de diciembre de 2026.

El interes de esta ficha es doble: por un lado, documenta el modelo merged original (un experimento de fusion automatica de pesos orientado a mejorar capacidades sobre un transformer de 7B); por otro, la version GGUF permite ejecutar ese modelo en hardware de consumo mediante cuantizaciones que van de 2,8 GB (Q2_K) a 14,6 GB (f16). La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

No obstante, la informacion publica es muy limitada: la model card del repositorio GGUF solo describe el proceso de cuantizacion y la tabla de ficheros, sin detallar arquitectura, datos de entrenamiento, contexto ni benchmarks. Todo lo que no aparece explicitamente en la informacion proporcionada se marca como no disponible en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base; detalles no disponibles) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base automerger/Experiment26Percival_01-7B es un merge construido con mergekit y lazymergekit, tecnicas de fusion de pesos que combinan los tensores de varios modelos para producir un nuevo checkpoint sin entrenamiento adicional. La etiqueta automerger sugiere que la fusion se genero de forma automatica, probablemente mediante busqueda o combinacion de capas de modelos donantes, pero la informacion proporcionada no especifica que modelos se fusionaron, con que metodo (SLERP, TIES, DARE, passthrough, etc.) ni con que hiperparametros.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento. El trabajo de mradermacher se limita a la conversion a GGUF y a la generacion de las cuantizaciones listadas; la model card indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles: el modelo declara unicamente el idioma en, por lo que no hay garantia de calidad en castellano ni en otros idiomas.
- Razonamiento y respuesta a instrucciones: al ser un merge de modelos de 7B, se espera capacidad conversacional basica, aunque no hay evaluacion publicada que lo confirme.
- Codigo y matematicas: no disponible; no se documentan capacidades especificas ni resultados en HumanEval, GSM8K u otros benchmarks.
- Tool calling / function calling: no disponible; la model card no menciona soporte de herramientas.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado local de asistentes conversacionales en ingles: con la cuantizacion Q4_K_M (4,5 GB) el modelo cabe en GPUs de consumo de 8 GB y permite iterar rapidamente sobre prompts y flujos de chat sin depender de APIs externas.
- Experimentacion con merges de modelos: util para investigadores que quieran evaluar como se comporta un merge automatico de 7B frente a sus modelos donantes, usando llama.cpp u Ollama para comparaciones cualitativas.
- Generacion de texto offline en entornos sin conectividad: al ser un GGUF estatico, puede desplegarse en portatiles o estaciones de trabajo aisladas para tareas de redaccion y resumen en ingles.
- Fine-tuning posterior sobre dominio especifico: al estar bajo Apache 2.0 y disponible en safetensors en el modelo base, puede servir como punto de partida para ajustes con LoRA en tareas concretas.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de 12 variantes (de Q2_K a f16) permite medir el impacto de la cuantizacion en perplejidad y calidad para un mismo checkpoint, siguiendo la guia de ikawrakow enlazada en la model card.
- Despliegue en pipelines de CI para pruebas de regresion de prompts: con la variante Q2_K (2,8 GB) se puede ejecutar en runners modestos y validar que los cambios en plantillas de prompt no rompen el formato de salida.
- Docencia y formacion: sirve para explicar el flujo completo de mergekit a GGUF y la diferencia entre cuantizaciones K-quant e IQ-quant en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y tampoco se han encontrado datos del modelo base en la busqueda web realizada.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 2,8 GB con Q2_K, 4,5 GB con Q4_K_M, 6,0 GB con Q6_K y 14,6 GB con f16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 y GPUs de datacenter como A100 o H100 para las variantes de mayor precision o para servir varias instancias.
- Cabe en GPU de consumo: si, la mayoria de cuantizaciones Q4 y Q5 caben en GPUs de 8 GB o mas; Q2_K y Q3_K_S pueden ejecutarse incluso en GPUs de 4-6 GB o en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion elegida. Como referencia cualitativa, la model card marca Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Experiment26Percival_01-7B-GGUF (este) | 7,24 B | no disponible | Apache 2.0 | GGUF | Merge automatico cuantizado por mradermacher; sin benchmarks publicados |
| Modelo base automerger/Experiment26Percival_01-7B | 7,24 B | no disponible | Apache 2.0 | safetensors | Checkpoint original del merge |
| Qwen3-30B-A3B-abliterated-GGUF (mismo publicador) | 30 B (MoE, ~3 B activos) | no disponible | no disponible | GGUF | Categoria distinta (MoE de mayor tamano); citado solo como referencia del mismo autor |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria (merges de 7B), ya que no hay benchmarks publicados ni informacion sobre los modelos donantes del merge.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, por lo que no deberia asumirse un rendimiento superior al de un 7B generico.
- Idioma limitado al ingles: no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, agravado por la falta de evaluacion y de datos de entrenamiento documentados.
- Sesgos desconocidos: al no documentarse la composicion del dataset ni los modelos donantes del merge, no es posible evaluar sesgos de genero, raza o ideologicos.
- Merge sin trazabilidad: la model card del modelo base no detalla los modelos fusionados ni los hiperparametros de mergekit, lo que dificulta reproducir o auditar el checkpoint.
- Contexto desconocido: no se especifica la longitud de contexto, por lo que no se recomienda su uso en tareas que requieran ventanas largas.
- Cuantizaciones de baja calidad: la propia model card advierte que Q3_K_M es de "lower quality"; para produccion conviene usar Q4_K_M o superior.
- Sin cuantizaciones imatrix: el autor indica que no hay versiones ponderadas/imatrix disponibles, que suelen ofrecer mejor calidad por tamano que las estaticas.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar la licencia del modelo base y de los donantes del merge antes de desplegarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Experiment26Percival_01-7B-GGUF
- Modelo base: https://huggingface.co/automerger/Experiment26Percival_01-7B
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#Experiment26Percival_01-7B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher
