# IzumiThe3rd/Suzu-2.4

## Resumen

Suzu-2.4 es un modelo de lenguaje de tipo GPT-2, con 12 capas, 512 dimensiones de embedding y 8 cabezas de atención, desarrollado por IzumiThe3rd. Con 40,9 millones de parámetros y una ventana de contexto efectiva de 30 caracteres, no es un modelo generativo de propósito general, sino un reranker especializado en el dominio de los métodos de entrada (input methods) chinos: recibe el contexto previo y un conjunto de candidatos homófonos bajo la misma lectura pinyin, y devuelve una puntuación de log-probabilidad para cada candidato con el fin de reordenarlos.

La versión 2.4 continúa el entrenamiento de Suzu-2.1 incorporando un nuevo tipo de tarea: la generación y el ranking de candidatos para abreviaturas pinyin (简拼), concretamente abreviaturas de dos letras (por ejemplo `zm`) y la combinación de pinyin completo del primer carácter con la inicial del segundo (por ejemplo `jingl`). El modelo mantiene exactamente la misma arquitectura, vocabulario y tamaño de fichero que Suzu-2.1, por lo que puede sustituirlo de forma directa en integraciones existentes como el motor de entrada Rime.

Su relevancia es acotada pero concreta: el modelo cubre una carencia típica de los motores de entrada chinos, donde las abreviaturas cortas tienen muchas lecturas posibles y el orden de candidatos por frecuencia falla con frecuencia. Suzu-2.4 mejora el acierto en primera posición de las abreviaturas de dos letras del 44,6 % al 51,2 % en el conjunto de evaluación del autor, manteniendo sin regresiones detectables el rendimiento en pinyin completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), 12 capas, 512 dimensiones, 8 cabezas de atencion |
| Parametros totales | 40.934.400 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 30 caracteres de texto previo, mas el caracter candidato |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado, 43,9 MB / 41,9 MiB) |
| Idiomas soportados | chino simplificado (zh) unicamente |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (`suzu-2.4.q8_0.gguf`) mas fichero de vocabulario `suzu-2.4.q8_0.gguf.vocab.txt` |
| Vocabulario | caracteres, 6000 entradas (0 relleno, 1 desconocido, 2 inicio de frase) |
| Modelo base | IzumiThe3rd/Suzu-2.1 (continuacion de entrenamiento, no entrenamiento desde cero) |
| Teacher / destilacion | Qwen3.5-4B-Base (Apache-2.0) |
| SHA-256 del GGUF | `a2ff2c46110c7ba47746871eaf8ff37cc4fab58105ddbe11e0a768e340cdb996` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo GPT-2 de tamano muy reducido: 12 capas, 512 dimensiones ocultas, 8 cabezas de atencion y un vocabulario a nivel de caracter de 6000 entradas, lo que da lugar a los 40,9 millones de parametros. La entrada se compone del simbolo de inicio de frase, hasta 30 caracteres del contexto previo y el caracter candidato; la salida es la suma de log-probabilidades de cada caracter del candidato, que se interpreta como puntuacion (a mayor valor, mejor candidato). El modelo no usa el tokenizador de llama.cpp: el integrador debe realizar el mapeo caracter-a-indice con el fichero `vocab.txt` (una linea por caracter, el numero de linea es el indice).

El entrenamiento parte de los pesos de Suzu-2.1 y anade 60.000 nuevos problemas de abreviatura pinyin (70 % abreviaturas de dos letras, 30 % pinyin completo del primer caracter mas inicial del segundo), mezclados con los problemas originales en proporcion 1:2 durante 30.000 pasos. La senal de supervision proviene de destilacion desde Qwen3.5-4B-Base como teacher, con una funcion de perdida que combina el objetivo de lenguaje y una KL sobre el ranking de candidatos. Los datos de entrenamiento incluyen Wikipedia en chino (CC BY-SA 3.0 y GFDL) y frases sinteticas generadas por Qwen3.5-9B (Apache-2.0); los candidatos de las tareas de abreviatura se extraen del lexico de rime-ice (wusong pinyin), usando solo entradas y pesos como candidatos del mismo acronimo, sin incorporar el texto del lexico a los pesos. El autor reporta una varianza de entrenamiento inferior a 1 punto porcentual en el acierto en primera posicion al reentrenar con dos semillas distintas.

## Capacidades

- Puntuacion y reordenacion de candidatos homofonos chinos bajo una misma lectura pinyin, a partir de hasta 30 caracteres de contexto previo.
- Generacion de candidatos y ranking para abreviaturas pinyin de dos letras (por ejemplo `zm`).
- Generacion de candidatos y ranking para el patron de pinyin completo del primer caracter mas inicial del segundo (por ejemplo `jingl`).
- Integracion en motores de entrada como Rime para el reordenamiento de la lista de candidatos y la generacion de candidatos abreviados.
- Soporte de ranking combinado con una probabilidad previa de frecuencia de palabra (el autor reporta el uso de "modelo + prior de frecuencia" en la evaluacion de pinyin completo).
- No realiza generacion de texto libre, razonamiento, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso. Es exclusivamente un reranker de caracteres para el dominio pinyin-chino.
- Soporte multilingue: no. Solo chino simplificado.

## Casos de uso

- Reordenamiento de candidatos en Rime: el modelo se integra en el pipeline de `suzu-ime` para reordenar la lista de candidatos que el motor genera para una lectura pinyin, usando el contexto de hasta 30 caracteres previos. Es adecuado porque opera con una latencia de decodificacion p99 de aproximadamente 11-12 ms por puntuacion en un Mac con 4 hilos.
- Generacion de candidatos para abreviaturas de dos letras: cuando el usuario teclea solo dos iniciales, el modelo puntua los cientos de palabras candidatas del lexico que comparten esas iniciales (el autor reporta una media de 492 candidatos por consulta) y coloca arriba las mas plausibles segun el contexto.
- Generacion de candidatos para el patron "pinyin completo del primer caracter + inicial del segundo": util en flujos de escritura rapida donde el usuario completa el primer caracter pero abrevia el segundo; el modelo mejora el acierto en primera posicion del 68,7 % al 72,5 % en la evaluacion del autor.
- Reordenamiento con puerta de primera posicion: en integraciones donde cambiar el primer candidato es arriesgado, el modelo puede usarse solo para reordenar posiciones 2 en adelante, o aplicar una puerta (`top_gate` en `suzu-ime`) que solo promueve un candidato cuando la puntuacion del modelo supera el primer candidato original por un margen configurable.
- Personalizacion por usuario: el autor documenta un metodo para ajustar el modelo con los registros de escritura del propio usuario (fine-tuning personal), pensado para adaptar el ranking a los habitos lexicos de una persona concreta; los pesos personalizados no deben publicarse.
- Despliegue en dispositivos de bajos recursos: con 43,9 MB en Q8_0 y 40,9 M de parametros, el modelo cabe en moviles, navegadores o sistemas embebidos, lo que permite un motor de entrada local sin dependencia de red.
- Evaluacion comparativa de motores de entrada: el modelo y sus conjuntos de evaluacion (abreviaturas de dos letras, pinyin completo por dominios) sirven como referencia para medir la calidad de ranking de otros motores o modelos en el mismo dominio.

## Benchmarks y rendimiento

Abreviaturas de dos letras (1300 preguntas, respuesta de dos caracteres, pool de todos los candidatos del lexico con la misma inicial, media de 492 candidatos; solo ranking del modelo; intervalos del 95 % por pares en parentesis):

| Modelo | Primera posicion | Top 5 | Diferencia primera posicion |
|---|---|---|---|
| Suzu-2.1 | 44,6 % | 75,9 % | — |
| Suzu-2.4 | 51,2 % | 79,7 % | +6,6 (+4,7 a +8,6) |
| Teacher Qwen3.5-4B-Base | 57,6 % | 76,7 % | +13,0 |

Primera posicion por dominio (Suzu-2.1 a Suzu-2.4): cotidiano 51,4 % a 59,9 %; tecnico 43,5 % a 53,3 %; anime 39,7 % a 41,1 % (solo 433 preguntas, dentro del ruido).

En el pipeline real de Rime (generacion de candidatos y ranking unificado, entrada tecla a tecla, contexto limpio):

| Entrada | Preguntas | Suzu-2.1 | Suzu-2.4 |
|---|---|---|---|
| Abreviatura de dos letras | 407 | 41,8 % | 49,4 % |
| Entrada mixta (pinyin completo del primer caracter + iniciales restantes) | 291 | 68,7 % | 72,5 % |
| Pinyin completo | 216 | 91,7 % | 90,7 % |

Regresion en pinyin completo (precision mixta con prior de frecuencia, diferencia pareada frente a Suzu-2.1 e intervalo del 95 %):

| Conjunto | Preguntas | Diferencia |
|---|---|---|
| Evaluacion Wikipedia | 16000 | +0,0 (±0,3) |
| Tecnico (holdout antiguo) | 221 | -0,5 (±3,2) |
| Anime (holdout antiguo) | 211 | +1,4 (±1,6) |
| Cotidiano (holdout antiguo) | 205 | -0,5 (±1,0) |
| Tecnico (holdout nuevo) | 220 | -0,9 (±2,2) |
| Anime (holdout nuevo) | 193 | -0,5 (±3,1) |
| Cotidiano (holdout nuevo) | 221 | +1,4 (±2,0) |

Latencia y memoria (Mac, 4 hilos, generacion de candidatos activada, simulacion de 100 palabras, dos rondas alternas): p99 por pulsacion de 22,3 y 23,0 ms para Suzu-2.4 frente a 21,3 y 22,2 ms para Suzu-2.1; p99 de puntuacion de aproximadamente 11-12 ms; tasa de omision del 0 % en ambos. El autor senala un pico aislado de 52 ms en la primera ronda de Suzu-2.4.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 50-100 MB en Q8_0 (fichero de 43,9 MB mas overhead de contexto y runtime); el modelo cabe holgadamente en cualquier GPU consumer, iGPU o incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada. Funciona en CPU; en GPU, cualquier modelo con al menos 1 GB de VRAM es suficiente (RTX 4090, A100 o H100 estan sobredimensionadas para este modelo).
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en telefonos moviles y sistemas embebidos.
- Opciones de despliegue: llama.cpp (formato GGUF), con integracion practica a traves de `suzu-ime` para Rime. El autor advierte que no debe usarse el tokenizador de llama.cpp, sino el mapeo manual caracter-a-indice con `vocab.txt`.
- Latencia y throughput estimados: p99 de puntuacion de 11-12 ms y p99 por pulsacion de aproximadamente 22-23 ms en un Mac con 4 hilos, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Primera posicion en abreviaturas de dos letras | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suzu-2.4 | 40,9 M | 30 caracteres | 51,2 % | CC BY-SA 4.0 | GGUF en Hugging Face |
| Suzu-2.1 | 40,9 M (misma arquitectura) | 30 caracteres | 44,6 % | CC BY-SA 4.0 | GGUF en Hugging Face |
| Qwen3.5-4B-Base (teacher) | 4 B (aproximado, no confirmado) | no disponible | 57,6 % | Apache-2.0 | pesos del modelo base en Hugging Face |

No se dispone de datos publicados de otros rerankers de candidatos pinyin comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre chino simplificado y solo sirve para reordenar o generar candidatos; no genera texto.
- El entrenamiento de abreviaturas cubre unicamente abreviaturas de dos letras y el patron "pinyin completo del primer caracter + inicial del segundo"; no se han entrenado ni evaluado abreviaturas mas largas.
- Las preguntas de evaluacion provienen de corpus publicos y frases sinteticas, con respuestas poco frecuentes, contexto limpio y una unica respuesta valida por pregunta; en uso real el usuario escribe palabras comunes y el diccionario de usuario ya aprende la mayoria de sus habitos, por lo que la mejora practica es mucho menor que la reportada. El propio autor recomienda guiarse por los datos de uso real.
- Cuando la puntuacion del modelo supera el primer candidato original por un margen pequeno, el cambio de primera posicion es erroneo con frecuencia; se recomienda integrar una puerta de primera posicion (`top_gate` en `suzu-ime`).
- Las abreviaturas de dos letras siguen siendo debiles: en texto real el teacher supera claramente a Suzu-2.4, con la diferencia concentrada en contextos largos, lo que indica que el modelo no aprovecha bien el contexto extendido; el autor probo un teacher mayor (9B) sin mejora.
- El orden de homofonos puede diferir de Suzu-2.1 en contextos concretos (por ejemplo, "经历" frente a "精力" tras "我最近没有太多"), con ambas opciones plausibles.
- Es una continuacion de entrenamiento sobre Suzu-2.1, no un modelo entrenado desde cero; el rendimiento adicional de mas datos de abreviaturas es marginal (60.000 preguntas y 30.000 pasos solo aportan aproximadamente 1 punto frente a 24.000 preguntas y 20.000 pasos).
- La licencia CC BY-SA 4.0 permite uso comercial, modificacion y redistribucion, pero exige atribucion, indicacion de cambios y que las obras derivadas se publiquen bajo la misma licencia. Debe conservarse el aviso de atribucion (`NOTICE.md`).
- El autor solo proporciona el metodo de personalizacion; los corpus personales y los pesos personalizados no deben publicarse en ningun repositorio.
- No se han publicado resultados de benchmarks en la informacion disponible para tareas fuera del ranking pinyin (MMLU, HumanEval, GSM8K u otras), ya que el modelo no las soporta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IzumiThe3rd/Suzu-2.4
- Modelo base Suzu-2.1: https://huggingface.co/IzumiThe3rd/Suzu-2.1
- Codigo de entrenamiento y evaluacion: https://github.com/1zumiii/Suzu
- Integracion con el motor de entrada: https://github.com/1zumiii/suzu-ime
- Configuracion y paquete de lexico para Rime: https://github.com/1zumiii/rime-suzu
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
