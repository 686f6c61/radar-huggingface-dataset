# flintglass/PrismVerify-27B-v2-GGUF

## Resumen

PrismVerify-27B-v2 es un modelo de verificacion de alucinaciones y fidelidad (groundedness/faithfulness) para pipelines de generacion aumentada por recuperacion (RAG), desarrollado por Flintglass Labs. Se distribuye bajo licencia Apache-2.0 y esta construido sobre Qwen3.8-27B, con 27.320.697.856 parametros totales. Su proposito es evaluar si una respuesta generada esta respaldada por los documentos recuperados, detectando afirmaciones no soportadas o contradictorias.

El repositorio reseñado contiene unicamente las cuantizaciones GGUF verificadas con llama.cpp del modelo base `flintglass/PrismVerify-27B-v2`, pensadas para despliegue local en llama.cpp y Ollama. El autor declara resultados destacados en tareas de verificacion: 79,68 % de Macro F1 en un conjunto de 5 benchmarks, 86,11 % de Macro F1 en RAGTruth, 95,37 % de F1 en LongRAG y 98,29 % de F1 en el conjunto fuera de distribucion PrismVerify-Hard.

La relevancia actual reside en que la deteccion de alucinaciones es un cuello de botella en produccion para sistemas RAG: un verificador especializado permite filtrar respuestas antes de entregarlas al usuario. La informacion disponible no detalla la arquitectura interna ni la composicion del entrenamiento mas alla de la referencia a RLVR (aprendizaje por refuerzo con recompensa verificable) en las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M (GGUF) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo. Se sabe que deriva de Qwen3.8-27B y que las etiquetas del repositorio incluyen `rlvr`, lo que indica el uso de aprendizaje por refuerzo con recompensas verificables en el entrenamiento o ajuste. El modelo esta especializado en tareas de verificacion de fidelidad y deteccion de alucinaciones en contextos RAG.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas como RLHF o DPO mas alla de la mencion a RLVR. Tampoco se documentan innovaciones tecnicas de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Verificacion de fidelidad (faithfulness): evalua si una respuesta esta respaldada por el contexto recuperado.
- Deteccion de alucinaciones en pipelines RAG, con enfasis en afirmaciones no soportadas o contradictorias.
- Evaluacion de groundedness sobre documentos largos (resultados reportados en LongRAG).
- Clasificacion pairwise de respuestas (96,62 % reportado en PrismVerify-Hard).
- Generacion de texto conversacional (pipeline `text-generation`).
- Soporte multilingue segun la etiqueta `multilingual`, aunque la model card solo declara `en` de forma explicita.
- Compatibilidad con endpoints y despliegue via llama.cpp y Ollama.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Filtrado de respuestas en produccion RAG: el modelo actua como verificador previo a la entrega al usuario, descartando o marcando respuestas no soportadas por los documentos recuperados.
- Evaluacion automatizada de pipelines RAG en CI/CD: con la cuantizacion Q5_K_M (19 GB) puede integrarse en pipelines de evaluacion continua para medir fidelidad de respuestas generadas.
- Auditoria de respuestas en dominios regulados: verificacion de que las respuestas de un asistente documental se apoyan en fuentes citadas antes de su publicacion.
- Deteccion de alucinaciones en resumenes de documentos largos: el rendimiento reportado en LongRAG (95,37 % F1) lo hace adecuado para verificar resumenes sobre contextos extensos.
- Control de calidad en generacion aumentada multilingue: uso del modelo para verificar respuestas en varios idiomas, aunque la cobertura declarada se centra en ingles.
- Despliegue local en estaciones de trabajo: con Q4_K_M (16 GB) puede ejecutarse en GPU de consumo de 24-32 GB o en Apple Silicon con memoria unificada, sin depender de APIs externas.
- Investigacion en evaluacion de fidelidad: uso como referencia para comparar metodos de verificacion en experimentos academicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| Macro F1 en 5 benchmarks (9.923 documentos) | 79,68 % (+4,13 pts) |
| RAGTruth Macro F1 | 86,11 % (reduccion de FPR de 2,7x) |
| LongRAG F1 | 95,37 % |
| PrismVerify-Hard F1 (OOD) | 98,29 % |
| PrismVerify-Hard Pairwise | 96,62 % |
| PrismVerify-Hard FPR | 0,56 % (4,7x inferior) |

El autor afirma un barrido unanime 6 de 6 en 9.923 documentos. No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores, ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB para Q4_K_M y 19 GB para Q5_K_M, segun los tamanos de archivo declarados.
- GPU recomendadas: no especificadas por el autor; por tamano, encajan GPU de 24-32 GB de VRAM (por ejemplo, RTX 3090/4090 de 24 GB, A100 de 40 GB, H100).
- Cabe en GPU de consumo: si, con Q4_K_M en GPU de 24 GB o superiores; tambien en Apple Silicon con memoria unificada de 24-32 GB.
- Opciones de despliegue: llama.cpp (`llama-server`) y Ollama; el modelo base soporta `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa fiable. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| PrismVerify-27B-v2 | 27,3 B | no disponible | Apache-2.0 | GGUF / safetensors |
| Modelos verificadores RAG alternativos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.
- La arquitectura interna, el contexto maximo y la composicion del entrenamiento no estan documentados en la informacion disponible.
- El soporte multilingue se declara mediante etiqueta, pero la model card solo explicita `en`; la calidad en otros idiomas no esta cuantificada.
- Riesgo de alucinacion del propio verificador: como modelo generativo, puede producir juicios de fidelidad incorrectos, especialmente fuera de su distribucion de entrenamiento.
- El conjunto PrismVerify-Hard es propio del autor, lo que puede introducir sesgo de evaluacion favorable.
- Uso comercial permitido por Apache-2.0, pero conviene revisar las condiciones del modelo base Qwen3.8-27B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Solo se ofrecen dos cuantizaciones (Q4_K_M y Q5_K_M); no hay versiones de menor precision para hardware mas limitado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismVerify-27B-v2-GGUF
- Modelo base (BF16 y benchmarks completos): https://huggingface.co/flintglass/PrismVerify-27B-v2
- Coleccion de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
