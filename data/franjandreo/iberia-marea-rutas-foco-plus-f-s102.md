# FranJAndreo/iberia-marea-rutas-foco-plus-f-s102

## Resumen

Iberia Marea Rutas Foco Plus F, con identificador `cks_100` en el repositorio `FranJAndreo/iberia-marea-rutas-foco-plus-f-s102`, es un modelo de lenguaje causal de arquitectura mixta basada en *mixture-of-experts* (MoE) entrenado desde cero por el usuario FranJAndreo como parte del proyecto Parámetro Golfo del ecosistema Cervantes Labs. El modelo cubre las cuatro lenguas oficiales del Estado espanol: castellano, catalan, gallego y euskera, y se publica bajo la etiqueta técnica `minigolfo`, con código de modelado personalizado (`custom_code`).

El checkpoint final `cks_100` expone 713.476.370 parámetros aprendidos (1.721.420.282 elementos totales en safetensors incluyendo tablas y búferes) y activa 65.595.538 parámetros por token, es decir, un 9,1 % del total. Su interés radica en ser una arquitectura muy dispersa con 160 expertos por capa y 8 activos por token, complementada con una memoria de recuperación basada en n-gramas. El entrenamiento procesó aproximadamente 500.000 filas (más 245.536 repetidas) en ventanas de 1.000 tokens, con semilla 102.

El modelo ha sido validado en el conjunto de evaluación BPB v1.2 (bits por byte) mediante `lm-eval` 0.4.13 y Transformers 4.57.6 en precisión FP32, mostrando mejora monótona en los cinco cortes publicados: el BPB ponderado baja de 1,137 en `ck_010` a 0,934 en `ck_100`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE con gate de memoria entrenado conjuntamente y memoria de recuperación de n-gramas (custom_code, `minigolfo`) |
| Parametros totales | 713.476.370 parámetros aprendidos; 1.721.420.282 elementos en safetensors (incluye tablas y búferes) |
| Parametros activos | 65.595.538 en las dos primeras pasadas; 67.954.834 en la tercera pasada (activa 9 expertos en lugar de 8) |
| Longitud de contexto | 1.000 tokens (ventana de entrenamiento). Memoria de recuperación con firmas de 8 a 32 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint se ofrece en safetensors FP32) |
| Idiomas soportados | ES, CA, GL, EU (castellano, catalan, gallego, euskera) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, con código personalizado (Transformers) |

Detalles adicionales relevantes: 18 capas de ancho 512, 160 expertos por capa con 8 activos por token, índice de continuaciones de hasta 128 candidatas por contexto. Tamaño total del repositorio: 29,8 GB. El corte final tiene dos capas de promediado: una capa de reordenación de 37.440 parámetros ajustada tras congelar la red, y una media de tres pasadas de los mismos pesos en inferencia (pesos 0,5 / 0,25 / 0,25).

## Arquitectura y entrenamiento

La arquitectura es un transformer causal MoE de 18 capas y ancho 512, con 160 expertos por capa y 8 seleccionados por token. Cada capa incluye una compuerta de memoria entrenada conjuntamente, que se complementa con un índice de continuaciones externo construido sobre el propio corpus de entrenamiento. Dicho índice contiene las 112.008.161 observaciones que quedaron fuera de las 128 últimas de cada trigrama y utiliza firmas compactas para contextos de 8 a 25 tokens. Si no hay coincidencia a partir de 8 tokens, se consulta un segundo índice con contextos de 5 a 7 tokens aplicando la misma regla de confianza. Este mecanismo de memoria es de solo lectura y no conserva estado entre llamadas.

El entrenamiento parte de las primeras 500.000 filas, en orden, del dataset `rubenfb23/parametro-golfo-train` (revisión `afaac338...`) y repite las primeras 245.536 filas, lo que da 745.536.000 tokens vistos. Los cinco cortes (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) corresponden a los hitos de 74,2 M, 185,5 M, 371,0 M, 556,6 M y 745,5 M tokens. El corte final combina las dos últimas EMA de la ejecución con pesos 0,8 y 0,2 (idea tomada de los PR #254 y #274 del proyecto Parámetro Golfo), conservando los búferes del 100 %.

Tras congelar la red, se ajusta una capa extra de 37.440 parámetros sobre 3.456 filas consecutivas (de 242.080 a 245.536) con semilla 103, que redistribuye la masa de las 32 candidatas más probables en el último paso. En inferencia se promedian las probabilidades finales de tres pasadas de los mismos pesos: la ruta de 8 expertos pesa 0,5, sustituir el último experto pesa 0,25 y activar 9 expertos pesa 0,25 (idea del PR #306). El cómputo total del entrenamiento se reporta en 298.211.452.237.154.574 FLOPs, más 1,728 PFLOP para el ajuste de la capa posterior. No se reporta RLHF ni DPO: se trata de un modelo de continuación sin alineamiento por preferencias.

## Capacidades

- Predicción del siguiente token en las quatro lenguas (es, ca, gl, eu).
- Generación de texto corto con ventana de 1.000 tokens.
- Recuperación de continuaciones mediante memoria de n-gramas (firmas de 8 a 25 tokens, con respaldo en 5 a 7 tokens).
- Ajuste de probabilidades finales mediante una capa de reordenación entrenada (37.440 parámetros).
- Promediado en inferencia de tres rutas de expertos (8 / 8 / 9 expertos activos) para reducir varianza en las probabilidades.
- No soporta tool calling, function calling ni agentes; no hay modo de razonamiento ni *thinking* explícito.
- No soporta visión ni audio; no es multimodal.
- No está ajustado para instrucciones: no hay formato de chat ni plantilla de conversación.

## Casos de uso

- Investigación en arquitecturas MoE muy dispersas: el modelo sirve como referencia educativa para estudiar el comportamiento de 160 expertos por capa con solo 8 activos, y las ablaciones documentadas entre cortes (EMA, promedio de pasadas, capa de reordenación) permiten aislar el efecto de cada componente.
- Estudio de modelos multilingües peninsulares: útil en trabajos sobre modelado de lenguas minorizadas (catalán, gallego, euskera) con corpus reducidos de ~745 M tokens y métrica BPB.
- *Perplexity* y puntuación de textos en lenguas peninsulares: la métrica BPB desglosada por lengua y corte permite usar el modelo para detectar detección de idioma o anomalías a nivel de byte, comparando la perplejidad de un texto frente a un umbral calibrado.
- Análisis de recuperación n-grama en la práctica: el índice de continuaciones (hasta 128 candidatas por contexto) puede utilizarse en generación aumentada por recuperación de bajo coste sin GPU para la parte de memoria.
- Experimentación reproducible de entrenamiento desde cero: la receta concreta (semilla 102, filas específicas, cómputo FLOPs documentado) permite replicar o extender el experimento en el proyecto Parámetro Golfo.
- Benchmarking de transformers personalizados: útil a mantenedores de librerías para validar la carga con `trust_remote_code=True`, el uso de `AutoModelForCausalLM` y el comportamiento en FP32.
- Docencia y demostraciones de inferencia en una sola GPU: con 713 M parámetros el modelo cabe en una RTX 4070 (se midió 1.617 s para el examen BPB completo en lote 1).

## Benchmarks y rendimiento

El examen BPB v1.2 completo se ejecutó con `lm-eval` 0.4.13, Transformers 4.57.6, FP32 y prefijo 1. El castellano pesa 40 % y catalán, gallego y euskera un 20 % cada uno. Valores medidos por el autor:

| Corte | Tokens | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|---:|
| ck_010 | 74.208.000 | 1.022814 | 1.141322 | 1.192765 | 1.305805 | 1.137104 |
| ck_025 | 185.520.000 | 0.941549 | 1.039772 | 1.093260 | 1.189691 | 1.041164 |
| ck_050 | 371.040.000 | 0.893661 | 0.980976 | 1.034148 | 1.119317 | 0.984353 |
| ck_075 | 556.560.000 | 0.869988 | 0.949195 | 1.002901 | 1.080473 | 0.954509 |
| ck_100 | 745.536.000 | 0.853846 | 0.926605 | 0.980456 | 1.055272 | 0.934005 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de razonamiento o instrucciones en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint en safetensors ocupa 1.721.420.282 elementos en total y el repositorio completo 29,8 GB, lo que sugiere pesos en FP32 (~2,85 GB solo para los 713 M parámetros aprendidos más búferes y tablas). En FP16/BF16 bajaría a ~1,4-2 GB; en 8 bits, ~0,8 GB. No se reportan cuantizaciones publicadas.
- GPU recomendadas: el autor reporta que el examen BPB se ejecutó en una NVIDIA GeForce RTX 4070 en lote 1, en 1.617 segundos para el corte final. La inferencia de continuación requiere tres pasadas de red por ventana, por lo que el coste es aproximadamente 3× el de un modelo transformer equivalente.
- Cabe en GPU de consumo (RTX 4070 y superiores; también en GPUs de 8 GB o menos en BF16).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (cargado con `AutoModelForCausalLM`), `huggingface_hub.snapshot_download` para descarga de un corte con `allow_patterns="ck_100/*"`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI (no disponibles para esta arquitectura con código propio).
- Latencia y throughput: solo se conoce el tiempo del examen BPB (1.617 s en RTX 4070 con lote 1). No se publican tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos por token | Contexto | Idiomas | Licencia |
|---|---:|---:|---:|---|---|
| Iberia Marea Rutas Foco Plus F (cks_100) | 713 M aprendidos / 1,72 B elementos | 65,6 M / 68,0 M en 3 pasadas | 1.000 tokens | es, ca, gl, eu | Apache-2.0 |
| Otros cortes del mismo experimento (cks_010 a cks_075) | 713 M (mismos parámetros, distinto EMA) | Igual | 1.000 tokens | es, ca, gl, eu | Apache-2.0 |
| Alternativas de MoE espanol comparables | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se ha proporcionado información sobre modelos comparables de la misma categoría (transformers MoE espanoles de ~700 M parámetros con soporte de las cuatro lenguas peninsulares). Se señala como no disponible.

## Limitaciones y advertencias

- Modelo de investigación para predicción del siguiente token: no está ajustado para seguir instrucciones ni para chat, por lo que su uso en atención al usuario o asistentes requiere un ajuste posterior.
- Riesgo de reproducción de sesgos, errores y fragmentos del corpus de entrenamiento (dataset `rubenfb23/parametro-golfo-train`); no se han documentado auditorías de sesgo.
- Riesgo de alucinación: es un modelo de lenguaje de 713 M parámetros con 745 M tokens vistos; el autor advierte explícitamente de que puede reproducir errores del corpus.
- Las firmas de memoria para sufijos largos admiten colisiones, lo que puede degradar silenciosamente la calidad de la recuperación.
- La memoria es de solo lectura y no conserva estado entre llamadas; no hay gestión de contexto conversacional.
- El contexto máximo es de 1.000 tokens: no sirve para tareas de contexto largo.
- El uso requiere `trust_remote_code=True` y revisar previamente el módulo de modelado, ya que incluye código personalizado con riesgo de ejecución de código arbitrario.
- Restricciones de licencia: Apache-2.0 cubre el modelo, pero los documentos y el tokenizador pueden tener condiciones propias según el aviso del autor (véanse `LICENSE`, `NOTICE`, `NOTICE-ns5`, `NOTICE-titan5`).
- La evaluación es autorreportada: se publica el menor BPB de las ejecuciones que pasaron los controles locales, pero la verificación por los mantenedores del concurso es independiente y no se confirma en la información disponible.
- Coste de inferencia triplicado: la evaluación del corte final requiere tres pasadas de red por ventana.
- Denominaciones adicionales del mismo modelo en los identificadores (`cks_100` en el texto, `iberia-marea-rutas-foco-plus-f-s102` en el repo); confirmar la revisión exacta (`REVISION`) antes de cargar.

## Enlaces

- Hugging Face: https://huggingface.co/FranJAndreo/iberia-marea-rutas-foco-plus-f-s102
- Parámetro Golfo (repositorio): https://github.com/cervanteslabs/parametro-golfo
- Código fijado del experimento (commit `e5f3c2dc2f3f40cd32a5140dd34be6932bdab7d9`): https://github.com/FranciscoAndreo/parametro-golfo/tree/e5f3c2dc2f3f40cd32a5140dd34be6932bdab7d9/experimentos/iberia_marea_v2
- Dataset de entrenamiento (revisión fijada): https://huggingface.co/datasets/rubenfb23/parametro-golfo-train/tree/afaac338583a34e7437504a26f2bfb12f7424285
- PR #254 (fj-blanco, promedio de EMA): https://github.com/cervanteslabs/parametro-golfo/pull/254
- PR #274 (VictorUceda, promedio de EMA): https://github.com/cervanteslabs/parametro-golfo/pull/274
- PR #302 (Pícaro V7, capa de reordenación): https://github.com/cervanteslabs/parametro-golfo/pull/302
- PR #306 (VictorUceda, promediado de pasadas en inferencia): https://github.com/cervanteslabs/parametro-golfo/pull/306
