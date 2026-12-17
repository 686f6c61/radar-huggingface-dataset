# chanind-goodfire/tabicl-v2-bsfs

## Resumen

TabICLv2 BSFs es un conjunto de block-sparse featurizers (BSFs) entrenados sobre las activaciones internas de TabICLv2, un modelo de aprendizaje en contexto (in-context learning) para datos tabulares desarrollado por jingang. Cada BSF se entrena sobre el residual stream a la salida de un bloque transformer concreto del modelo TabICLv2, produciendo un vector disperso de 512 dimensiones por cada fila de la tabla de entrada.

El repositorio lo publica el usuario chanind-goodfire y contiene siete variantes (tanto para el clasificador como para el regresor, en distintos bloques y anchos), cada una con su archivo `model.safetensors` y `config.json`. Su relevancia radica en que permite interpretar y analizar las representaciones internas de TabICLv2 mediante diccionarios dispersos con estructura de bloques, una tecnica util para investigacion de mecanismos internos en modelos tabulares.

El tamano del repositorio es de 0,2 GB y el modelo base es `jingang/TabICL`. No se dispone de informacion sobre licencia, idiomas, pipeline ni metricas de rendimiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (BSF) sobre activaciones de TabICLv2; bloques de 4 atomos con compuerta top-k por bloque (BatchTopK) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `config.json` por carpeta) |

## Arquitectura y entrenamiento

Cada BSF es un featurizer disperso estructurado en bloques de 4 atomos, con una compuerta top-k a nivel de bloque implementada mediante BatchTopK sobre bloques. El ancho corresponde al numero de atomos (4.096 o 8.192) y L0 indica el numero de bloques activos por fila (8 en todas las variantes). La representacion resultante es un vector de 512 dimensiones por fila de tabla, extraido del residual stream a la salida de un bloque ICL concreto de TabICLv2.

Las siete variantes disponibles son:

| Carpeta | Modelo | Sitio | Filas | Ancho | L0 |
|---|---|---|---|---|---|
| `clf_icl11_test_a4096_gs4_l8` | clasificador | bloque ICL 11 (ultimo) | test | 4.096 (1.024 x 4) | 8 |
| `reg_icl11_test_a4096_gs4_l8` | regresor | bloque ICL 11 (ultimo) | test | 4.096 (1.024 x 4) | 8 |
| `clf_icl8_a4096_gs4_l8` | clasificador | bloque ICL 8 | all | 4.096 (1.024 x 4) | 8 |
| `reg_icl5_a4096_gs4_l8` | regresor | bloque ICL 5 | all | 4.096 (1.024 x 4) | 8 |
| `clf_icl11_a8192_gs4_l8` | clasificador | bloque ICL 11 (ultimo) | all | 8.192 (2.048 x 4) | 8 |
| `clf_icl8_a8192_gs4_l8` | clasificador | bloque ICL 8 | all | 8.192 (2.048 x 4) | 8 |
| `reg_icl5_a8192_gs4_l8` | regresor | bloque ICL 5 | all | 8.192 (2.048 x 4) | 8 |

Los checkpoints base empleados para extraer las activaciones son `tabicl-classifier-v2-20260212.ckpt` y `tabicl-regressor-v2-20260212.ckpt`. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Extraccion de representaciones dispersas por fila de tabla a partir de activaciones internas de TabICLv2.
- Soporte para dos tareas: clasificacion (`clf_*`) y regresion (`reg_*`).
- Extraccion desde distintos bloques ICL (bloques 5, 8 y 11), permitiendo analisis por capa.
- Dos anchos configurables: 4.096 y 8.192 atomos, con L0 fijo de 8 bloques activos por fila.
- Uso orientado a interpretabilidad y analisis de mecanismos internos del modelo base.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni multilingues.

## Casos de uso

- Interpretabilidad de modelos tabulares: analizar que caracteristicas del residual stream de TabICLv2 se activan para cada fila de una tabla, usando los BSFs como diccionarios dispersos para identificar patrones por bloque.
- Comparativa entre capas: entrenar o evaluar featurizers en los bloques 5, 8 y 11 para estudiar como evoluciona la representacion de la tabla a lo largo de la red.
- Analisis de clasificacion vs. regresion: comparar los featurizers `clf_*` y `reg_*` para estudiar diferencias en las representaciones aprendidas por cada cabeza.
- Deteccion de caracteristicas relevantes por columna o fila: usar los vectores dispersos de 512 dimensiones para localizar que atomos se activan ante valores atipicos o patrones concretos.
- Investigacion de mecanismos de in-context learning: emplear los BSFs para estudiar como TabICLv2 procesa ejemplos de contexto en tareas tabulares.
- Experimentos de edicion o probing: utilizar los atomos activos como base para sondas lineales o tecnicas de intervencion sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,2 GB, por lo que cada variante individual es de tamano reducido y previsiblemente cabe en GPU consumer.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repo (0,2 GB), aunque no se especifica.
- Opciones de despliegue: no disponible; los pesos estan en `safetensors` con `config.json`, lo que permite cargarlos con librerias estandar de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion recibida.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- Los BSFs dependen de los checkpoints concretos de TabICLv2 (`tabicl-classifier-v2-20260212.ckpt` y `tabicl-regressor-v2-20260212.ckpt`); cambios en el modelo base pueden invalidar las representaciones.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- No se especifican requisitos de preprocesado ni el formato exacto de entrada esperado mas alla de "una fila de tabla".
- Uso previsto fundamentalmente de investigacion e interpretabilidad; no es un modelo generativo ni un clasificador/regresor autonomo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chanind-goodfire/tabicl-v2-bsfs
- Modelo base TabICLv2: https://huggingface.co/jingang/TabICL
