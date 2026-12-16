# flintglass/PrismPolars-27B-GGUF

## Resumen

PrismPolars-27B-GGUF es la distribucion en formato GGUF del modelo PrismPolars-27B, desarrollado por flintglass y especializado en generacion de codigo Python para ingenieria de datos con la libreria Polars. El modelo se publica bajo licencia Apache-2.0 y esta orientado a tareas de generacion de codigo ejecutable, con enfasis en la exactitud sintactica y semantica de las expresiones Polars.

El modelo base cuenta con 26.895.998.464 parametros y se distribuye en dos cuantizaciones GGUF (Q4_K_M y Q5_K_M) para su uso en llama.cpp y Ollama. Segun la model card, alcanza un 66,00% de Both-DF Exec Pass@1 en el corpus PrismPolars-Hard-Corpus, lo que representa una mejora de 33,40 puntos respecto al modelo base, con un 92,80% de codigo valido.

Su relevancia actual radica en la combinacion de una licencia permisiva (Apache-2.0) con un enfoque muy especializado: no es un modelo generalista, sino un asistente de codigo para data engineering que puede desplegarse en entornos locales mediante cuantizacion GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (15,59 GB), Q5_K_M (18,00 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura del transformer subyacente, el numero de tokens de entrenamiento ni la composicion del dataset. Se indica que el modelo se entreno o ajusto sobre el dataset `flintglass/PrismPolars-Hard-Corpus`, orientado a generacion de codigo Polars de dificultad elevada, y que el modelo base es `flintglass/PrismPolars-27B`.

La unica innovacion tecnica documentada es el resultado del ajuste: una mejora de 33,40 puntos en Both-DF Exec Pass@1 respecto al modelo base, lo que sugiere un entrenamiento supervisado especifico sobre codigo Polars ejecutable. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de codigo Python, con especializacion en la libreria Polars para manipulacion de dataframes.
- Generacion de codigo ejecutable verificada: la metrica Both-DF Exec Pass@1 mide ejecucion correcta de las expresiones generadas.
- Conversacion multi-turno (tag `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Soporte de despliegue local mediante llama.cpp y Ollama.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Generacion de pipelines de transformacion de datos: el modelo puede producir expresiones Polars para operaciones de filtrado, agregacion y join, con una tasa de codigo valido del 92,80% que reduce la necesidad de correccion manual.
- Asistencia en notebooks de analisis exploratorio: integrado en un entorno local via Ollama, permite generar y refinar consultas Polars sobre dataframes sin enviar datos a servicios externos.
- Migracion de codigo pandas a Polars: el modelo puede traducir operaciones equivalentes entre ambas librerias, aprovechando su especializacion en la API de Polars.
- Automatizacion de tareas ETL en scripts de produccion: con cuantizacion Q4_K_M (15,59 GB) puede ejecutarse en una GPU de consumo, generando funciones de transformacion que se validan en CI antes de desplegar.
- Formacion y documentacion tecnica: generacion de ejemplos comentados de expresiones Polars para guias internas de equipos de data engineering.
- Revision de codigo Polars: el modelo puede detectar expresiones no ejecutables o semanticamente incorrectas, dado su entrenamiento sobre el corpus Hard-Corpus orientado a casos dificiles.

## Benchmarks y rendimiento

| Benchmark | PrismPolars-27B-GGUF | Modelo base PrismPolars-27B | Diferencia |
|---|---|---|---|
| Both-DF Exec Pass@1 (PrismPolars-Hard-Corpus) | 66,00% | 32,60% (inferido de +33,40 pts) | +33,40 pts |
| Valid Code (PrismPolars-Hard-Corpus) | 92,80% | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. Los datos anteriores corresponden exclusivamente al corpus de evaluacion propio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-17 GB para Q4_K_M (pesos de 15,59 GB mas overhead de contexto) y 18-19 GB para Q5_K_M (pesos de 18,00 GB).
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M con contexto amplio; RTX 4080/4070 Ti Super (16 GB) para Q4_K_M con contexto moderado; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM usando Q4_K_M; en tarjetas de 24 GB con Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismPolars-27B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| PrismPolars-27B-GGUF | ~27B | no disponible | Codigo Polars / data engineering | Apache-2.0 | GGUF |
| PrismPolars-27B (base) | ~27B | no disponible | Codigo Polars / data engineering | Apache-2.0 | no disponible |
| Modelos generalistas de ~27B | ~27B | no disponible | Proposito general | variable | variable |

No se dispone de datos de benchmarks comparativos frente a modelos de terceros en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Especializacion estrecha: el entrenamiento sobre un corpus especifico de Polars puede degradar el rendimiento en tareas generales de codigo o conversacion fuera de ese dominio.
- Riesgo de alucinacion: como modelo generativo de codigo, puede producir expresiones Polars sintacticamente validas pero semanticamente incorrectas; la metrica de codigo valido (92,80%) no garantiza correccion funcional en todos los casos.
- Longitud de contexto no documentada: no se puede garantizar el manejo de repositorios o dataframes descritos en prompts extensos.
- Sesgos conocidos: no disponible.
- Uso comercial: la licencia Apache-2.0 permite uso comercial sin restricciones adicionales, siempre que se conserve el aviso de licencia y atribucion.
- Advertencia de produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y fue creado en diciembre de 2026; no existe validacion comunitaria independiente de los resultados declarados.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismPolars-27B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismPolars-27B
- Dataset de entrenamiento/evaluacion: https://huggingface.co/datasets/flintglass/PrismPolars-Hard-Corpus
