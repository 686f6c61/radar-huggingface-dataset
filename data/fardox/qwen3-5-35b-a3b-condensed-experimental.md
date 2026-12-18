# FardoX/Qwen3.5-35B-A3B-condensed-experimental

## Resumen

FardoX/Qwen3.5-35B-A3B-condensed-experimental es un artefacto de investigacion experimental derivado de Qwen/Qwen3.5-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B). El autor, FardoX, publica dos mascaras de poda del 50% de las neuronas enrutadas de las capas FFN de los expertos, junto con un script (`gguf_zero.py`) para parchear in situ un GGUF en BF16. No se publica ningun modelo listo para usar: solo las mascaras y el script.

El objetivo del estudio es comprobar si un MoE podado al 50% puede compensar la perdida de pesos apoyandose en herramientas externas (busqueda web y Python). La mascara recomendada, `mask_mixed50.npz` (Cmista), calibrada con una mezcla 50/50 de trayectorias de TriviaQA con busqueda y de Hendrycks MATH con Python, recupera el rendimiento en MATH (0,910 con Python y 0,950 sin Python, frente a 0,930 del modelo completo) y mantiene HotpotQA con busqueda cerca del modelo base (0,635 frente a 0,682 F1). Sin embargo, ninguna de las dos mascaras supero la puerta preregistrada de publicacion de GGUF, por lo que el artefacto debe considerarse estrictamente material de investigacion y no un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con experto compartido y enrutamiento top-8; 40 capas |
| Parametros totales | 35.000 millones (modelo base Qwen3.5-35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (el script de parcheo opera sobre GGUF BF16); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Mascaras en `.npz` (NumPy) y script de parcheo para GGUF; no se publican pesos completos |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas, 256 expertos enrutados por capa y un experto compartido. Cada capa contiene 131.072 neuronas enrutadas en las FFN de los expertos; la poda mantiene las 65.536 neuronas con mayor energia por capa (2.621.440 neuronas conservadas en total), poniendo a cero las columnas correspondientes de `ffn_down_exps`. La atencion, el experto compartido, el router y los pesos de enrutamiento top-8 (sin renormar) no se modifican. La seleccion es por capa completa y no por experto, de modo que algunos expertos quedan completamente vaciados (de media 50,90 de 256 expertos por capa, aproximadamente el 19,9%; minimo 1, maximo 72) pero siguen siendo enrutables y reciben su peso original, contribuyendo cero a la salida de la capa.

Los tensores FFN de expertos enrutados representan unos 64,5 GB de los 69,4 GB del GGUF BF16 (aproximadamente el 93%), por lo que anular el 50% de las neuronas enrutadas desactiva una estimacion aritmetica del 46% de los parametros totales (no medido directamente). La mascara `Cmista` se calibro con 200 trayectorias de TriviaQA con busqueda y 200 de Hendrycks MATH con Python; la mascara legacy `C50` se calibro solo con las 200 trayectorias de TriviaQA. El solapamiento Jaccard global entre ambas mascaras es de 0,698 (por capa, entre 0,619 y 0,876), lo que implica que el 82,2% de las neuronas conservadas son compartidas y el 17,8% se intercambiaron. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en el modelo base; el artefacto podado conserva capacidad de razonamiento matematico cuando se calibra con trayectorias de MATH (Cmista).
- Razonamiento matematico con y sin Python: 0,910 y 0,950 en MATH (`math_verify`, N=100) con Cmista, frente a 0,930 del modelo completo.
- Respuesta a preguntas con busqueda local (HotpotQA): 0,635 F1 y 0,500 EM con Cmista, frente a 0,682 F1 y 0,535 EM del modelo completo.
- Uso de herramientas externas (busqueda web, interprete de Python) como mecanismo de compensacion de la poda.
- Enrutamiento top-8 con experto compartido heredado del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision, audio o modo de pensamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre poda de MoE: el artefacto permite reproducir el estudio de si un MoE podado al 50% puede mantener rendimiento apoyandose en herramientas, aplicando las mascaras `.npz` sobre el GGUF BF16 del modelo base con `gguf_zero.py`.
- Evaluacion de calibracion de mascaras de poda: comparar `Cmista` (calibracion mixta TriviaQA + MATH) frente a `C50` (solo TriviaQA) para estudiar como la composicion del conjunto de calibracion afecta a tareas de razonamiento frente a tareas factuales.
- Analisis de la relacion entre poda y bucles de repeticion: el artefacto documenta un aumento de bucles de repeticion en HotpotQA (10,5% con Cmista y 9,5% con C50 frente a 6,0% del modelo completo), util para estudiar degradacion de coherencia en modelos podados.
- Estudio de compensacion con herramientas: medir la brecha entre rendimiento con y sin herramientas (por ejemplo, MATH con Python 0,910 frente a sin Python 0,950 en Cmista) para disenar estrategias de aumento con herramientas en modelos comprimidos.
- Reproducibilidad de puertas preregistradas: el repositorio incluye hashes SHA-256 de los ficheros `PREREGISTRO.txt` de ambas fases, lo que permite auditar el cumplimiento de los criterios de publicacion fallidos.
- Analisis de solapamiento de mascaras: el valor Jaccard de 0,698 entre mascaras permite estudiar la estabilidad de la seleccion de neuronas conservadas entre distintos conjuntos de calibracion.
- Docencia y formacion en compresion de modelos: como caso practico de poda estructurada en MoE con evaluacion estadistica pareada (intervalos de confianza, test de McNemar).

## Benchmarks y rendimiento

Resultados medidos en BF16, decodificacion greedy, con llama.cpp, emparejados contra el modelo 35B sin podar:

| Tarea (metrica, N) | Brazo | Puntuacion | Ratio R [IC 95%] | Delta vs. completo [IC 95%] | McNemar p |
|---|---|---|---|---|---|
| MATH con Python (`math_verify`, N=100) | completo | 0,930 | 1,000 | n/a | n/a |
| MATH con Python (`math_verify`, N=100) | C50 (solo TriviaQA) | 0,190 | 0,204 [0,124; 0,289] | -0,740 [-0,830; -0,650] | < 1e-15 |
| MATH con Python (`math_verify`, N=100) | Cmista (mixta) | 0,910 | 0,978 [0,914; 1,045] | -0,020 [-0,080; +0,040] | 0,754 |
| MATH sin Python (`math_verify`, N=100) | completo | 0,930 | 1,000 | n/a | n/a |
| MATH sin Python (`math_verify`, N=100) | C50 (solo TriviaQA) | 0,280 | 0,301 [0,209; 0,394] | -0,650 [-0,740; -0,560] | < 1e-15 |
| MATH sin Python (`math_verify`, N=100) | Cmista (mixta) | 0,950 | 1,022 [0,969; 1,078] | +0,020 [-0,030; +0,070] | 0,688 |
| HotpotQA con busqueda local (F1, N=200) | completo | 0,682 | 1,000 | n/a | n/a |
| HotpotQA con busqueda local (F1, N=200) | C50 (solo TriviaQA) | 0,661 | 0,969 [0,910; 1,030] | -0,021 [-0,063; +0,020] | n/a (F1) |
| HotpotQA con busqueda local (F1, N=200) | Cmista (mixta) | 0,635 | 0,930 [0,869; 0,991] | -0,048 [-0,091; -0,006] | n/a (F1) |
| HotpotQA con busqueda local (EM, N=200) | completo | 0,535 | 1,000 | n/a | n/a |
| HotpotQA con busqueda local (EM, N=200) | C50 (solo TriviaQA) | 0,535 | 1,000 [0,920; 1,086] | 0,000 [-0,045; +0,045] | 1,0 |
| HotpotQA con busqueda local (EM, N=200) | Cmista (mixta) | 0,500 | 0,935 [0,858; 1,011] | -0,035 [-0,080; +0,005] | 0,167 |
| TriviaQA 0..99 sin herramientas (lm-eval EM, N=100) | completo | 0,560 | 1,000 | n/a | n/a |

La tabla de TriviaQA sin herramientas queda incompleta en la informacion proporcionada (solo se incluye la fila del modelo completo). El modelo card tambien reporta una caida fuerte en recuerdo factual sin herramientas (`R_factual = 0,571`) y un aumento de bucles de repeticion en HotpotQA hasta el 10,5% con Cmista (21 de 200) y el 9,5% con C50 (19 de 200), frente al 6,0% (12 de 200) del modelo completo. Ninguna mascara supero la puerta preregistrada de publicacion de GGUF (F1 de HotpotQA >= 0,85 y tasa de bucles <= 5%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el artefacto (no se publican pesos podados); el modelo base en BF16 ocupa aproximadamente 69,4 GB en formato GGUF.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo base en BF16 requiere del orden de 70 GB de memoria, lo que exige GPUs de centro de datos como A100 80 GB o H100 80 GB, o bien cuantizacion para GPUs de consumo.
- Cabe en GPU de consumo: no disponible; el modelo base en BF16 no cabe en GPUs de consumo de 24 GB sin cuantizacion.
- Opciones de despliegue: llama.cpp (formato GGUF BF16, usado en las mediciones del autor); vLLM, TGI, Ollama y otras no estan mencionadas en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FardoX/Qwen3.5-35B-A3B-condensed-experimental | 35B / ~3B (base) | no disponible | MATH 0,910 con Python (Cmista); HotpotQA F1 0,635 | Apache 2.0 | Solo mascaras `.npz` y script; sin GGUF publicado |
| Qwen/Qwen3.5-35B-A3B (modelo base) | 35B / ~3B | no disponible | MATH 0,930 con Python; HotpotQA F1 0,682 | Apache 2.0 | Pesos completos en Hugging Face |
| Mascara C50 (legacy, mismo repo) | 35B / ~3B (base) | no disponible | MATH 0,190 con Python (colapso); HotpotQA F1 0,661 | Apache 2.0 | Mascara `.npz` en el mismo repositorio |

No se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo listo para usar: el repositorio solo contiene mascaras de poda y un script de parcheo; no se publica ningun GGUF podado.
- Ninguna mascara supero la puerta preregistrada de publicacion: Cmista fallo el techo de tasa de bucles (10,5% frente al maximo del 5%) y el limite inferior de su IC 95% para el ratio F1 de HotpotQA (0,869) queda por debajo del umbral de 0,88.
- Caida fuerte en recuerdo factual sin herramientas: `R_factual = 0,571`.
- Aumento de bucles de repeticion en HotpotQA: 10,5% con Cmista y 9,5% con C50 frente al 6,0% del modelo completo.
- La mascara C50 provoca el colapso del razonamiento matematico: 0,190 en MATH con Python y 0,280 sin Python, frente a 0,930 del modelo completo.
- La poda es por capa completa y no por experto: algunos expertos quedan completamente vaciados pero siguen siendo enrutables, lo que anade ruido de enrutamiento sin contribucion a la salida.
- La estimacion de que se desactiva el 46% de los parametros totales es aritmetica y no medida.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; la caida de recuerdo factual sin herramientas sugiere mayor riesgo en tareas factuales.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales conocidas, pero el artefacto es experimental y no apto para produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FardoX/Qwen3.5-35B-A3B-condensed-experimental
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
