# mradermacher/Euphoria-27B-i1-GGUF

## Resumen

Euphoria-27B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base ProjectEuphoria/Euphoria-27B, un modelo de lenguaje de aproximadamente 26,9 mil millones de parametros orientado a uso conversacional. La publicacion emplea el metodo "i1" de mradermacher, basado en cuantizacion con matriz de importancia (imatrix) y pesos ponderados, lo que permite reducir el espacio en disco y la memoria necesaria para inferencia manteniendo la calidad relativa del modelo original.

El repositorio ocupa 11,1 GB e incluye un amplio abanico de niveles de cuantizacion, desde IQ1_S hasta Q6_K, lo que facilita desplegar el modelo tanto en GPU de consumo como en servidores con mayor VRAM. La ficha del Hub no proporciona informacion sobre licencia, idiomas ni pipeline, y no consta que el autor haya publicado resultados de benchmarks.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en hardware modesto mediante llama.cpp u otros motores compatibles con GGUF, aunque el modelo base y sus detalles de entrenamiento no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.895.998.464 (aprox. 26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors del modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Euphoria-27B (tipo de transformer, atencion, capas, dimensiones) ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO). El unico dato tecnico disponible en la model card es que las cuantizaciones se han generado mediante un proceso "weighted/imatrix" con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica que los pesos originales provenian de un checkpoint en formato Hugging Face y se convirtieron a GGUF aplicando una matriz de importancia para preservar los tensores mas sensibles.

La coleccion cubre un rango muy amplio de niveles de compresion, desde cuantizaciones de 1 bit (IQ1_S, IQ1_M) hasta 6 bits (Q6_K), pasando por variantes IQ2, IQ3, IQ4 y Q4/Q5. Esto sugiere que el autor ha priorizado la cobertura de escenarios de despliegue (desde consumer GPU hasta servidores) mas que una unica configuracion optimizada.

## Capacidades

- Generacion de texto y conversacion multi-turno (el tag "conversational" aparece en los metadatos del Hub).
- Compatibilidad con endpoints tipo OpenAI (tag "endpoints_compatible").
- Ejecucion mediante motores compatibles con GGUF (llama.cpp, Ollama, entre otros).
- No se documentan capacidades especificas de razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- No se documenta soporte multilingue ni modo de pensamiento.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M o IQ4_XS permiten ejecutar un modelo de 27B en tarjetas con 16-24 GB de VRAM, adecuado para prototipos y uso personal.
- Servidores de inferencia con llama.cpp: la disponibilidad de multiples niveles de cuantizacion permite ajustar el equilibrio entre calidad y latencia segun la carga del servicio.
- Integracion en aplicaciones conversacionales mediante API compatible con OpenAI: el tag "endpoints_compatible" sugiere que puede exponerse a traves de servidores GGUF compatibles con el esquema de la API de OpenAI.
- Evaluacion comparativa de cuantizaciones: el repositorio es util para investigar el impacto de distintas tecnicas de cuantizacion (IQ vs Q, imatrix ponderada) sobre la calidad de un modelo de 27B.
- Despliegue en entornos con memoria limitada: las variantes IQ2 e IQ3 permiten ejecutar el modelo en GPUs de 8-12 GB, a costa de perdida de calidad no cuantificada en la informacion disponible.
- Fine-tuning posterior o destilacion: los pesos GGUF no son adecuados para reentrenamiento directo, pero el modelo base referenciado (ProjectEuphoria/Euphoria-27B) podria usarse como punto de partida si su licencia lo permite (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto): IQ1/IQ2 en torno a 6-9 GB; IQ3 en torno a 10-13 GB; Q4_K_M en torno a 15-17 GB; Q5_K_M en torno a 18-20 GB; Q6_K en torno a 21-23 GB. Estas cifras son estimaciones basadas en el tamano de los pesos y no en mediciones del autor.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para cuantizaciones altas con contexto largo; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) para IQ3/IQ4.
- Cabe en GPU de consumo: si, en RTX 4090/3090 para Q4 y superiores; en GPUs de 12 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, servidores GGUF compatibles con OpenAI, y en general cualquier runtime que soporte GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, un modelo denso de ~27B en GGUF suele compararse con otros modelos de tamano similar (por ejemplo, familias de 24-32B), pero no hay informacion en la ficha que permita afirmar rendimiento relativo, contexto o licencia frente a ellos.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Euphoria-27B-i1-GGUF | ~26,9B | no disponible | no disponible | GGUF |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documenta la licencia del modelo base ni de las cuantizaciones, por lo que no puede confirmarse el uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni calidad multilingue.
- No se han publicado benchmarks; el rendimiento real y la tasa de alucinacion son desconocidos.
- Las cuantizaciones de baja precision (IQ1, IQ2) pueden degradar notablemente la coherencia y la fidelidad factual; no hay evaluaciones que cuantifiquen esa perdida.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Es un artefacto derivado (cuantizacion) y no el modelo original; para uso en produccion conviene verificar el modelo base ProjectEuphoria/Euphoria-27B y su licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Euphoria-27B-i1-GGUF
- Modelo base referenciado en la model card: https://huggingface.co/ProjectEuphoria/Euphoria-27B
