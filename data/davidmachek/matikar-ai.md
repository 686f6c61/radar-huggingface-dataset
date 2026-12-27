# davidmachek/matikar-ai

## Resumen

matikar-ai es un proyecto experimental de modelos de lenguaje de parametros reducidos desarrollado por el usuario davidmachek, orientado a resolver problemas de matematicas mediante prediccion autorregresiva de texto token a token. El repositorio agrupa varias iteraciones del modelo (desde `matikar-beta` hasta `matikar-1.2.2-27.8M`) con tamanos de 3,7 M, 11,9 M y 27,8 M de parametros, entrenadas con el objetivo declarado por el autor de construir un sistema que no replique procedimientos memorizados, sino que explore distintas rutas de resolucion y aprenda a descartar las fallidas.

La arquitectura descrita en la model card corresponde a un transformer de 8 bloques con atencion y red feed-forward, sobre un vocabulario cerrado de 1024 tokens generado con `tokenizer.json`. La decision tecnica mas destacable es el troceado por digitos: cada cifra constituye un token independiente, de modo que la cadena `77*42` se descompone en `['7','7','*','4','2']`, lo que expone al modelo la estructura posicional de los numeros y facilita el aprendizaje de operaciones con acarreo.

El proyecto es relevante como caso de estudio de escalado pequeno aplicado a razonamiento aritmetico, porque publica una comparativa interna de 900 tareas repartidas en tres niveles educativos. Con licencia MIT y un repositorio de aproximadamente 0,5 GB, su utilidad practica es experimental, no de produccion: el propio autor advierte que todas las versiones son beta y que no las emplearia para tareas matematicas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 8 bloques (atencion + red feed-forward) |
| Parametros totales | No disponible de forma global; variantes publicadas de 3,7 M, 11,9 M y 27,8 M |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio ocupa 0,5 GB; no se indica el formato) |
| Vocabulario | 1024 tokens, con tokenizacion digito a digito |
| Dimension del embedding | 1024 x 512 (segun el diagrama de la model card) |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo sigue un esquema transformer clasico. El diagrama de la model card muestra una secuencia de entrada que se convierte en tokens, pasa por una tabla de embedding de 1024 x 512 valores, atraviesa un bloque repetido 8 veces compuesto por mecanismo de atencion seguido de una red neuronal pequena, y finaliza en una capa que produce una distribucion de probabilidad sobre los 1024 tokens del vocabulario. La generacion es autoregresiva: se anade el token elegido y se repite el proceso.

El entrenamiento se ha realizado de forma iterativa, con sucesivas versiones numeradas (`1.0`, `1.1`, `1.1.5`, `1.2`, `1.2.1`, `1.2.2`). La model card menciona que la ultima iteracion estaba en curso en Kaggle sobre datos nuevos e incorpora una estrategia basada en verificacion: tras resolver un problema, el modelo debe escribir una comprobacion del resultado y, si no coincide, localizar el error y corregirlo. No se especifican el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplico RLHF o DPO. La innovacion tecnica mas concreta documentada es la segmentacion por digitos del vocabulario, que obliga al modelo a operar sobre componentes posicionales en lugar de paquetes numericos agregados.

## Capacidades

- Generacion de texto autoregresiva: predice el siguiente token sobre un vocabulario de 1024 entradas.
- Resolucion de problemas matematicos por niveles: tareas de primaria (calculos, fracciones, porcentajes, problemas verbales), secundaria (ecuaciones, potencias, logaritmos, sucesiones) y universidad (derivadas, integrales, limites, matrices).
- Multiplicacion y operaciones con numeros pequenos: las variantes de 27,8 M se describen como fiables en la tabla de multiplicar.
- Derivadas de polinomios: los modelos `1.2` y `1.2.2` son los mejores del conjunto en esta tarea segun el autor.
- Problemas verbales y maximo comun divisor: destacados en `1.2.1` y `1.1.5`, respectivamente.
- Escritura de pasos intermedios: la model card muestra ejemplos de procedimientos de multiplicacion con acarreo paso a paso.
- No se documenta soporte de tool calling, function calling, uso de agentes, capacidades multimodales de vision o audio, ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Estudio de mecanismos de razonamiento aritmetico en transformers pequenos: el proyecto permite observar como cambia el rendimiento de primaria, secundaria y universidad entre 3,7 M, 11,9 M y 27,8 M de parametros, con 900 tareas de evaluacion comparables entre versiones.
- Docencia e investigacion sobre tokenizacion numerica: el vocabulario de 1024 tokens con digitos separados sirve como ejemplo reproducible de por que la segmentacion afecta al aprendizaje de operaciones con acarreo, y puede compararse contra tokenizadores BPE que agrupan cifras.
- Evaluacion de tecnicas de autoverificacion: la estrategia anunciada de escribir una comprobacion tras cada resultado (por ejemplo, 3 multiplicado por 5 igual a 15, 15 mas 5 igual a 20) constituye un caso practico para estudiar deteccion y correccion de errores en modelos pequenos.
- Experimento academico de scaling laws en dominios acotados: el repositorio permite trazar curvas de precision frente a parametros dentro de un mismo dominio y conjunto de tareas, con ocho variantes publicadas.
- Pruebas de sueguridad y alucinacion en modelos minimos: al operar sobre un vocabulario cerrado de 1024 tokens, resulta util para analizar como fallan los modelos pequenos cuando no pueden expresar el resultado correcto.
- Referencia educativa de entrenamiento en recursos gratuitos: la model card indica que el entrenamiento se lleva a cabo en Kaggle, lo que lo convierte en un ejemplo de flujo de trabajo de bajo coste para aulas y talleres.
- Generacion de datos sinteticos adicionales no documentada en la informacion disponible.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre 900 tareas divididas en tres dificultades: 360 de primaria, 240 de secundaria y 300 de universidad.

| Puesto | Modelo | Primaria | Secundaria | Universidad | Total | Tiempo |
|---|---|---|---|---|---|---|
| 1 | `matikar-1.1-3.7M` | 74 % | 60 % | 12 % | 49,3 % | 4 min 20 s |
| 2 | `matikar-1.1.5-3.7M` | 70 % | 60 % | 13 % | 48,4 % | 4 min 55 s |
| 3 | `matikar-1.2.2-27.8M` | 46 % | 35 % | 11 % | 31,3 % | 15 min 59 s |
| 4 | `matikar-1.2.1-27.8M` | 45 % | 33 % | 8 % | 29,4 % | 23 min 31 s |
| 5 | `matikar-1.0-3.7M` | 41 % | 32 % | 3 % | 26,0 % | 4 min 5 s |
| 6 | `matikar-1.2-27.8M` | 36 % | 26 % | 8 % | 24,0 % | 23 min 30 s |
| 7 | `matikar-beta` | 16 % | 6 % | 2 % | 8,6 % | 1 min 34 s |
| 8 | `matikar-1.1.5-11.9M` | 8 % | 5 % | 5 % | 6,1 % | 11 min 4 s |

Nota metodologica del autor: el modelo `1.2.2` se ejecuto en solitario, mientras que el resto se evaluaron de tres en tres, por lo que los tiempos no son estrictamente comparables. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 27,8 M de parametros en precision de 32 bits el peso del modelo rondaria los 111 MB, y en 16 bits unos 56 MB, por lo que cualquier GPU consumer puede alojarlo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Dados los tamanos manejados, no se requiere hardware de centro de datos.
- GPU de consumo: el modelo cabe sin problema en cualquier GPU de gama media o incluso en CPU; el repositorio completo ocupa 0,5 GB, lo que incluye las variantes publicadas.
- Opciones de despliegue: no disponibles en la informacion proporcionada. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Si que se publican tiempos totales de evaluacion de la bateria de 900 tareas, que oscilan entre 1 min 34 s y 23 min 31 s segun modelo, aunque no son comparables entre si segun el propio autor.
- Entorno de entrenamiento: se menciona Kaggle como plataforma donde se entrenan las versiones en curso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `matikar-1.1-3.7M` | 3,7 M | No disponible | 49,3 % sobre 900 tareas matematicas (primaria, secundaria, universidad) | MIT | Repositorio davidmachek/matikar-ai |
| `matikar-1.2.2-27.8M` | 27,8 M | No disponible | 31,3 % sobre las mismas 900 tareas | MIT | Repositorio davidmachek/matikar-ai |
| `matikar-1.1.5-11.9M` | 11,9 M | No disponible | 6,1 % sobre las mismas 900 tareas | MIT | Repositorio davidmachek/matikar-ai |
| Modelos externos comparables de codigo abierto | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos de terceros comparables en la documentacion proporcionada; la comparativa se limita a las variantes internas del proyecto. Destaca que la variante mas pequena (`1.1`, 3,7 M) supera a la mayor (`1.2.2`, 27,8 M) en el conjunto agregado, resultado que el propio autor senala como inesperado.

## Limitaciones y advertencias

- Advertencia explicita del autor: todas las versiones son beta y, en sus palabras, todavia deficientes; no se recomienda su uso para tareas matematicas reales. El proyecto sirve unicamente para experimentar con IA.
- Alucinacion y errores de calculo: la model card documenta casos como el de `matikar-1.1` (3,7 M), que al resolver 3x+5=20 llega a x = 15/3 y falla porque concluye erroneamente que 15 entre 3 no es exacto. El modelo no dispone de mecanismo de parada para reconsiderar un paso erroneo.
- Fragilidad en tareas compuestas: la variante minima muestra resultados deficientes en el bloque universitario (12 % en el mejor caso), con caida severa frente a primaria (74 %).
- Escasa consistencia entre versiones: el rendimiento no crece de forma monotona con el tamano; `matikar-1.1.5-11.9M` obtiene 6,1 %, por debajo de variantes de 3,7 M.
- Vocabulario cerrado de 1024 tokens: limita la expresion a un repertorio muy reducido de simbolos y probablemente restringe la generalizacion fuera del dominio aritmetico.
- Idiomas: no se especifican idiomas soportados. La model card esta escrita en checo, pero no hay confirmacion de capacidades multilingues.
- Licencia MIT: permisiva para uso comercial segun los terminos de la licencia, pero el autor desaconseja el uso en produccion por los motivos anteriores.
- Ausencia de metricas externas: no hay evaluacion con benchmarks estandar, por lo que no puede compararse con modelos de proposito general.
- Contexto y cuantizacion no documentados: se desconoce la longitud maxima de contexto y si el formato de pesos es compatible con runners habituales.
- Evaluacion no homogenea: los tiempos de la comparativa no son directamente equiparables porque el modelo `1.2.2` se ejecuto aislado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davidmachek/matikar-ai
