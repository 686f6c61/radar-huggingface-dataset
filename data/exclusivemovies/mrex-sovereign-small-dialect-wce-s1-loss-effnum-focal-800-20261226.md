# ExclusiveMovies/mrex-sovereign-small-dialect-wce-s1-loss-effnum-focal-800-20261226

## Resumen

`mrex-sovereign-small-dialect-wce-s1-loss-effnum-focal-800-20261226` es un punto de control (checkpoint) intermedio del modelo `mrex-sovereign-small-dialect-wce-s1`, un clasificador de dialectos arabes desarrollado por el usuario ExclusiveMovies. No es un modelo de generacion de texto, sino un clasificador de 4 clases dialectales (gulf, levant, msa y una cuarta no detallada) afinado sobre un modelo base propio del mismo autor.

El artefacto documenta un experimento de reajuste de funcion de perdida: pesos de balanceo de clase por numero efectivo de muestras (beta 0.999, Cui et al. 2019) combinados con focal loss (gamma 2, Lin et al. 2017), entrenados durante 800 pasos con AdamW 3e-4, OneCycle, batch 32, longitud de secuencia <= 64 y semilla 13. El propio autor lo publica como un fracaso medido: supera la prueba de aceptacion de macro-F1 (0.3195 frente a 0.2720 del base) pero falla tres de las cinco condiciones pre-registradas, y el aumento de exactitud se debe a un colapso hacia la clase `msa`.

Es relevante para desarrolladores e investigadores porque ejemplifica una practica de documentacion de resultados negativos con metricas por clase y predicciones absolutas, algo poco frecuente en modelos publicados de clasificacion de dialectos arabes. El repositorio ocupa 0.1 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador sobre el modelo base `mrex-sovereign-small-dialect-wce-s1`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible; durante el entrenamiento se uso secuencia <= 64 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles como lista formal; las etiquetas y el entrenamiento apuntan a arabe (variantes gulf, levant y msa) |
| Licencia | Propietaria, Exclusive Movies Ltd. (identificador `proprietary-exclusive-movies-ltd`, dentro de `license: other`) |
| Formato de pesos | No disponible; el campo de libreria indica PyTorch |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni la cabeza de clasificacion. La informacion disponible se limita al procedimiento de entrenamiento del checkpoint: parte de `mrex-sovereign-small-dialect-wce-s1` en el paso 1412 y aplica 800 pasos de ajuste con AdamW a tasa 3e-4, programador OneCycle, tamano de lote 32, secuencias de hasta 64 tokens y semilla 13.

La innovacion tecnica, y a la vez el objeto del estudio, es la funcion de perdida: pesos de clase basados en el numero efectivo de muestras (beta 0.999, segun Cui et al. 2019) mas focal loss con gamma 2 (Lin et al. 2017). El autor explica que la perdida inicial del primer lote (0.388894 frente a 1.29 en las corridas con entropia cruzada simple) refleja el reescalado de ejemplos faciles propio de la focal loss, no una mejora del modelo. No se menciona RLHF, DPO ni datos de preentrenamiento.

## Capacidades

- Clasificacion de texto arabe en cuatro clases dialectales; las metricas reportadas cubren `gulf`, `levant` y `msa`, pero la cuarta clase no se nombra.
- Salida de probabilidades de clase por ejemplo (se usan precision y recall por clase, por lo que el modelo expone predicciones y confianza).
- No es un modelo generativo: no hay indicacion de generacion de texto libre, codigo, matematicas ni vision.
- No se documenta soporte de tool calling, function calling ni ejecucion de agentes.
- No se documenta modo de razonamiento (`thinking mode`), etiquetas think, audio u otras modalidades.
- El autor propio advierte que el modelo se ha degradado como clasificador de dialectos: se comporta mejor como detectora de `msa` que como discriminar de variedades dialectales.

## Casos de uso

- Clasificacion de procedencia dialectal de texto arabe en grandes volumenes: sirve para etiquetar un corpus o enrutar contenido hacia variantes de `msa`, `gulf` o `levant`. Es adecuado para entornos donde la clase mayoritaria domina y se tolera baja precision en las clases dialectales.
- Analisis de moderacion o triaje de contenido arabe por variante regional: con predicciones en 3.000 ejemplos reportadas, un pipeline puede usar la probabilidad de clase como senal de filtrado previa a revision humana, teniendo en cuenta que los falsos positivos en `levant` y `gulf` son altos.
- Documentacion de investigacion reproducible en clasificacion de dialectos: el valor principal del repositorio es servir de referencia metodologica para comparar focal loss y ponderacion por numero efectivo frente a entropia cruzada en un mismo modelo base.
- Deteccion de textos en arabe estandar moderno (`msa`): el experimento eleva la precision de `msa` en volumen (2.011 predicciones frente a 966) y la exactitud global a 0.6173; puede usarse, con cautela, como filtro `msa` frente a dialectal.
- Generacion de conjuntos de datos de evaluacion: las predicciones reportadas y las pruebas de aceptacion pre-registradas permiten construir pruebas de regresion para modelos de clasificacion de dialectos.
- Estudio de sesgos por desbalance de clases: el modelo ilustra el colapso hacia la clase mayoritaria al ponderar con focal loss, y puede usarse como caso de estudio en auditorias de modelos.

## Benchmarks y rendimiento

Datos de la prueba de aceptacion pre-registrada del autor:

| Medida | Base (paso 1412) | Este run | Condicion | Veredicto |
|---|---|---|---|---|
| Macro-F1 en 4 clases | 0.2720 | 0.3195 | >= 0.2720 | PASS |
| Precision / recall `gulf` | 0.2324 / 0.3385 | 0.2500 / 0.0901 | recall igual o mejor con precision no peor | FAIL |
| Predicciones `gulf` | 469 | 116 | - | - |
| Precision `levant` | 0.0155 | 0.0259 | > 0.10 | FAIL |
| Predicciones `levant` | 388 | 232 | - | - |
| Precision `msa` | 0.8634 | 0.8240 | >= 0.8634 | FAIL |
| Predicciones `msa` | 966 | 2011 | - | - |
| Exactitud | no reportada | 0.6173 | - | - |

Sobre un total de 3.000 ejemplos evaluados. No se han publicado resultados de benchmarks estandar (MMLU, HUMANEVAL, GSM8K u similares) en la informacion disponible; el modelo no es generativo, por lo que esas metricas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0.1 GB, lo que sugiere un modelo pequeno, pero no se publica el numero de parametros ni la precision de los pesos.
- GPU recomendadas: no disponibles. Por el tamano del artefacto, la inferencia cabe previsiblemente en cualquier GPU de consumo, pero no hay datos que lo confirmen.
- Cabe en GPU de consumo: probablemente si, segun el tamano del repositorio (0.1 GB); falta confirmacion del autor.
- Opciones de despliegue: no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI. La libreria declarada es PyTorch, por lo que cabe esperar despliegue con `transformers` o codigo PyTorch propio, sin garantias.
- Latencia y throughput: no disponibles. El entrenamiento uso secuencia <= 64 y lotes de 32, lo que da una referencia del orden de magnitud de las entradas esperadas.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Este checkpoint | Clasificador de dialectos arabes | No disponible | No disponible | Macro-F1 0.3195 en 4 clases; exactitud 0.6173 | Propietaria, Exclusive Movies Ltd. |
| `mrex-sovereign-small-dialect-wce-s1` (base, paso 1412) | Clasificador de dialectos arabes | No disponible | No disponible | Macro-F1 0.2720 | No disponible |
| Otros clasificadores de dialectos arabes | - | - | - | - | No disponible |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion proporcionada; la unica comparacion documentada es la del propio autor contra su modelo base.

## Limitaciones y advertencias

- El experimento declara explicitamente su propio fracaso: falla 3 de las 5 condiciones pre-registradas (recall de `gulf` con precision comparable, precision de `levant` > 0.10 y precision de `msa` >= 0.8634).
- Colapso hacia la clase `msa`: las predicciones de `msa` pasan de 966 a 2.011 de 3.000 ejemplos, lo que explica la subida de exactitud a 0.6173 sin mejora real en la clasificacion dialectal.
- Precision extremadamente baja en `levant` (0.0259), lo que implica que alrededor del 97% de las predicciones de esa clase son falsas.
- Recall de `gulf` se desploma de 0.3385 a 0.0901; el modelo "compra precision con silencio", en palabras del autor.
- Riesgo de alucinacion no aplica a un clasificador, pero si existe riesgo de etiquetado erroneo sistematico.
- Sesgos: no documentados de forma explicita; cabe esperar sesgo hacia variedades mayoritarias o hacia `msa` por el desbalance del corpus de entrenamiento, segun el propio analisis del experimento.
- Restricciones de licencia: licencia propietaria de Exclusive Movies Ltd. (`proprietary-exclusive-movies-ltd`), lo que impide asumir uso comercial o redistribucion sin revisar el archivo `LICENSE`.
- No se publican idiomas soportados formalmente; las clases reportadas cubren solo variantes del arabe (`gulf`, `levant`, `msa`) y una clase sin identificar.
- No hay datos de parametros, cuantizacion ni contexto, lo que dificulta planificar presupuesto de hardware o integracion en produccion.
- Es un checkpoint intermedio de un experimento fallido, no un modelo recomendado para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-sovereign-small-dialect-wce-s1-loss-effnum-focal-800-20261226
- Referencia de ponderacion por numero efectivo: Cui et al. 2019 (citado en la model card, sin enlace proporcionado)
- Referencia de focal loss: Lin et al. 2017 (citado en la model card, sin enlace proporcionado)
- Licencia del repositorio: archivo `LICENSE` dentro del repositorio de Hugging Face
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la informacion disponible.
