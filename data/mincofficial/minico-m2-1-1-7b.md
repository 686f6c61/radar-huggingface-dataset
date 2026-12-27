# Mincofficial/Minico-M2.1-1.7B

## Resumen

Minico M2.1 (1.7B) es un modelo de razonamiento de 1.700 millones de parametros desarrollado por Mincofficial, obtenido mediante ajuste fino (dos adaptadores LoRA fusionados en los pesos) de Minico M2, que a su vez deriva del LFM3-1.7B de Liquid AI. Su tarea principal es el razonamiento de cadena larga con control explicito del esfuerzo computacional: el usuario elige cuanto puede "pensar" el modelo antes de responder (`low`, `medium` o `high`), lo que permite ajustar el equilibrio entre precision y consumo de tokens.

El resultado de esta estrategia es un modelo que reduce el numero de tokens generados por respuesta un 42 % respecto a LFM3-1.7B (5.070 frente a 8.683 en media) manteniendo una puntuacion comparable (72,2 frente a 73,4), y que a 16.000 tokens de limite mejora 7 puntos sobre su modelo base (70,7 frente a 63,8). Con 1,7B de parametros, 3,5 GB de repo y arquitectura LFM3 compatible, es relevante para despliegues de razonamiento en GPU de consumo.

No hay datos publicados sobre longitud de contexto, cuantizaciones soportadas ni composicion del dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (familia Liquid AI); transformer con codigo personalizado (`lfm3`, `custom_code`) |
| Parametros totales | 1.728.801.536 (1,7B) |
| Parametros activos | no aplica (modelo denso, no MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (los experimentos limitan la generacion a 8k/16k/32k tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (`license: other`) |
| Formato de pesos | safetensors |
| Tamano del repo | 3,5 GB |
| Modelo base | Mincofficial/Minico-M2-1.7B (finetune) |
| Fecha de publicacion | 2026-12-24 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura y el tokenizador son los del LFM3-1.7B de Liquid AI; el modelo se ejecuta, por tanto, en los mismos entornos compatibles con LFM3. Minico M2.1 se construyo aplicando dos adaptadores LoRA de pequeno tamano sobre Minico M2, ambos fusionados (merged) en los pesos finales. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion principal es el control de presupuesto de razonamiento: el modelo estima por si mismo el tipo de tarea y para de pensar a los ~6.000 tokens (12.000 en codigo y matematicas dificiles) en `low`/`medium`, y a los ~14.000 tokens (28.000 en codigo y matematicas) en `high`. La plantilla de chat anade una linea de instruccion de esfuerzo, similar a la de M2; segun las pruebas del autor, esa linea por si sola reduce un ~15 % los tokens de LFM3-1.7B sin bajar su puntuacion, por lo que parte de la mejora de eficiencia no proviene del entrenamiento. Los limites son habitos aprendidos, no paradas duras: con 16k de limite, `high` se trunca en un 19,8 % de las respuestas.

## Capacidades

- Generacion de texto y razonamiento de respuesta unica con modo pensamiento (etiquetas think).
- Control del esfuerzo de razonamiento en tres niveles (`low`, `medium`, `high`), con estimacion automatica del tipo de tarea.
- Matematicas y resolucion de problemas de competicion: AIME 2025-2026 (66,7 en `medium`, 70,0 en `high`) y MATH-500 (95,8 en `medium`, 97,5 en `high`).
- Generacion de codigo: HumanEval+ 92,9 y LiveCodeBench 45,1 (`medium`); 92,9 y 51,0 en `high`.
- Conocimiento general y preguntas de nivel avanzado: MMLU-Pro 59,3 (`medium`) y GPQA Diamond 61,6.
- Seguimiento de instrucciones: IFEval 95,5 e IFBench 61,0.
- Soporte multilingue: no disponible (no se documentan idiomas).
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita.
- Capacidades especiales: "thinking mode" con presupuesto de tokens autoimpuesto y corte por esfuerzo.

## Casos de uso

- Razonamiento matemático con latencia acotada: en un servicio de resolucion de problemas se usaria `low` o `medium` con un limite de generacion de 8k-16k tokens. A 8k de presupuesto obtiene 65,2 puntos medios con solo 4.870 tokens por respuesta, frente a 57,4 de LFM3-1.7B en el mismo presupuesto.
- Generacion de codigo y pruebas: con `high` alcanza 92,9 en HumanEval+ y 51,0 en LiveCodeBench, adecuado para asistencia de programacion en local con GPU de consumo. No hay datos de tool calling, por lo que la integracion en pipelines CI/CD requeriria validacion propia.
- Sistemas de chat y soporte con coste por token controlado: el control `low`/`medium` recorta el pensamiento a ~2.650-5.070 tokens por respuesta, reduciendo el coste de GPU y la latencia en conversaciones frecuentes.
- Evaluacion de razonamiento en entornos academicos: la reduccion del 42 % de tokens y el 0,4 % de respuestas truncadas a 32k lo hacen util para experimentos sobre presupuestos de pensamiento en modelos pequenos.
- Inferencia en hardware de consumo: con 1,7B de parametros y pesos safetensors, es candidato a despliegue en Mac (MLX), como hicieron las pruebas del autor, o en GPU RTX consumer mediante entornos compatibles con LFM3.
- Clasificacion y extraccion con respuesta corta: con presupuesto de 1k-2k tokens, `low` obtiene 42,2 y 56,9 puntos medios, por encima de M2 (15,5 y 33,8) y de LFM3-1.7B (13,6 y 28,6), lo que lo hace adecuado cuando las respuestas deben ser breves.
- Integracion en servicios self-hosted con vLLM: las pruebas del autor se ejecutaron en vLLM (nube) y en MLX (Mac), lo que documenta dos caminos de despliegue reales.

## Benchmarks y rendimiento

Prueba de 591 preguntas sobre 8 benchmarks, 2 intentos por pregunta, temperatura 0,6, top_p 0,95. Limite de 32k tokens (16k en IFEval, IFBench, MMLU-Pro y HumanEval+), con una ejecucion adicional a la mitad de esos limites ("16k"). Los valores son porcentajes.

| Benchmark (preguntas) | M2.1 medium | LFM3-1.7B | M2.1 low | M2.1 high | M2 (default) |
|---|---|---|---|---|---|
| AIME 2025-2026 (60) | 66,7 | 68,3 | 52,5 | 70,0 | 73,3 |
| GPQA Diamond (99) | 61,6 | 62,6 | 53,5 | 67,2 | 65,2 |
| HumanEval+ (21) | 92,9 | 92,9 | 95,2 | 92,9 | 97,6 |
| IFBench (50) | 61,0 | 60,0 | 55,0 | 67,0 | 64,0 |
| IFEval (100) | 95,5 | 93,5 | 90,0 | 94,5 | 95,5 |
| LiveCodeBench (51) | 45,1 | 48,0 | 43,1 | 51,0 | 48,0 |
| MATH-500 (60) | 95,8 | 97,5 | 95,8 | 97,5 | 96,7 |
| MMLU-Pro (150) | 59,3 | 64,0 | 59,3 | 61,3 | 63,3 |
| **Media** | **72,2** | **73,4** | **68,1** | **75,2** | **75,5** |
| Tokens por respuesta | 5.070 | 8.683 | 2.653 | 7.935 | 6.931 |
| Respuestas truncadas | 0,4 % | 11,2 % | 0,6 % | 3,2 % | 5,2 % |

Ejecucion con limite de 16k (8k en los cuatro benchmarks cortos):

| Modelo y ajuste | Puntuacion | Tokens por respuesta | Truncadas |
|---|---|---|---|
| M2.1 medium (por defecto) | 70,7 | 4.870 | 4,6 % |
| M2.1 low | 67,8 | 2.544 | 1,2 % |
| M2.1 high | 68,2 | 6.447 | 19,8 % |
| M2 (default) | 69,2 | 5.426 | 18,2 % |
| LFM3-1.7B | 63,8 | 6.369 | 26,6 % |
| MiniCPM5-2B (2,5B) | 67,5 | 6.003 | 24,3 % |

Bajo presupuesto fijo de tokens por respuesta (las respuestas que exceden el presupuesto cuentan como incorrectas):

| Presupuesto | 1k | 2k | 4k | 8k | 16k |
|---|---|---|---|---|---|
| M2.1 medium | 15,9 | 32,5 | 51,7 | 65,2 | 71,7 |
| M2.1 low | 42,2 | 56,9 | 61,8 | 65,6 | 67,9 |
| M2.1 high | 2,9 | 9,5 | 39,0 | 61,1 | 71,9 |
| M2 (default) | 15,5 | 33,8 | 50,4 | 64,5 | 72,1 |
| LFM3-1.7B | 13,6 | 28,6 | 43,8 | 57,4 | 69,1 |
| MiniCPM5-2B | 26,1 | 36,2 | 48,4 | 60,3 | 68,8 |

Comparacion con otros modelos pequenos (mismas 591 preguntas; M2.1, M2, M2 Flash y LFM3 con 2 intentos, el resto con 1):

| Modelo (tamano real) | Media | Media en 16k/8k | Tokens por respuesta | Truncadas |
|---|---|---|---|---|
| M2.1 medium (1,7B) | 72,2 | 70,7 | 5.070 | 0,4 % |
| Minico M2 (1,7B) | 75,5 | 69,2 | 6.931 | 5,2 % |
| MiniCPM5-2B (2,5B), thinking | 75,8 | 67,5 | 8.705 | 12,5 % |
| LFM3-1.7B | 73,4 | 63,8 | 8.683 | 11,2 % |
| Minico M2 Flash (594 MB) | 64,8 | 60,0 | 7.637 | 9,0 % |
| Qwen3.5-2B (2,3B), thinking | 43,6 | 31,4 | 16.675 | 38,0 % |
| Qwen3.5-2B (2,3B), sin pensar | 41,7 | 41,4 | 4.872 | 0,9 % |
| Minico M1 1105 (0,35B) | 21,4 | 21,2 | 973 | 1,7 % |

Nota metodologica del autor: M2.1 y M2 se ejecutaron en la misma GPU en la nube (vLLM); LFM3-1.7B y el resto, en un Mac (MLX); la correccion se repitio en un Mac en reposo. Las diferencias medias no son concluyentes: frente a LFM3-1.7B, -1,1 (IC 95 %: -3,5 a +1,2); frente a M2, -3,2 (IC 95 %: -5,3 a -1,2); frente a MiniCPM5-2B, -3,5 (IC 95 %: -6,5 a -0,6). Los tokens de MiniCPM5, Qwen y M2 Flash se contabilizan con sus propios tokenizadores y no son comparables con exactitud.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 1,728.801.536 parametros en safetensors (3,5 GB de repo) y pesos en punto flotante de 16 bits, se requiere aproximadamente 3,5 GB para los pesos mas el KV cache y el espacio de activaciones, segun la cuantizacion y el limite de generacion.
- GPU recomendadas: no disponibles. El autor ejecuto M2.1 en una GPU de nube con vLLM y LFM3-1.7B en un Mac con MLX.
- Compatibilidad con GPU de consumo: previsiblemente si, al ser un modelo de 1,7B, pero no se aportan mediciones.
- Opciones de despliegue: vLLM (usado por el autor), MLX (usado por el autor para modelos comparables), y cualquier entorno compatible con la arquitectura LFM3-1.7B y tokenizador LFM3. No se confirman llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Si se documenta el coste en tokens por respuesta: 2.653 (`low`), 5.070 (`medium`) y 7.935 (`high`), lo que condiciona la latencia.
- Contexto de generacion: `high` necesita un limite de generacion de aproximadamente 32k tokens; con 16k se trunca el 19,8 % de las respuestas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media (32k) | Media (16k/8k) | Tokens/resp. | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Minico M2.1 medium | 1,7B | no disponible | 72,2 | 70,7 | 5.070 | lfm1.0 | Hub (Mincofficial) |
| Minico M2 | 1,7B | no disponible | 75,5 | 69,2 | 6.931 | lfm1.0 | Hub (Mincofficial) |
| LFM3-1.7B (Liquid AI) | 1,7B | no disponible | 73,4 | 63,8 | 8.683 | no disponible | Hub |
| MiniCPM5-2B | 2,5B | no disponible | 75,8 | 67,5 | 8.705 | no disponible | no disponible |
| Qwen3.5-2B (thinking) | 2,3B | no disponible | 43,6 | 31,4 | 16.675 | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Los idiomas soportados no se especifican, lo que impide garantizar un comportamiento adecuado en castellano.
- Riesgo de alucinacion: no se publica analisis especifico; MMLU-Pro 59,3 indica capacidad de conocimiento general limitada propia de un modelo de 1,7B.
- Rendimiento inferior a Minico M2 y MiniCPM5-2B en respuesta sin limite estricto: -3,2 y -3,5 puntos medios en la ejecucion a 32k.
- El ajuste `high` exige ~32k tokens de generacion; a 16k se trunca el 19,8 % de las respuestas y cae a 68,2 puntos.
- Parte de la reduccion del 42 % de tokens proviene de la linea de instruccion de esfuerzo en la plantilla, no solo del entrenamiento.
- Las muestras por benchmark son pequenas (21 preguntas en HumanEval+, 60 en AIME y MATH-500); los intervalos de confianza de las diferencias incluyen el cero.
- Los batches de comparacion no se ejecutaron en el mismo hardware: M2.1/M2 en GPU vLLM y LFM3 en Mac MLX.
- Licencia `lfm1.0` (`license: other`): se deben consultar las condiciones para uso comercial antes de desplegar.
- Codigo personalizado (`custom_code`): la carga requiere confiar en el codigo remoto del repositorio o revisarlo.
- Descargas: 0 y 1 like en el Hub; modelo recien publicado sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B
- Modelo base: https://huggingface.co/Mincofficial/Minico-M2-1.7B
- Licencia: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B/blob/main/LICENSE
- LFM3-1.7B de Liquid AI: no disponible (enlace no incluido en la informacion)
- Paper, blog o demo: no disponibles en la informacion proporcionada.
