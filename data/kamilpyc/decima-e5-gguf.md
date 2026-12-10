# KamilPyc/decima-e5-gguf

## Resumen

Decima encoder GGUF (Q8_0) es una conversión del encoder afinado de Decima, un modelo de decisión derivado de `intfloat/multilingual-e5-small`, publicada por Kamil Pyc para su uso con llama.cpp. No se trata del encoder multilingual-e5-small original: el entrenamiento de Decima actualizó los pesos del encoder (la capa 11 es la que más se aleja del modelo base), y esta conversión parte de esos pesos afinados, no de los originales. El resultado es un fichero GGUF de 132,0 MB (125,8 MiB) que permite ejecutar localmente, sin nube, tareas de embedding y decisión sobre opciones.

El modelo resuelve un problema concreto: seleccionar una opción entre varias (decisiones de elección múltiple) y generar embeddings multilingües en dispositivos locales, con un coste de almacenamiento muy reducido. Con 117,5 millones de parámetros en cuantización Q8_0, ocupa aproximadamente un tercio del espacio que los mismos pesos en fp32 (unos 470 MB) y es comparable al encoder ONNX int8 de 122,2 MB del repositorio original. El conjunto completo de Decima en aplicación (este GGUF más la cabeza de puntuación de 18,9 MB y el tokenizador) ronda los 168 MB.

La relevancia actual está en su orientación a inferencia en el dispositivo: se usa junto a la cabeza de puntuación fp32 de Decima (`head.safetensors`) para cargas de trabajo de decisión y embedding locales mediante llama.cpp, con latencias de decenas de milisegundos en hardware de consumo. La licencia es Apache-2.0, aunque el autor advierte de una salvedad sobre datos de entrenamiento que afecta al uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R / multilingual-e5-small afinado) |
| Parametros totales | 117.505.920 (117,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); el modelo base admite otras cuantizaciones GGUF, no detalladas para esta conversión |
| Idiomas soportados | multilingüe (validado en EN, PL, DE, FR, ES, AR, ZH, JA, RU, HI); lista completa no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`decima-e5-q8_0.gguf`, 131.952.672 bytes); cabeza de puntuación aparte en safetensors fp32 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia XLM-R, con 117,5 M de parámetros, derivado de `intfloat/multilingual-e5-small`. Decima lo afina como modelo de decisión: recibe un estado y un conjunto de opciones, y produce una puntuación por opción para seleccionar la más adecuada. La conversión a GGUF aplica cuantización Q8_0 (aproximadamente 1,12 bytes por parámetro, incluidas las escalas) sobre los pesos afinados del encoder. La cabeza de puntuación no forma parte del GGUF: se usa la versión fp32 del repositorio upstream (`head.safetensors`).

El autor documenta una validación de fidelidad frente a la pipeline ONNX de referencia (encoder y scorer ONNX del autor). En filas de token-IDs aleatorios (semilla 1, con formas y máscaras de estrés, no texto real), la diferencia máxima de puntuación frente a ONNX fue de 0,073 (caso pequeño, 30 tokens más 3×6 opciones), 0,069 (medio, 120 tokens más 6×16) y 0,051 (grande, 400 tokens más 10×40), con el orden completo de ranking preservado en los tres casos. En texto real (24 frases en diez idiomas), la similitud coseno media frente al encoder ONNX fue de 0,99974 (mínimo 0,99964), con coincidencia de vecino más próximo en 24 de 24 casos. En 10 prompts de decisión realistas, la coincidencia de argmax fue de 10 sobre 10. El autor atribuye la deriva a la cuantización Q8_0 del encoder, no al scorer: el port en Rust del scorer coincide con el grafo ONNX fp32 con una diferencia máxima de 1,43e-6.

## Capacidades

- Extracción de características y generación de embeddings de texto multilingües.
- Decisión entre opciones (decision model): puntúa cada opción dado un estado y selecciona la mejor.
- Multilingüe: validado en inglés, polaco, alemán, francés, español, árabe, chino, japonés, ruso e hindi.
- Ejecución local en el dispositivo mediante llama.cpp, sin dependencia de la nube.
- Integración con la cabeza de puntuación fp32 de Decima para el flujo completo de decisión.
- No dispone de generación de texto libre, tool calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Clasificación de intención en asistentes conversacionales: el modelo puede asignar una intención entre un conjunto cerrado de opciones en 13 idiomas no ingleses, con una precisión macro reportada de 0,857 en MASSIVE por el autor upstream, lo que lo hace adecuado para enrutado local de consultas.
- Enrutado de decisiones en aplicaciones móviles: al ocupar unos 168 MB con la cabeza y el tokenizador, cabe en aplicaciones de dispositivo y permite decidir entre opciones sin llamadas a servidor, con latencias de 13 a 108 ms en un Apple M4 Pro según el tamaño del caso.
- Búsqueda semántica multilingüe: los embeddings generados (con similitud coseno de 0,99974 frente a ONNX en la validación) sirven para indexar y recuperar documentos en varios idiomas en un índice vectorial local.
- Moderación o filtrado de contenido por categorías: el modelo puntúa opciones predefinidas (por ejemplo, categorías de riesgo) y elige la más probable, con estabilidad frente al orden de las opciones (0 % de cambios de respuesta bajo barajado, según el autor upstream).
- Sistemas de recomendación de opciones cerradas: dado un estado del usuario y un conjunto de alternativas, selecciona la más adecuada, apropiado para menús, formularios o asistentes de configuración.
- Procesamiento por lotes en CPU: con un consumo de unos 16 a 20 ms por decisión corta de 4 opciones en un núcleo x86 (int8 ONNX, medición del autor upstream), es viable para pipelines de clasificación masiva en servidores sin GPU.
- Deduplicación y agrupación de textos multilingües: los embeddings permiten agrupar documentos similares en varios idiomas dentro de un mismo espacio vectorial.

## Benchmarks y rendimiento

Los datos disponibles son los reportados por el autor upstream para Decima-small (ONNX int8), no reejecutados para esta conversión GGUF. Se presentan tal cual, con la advertencia de que algunas suites son in-distribution para Decima (entrenado con los splits de train de MASSIVE, XNLI y MNLI).

| Benchmark | Decima-small | Referencia (Laya 421M) |
|---|---|---|
| Precisión macro en jabr/classifier-benchmark (zero-shot, 49 tareas) | 0,616 | 0,583 |
| Intención MASSIVE (13 idiomas no ingleses) | 0,857 | no disponible |
| Cambios de respuesta bajo barajado de opciones | 0 % | 10–27 % (modelos abiertos comparados) |
| ECE (calibración) | 0,058–0,064 | 0,117–0,370 (Kev/Laya) |

Fidelidad de esta conversión GGUF frente a ONNX (validación del autor de la conversión):

| Caso | Máx. diferencia de puntuación | Máx. diferencia de z | Ranking preservado |
|---|---|---|---|
| Pequeño (30 tok + 3×6) | 0,073 | 0,013 | sí |
| Medio (120 tok + 6×16) | 0,069 | 0,007 | sí |
| Grande (400 tok + 10×40) | 0,051 | 0,012 | sí |

Latencia en caliente en Apple M4 Pro (encoder Metal, build release, mediana de 6): pequeño ~13 ms, medio ~33 ms, grande ~108 ms (encode más score).

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 132,0 MB; con la cabeza de puntuación (18,9 MB) y el tokenizador, el conjunto ronda los 168 MB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos cientos de MB libres; el autor valida con Metal en Apple M4 Pro. No se detallan modelos concretos de NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, dado el tamaño del modelo.
- Opciones de despliegue: llama.cpp (formato GGUF); el modelo base puede ejecutarse con otras herramientas compatibles con GGUF, no detalladas para esta conversión.
- Latencia y throughput: 13 ms (caso pequeño), 33 ms (medio) y 108 ms (grande) en Apple M4 Pro; unos 16 a 20 ms por decisión corta de 4 opciones en un núcleo x86 con int8 ONNX (medición del autor upstream, hardware y runtime distintos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Decima encoder GGUF (este) | 117,5 M | no disponible | Apache-2.0 | GGUF Q8_0 | Modelo de decisión y embedding, 132 MB |
| intfloat/multilingual-e5-small | 117,5 M | no disponible | MIT (según modelo base) | safetensors, ONNX | Encoder base sin afinado de decisión |
| Laya 421M | 421 M | no disponible | no disponible | no disponible | Referencia de decisión; 0,583 de precisión macro frente a 0,616 de Decima |
| Kev | no disponible | no disponible | no disponible | no disponible | Modelo de decisión comparado; ECE 0,117–0,370 |

## Limitaciones y advertencias

- El tokenizador GGUF está registrado como `bert`, por lo que el tokenizador de cadenas de llama.cpp segmenta mal el texto XLM-R (la similitud coseno media cae a ~0,65). Es obligatorio alimentar el modelo con token-IDs del `tokenizer.json` de XLM-R, no con cadenas en bruto.
- La cuantización Q8_0 introduce una deriva medible frente a ONNX (hasta 0,073 de diferencia de puntuación en el caso pequeño y 0,114 en prompts realistas), aunque el ranking se preserva en las pruebas realizadas.
- Algunas suites de evaluación son in-distribution para Decima (entrenado con MASSIVE, XNLI y MNLI), por lo que las cifras de precisión pueden estar infladas respecto a un uso fuera de distribución.
- El autor upstream advierte de que los datos de entrenamiento incluyen conjuntos no comerciales (ANLI, XNLI); conviene revisar el repositorio upstream si el uso comercial es un requisito.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero el modelo puede asignar puntuaciones poco fiables a opciones fuera de su distribución de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- La lista completa de idiomas soportados y la longitud de contexto no están disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KamilPyc/decima-e5-gguf
- Repositorio upstream de Decima: https://huggingface.co/amyrmahdy/decima-small
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
