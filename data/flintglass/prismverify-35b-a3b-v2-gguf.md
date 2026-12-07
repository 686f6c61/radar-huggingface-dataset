# flintglass/PrismVerify-35B-A3B-v2-GGUF

## Resumen

PrismVerify-35B-A3B-v2 es un modelo verificador especializado en deteccion de alucinaciones y evaluacion de fidelidad (faithfulness) en pipelines de generacion aumentada por recuperacion (RAG). Lo desarrolla Flintglass Labs sobre la base de Qwen3.6-35B-A3B, un modelo de arquitectura MoE (mixture of experts) con 35.505.251.456 parametros totales y aproximadamente 3.000 millones de parametros activos por token, distribuido bajo licencia Apache-2.0. Esta ficha concreta corresponde a la version cuantizada en formato GGUF para su uso con llama.cpp y Ollama.

El modelo resuelve un problema acotado pero critico en produccion: determinar si una respuesta generada esta efectivamente respaldada por el contexto recuperado, o si contiene afirmaciones no soportadas. Segun la model card del autor, obtiene un barrido unanime en seis benchmarks sobre 9.923 documentos, con un 78,63 % de macro F1 en el agregado de cinco benchmarks, 85,23 % de macro F1 en RAGTruth y 98,86 % de F1 con 0,00 % de falsos positivos en el conjunto fuera de distribucion PrismVerify-Hard. El autor afirma que supera a un modelo denso de 27B con solo 3B de parametros activos.

La relevancia practica esta en el coste de inferencia: al ser un MoE con 3B activos, puede desplegarse en GPUs de consumo (24-32 GB de VRAM con cuantizacion Q4_K_M) y en Apple Silicon con memoria unificada, manteniendo un rendimiento declarado superior al de modelos densos mucho mas pesados en la tarea de verificacion. El repositorio GGUF ofrece dos cuantizaciones verificadas con `llama-cli`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), base Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de arranque usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M (21 GB) y Q6_K (28 GB); el modelo base en BF16 esta en el repo separado |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer con mezcla de expertos en el que solo se activan aproximadamente 3.000 millones de parametros por token, lo que reduce el coste computacional de inferencia frente a un denso de tamano equivalente. La model card etiqueta el entrenamiento con RLVR (reinforcement learning with verifiable rewards), orientado a la tarea de verificacion de groundedness y faithfulness; no se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases adicionales de RLHF o DPO.

La innovacion principal no es arquitectonica sino de especializacion: el modelo se presenta como verificador de RAG, evaluando pares contexto-respuesta para detectar afirmaciones no soportadas. Los resultados declarados incluyen conjuntos fuera de distribucion (PrismVerify-Hard) y dominios especificos (FinQA-OOD), lo que sugiere un entrenamiento orientado a robustez en dominios no vistos. No se dispone de detalles sobre la estrategia de decodificacion ni sobre optimizaciones de atencion en la informacion proporcionada.

## Capacidades

- Verificacion de fidelidad en RAG: evaluacion de si una respuesta esta respaldada por el contexto recuperado.
- Deteccion de alucinaciones: clasificacion de afirmaciones no soportadas o contradictorias con la evidencia.
- Evaluacion pairwise: comparacion de pares de respuestas para determinar cual esta mejor fundamentada.
- Razonamiento multi-paso sobre evidencia documental (etiquetas think, segun la model card).
- Generacion de texto conversacional (pipeline `text-generation`).
- Capacidades multilingues, con ingles como idioma principal declarado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente autonomo: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion en pipelines RAG de produccion: insertar el modelo como etapa de control entre la recuperacion y la entrega de la respuesta, comprobando que cada afirmacion esta respaldada por los fragmentos recuperados. El 0,00 % de falsos positivos declarado en PrismVerify-Hard lo hace adecuado para filtros que no deben bloquear respuestas correctas.
- Moderacion de respuestas en atencion al cliente: validar respuestas generadas contra la base de conocimiento antes de enviarlas al usuario, reduciendo el riesgo de afirmaciones inventadas sobre productos o politicas.
- Auditoria de documentacion financiera: el rendimiento declarado en FinQA-OOD (62,14 % de macro F1) lo orienta a la verificacion de respuestas sobre informes y datos financieros fuera del dominio de entrenamiento.
- Evaluacion de calidad de datasets sinteticos: puntuar pares contexto-respuesta generados por otros modelos para filtrar ejemplos no fundamentados antes de usarlos en ajuste fino.
- Control de calidad en generacion de resumenes: verificar que los resumenes de documentos largos no introducen hechos ausentes en el original.
- Despliegue en hardware de consumo: con Q4_K_M (21 GB) puede ejecutarse en una RTX 4090 o en Apple Silicon con memoria unificada, permitiendo verificar en local sin dependencia de APIs externas.
- Evaluacion comparativa de sistemas RAG: usar la salida pairwise para comparar dos configuraciones de recuperacion o dos modelos generadores sobre el mismo corpus.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado | Nota |
|---|---|---|
| Macro F1 agregado (5 benchmarks) | 78,63 % | +11,49 pts frente al denso de 27B |
| RAGTruth MacroF1 | 85,23 % | Reduccion de FPR de 4,4x |
| FinQA-OOD | 62,14 % | +20,03 pts frente al denso de 27B |
| PrismVerify-Hard F1 | 98,86 % | Conjunto fuera de distribucion |
| PrismVerify-Hard Pairwise | 97,75 % | — |
| PrismVerify-Hard FPR | 0,00 % | 0 de 533 falsos positivos, precision del 100,00 % |

La evaluacion cubre 9.923 documentos en total. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: 21 GB para Q4_K_M y 28 GB para Q6_K, segun los tamanos de fichero indicados por el autor.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; GPUs de 32 GB o mas (A100 40 GB, RTX 5090 si dispone de 32 GB) para Q6_K.
- Cabe en GPU de consumo: si, Q4_K_M en tarjetas de 24 GB y en Apple Silicon con memoria unificada de 24-32 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...`), y servidores compatibles con endpoints segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor describe el modelo como "ultra-fast" por sus 3B activos, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| PrismVerify-35B-A3B-v2 | 35,5B | ~3B | no disponible | Verificador RAG (MoE) | Apache-2.0 |
| Denso de 27B citado por el autor | 27B | 27B | no disponible | Verificador RAG (referencia) | no disponible |
| Qwen3.6-35B-A3B (base) | 35,5B | ~3B | no disponible | Modelo generalista | Apache-2.0 |

El autor compara su modelo con un denso de 27B no identificado explicitamente, sobre el que declara ventajas de 11,49 puntos en macro F1 agregado y 20,03 puntos en FinQA-OOD. No se dispone de comparaciones con otros verificadores especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks provienen unicamente de la model card del autor y no han sido verificados de forma independiente.
- El modelo esta especializado en verificacion de groundedness; su uso como generador generalista no esta validado por los datos disponibles.
- Idioma principal declarado: ingles. El soporte multilingue aparece como etiqueta pero sin evaluacion detallada en la informacion proporcionada.
- Riesgo de alucinacion en la propia tarea de verificacion: no se han publicado tasas de error en dominios distintos de los evaluados.
- La longitud de contexto no esta especificada; el ejemplo de arranque usa 16.384 tokens, pero no se confirma que sea el maximo.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.6-35B-A3B.
- El repositorio tiene 0 descargas en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a BF16; para tareas de verificacion con umbrales ajustados puede ser preferible Q6_K.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismVerify-35B-A3B-v2-GGUF
- Modelo base BF16 y benchmarks completos: https://huggingface.co/flintglass/PrismVerify-35B-A3B-v2
- Coleccion de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
