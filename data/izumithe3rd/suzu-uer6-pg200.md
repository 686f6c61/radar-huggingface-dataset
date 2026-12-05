# IzumiThe3rd/Suzu-UER6-PG200

## Resumen

Suzu-UER6-PG200 es un modelo de lenguaje de pequeno tamano (47,26 millones de parametros) desarrollado por IzumiThe3rd, especializado en una tarea muy concreta: la reordenacion de candidatos y la busqueda de frases completas en motores de entrada de pinyin para chino simplificado. No es un modelo de proposito general ni genera texto abierto; recibe un contexto previo y un conjunto de candidatos bajo una misma codificacion pinyin y devuelve una puntuacion que permite reordenarlos. Se integra en motores de entrada como Rime a traves del proyecto suzu-ime.

El modelo parte del GPT-2 chino de 6 capas de UER (uer/gpt2-distil-chinese-cluecorpussmall) y aplica un proceso en dos fases: primero reduce el vocabulario a 5142 caracteres y continua el preentrenamiento sobre texto coloquial de foros (MNBVC: arbol de Pekin, Tianya, Zhihu), y despues realiza un ajuste fino de 200 pasos con la tarea de ranking de candidatos. El nombre PG200 refleja ese esquema ("preentrenamiento P, ajuste con palabras originales G, 200 pasos").

Su relevancia practica radica en que esta pensado como modelo por defecto para dispositivos Android sin soporte i8mm: con un archivo GGUF Q8_0 de solo 52,8 MB y unos 159 MB de memoria residente, ofrece latencias P50 de 11 a 21 ms en un Snapdragon 8 Gen 2, lo que permite ejecutar busqueda de frases completas dentro del presupuesto de computo en tiempo real de un teclado movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder), 6 capas, 768 dimensiones |
| Parametros totales | 47.264.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 30 caracteres de contexto previo mas el candidato |
| Tipos de cuantizacion | Q8_0 (unico publicado) |
| Idiomas soportados | chino simplificado (zh) |
| Licencia | no disponible (el autor no la declara por ambiguedad de la licencia del modelo base UER) |
| Formato de pesos | GGUF (suzu-uer6-pg200.q8_0.gguf) mas vocabulario en texto plano |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder tipo GPT-2 de 6 capas y 768 dimensiones, con un vocabulario a nivel de caracter de 5142 entradas (indice 0 relleno, 1 desconocido, 2 inicio de frase, equivalente al `[CLS]` de UER). El vocabulario original de BERT (21128 entradas) se recorto a la interseccion con el conjunto de caracteres de Suzu-2.x y los embeddings se reordenaron en consecuencia. La inferencia requiere que el cliente realice el mapeo caracter a indice de forma manual; no se usa el tokenizador de llama.cpp.

El entrenamiento consta de dos fases. En la fase de preentrenamiento continuo se usaron 6,926 millones de ventanas de 32 a 64 caracteres (186 millones de caracteres) extraidas de MNBVC (arbol de Pekin, Tianya y Zhihu), con limpieza de citas, cabeceras, menciones y enlaces, y deduplicacion contra el conjunto de evaluacion. Se entreno con perdida de lenguaje pura, lotes de 64 ventanas, learning rate 3e-5 con calentamiento de 500 pasos y decaimiento coseno, durante 40000 pasos, seleccionando el paso 30000 (unos 52 millones de caracteres leidos). En la fase de ajuste fino se usaron 75000 problemas (60000 coloquiales de MNBVC y 15000 de generacion de candidatos de pinyin abreviado), con perdida de entropia cruzada a nivel de candidato mas una perdida de lenguaje sobre "contexto + respuesta" con peso 0,5, AdamW, learning rate 3e-5, lotes de 16 y seleccion del paso 200 de 1000. No se uso modelo profesor: una prueba de destilacion desde Qwen3.5-4B-Base sobre la variante de 12 capas empeoro el resultado en 2,0 puntos, por lo que se descarto.

## Capacidades

- Puntuacion y reordenacion de candidatos de entrada pinyin: dado un contexto y un conjunto de candidatos bajo la misma codificacion, devuelve la suma de log-probabilidades de los caracteres del candidato.
- Generacion de candidatos para pinyin abreviado (iniciales de silaba), usada para proponer palabras cortas.
- Busqueda de frases completas sobre un grafo de palabras para entrada de frase entera tecla a tecla.
- Modelado de lenguaje a nivel de caracter sobre chino coloquial de foros, aprovechado como senal auxiliar.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No soporta vision ni audio.
- Multilingue: no; unicamente chino simplificado.
- Generacion de texto abierto: no contemplada por diseno.

## Casos de uso

- Reordenacion de candidatos en teclados pinyin para moviles: el modelo puntua los candidatos de Rime y reordena la lista; con 159 MB de memoria residente y latencias P50 de 11 a 21 ms en un Snapdragon 8 Gen 2 encaja en el presupuesto de un teclado Android sin soporte i8mm.
- Busqueda de frases completas en entrada de frase entera: en la evaluacion Neutral alcanza un 83,7 % de acierto en frases de chat largas y un 61,6 % en frases dificiles, frente al 61,1 % y 27,7 % sin asistencia de IA, lo que lo hace util para usuarios que escriben frases largas de una tirada.
- Generacion de candidatos de pinyin abreviado: a partir de las iniciales de las silabas propone palabras completas y las puntua, lo que reduce las pulsaciones en escritura rapida.
- Teclados para dispositivos de gama media o antiguos: al ser el modelo por defecto para Android sin i8mm, es la opcion indicada cuando no se dispone de aceleracion de CPU moderna.
- Integracion en el ecosistema Rime: se puede incorporar mediante el proyecto suzu-ime y el paquete de configuracion rime-suzu, sustituyendo directamente a Suzu-UER6-KD500 sin cambios de estructura ni de vocabulario.
- Aplicaciones de escritura en macOS y Windows: en un Apple M1 Pro con 4 hilos el coste por pulsacion es de 15,9 ms P50 para pinyin abreviado y 45,3 ms P50 para busqueda de frase completa, adecuado para escritorio.
- Investigacion sobre modelos pequenos para tareas de ranking en entornos con recursos limitados: sirve como referencia reproducible (sha256 publicados, receta de entrenamiento detallada) para estudios de eficiencia en teclados.

## Benchmarks y rendimiento

Resultados en PyTorch a precision completa sobre devclean (2400 problemas de pinyin abreviado de dos letras, 48 candidatos cada uno):

| Grupo | Suzu-UER6-KD500 | Suzu-UER6-PG200 | Suzu-UER12-PG100 | Profesor Qwen3.5-4B-Base |
|---|---:|---:|---:|---:|
| Todos (2400) | 59,5 % | 61,9 % | 63,7 % | 60,0 % |
| Arbol de Tsinghua | 61,9 % | 67,0 % | 69,4 % | 62,2 % |
| Tianya | 56,4 % | 57,1 % | 59,8 % | 56,5 % |
| Zhihu | 60,4 % | 61,6 % | 62,0 % | 61,1 % |
| Contexto 2-3 caracteres | 50,7 % | 54,5 % | 56,7 % | 43,7 % |
| Contexto mas de 10 caracteres | 65,7 % | 67,8 % | 69,8 % | 73,8 % |

Tras cuantizacion Q8_0 y sobre el nucleo de inferencia: 61,21 % en devclean (+2,46 puntos frente a Suzu-UER6-KD500) y 58,31 % en evalv2x (1600 problemas, +3,06 puntos).

Prueba de integracion en Suzu IME 1.1.0 (macOS, 1196 problemas de validacion, pinyin abreviado tecla a tecla):

| Modelo | Primera opcion | Cambios de primera posicion | De ellos, erroneos |
|---|---:|---:|---:|
| Suzu-UER6-KD500 | 49,9 % | 427 | 3 |
| Suzu-UER6-PG200 | 53,9 % | 540 | 7 |
| Suzu-UER12-PG100 | 56,0 % | 562 | 8    |

Entrada de frase completa (evaluacion Neutral, pinyin completo tecla a tecla):

| Conjunto | Problemas | Sin IA | Suzu-UER6-PG200 | Suzu-UER12-PG100 |
|---|---:|---:|---:|---:|
| Frases de chat largas (v4) | 203 | 61,1 % | 83,7 % | 75,9 % |
| Frases dificiles (v5 muestreado) | 593 | 27,7 % | 61,6 % | 53,8 % |

Regresion de pinyin completo (1293 problemas homofonos, maximo 5 candidatos):

| Grupo | Suzu-2.4 | Suzu-UER6-KD500 | Suzu-UER6-PG200 |
|---|---:|---:|---:|
| Todos | 92,73 % | 92,81 % | 93,43 % |
| Caracter unico (74) | 81,08 % | 85,14 % | 87,84 % |
| Multiples caracteres | 93,44 % | 93,27 % | 93,77 % |

Latencia en ASUS Zenfone 10 (Snapdragon 8 Gen 2, i8mm, 2 hilos, 10 candidatos, media de dos rondas, en ms):

| Escenario | PG200 P50 / P95 / P99 | PG100 P50 / P95 / P99 |
|---|---|---|
| Contexto en frio (30 caracteres) | 14,7 / 19,3 / 24,8 | 28,0 / 31,8 / 34,9 |
| Cache activa, puntuacion y generacion | 16,2 / 19,3 / 21,2 | 26,4 / 31,0 / 33,8 |
| Solo puntuacion | 11,2 / 14,2 / 17,8 | 18,7 / 21,7 / 23,4 |
| Primera tecla tras 1,5 s de inactividad | 16,5 / 20,4 / 23,0 | 26,1 / 30,5 / 30,9 |
| Entrada continua 60 s | 20,7 / 24,8 / 26,6 | 34,1 / 40,0 / 42,8 |

Memoria residente: aproximadamente 159 MB (PG200) frente a 297 MB (PG100).

## Requisitos de hardware

- VRAM/almacenamiento: el archivo GGUF Q8_0 ocupa 52,8 MB; el modelo completo en safetensors ronda los 95 MB (repo de 0,1 GB).
- Memoria en ejecucion: unos 159 MB residentes en Android segun la medicion del autor.
- GPU recomendadas: no requiere GPU; esta disenado para CPU. En moviles se beneficia de i8mm (el autor lo recomienda como modelo por defecto para dispositivos que no lo soportan).
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU de escritorio o movil, dado su tamano.
- Opciones de despliegue: el autor publica el nucleo de inferencia propio integrado en suzu-ime; no se menciona soporte de vLLM, TGI ni llama.cpp (de hecho, la model card indica que no se usa el tokenizador de llama.cpp). Ollama no esta documentado.
- Latencia y throughput: en Snapdragon 8 Gen 2 con 2 hilos, P50 de 11,2 ms para solo puntuacion y 20,7 ms en entrada continua; en Apple M1 Pro con 4 hilos, P50 de 15,9 ms para pinyin abreviado y 45,3 ms para busqueda de frase completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (devclean) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Suzu-UER6-PG200 | 47,26 M | 30 caracteres | 61,9 % (PyTorch), 61,21 % (Q8_0) | no disponible | Hugging Face, GGUF |
| Suzu-UER6-KD500 | no disponible (misma estructura) | 30 caracteres | 59,5 % (PyTorch) | no disponible | Hugging Face |
| Suzu-UER12-PG100 | no disponible (12 capas) | 30 caracteres | 63,7 % (PyTorch) | no disponible | Hugging Face |
| Qwen3.5-4B-Base (profesor) | 4 000 M (aproximado) | no disponible | 60,0 % (PyTorch) | no disponible en la informacion | no disponible |

El modelo de 6 capas sacrifica 1,8 puntos de precision en pinyin abreviado frente al de 12 capas, pero reduce el coste por puntuacion a aproximadamente el 59 % (1,7 veces mas rapido) y la memoria residente a casi la mitad. Frente al profesor de 4B supera la precision global en 2,0 puntos y pierde 6,0 puntos cuando el contexto supera los 10 caracteres.

## Limitaciones y advertencias

- Solo cubre chino simplificado y unicamente la tarea de reordenacion de candidatos, generacion de candidatos de pinyin abreviado y busqueda de frases; no sirve para generacion de texto abierto ni para otras tareas de NLP.
- El contexto largo es su punto debil: con mas de 10 caracteres de contexto queda 6,0 puntos por debajo del profesor Qwen3.5-4B-Base.
- El vocabulario de 5142 caracteres es unos 850 menor que el de Suzu-2.x; los candidatos con caracteres fuera de vocabulario no reciben puntuacion y se colocan al final en el orden original de Rime.
- La mejora en los problemas de Tianya es de solo 0,7 puntos y el autor no ha identificado la causa.
- Riesgo de contaminacion: el corpus de preentrenamiento de UER (CLUECorpusSmall) proviene de rastreo web y podria contener frases originales de Zhihu y Tianya, aunque los posts de Tsinghua no estan en la web publica.
- Solo se entreno con una semilla; no se midio la variabilidad entre semillas.
- La licencia no esta declarada por ambiguedad en la licencia de los pesos de UER, lo que impide confirmar el uso comercial. El codigo de UER-py es Apache-2.0, pero los pesos base no tienen licencia explicita.
- El umbral de compuerta de primera posicion esta calibrado para la escala de esta familia (valor por defecto 1,5); al cambiar a Suzu-2.4 debe ajustarse a 2,5.
- Las mediciones de latencia en Windows estan desactualizadas y pendientes de repetir con la aplicacion nativa.
- El modelo no incluye tokenizador: el cliente debe implementar el mapeo caracter a indice a partir del archivo de vocabulario, con el riesgo de error que ello implica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IzumiThe3rd/Suzu-UER6-PG200
- Modelo base UER: https://huggingface.co/uer/gpt2-distil-chinese-cluecorpussmall
- Version de 12 capas: https://huggingface.co/IzumiThe3rd/Suzu-UER12-PG100
- Integracion en el motor de entrada: https://github.com/1zumiii/suzu-ime
- Configuracion y paquetes de diccionarios: https://github.com/1zumiii/rime-suzu
- Documentacion del proyecto Suzu: https://github.com/1zumiii/Suzu
- Repositorio UER-py: https://github.com/dbiir/UER-py
- Evaluacion Neutral (benchmarks): https://github.com/dd1000001000/zhiyi_models/tree/e12053fe/benchmarks
- Dataset MNBVC: https://huggingface.co/datasets/liwu/MNBVC
