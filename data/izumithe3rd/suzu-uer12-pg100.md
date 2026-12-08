# IzumiThe3rd/Suzu-UER12-PG100

## Resumen

Suzu-UER12-PG100 es un modelo de lenguaje de tipo GPT-2 de 12 capas y 768 dimensiones (aproximadamente 89,8 millones de parametros) desarrollado por IzumiThe3rd. No es un modelo conversacional ni de proposito general: es un reranker especializado en ordenar candidatos de entrada para metodos de entrada (IME) en chino, concretamente para el sistema Rime y su integracion en la aplicacion Suzu. Dado un contexto previo de hasta 30 caracteres y un conjunto de candidatos asociados a una misma codificacion pinyin, el modelo asigna una puntuacion (suma de log-probabilidades de cada caracter) que permite reordenar las sugerencias del IME.

El modelo parte del checkpoint chino de UER (`uer/gpt2-chinese-cluecorpussmall`, commit `c2c0249`) y aplica un pipeline de dos fases: primero reduce el vocabulario original de 21.128 tokens BERT a 5.142 caracteres y realiza un continued pretraining sobre texto oral de foros (MNBVC: Beida Treehole, Tianya, Zhihu), y despues un fine-tuning de 100 pasos con la perdida de ranking sobre candidatos. El resultado es un modelo que, en tareas de desambiguacion de pinyin de dos letras, supera a su predecesor de 6 capas y al propio modelo profesor destilado Qwen3.5-4B-Base en la mayoria de los cortes evaluados.

Su relevancia es acotada pero concreta: demuestra que un modelo de menos de 100M de parametros, cuantizado a Q8_0 (98,2 MB), puede mejorar la precision de un IME en produccion en moviles de gama alta (Snapdragon 8 Gen 1 o superior con soporte i8mm) y en escritorio, con latencias P50 de 12,6 a 18,6 ms en Android y de 16,2 ms en macOS. No es un modelo para generacion de texto libre, razonamiento ni codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), 12 capas, 768 dimensiones |
| Parametros totales | 89.791.488 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 caracteres de contexto previo + candidato (ventana de entrenamiento de 32 a 64 caracteres) |
| Tipos de cuantizacion | Q8_0 (unico publicado; fichero de 98,2 MB) |
| Idiomas soportados | zh (chino) |
| Licencia | no disponible |
| Formato de pesos | GGUF (`suzu-uer12-pg100.q8_0.gguf`) + vocabulario en texto plano (`suzu-uer12-pg100.q8_0.gguf.vocab.txt`) |
| Vocabulario | 5.142 caracteres (0 padding, 1 desconocido, 2 inicio de secuencia) |
| Modelo base | uer/gpt2-chinese-cluecorpussmall (commit c2c0249) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo GPT-2 de 12 capas y 768 dimensiones ocultas, con vocabulario a nivel de caracter de 5.142 entradas. El checkpoint de partida es UER GPT-2 chino de 12 capas; el autor recorta el vocabulario BERT original de 21.128 tokens a la interseccion con el conjunto de caracteres de Suzu-2.x (5.142) y reordena las embeddings segun el nuevo indice. El modelo no usa tokenizador de llama.cpp: la aplicacion debe mapear caracteres a identificadores con el fichero `vocab.txt` (una linea por caracter, el numero de linea es el ID).

El continued pretraining se realizo sobre 1,86 millones de caracteres organizados en 6,926 millones de ventanas de 32 a 64 caracteres, extraidas de MNBVC (dos shards de Beida Treehole, uno de Tianya, uno de Zhihu) tras limpieza de citas, cabeceras de post, menciones `@`, enlaces y marcadores de imagen, y tras deduplicacion contra el conjunto de evaluacion con ventana de 12 caracteres. Se entrenaron 40.000 pasos con batches de 64 ventanas, learning rate 3e-5 con warmup de 500 pasos y decaimiento coseno hasta el 10%, leyendo aproximadamente 68,8 millones de caracteres en total (orden secuencial sin repeticion). Solo se uso perdida de lenguaje.

El fine-tuning consistio en 100 pasos (nombre PG100: pretraining + 100 pasos de ajuste con el vocabulario original) sobre 75.000 problemas: 60.000 orales de MNBVC y 15.000 de las tareas de pinyin abreviado de Suzu-2.4. Los candidatos son la respuesta correcta mas las palabras de mayor peso del diccionario Baishuang con la misma codificacion, mas palabras aleatorias. La perdida es entropia cruzada a nivel de candidato con la palabra original como etiqueta, mas una perdida de lenguaje sobre "contexto + respuesta" con peso 0,5. Optimizador AdamW, learning rate 3e-5 con warmup de 200 pasos y decaimiento coseno a 6.000 pasos, batch de 16 problemas, evaluacion cada 100 pasos sobre el conjunto devclean2 (2.400 preguntas de dos letras de un shard distinto de Tsinghua Treehole) y seleccion del paso 100. El autor documento experimentos de control: solo continued pretraining alcanza 63,3% en devclean, el fine-tuning anade 0,4 puntos (intervalo que incluye 0), la destilacion desde Qwen3.5-4B-Base tras pretraining baja 2,0 puntos (61,4%), y sin pretraining y con destilacion directa se obtiene 61,5%.

## Capacidades

- Puntuacion y reordenacion de candidatos de IME chino dado un contexto previo de hasta 30 caracteres y un conjunto de candidatos bajo la misma codificacion pinyin.
- Generacion de candidatos de pinyin abreviado (dos letras) y busqueda de frase completa en el IME.
- Desambiguacion de homofonos en chino a nivel de caracter y de palabra.
- Soporte de contexto corto (hasta 30 caracteres) optimizado para latencia de tecleo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta vision, audio ni otras modalidades.
- No es un modelo de chat ni de generacion libre de texto: su salida es una puntuacion de ranking, no texto generado.
- Capacidad multilingue limitada al chino (vocabulario de 5.142 caracteres chinos).

## Casos de uso

- Reordenacion de candidatos en Rime: el modelo puntua los candidatos generados por el motor Rime bajo una codificacion pinyin y reordena la lista antes de mostrarla, mejorando la tasa de acierto en el primer candidato de 53,9% (PG200) a 56,0% en el conjunto de validacion de 1.196 preguntas.
- Generacion de candidatos de pinyin abreviado: dado el contexto y la codificacion de dos letras, el modelo puntua los candidatos del diccionario y permite ofrecer opciones relevantes sin escribir el pinyin completo.
- Busqueda de frase completa en el IME: en la evaluacion de frases largas de chat (203 preguntas) el modelo alcanza 80,8% de acierto en v1.2.0, y en frases largas dificiles (593 preguntas) 56,7%, con la reutilizacion de grafo de palabras y batches dinamicos 6/4 bajo un presupuesto de 80 ms por tecla.
- Integracion en IME de escritorio en macOS: con Apple M1 Pro, el modelo puntua en 16,2 ms P50 y 35,4 ms P99 para pinyin abreviado, y en 5,7 ms P50 (sin IA) hasta el corte de frase larga, lo que permite reordenar en tiempo real sin bloquear el hilo de entrada.
- Integracion en IME de movil de gama alta: en ASUS Zenfone 10 (Snapdragon 8 Gen 2, variante i8mm) el modelo ocupa aproximadamente 293 MB residentes y puntua en 12,6 ms P50 (solo puntuacion) y 18,6 ms P50 con contexto frio de 30 caracteres, con P99 de 24,7 ms en el peor caso de contexto frio.
- Filtrado y desambiguacion en pipelines de transcripcion o correccion de texto chino: el modelo puede puntuar alternativas de caracteres homofonos en un contexto corto, util para postprocesado de ASR o de OCR en chino.
- Evaluacion comparativa de modelos de ranking para IME: el autor publica conjuntos de evaluacion (devclean, evalv2x, Neutral) y resultados por subconjunto (Tsinghua Treehole, Tianya, Zhihu, contexto corto y largo) que permiten reproducir y comparar variantes del modelo.

## Benchmarks y rendimiento

Resultados en PyTorch a precision completa sobre devclean (2.400 preguntas de dos letras, 48 candidatos por pregunta):

| Grupo | Suzu-UER6-KD500 | Suzu-UER6-PG200 | Suzu-UER12-PG100 | Profesor Qwen3.5-4B-Base |
|---|---:|---:|---:|---:|
| Todo (2400) | 59,5% | 61,9% | 63,7% | 60,0% |
| Tsinghua Treehole | 61,9% | 67,0% | 69,4% | 62,2% |
| Tianya | 56,4% | 57,1% | 59,8% | 56,5% |
| Zhihu | 60,4% | 61,6% | 62,0% | 61,1% |
| Contexto 2-3 caracteres | 50,7% | 54,5% | 56,7% | 43,7% |
| Contexto 10+ caracteres | 65,7% | 67,8% | 69,8% | 73,8% |

Intervalos de confianza al 95% por bootstrap a nivel de pregunta (comparacion pareada): frente a Suzu-UER6-PG200, +1,8 puntos (+0,6 a +3,0); frente a Suzu-UER6-KD500, +4,2 (+2,8 a +5,7); frente al profesor, +3,8 (+2,1 a +5,5), aunque con contexto de 10+ caracteres el modelo queda 4,0 puntos por debajo del profesor (-7,0 a -1,0).

Tras cuantizacion Q8_0 y en el nucleo de inferencia (hasta 48 candidatos por pregunta): devclean 62,96%, evalv2x (1.600 preguntas) 62,19%. En las mismas condiciones, Suzu-UER6-PG200 obtiene 61,21% y 58,31%.

Prueba de entrada real en Suzu for macOS (M1 Pro), 1.196 preguntas de dos letras, grupos de 10 candidatos, comparacion pareada por pregunta (sin modelo, el primer candidato acierta el 28,5%):

| Modelo | v1.1.0 primer candidato | v1.2.0 primer candidato | Cambios de posicion | De ellos, erroneos |
|---|---:|---:|---:|---:|
| Suzu-UER6-KD500 | 49,9% | 49,8% | 426 | 3 |
| Suzu-UER6-PG200 | 53,9% | 53,9% | 540 | 7 |
| Suzu-UER12-PG100 | 56,0% | 56,0% | 563 | 8 |

Frases largas (Neutral benchmark, entrada tecla a tecla en pinyin completo):

| Conjunto | Modelo | Sin IA | v1.1.0 | v1.2.0 | Variacion |
|---|---|---:|---:|---:|---:|
| Chat (v4) | Suzu-UER6-PG200 | 61,1% | 83,7% | 82,3% | -1,4 pp |
| Chat (v4) | Suzu-UER12-PG100 | 61,1% | 75,9% | 80,8% | +4,9 pp |
| Dificil (v5, muestreo) | Suzu-UER6-PG200 | 27,7% | 61,6% | 61,9% | +0,3 pp |
| Dificil (v5, muestreo) | Suzu-UER12-PG100 | 27,7% | 53,8% | 56,7% | +2,9 pp |

Regresion de pinyin completo (1.293 preguntas homofonas, hasta 5 candidatos con la respuesta, ordenados solo por puntuacion del modelo, comparacion pareada):

| Grupo | Suzu-2.4 | Suzu-UER6-PG200 | Suzu-UER12-PG100 | Diferencia vs Suzu-2.4 |
|---|---:|---:|---:|---|
| Todo | 92,73% | 93,43% | 93,50% | +0,77 (-0,77 a +2,32) |
| Un caracter (74) | 81,08% | 87,84% | 86,49% | +5,41 (-2,70 a +13,51) |
| Multi-caracter | 93,44% | 93,77% | 93,93% | +0,49 (-1,15 a +2,05) |

Latencia en Android (ASUS Zenfone 10, Snapdragon 8 Gen 2, variante i8mm, pantalla encendida, grupos de 10 candidatos, v1.2.0 con 4 hilos automaticos y 3 para lotes pequenos; memoria residente aproximada de 293 MB):

| Metrica | v1.1.0 | v1.2.0 | Reduccion |
|---|---:|---:|---:|
| Contexto frio (30 caracteres) P50 | 28,0 ms | 18,6 ms | -34% |
| Contexto frio (30 caracteres) P99 | 34,9 ms | 24,7 ms | -29% |
| Puntuacion con cache + generacion P50 | 26,4 ms | 16,6 ms | -37% |
| Puntuacion con cache + generacion P99 | 33,8 ms | 20,9 ms | -38% |
| Solo puntuacion P50 | 18,7 ms | 12,6 ms | -33% |
| Solo puntuacion P99 | 23,4 ms | 17,0 ms | -27% |
| Primera tecla tras 1,5 s inactivo P50 | 26,1 ms | 16,6 ms | -36% |
| Primera tecla tras 1,5 s inactivo P99 | 30,9 ms | 20,6 ms | -33% |
| Entrada continua 60 s P50 | 34,1 ms | 21,9 ms | -36% |
| Entrada continua 60 s P99 | 42,8 ms | 29,5 ms | -31% |

Latencia en macOS (Apple M1 Pro, Suzu for macOS, v1.2.0 con batches dinamicos 6/4, tiempo en el hilo del IME al procesar la ultima tecla):

| Configuracion | v1.1.0 P50 | v1.2.0 P50 | v1.1.0 P99 | v1.2.0 P99 |
|---|---:|---:|---:|---:|
| Sin IA (pinyin abreviado) | 5,4 ms | 4,7 ms | 21,0 ms | 10,7 ms |
| PG200 (pinyin abreviado) | 15,9 ms | 12,3 ms | 38,0 ms | 24,2 ms |
| PG100 (pinyin abreviado) | 22,1 ms | 16,2 ms | 46,7 ms | 35,4 ms |

## Requisitos de hardware

- VRAM/ memoria: el fichero Q8_0 ocupa 98,2 MB; el modelo residente en Android consume aproximadamente 293 MB (frente a 158 MB del PG200 de 6 capas). Cabe holgadamente en cualquier GPU consumer y en moviles de gama alta.
- GPU recomendadas: no requiere GPU dedicada; esta disenado para CPU. En escritorio funciona en Apple M1 Pro y superiores. En movil requiere soporte de instrucciones i8mm, disponible en Snapdragon 8 Gen 1 y posteriores (y equivalentes de otros fabricantes con dicha extension).
- GPU consumer: si, cualquier GPU con al menos 1 GB de VRAM libre; el cuello de botella es la latencia por tecla, no la memoria.
- Opciones de despliegue: el autor integra el modelo en la aplicacion Suzu (macOS y Android) mediante un nucleo de inferencia propio basado en llama.cpp con grafo de palabras y batches dinamicos. El formato GGUF Q8_0 es compatible con llama.cpp, aunque el autor advierte que la aplicacion debe mapear caracteres a IDs con el `vocab.txt` y no usar el tokenizador de llama.cpp. No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: en Android (Snapdragon 8 Gen 2) P50 de 12,6 ms para solo puntuacion y 18,6 ms con contexto frio de 30 caracteres; P99 de 24,7 ms en el peor caso. En macOS (M1 Pro) P50 de 16,2 ms y P99 de 35,4 ms para pinyin abreviado. Bajo un presupuesto de 80 ms por tecla, el modelo procesa grupos de 10 candidatos con reutilizacion de grafo y batches 6/4.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | Preprecision devclean (Q8_0) | Memoria residente Android | Licencia | Disponibilidad |
|---|---|---:|---|---:|---:|---|---|
| Suzu-UER12-PG100 | 89,8 M | 12 | 30 caracteres | 62,96% | ~293 MB | no disponible | Hugging Face (GGUF Q8_0) |
| Suzu-UER6-PG200 | no disponible | 6 | 30 caracteres | 61,21% | ~158 MB | no disponible | Hugging Face |
| Suzu-UER6-KD500 | no disponible | 6 | 30 caracteres | no disponible (59,5% en PyTorch) | no disponible | no disponible | Hugging Face |
| Qwen3.5-4B-Base (profesor) | 4.000 M (aprox.) | no disponible | no disponible | 60,0% (PyTorch) | no aplica | no disponible | Hugging Face |

El modelo de 12 capas es mas preciso que el de 6 capas en la tarea de dos letras (+1,8 puntos) a costa de aproximadamente 1,7 veces mas tiempo por puntuacion y casi el doble de memoria residente. Frente al profesor Qwen3.5-4B-Base, el modelo pequeno gana en el global (+3,8 puntos) pero pierde con contexto largo (4,0 puntos por debajo con 10+ caracteres). Para frases largas en tiempo real, el autor recomienda el PG200 de 6 capas por su menor latencia.

## Limitaciones y advertencias

- No es un modelo de proposito general: no genera texto, no responde preguntas, no razona ni escribe codigo. Su unica salida valida es una puntuacion de ranking sobre candidatos.
- El contexto maximo es de 30 caracteres previos; no maneja documentos largos ni conversaciones multi-turno.
- Vocabulario limitado a 5.142 caracteres chinos; cualquier caracter fuera del vocabulario invalida el candidato que lo contenga.
- Solo chino; no soporta otros idiomas ni mezcla de codigos de forma nativa.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido. Es un caveat critico para produccion.
- El modelo se entreno sobre texto oral de foros (Beida Treehole, Tianya, Zhihu), por lo que puede heredar sesgos, vocabulario coloquial y ruido de esos corpus; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto libre), pero si puede producir rankings incorrectos en contextos ambiguos, especialmente con contexto muy corto (2-3 caracteres: 56,7% de acierto).
- La latencia depende de la extension i8mm en movil; en dispositivos sin ella el rendimiento puede degradarse significativamente y no se documentan cifras para esos casos.
- El modelo no usa el tokenizador estandar de llama.cpp; una integracion incorrecta del mapeo de caracteres a IDs producira resultados invalidos.
- El autor advierte que la version de 12 capas consume aproximadamente el doble de memoria que la de 6 capas en Android, lo que puede ser problematico en dispositivos con poca RAM o en segundo plano.
- El checkpoint base UER GPT-2 chino tiene su propia licencia, no declarada en esta ficha, que puede imponer restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IzumiThe3rd/Suzu-UER12-PG100
- Modelo base: https://huggingface.co/uer/gpt2-chinese-cluecorpussmall
- Modelo hermano de 6 capas: https://huggingface.co/IzumiThe3rd/Suzu-UER6-PG200
- Conjunto de evaluacion Neutral: https://github.com/dd1000001000/zhiyi_models/tree/e12053fe/benchmarks
- Dataset MNBVC: https://huggingface.co/datasets/liwu/MNBVC
