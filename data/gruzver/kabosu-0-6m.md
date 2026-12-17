# Gruzver/Kabosu-0.6M

## Resumen

Kabosu-0.6M es un codificador congelado de pequeno tamano (615.008 parametros) desarrollado por Gruzver para extraer representaciones de grabaciones de sistemas fisicos. Recibe series temporales de un numero arbitrario de sensores y produce un vector de 256 valores por sensor en una unica pasada, sin calculos externos a la red. Se entrena desde pesos aleatorios, sin etiquetas, sobre senales sinteticas y simulaciones de robot.

El modelo emplea una arquitectura Transformer de tres bloques, anchura 128 y 2 cabezas de atencion, con tokens construidos a partir de parches de 16 muestras y estadisticos derivados (diferencias, media, dispersion y respuestas de 32 filtros aprendidos de 41 muestras). Su relevancia actual radica en que, con 34 veces menos parametros que Saturn-20M, obtiene una puntuacion total superior en el conjunto de evaluacion CAFE (46 conjuntos de datos): 74,82 frente a 74,33, con una mejora estadisticamente significativa en la tarea de identificacion de anomalias.

La licencia Apache 2.0 y el codigo de entrenamiento publico facilitan su reproduccion y uso comercial. El modelo se distribuye como pesos safetensors y esta pensado para tareas de extraccion de caracteristicas en series temporales fisicas, no para generacion de texto ni conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (3 bloques, anchura 128, 2 cabezas de atencion) |
| Parametros totales | 615.008 (0,62M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 posiciones temporales aprendidas (512 muestras); las grabaciones mas largas estiran estas posiciones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con SHA-256) |

## Arquitectura y entrenamiento

Cada sensor se estandariza y se corta en parches de 16 muestras. Un token contiene las muestras del parche, sus diferencias, su media y dispersion, y la media y el maximo de 32 filtros aprendidos de 41 muestras. El nivel y el tamano del sensor se anaden como embedding. Tres bloques Transformer de anchura 128 y 2 cabezas procesan los tokens, con atencion completa entre todos los tokens de todos los sensores. La representacion final se obtiene como media y maximo sobre el tiempo del ultimo bloque, produciendo 256 valores por sensor, identicos para todos los conjuntos de datos. Toda la grabacion se lee en una sola pasada; la red dispone de 32 posiciones temporales aprendidas (512 muestras) que se estiran para grabaciones mas largas.

El entrenamiento se realiza desde pesos aleatorios, sin etiquetas, durante 8.000 pasos (5 a 7 minutos en una GPU RTX 5070 de portatil). Cada lote contiene un 85% de series sinteticas generadas por `generator.py` y un 15% de simulaciones de robot procedentes de dos archivos del subconjunto `simulations` de FactoryNet (licencia MIT, revision fija con sumas de comprobacion). Se emplean tres objetivos: reconocimiento de dos vistas de una misma ventana (contraste), prediccion de un resumen de las siguientes 64 muestras y separacion de embeddings (KoLeo). No se usa ninguna grabacion de CAFE durante el entrenamiento.

## Capacidades

- Extraccion de caracteristicas de series temporales: produce un vector de 256 valores por sensor para grabaciones de sistemas fisicos.
- Entrada de numero arbitrario de sensores, con estandarizacion y embedding de nivel y tamano por sensor.
- Procesamiento de la grabacion completa en una unica pasada de red, sin calculos externos.
- Clasificacion de series temporales (19 conjuntos en CAFE).
- Identificacion de anomalias (12 conjuntos en CAFE).
- Prediccion de eventos (15 conjuntos en CAFE).
- Aprendizaje autosupervisado sin etiquetas.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Monitorizacion industrial de sensores: el modelo puede procesar grabaciones de multiples sensores de maquinaria y generar embeddings de 256 valores por sensor que alimenten un clasificador de estados operativos o de fallos, aprovechando su entrenamiento con simulaciones de robot de FactoryNet.
- Deteccion de anomalias en sistemas fisicos: los embeddings pueden compararse contra una distribucion de referencia para identificar comportamientos atipicos, tarea en la que el modelo obtiene 67,15 puntos en CAFE, su mayor ventaja frente a Saturn-20M (+1,24).
- Prediccion de eventos en series temporales: con 73,30 puntos en la tarea de forecasting events de CAFE, el modelo es adecuado para anticipar eventos futuros a partir de ventanas de 64 muestras.
- Clasificacion de senales sismicas y de vibracion: aunque el modelo pierde 8 puntos en `lendb` (registros sismicos cortos), sigue siendo util para clasificar senales de sensores fisicos con un codificador de 0,62M parametros desplegable en entornos con recursos limitados.
- Prototipado rapido en investigacion: el entrenamiento completo dura entre 5 y 7 minutos en una GPU de portatil, lo que permite reproducir y ajustar el modelo para nuevos dominios de sensores con coste minimo.
- Extraccion de caracteristicas en dispositivos con restricciones de memoria: con 615.008 parametros y pesos safetensors, el modelo cabe en memoria muy reducida y puede ejecutarse en CPU o GPU de gama baja.
- Pipeline de analisis de grabaciones de laboratorio: el codificador procesa grabaciones completas en una pasada y produce representaciones homogeneas de 256 valores por sensor, independientes del conjunto de datos, lo que simplifica la integracion en pipelines de analisis.

## Benchmarks y rendimiento

Resultados en CAFE (46 conjuntos de datos). Puntuaciones normalizadas respecto al azar (x100) con intervalos de confianza del 95% sobre 10.000 muestras compartidas del material de test. C: clasificacion (19 conjuntos), A: identificacion de anomalias (12), FE: prediccion de eventos (15).

| Modelo | Parametros | Total | C | A | FE |
|---|---:|---:|---:|---:|---:|
| Kabosu-0.6M | 0,62M | 74,82 [74,30; 75,29] | 84,00 | 67,15 | 73,30 |
| Kabosu-0.6M reentrenado con `train.py` | 0,62M | 74,72 [74,19; 75,21] | 83,64 | 67,19 | 73,35 |
| Saturn-20M | 20,8M | 74,33 [73,80; 74,82] | 84,08 | 65,92 | 72,99 |
| Saturn-10M | 10,6M | 74,08 [73,55; 74,57] | 83,81 | 65,93 | 72,49 |
| Saturn-1M | 0,97M | 73,37 [72,86; 73,84] | 82,44 | 65,49 | 72,19 |

Diferencia Kabosu-0.6M menos Saturn-20M:

| Comparacion | Total |
|---|---:|
| 46 conjuntos, muestras compartidas | +0,49 [+0,19; +0,78] |
| 22 conjuntos publicos nunca usados en desarrollo | +0,50 [+0,14; +0,88] |
| 46 conjuntos, remuestreo tambien | +0,49 [-0,34; +1,30] |

La ventaja procede de la tarea de anomalias (+1,24); la clasificacion esta practicamente empatada (-0,08). La mayor perdida se da en `lendb`, registros sismicos cortos (-8 puntos). Cuando se remuestrean tambien los conjuntos de datos, el intervalo incluye cero, por lo que la superioridad no esta demostrada fuera de estos 46 conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 615.008 parametros en safetensors, el modelo ocupa menos de 3 MB en precision completa (no se proporciona una cifra oficial de VRAM).
- GPU recomendadas: no disponible; el modelo cabe en cualquier GPU consumer actual y tambien en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer (el entrenamiento completo se ejecuta en una RTX 5070 de portatil en 5 a 7 minutos).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el despliegue se realiza mediante `network.py` y `example.py` del repositorio, o generando un encoder de un solo archivo con `make_encoder.py`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Total CAFE | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Kabosu-0.6M | 0,62M | 32 posiciones (512 muestras) | 74,82 | Apache 2.0 | Hugging Face y GitHub |
| Saturn-20M | 20,8M | no disponible | 74,33 | no disponible | liberado con CAFE |
| Saturn-10M | 10,6M | no disponible | 74,08 | no disponible | liberado con CAFE |
| Saturn-1M | 0,97M | no disponible | 73,37 | no disponible | liberado con CAFE |

Kabosu-0.6M supera a Saturn-20M en el total de CAFE con 34 veces menos parametros, con una ventaja estadisticamente significativa en anomalias y practicamente empatado en clasificacion. Frente a Saturn-1M, de tamano comparable (0,97M), la diferencia es de +1,45 puntos.

## Limitaciones y advertencias

- Dos entrenamientos que solo difieren en la semilla pueden variar en torno a 0,3 puntos.
- El generador sintetico produce ruido mediante una transformada de Fourier circular, lo que provoca una pequena filtracion del futuro hacia la parte observada durante el entrenamiento. Un generador corregido dio puntuaciones equivalentes dentro del ruido.
- Si la longitud de una grabacion no es multiplo de 16, sus ultimas muestras no se leen. Las grabaciones deben tener al menos 16 muestras.
- La ventaja frente a Saturn-20M no se sostiene cuando se remuestrean los conjuntos de datos (el intervalo de confianza incluye cero).
- La semilla liberada es la mejor de tres en los conjuntos de desarrollo, por lo que su puntuacion en desarrollo es optimista; los 22 conjuntos publicos fuera de desarrollo y la copia reentrenada no presentan este sesgo.
- La eleccion del readout se realizo sobre los conjuntos de desarrollo; con la media del ultimo bloque en solitario, la puntuacion en desarrollo seria 75,56 en lugar de 77,28.
- Perdida notable en `lendb` (registros sismicos cortos, -8 puntos).
- El modelo no es linguistico: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft.

## Enlaces

- Hugging Face: https://huggingface.co/Gruzver/Kabosu-0.6M
- Repositorio GitHub (PhysFM, carpeta kabosu-0.6M): https://github.com/Gruzver/PhysFM/tree/main/kabosu-0.6M
- Tablas de resultados completas: https://github.com/Gruzver/PhysFM/blob/main/kabosu-0.6M/results/comparison.md
- Repositorio CAFE: https://github.com/Forgis-Labs/CAFE
- Conjunto de datos FactoryNet: https://huggingface.co/datasets/Forgis/FactoryNet
