# IzumiThe3rd/Suzu-UER12-PG100

## Resumen

Suzu-UER12-PG100 es un modelo de lenguaje de pequeno tamano (89,8 millones de parametros) desarrollado por IzumiThe3rd, especializado en una tarea muy concreta: la ordenacion de candidatos y la busqueda de frases completas en sistemas de entrada de texto en chino (input methods, IME). No es un modelo de proposito general, sino un componente de ranking que puntua candidatos bajo un mismo codigo pinyin dado un contexto previo, pensado para integrarse en motores como Rime.

El modelo parte del GPT-2 chino de UER (12 capas, 768 dimensiones, `uer/gpt2-chinese-cluecorpussmall`) y aplica un proceso de dos fases: primero reduce el vocabulario a 5142 caracteres y continua el preentrenamiento sobre texto coloquial de foros (MNBVC), y despues realiza un ajuste fino de 100 pasos con la funcion de perdida de ranking por candidatos. El nombre PG100 refleja ese esquema: continuacion de preentrenamiento (P) seguida de ajuste fino con vocabulario original (G) durante 100 pasos.

Su relevancia radica en que demuestra que un modelo de 90M puede superar a un profesor de 4B parametros en una tarea acotada y sensible a la latencia, con un consumo de memoria de aproximadamente 297 MB en dispositivo movil. Es la variante de alta precision de la familia Suzu-UER, pensada para equipos de escritorio y moviles con soporte i8mm (Snapdragon 8 Gen 1 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), 12 capas, 768 dimensiones |
| Parametros totales | 89.791.488 (~90M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 caracteres de texto previo + candidato (ventana de entrada fija) |
| Tipos de cuantizacion | Q8_0 (GGUF); el modelo card solo publica Q8_0 |
| Idiomas soportados | chino simplificado (zh) |
| Licencia | no disponible (el autor indica que UER no declara licencia de los pesos base) |
| Formato de pesos | GGUF (`suzu-uer12-pg100.q8_0.gguf`, 98,2 MB) + fichero de vocabulario `.vocab.txt` |

## Arquitectura y entrenamiento

La arquitectura es un GPT-2 estandar de 12 capas y 768 dimensiones con vocabulario a nivel de caracter de 5142 entradas. El modelo original de UER tenia un vocabulario BERT de 21128 entradas; el autor lo recorto a la interseccion con la tabla de caracteres de Suzu-2.x y reordeno los embeddings segun el nuevo indice. La entrada se compone del simbolo de inicio de secuencia (equivalente al `[CLS]` de UER), hasta 30 caracteres de contexto previo y el caracter candidato; la salida es la suma de log-probabilidades de los caracteres del candidato.

El preentrenamiento continuo uso 1,86 millones de ventanas (692,6 millones de ventanas de 32 a 64 caracteres, 186 millones de caracteres en total) extraidas de MNBVC (foros de Beida Treehole, Tianya y Zhihu), con limpieza de citas, cabeceras, menciones y enlaces, y deduplicacion frente al conjunto de evaluacion. Se entrenaron 40000 pasos con perdida de lenguaje, learning rate 3e-5, warmup de 500 pasos y decaimiento coseno hasta el 10%, leyendo aproximadamente 68,8 millones de caracteres. El ajuste fino uso 75000 problemas (60000 coloquiales de MNBVC y 15000 de las preguntas de shuangpin de Suzu-2.4) con perdida de entropia cruzada a nivel de candidato mas una perdida de lenguaje sobre "contexto + respuesta" con peso 0,5, AdamW, learning rate 3e-5, warmup de 200 pasos, batch de 16 y 1000 pasos totales, seleccionando el checkpoint del paso 100 sobre el conjunto devclean2.

Como innovacion destacable, el autor realizo un experimento controlado de destilacion con Qwen3.5-4B-Base que resulto contraproducente (61,4% frente a 63,3% del modelo solo con preentrenamiento continuo), por lo que descarto el uso de profesor. El modelo no emplea decodificacion especulativa ni atencion lineal; su eficiencia proviene del tamano reducido y de la cuantizacion Q8_0.

## Capacidades

- Puntuacion y reordenacion de candidatos bajo un mismo codigo pinyin (shuangpin de dos letras y pinyin completo), devolviendo un score por candidato.
- Generacion de candidatos para abreviaturas pinyin (jianpin) a partir del contexto.
- Busqueda de frases completas en grafos de palabras para entrada de frases largas (整句搜索).
- Modelado de lenguaje a nivel de caracter en chino simplificado coloquial (foros, conversacion).
- Inferencia en dispositivo con latencia de decenas de milisegundos (ver seccion de requisitos).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.
- No realiza generacion abierta de texto; su salida es exclusivamente una puntuacion de ranking.

## Casos de uso

- Reordenacion de candidatos en Rime: el modelo puntua los candidatos que Rime genera para un codigo pinyin y reordena la lista; en la prueba de integracion con Suzu IME 1.1.0 elevo el primer acierto del 28,5% (sin modelo) al 56,0% en 1196 problemas de shuangpin de dos letras.
- Generacion de candidatos jianpin: dado el contexto previo, el modelo puntua combinaciones de abreviaturas pinyin para proponer palabras que el diccionario no ofrece por defecto, con un 63,7% de acierto en devclean (2400 problemas, 48 candidatos).
- Busqueda de frases largas en IME: en entrada pinyin completa, el modelo participa en la busqueda sobre el grafo de palabras; en el conjunto Neutral v4 logra un 75,9% de acierto en frases de chat (frente al 61,1% sin IA) y un 53,8% en frases dificiles v5.
- Integracion en teclados moviles de gama alta: con 297 MB de memoria residente y latencias P50 de 18,7 ms (solo puntuacion) en un Snapdragon 8 Gen 2, es viable en teclados Android que requieran ranking en tiempo real.
- Aplicaciones de escritorio en macOS/Windows: en Apple M1 Pro con 4 hilos, el coste por pulsacion con IA activa es de 22,1 ms P50 en shuangpin y 58,7 ms P50 en frase larga, adecuado para IME nativos.
- Correccion de transcripcion pinyin en pipelines de texto: puede usarse como componente de desambiguacion de homofonos en sistemas de conversion pinyin-a-hanzi fuera del IME, siempre que se respete la ventana de 30 caracteres de contexto.
- Investigacion en modelos de ranking compactos: sirve como linea base reproducible (el autor publica semillas, pasos, hashes y regimen de entrenamiento) para estudiar destilacion y preentrenamiento continuo en tareas de ranking de caracteres.

## Benchmarks y rendimiento

Resultados en PyTorch a precision completa sobre devclean (2400 problemas de shuangpin de dos letras, 48 candidatos):

| Grupo | Suzu-UER6-KD500 | Suzu-UER6-PG200 | Suzu-UER12-PG100 | Profesor Qwen3.5-4B-Base |
|---|---:|---:|---:|---:|
| Todos (2400) | 59,5% | 61,9% | 63,7% | 60,0% |
| Beida Treehole | 61,9% | 67,0% | 69,4% | 62,2% |
| Tianya | 56,4% | 57,1% | 59,8% | 56,5% |
| Zhihu | 60,4% | 61,6% | 62,0% | 61,1% |
| Contexto 2-3 caracteres | 50,7% | 54,5% | 56,7% | 43,7% |
| Contexto 10+ caracteres | 65,7% | 67,8% | 69,8% | 73,8% |

Intervalos de confianza al 95% (bootstrap por problema): +1,8 puntos frente a PG200 (+0,6 a +3,0), +4,2 frente a KD500 (+2,8 a +5,7) y +3,8 frente al profesor (+2,1 a +5,5); con contexto de 10+ caracteres sigue 4,0 puntos por debajo del profesor (−7,0 a −1,0). Tras cuantizacion Q8_0: 62,96% en devclean y 62,19% en evalv2x (1600 problemas), frente a 61,21% y 58,31% de PG200.

Prueba de integracion en Suzu IME 1.1.0 (1196 problemas de validacion, primer acierto): 56,0% para PG100, 53,9% para PG200, 49,9% para KD500 y 28,5% sin modelo. En frases completas (Neutral): 75,9% en chat v4 (203 problemas) y 53,8% en dificiles v5 (593), frente a 83,7% y 61,6% de PG200, que dispone de mas presupuesto de computo en tiempo real.

Regresion de pinyin completo (1293 problemas homofonos, hasta 5 candidatos): 93,50% global, 86,49% en caracteres unicos (74) y 93,93% en multi-caracter.

Latencia en ASUS Zenfone 10 (Snapdragon 8 Gen 2, 2 hilos, 10 candidatos por grupo, P50/P95/P99 en ms):

| Escenario | PG200 | PG100 |
|---|---|---|
| Contexto frio (30 caracteres) | 14,7 / 19,3 / 24,8 | 28,0 / 31,8 / 34,9 |
| Cache hit + generacion | 16,2 / 19,3 / 21,2 | 26,4 / 31,0 / 33,8 |
| Solo puntuacion | 11,2 / 14,2 / 17,8 | 18,7 / 21,7 / 23,4 |
| Primera tecla tras 1,5 s | 16,5 / 20,4 / 23,0 | 26,1 / 30,5 / 30,9 |
| Entrada continua 60 s | 20,7 / 24,8 / 26,6 | 34,1 / 40,0 / 42,8 |

Memoria residente: ~297 MB (PG100) frente a ~159 MB (PG200). En Apple M1 Pro (4 hilos): 22,1/46,7 ms P50/P99 en shuangpin y 58,7/138,7 ms en frase larga.

## Requisitos de hardware

- VRAM/RAM de inferencia: aproximadamente 297 MB de memoria residente en dispositivo movil con Q8_0; el fichero GGUF ocupa 98,2 MB, por lo que en GPU el peso en VRAM es inferior a 150 MB mas estados de activacion.
- GPU recomendadas: cualquier GPU consumer moderna sirve; para despliegue en servidor, A100, H100 o L4 estan sobredimensionadas para este modelo y solo se justifican por agregacion de peticiones.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, Apple Silicon, Adreno con i8mm).
- Moviles: requiere soporte i8mm, es decir, Snapdragon 8 Gen 1 o superior segun el autor.
- Opciones de despliegue: el autor integra el modelo en su propio nucleo de inferencia dentro de Suzu IME; el fichero es GGUF, por lo que es compatible con llama.cpp y Ollama, aunque el autor advierte que el consumidor debe realizar el mapeo caracter-a-indice sin usar el tokenizador de llama.cpp.
- Latencia y throughput: ver tabla de la seccion anterior; el modelo esta disenado para una puntuacion por pulsacion, no para throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | devclean (Q8_0) | Memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Suzu-UER12-PG100 | ~90M (12 capas) | 30 caracteres | 62,96% | ~297 MB | no disponible | GGUF en HF |
| Suzu-UER6-PG200 | ~45M (6 capas, estimado por la mitad de capas) | 30 caracteres | 61,21% | ~159 MB | no disponible | GGUF en HF |
| Suzu-UER6-KD500 | ~45M (6 capas, estimado) | 30 caracteres | no disponible en Q8_0 | no disponible | no disponible | GGUF en HF |
| Qwen3.5-4B-Base (profesor) | 4B | no disponible | 60,0% (PyTorch) | no disponible | no disponible | no disponible |

La comparacion con el profesor de 4B es la mas significativa: PG100 lo supera en 3,8 puntos en devclean global, aunque pierde 4,0 puntos cuando el contexto supera los 10 caracteres. Frente a PG200, gana 1,8 puntos en puntuacion pero es aproximadamente 1,7 veces mas lento y consume casi el doble de memoria; en busqueda de frases largas en tiempo real, PG200 obtiene mejores resultados (83,7% frente a 75,9% en chat v4).

## Limitaciones y advertencias

- Solo cubre chino simplificado y exclusivamente la tarea de ranking y busqueda en IME; no es un modelo generativo.
- El vocabulario de 5142 caracteres deja fuera aproximadamente 850 caracteres respecto a Suzu-2.x; los candidatos con caracteres fuera de vocabulario no reciben puntuacion y quedan en el orden original de Rime.
- El contexto de entrada esta limitado a 30 caracteres previos; con contextos de 10 o mas caracteres el modelo queda 4,0 puntos por debajo del profesor Qwen3.5-4B-Base.
- Los conjuntos de evaluacion usan el termino original como unica respuesta valida y contexto limpio; el rendimiento en texto real con ruido, errores o contexto sucio puede ser inferior.
- Riesgo de contaminacion: el corpus de preentrenamiento de UER (CLUECorpusSmall) proviene de rastreo web y podria haber visto frases originales de Zhihu o Tianya, aunque el autor senala que las publicaciones de Beida Treehole no estan en la web publica.
- Solo se entreno una semilla; no se midio la varianza entre semillas con la misma receta.
- La licencia no esta declarada porque UER no especifica la licencia de los pesos base; no hay autorizacion explicita para uso comercial. El codigo de UER-py es Apache-2.0, pero los pesos no.
- El umbral de activacion por defecto es 1,5, calibrado para esta familia; al sustituir por Suzu-2.4 debe ajustarse a 2,5.
- Los datos de latencia en Windows estan desactualizados segun el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IzumiThe3rd/Suzu-UER12-PG100
- Modelo hermano Suzu-UER6-PG200: https://huggingface.co/IzumiThe3rd/Suzu-UER6-PG200
- Modelo base UER GPT-2 chino: https://huggingface.co/uer/gpt2-chinese-cluecorpussmall
- Repositorio de integracion en IME: https://github.com/1zumiii/suzu-ime
- Configuracion y paquetes de diccionarios Rime: https://github.com/1zumiii/rime-suzu
- Documentacion del proyecto Suzu y versiones anteriores: https://github.com/1zumiii/Suzu
- Repositorio de UER-py: https://github.com/dbiir/UER-py
- Conjunto de evaluacion Neutral: https://github.com/dd1000001000/zhiyi_models/tree/e12053fe/benchmarks
- Dataset MNBVC: https://huggingface.co/datasets/liwu/MNBVC
