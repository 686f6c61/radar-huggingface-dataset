# aeril716/Qwen2.5-7B-MovieLens-Rank1

## Resumen

`aeril716/Qwen2.5-7B-MovieLens-Rank1` es un adaptador LoRA de reranking de recomendaciones de peliculas construido sobre `Qwen/Qwen2.5-7B-Instruct`. Lo desarrolla el usuario independiente aeril716 como parte de un estudio (diciembre de 2026, manuscrito no publicado) sobre cuantas listas de recomendacion debe muestrear un modelo durante el aprendizaje por refuerzo. El repositorio es solo la model card: no contiene pesos, ficheros de adaptador LoRA ni datos de MovieLens, por lo que no puede ejecutarse desde el mismo.

La tarea concreta es de reranking: el modelo recibe hasta diez valoraciones previas del espectador (con identificadores de historial, titulos y generos) y 20 peliculas candidatas distintas no valoradas, y devuelve un array JSON con los cinco titulos que el usuario tiene mas probabilidad de valorar con cuatro estrellas o mas. El nombre "Rank 1" alude al numero de listas muestreadas por espectador en el RL, no al rango del adaptador, que es 8.

Su relevancia es metodologica: segun el estudio, muestrear una sola lista reduce el tiempo de entrenamiento por RL un 80,3 % frente a muestrear ocho, con una diferencia media de NDCG@5 de -0,0014 (IC del 95 % emparejado: -0,0042 a +0,0014). No obstante, el propio autor señala que el estudio no pudo establecer equivalencia estadistica entre ambas politicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) con adaptador LoRA de rango 8 cargado mediante PEFT |
| Parametros totales | No disponible (el adaptador LoRA no distribuye pesos en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | No disponible; el repositorio no contiene pesos ni ficheros de adaptador |
| Modelo base | Qwen/Qwen2.5-7B-Instruct, revision `a09a35458c702b33eeacc393d103063234e8bc28` |
| Tarea | Reranking de peliculas sobre MovieLens 32M |
| Entrenamiento | SFT + RL (policy gradient), LoRA rank 8 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct y anade un adaptador LoRA de rango 8 aplicado con PEFT sobre la revision `a09a35458c702b33eeacc393d103063234e8bc28` del modelo base. El entrenamiento tiene dos fases: un ajuste supervisado fino (SFT) con 5.059 espectadores y una fase de aprendizaje por refuerzo (policy gradient) con 1.732 espectadores distintos y 433 pasos de optimizador. La recompensa es la puntuacion binaria por posicion de acierto a la que se resta 0,25. En la variante Rank 1 se muestrea una lista completa por espectador y paso.

El pool de evaluacion contiene cinco positivos futuros conocidos y 15 peliculas emparejadas por popularidad, periodo de estreno y valoracion media, lo que mide reranking en un entorno controlado. La inferencia evaluada uso decodificacion greedy, un solo haz y un maximo de 192 tokens generados. Cualquier lista con duplicados, titulos fuera del pool o JSON malformado recibe puntuacion cero para toda la lista. Los datos provienen de MovieLens 32M (GroupLens Research, Universidad de Minnesota).

## Capacidades

- Reranking de un pool de 20 peliculas candidatas y devolucion de los cinco titulos mas probables en un array JSON ordenado.
- Condicionamiento sobre historial de hasta diez valoraciones previas con identificadores, titulos y generos disponibles.
- Cumplimiento de formato estricto: los titulos deben coincidir en anio y puntuacion con la entrada.
- Generacion de listas validas en el 98,30 % de los casos con la semilla 42 (97,95 % de media en tres semillas).
- Modelo solo de texto; no se documentan capacidades multimodales, tool calling ni modo de razonamiento extendido.
- Especializado en dominios de peliculas; las capacidades genericas de Qwen2.5-7B-Instruct no estan validadas en esta configuracion.
- No realiza recuperacion de catalogo: requiere que un sistema separado aporte los 20 candidatos.

## Casos de uso

- Reranking de recomendaciones cinematograficas en produccion: un motor de recuperacion previo (filtrado colaborativo o embeddings) entrega 20 candidatos al modelo, que devuelve el top 5 para el usuario; la evaluacion muestra NDCG@5 binario de 0,4244 y Recall@5 de 0,4048 en el conjunto de test de 2.062 espectadores.
- Estudio de metodo de RL: comparar 1 frente a 8 rollouts por paso de entrenamiento para decidir la configuracion de un pipeline de policy gradient con ahorro de tiempo de GPU (80,3 % menos tiempo por RL en H100).
- Personalizacion de carruseles de inicio con un pool curado: el pool de 20 peliculas puede generarse combinando popularidad y afinidad de genero para integrarse como fase final de un recomendador multi-etapa.
- Generacion de datos de evaluacion controlada: la estructura de positivos conocidos mas negativos emparejados permite construir conjuntos de prueba de reranking reproducibles a partir de MovieLens.
- Investigacion academica de sistemas de recomendacion: el codigo y los resultados por semilla publicados en GitHub permiten reproducir y extender el analisis de numero de muestras.
- Prototipos de recomendacion en entornos limitados: el adaptador LoRA rango 8 es pequeno y puede combinarse con el modelo base sin reentrenar este ultimo, lo que facilita iteraciones rapidas.

## Benchmarks y rendimiento

Evaluacion held-out sobre los 2.062 espectadores elegibles del test (incluyendo respuestas invalidas), decodificacion greedy, un haz, maximo 192 tokens:

| Resultado | NDCG@5 binario | Recall@5 | Listas validas |
|---|---:|---:|---:|
| Checkpoint completo, semilla 42 | 0,4244 | 0,4048 | 98,30 % |
| Rank 1, media de semillas 42, 123 y 2026 | 0,4234 | 0,4049 | 97,95 % |
| Rank 8 (comparacion) | Diferencia media NDCG@5: -0,0014 (IC 95 % emparejado: -0,0042 a +0,0014) | No disponible | No disponible |

El estudio informa de que Rank 1 utilizo un 80,3 % menos de tiempo de RL que Rank 8 en una H100, pero no pudo demostrar equivalencia estadistica entre ambas politicas; ademas, las dos politicas difieren en el centrado y escalado de recompensas.

## Requisitos de hardware

- El repositorio no distribuye pesos, por lo que no hay estimaciones de VRAM validadas para este checkpoint; al usar el modelo base Qwen2.5-7B-Instruct, los requisitos de inferencia son los del modelo base (no disponibles en la informacion proporcionada).
- Entrenamiento: el estudio ejecuto el RL sobre GPU H100; no se documentan requisitos minimos de memoria.
- Cabe en GPU de consumo solo en cuantizaciones del modelo base, no documentadas para este adaptador.
- Opciones de despliegue: la configuracion evaluada uso PEFT para cargar el adaptador sobre el modelo base; no hay instrucciones publicadas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de reranking de peliculas con LLM sobre MovieLens.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-MovieLens-Rank1 (este) | LoRA rango 8 sobre 7B | No disponible | NDCG@5 0,4244; Recall@5 0,4048 | No disponible | Solo model card, sin pesos |
| Qwen2.5-7B-Instruct (base) | 7B | No disponible | No disponible para esta tarea | No disponible | Pesos publicados en Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio contiene unicamente la model card: no hay pesos, adaptador LoRA ni registros de MovieLens, por lo que el checkpoint no es ejecutable desde Hugging Face.
- Licencia no declarada; no se puede asumir uso comercial permitido.
- Sesgos conocidos: no documentados; los datos de MovieLens introducen sesgos de popularidad y de catalogos historicos.
- Riesgo de alucinacion de titulos: el 1,70 % de las listas evaluadas fueron invalidas (titulos duplicados, fuera del pool o JSON malformado), penalizadas con cero.
- La evaluacion mide reranking sobre un pool controlado de 20 candidatos; la recuperacion del catalogo y la calidad en un entorno real de recomendacion no han sido probadas.
- Una pelicula sin valoracion previa puede seguir siendo atractiva para el usuario, lo que no captura la metrica binaria.
- El estudio no establecio equivalencia entre Rank 1 y Rank 8; no se debe concluir que muestrear una sola lista sea suficiente de forma general.
- Solo ingles; no se documenta comportamiento en otros idiomas.
- El resultado de NDCG@5 es modesto y la comparacion con sistemas de recomendacion clasicos no se incluye en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aeril716/Qwen2.5-7B-MovieLens-Rank1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio GitHub: https://github.com/aeril716/Recsys-Ranking-RL
- Paper de dos paginas: https://github.com/aeril716/Recsys-Ranking-RL/blob/main/paper/One-rollout-or-eight-EN.pdf
- Informe completo: https://github.com/aeril716/Recsys-Ranking-RL/blob/main/reports/Recsys-Ranking-RL-EN.pdf
- Metodologia: https://github.com/aeril716/Recsys-Ranking-RL/blob/main/METHODS.md
- Resultados por semilla: https://github.com/aeril716/Recsys-Ranking-RL/blob/main/results/scores.csv
- Comparaciones emparejadas: https://github.com/aeril716/Recsys-Ranking-RL/blob/main/results/comparisons.csv
- Dataset MovieLens 32M: https://grouplens.org/datasets/movielens/32m/
- Condiciones de uso de MovieLens 32M: https://files.grouplens.org/datasets/movielens/ml-32m-README.html
- Referencia del dataset: https://doi.org/10.1145/2827872
