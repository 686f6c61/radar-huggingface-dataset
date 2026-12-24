# Centauri-Bloom/Bloom-Text-0.3

## Resumen
Bloom-Text-0.3 es un checkpoint de modelo de lenguaje de pequeno tamano (98.425.344 parametros) desarrollado por Centauri-Bloom, un proyecto independiente que entrena modelos desde cero. No guarda relacion con BigScience BLOOM ni es un wrapper de un modelo alojado. El modelo se distribuye como base preentrenada para completado de texto o para continuar su entrenamiento.

El repositorio principal es solo documentacion; los pesos reales residen en revisiones concretas (commits fijados). Existe una variante derivada, Bloom Chat 0.3, obtenida mediante ajuste por instrucciones y con un formato de prompt basado en `User:` y `Assistant:`. El autor lo describe como checkpoints experimentales y no como una publicacion revisada de IA de codigo abierto.

Su relevancia es limitada pero util como ejemplo reproducible de entrenamiento de modelos de ~100 M de parametros desde cero, con codigo de entrenamiento y constructor de shards publicados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 98.425.344 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repo indica pesos, config y tokenizer por revision) |

## Arquitectura y entrenamiento
No se detalla la arquitectura interna (tipo de transformer, atencion, etc.) en la informacion disponible. El modelo base fue preentrenado con 98.425.344 parametros y se ofrece para completado de texto o para continuar el entrenamiento.

La variante Chat 0.3 se obtuvo tras ajuste por instrucciones sobre la misma arquitectura. Para el entrenamiento del Chat se seleccionaron 60.000 ejemplos de contribuyentes, de los cuales 59.768 se usaron para entrenar y 232 se reservaron como conjunto de validacion. La URL y revision exactas del dataset upstream no estan verificadas publicamente. El codigo de entrenamiento de 100M y el constructor de shards estan disponibles en GitHub, aunque el registro publico no enlaza los shards exactos del Text ni la mezcla completa del Chat.

## Capacidades
- Generacion y completado de texto (modelo base `Bloom Text 0.3`).
- Instrucciones basicas en la variante `Bloom Chat 0.3` con formato `User:` / `Assistant:`.
- Aritmetica: la sesion 5 del Chat reporta 147/205 (71,7 %) en una evaluacion aritmetica bloqueada y acotada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso
- Correccion y autocompletado de texto en entornos experimentales: el modelo base puede usarse para completado de texto dentro de prototipos de investigacion, aprovechando su tamano reducido.
- Base para fine-tuning ligero: investigadores pueden continuar el preentrenamiento o aplicar ajuste especifico sobre 98 M de parametros.
- Ensayos de destilacion o comparacion de arquitecturas: util como linea base pequena en estudios academicos.
- Experimentos de reproduccion del pipeline de entrenamiento: el codigo y el constructor de shards permiten reconstruir el flujo con conjuntos de datos permitidos.
- Evaluacion acotada de aritmetica en Chat: la variante Chat puede servir para pruebas controladas de resolucion de operaciones aritmeticas simples.
- Prototipos de asistente conversacional muy basico en local: el Chat 0.3 con el formato `User:` / `Assistant:` puede integrarse en demos de bajo coste de computo, siempre asumiendo su naturaleza experimental.

## Benchmarks y rendimiento
| Evaluacion | Bloom Chat 0.3 (sesion 5) | Notas |
|---|---|---|
| Evaluacion aritmetica bloqueada | 147/205 (71,7 %) | Benchmarks acotado; el autor advierte que no es una medida general de fiabilidad |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: con ~98 M de parametros, la inferencia en fp16 ronda ~0,2 GB solo de pesos; el consumo total depende del contexto y del framework (no disponible como cifra oficial).
- GPU recomendadas: suficiente con GPUs consumer y tambien con CPU; no se recomienda hardware de datacenter para este tamano.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos unos pocos GB de VRAM.
- Opciones de despliegue: no se listan oficialmente frameworks soportados (no disponible); el modelo se distribuye como pesos, config y tokenizer por revision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Bloom-Text-0.3 (Centauri-Bloom) | 98,4 M | no disponible | apache-2.0 | Proyecto independiente, experimental |
| Modelos tipo GPT-2 small (referencia) | ~124 M | ~1024 tokens (referencia estandar) | MIT (referencia) | Ampliamente soportado en frameworks; no es el modelo descrito |
| Modelos pequenos ~100 M open source (referencia) | ~100 M | variable | variable | No se dispone de comparativa oficial detallada en la informacion proporcionada |

No hay datos comparativos especificos publicados en la informacion disponible. Los modelos de referencia se indican solo para situar la categoria de tamano.

## Limitaciones y advertencias
- Modelo experimental: el autor lo declara explicitamente como checkpoint no revisado y no como una publicacion de IA de codigo abierto revisada.
- Riesgo de alucinacion: esperable en un modelo de ~100 M sin evaluaciones extensas de fiabilidad; el propio autor advierte que el resultado aritmetico no representa fiabilidad general.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: no documentadas; los idiomas soportados figuran como no disponibles.
- Faltan datos de trazabilidad del dataset Chat (URL y revision upstream sin verificar) y no hay enlaces directos a los shards exactos del Text.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero sin garantias asociadas y con la salvedad de que se trata de checkpoints experimentales.
- En produccion: no se recomienda su despliegue en aplicaciones criticas sin validacion adicional; la ausencia de benchmarks y de documentacion de arquitectura supone un riesgo importante.

## Enlaces
- Hugging Face: https://huggingface.co/Centauri-Bloom/Bloom-Text-0.3
- Discusion Bloom Text 0.3, sesion 5: https://huggingface.co/Centauri-Bloom/Bloom-Text-0.3/discussions/8
- Commit fijado (Text 0.3 sesion 5): https://huggingface.co/Centauri-Bloom/Bloom-Text-0.3/commit/77b3850eeeb99b69771fa3c39220c47d780ffd26
- Discusion Bloom Chat 0.3, sesion 5: https://huggingface.co/Centauri-Bloom/Bloom-Text-0.3/discussions/9
- Commit fijado (Chat 0.3 sesion 5): https://huggingface.co/Centauri-Bloom/Bloom-Text-0.3/commit/d668c2c0e2fda1afcb34aa5cbfe5b78de0c0a61a
- Model card Chat 0.3 sesion 5: https://github.com/InterstellarNerd8760/centauri-bloom/blob/main/hf/Bloom-Chat-0.3-session5-README.md
- Codigo de entrenamiento 100M y constructor de shards: https://github.com/InterstellarNerd8760/centauri-bloom/tree/main/bloom-100m
- Notas de linaje y reconstruccion: https://github.com/InterstellarNerd8760/centauri-bloom#model-lineage-and-rebuilding
- Desglose de datasets: https://westonrosch.com/projects/centauri-bloom/#datasets
- Bloom Hub: https://chat.westonrosch.com/
