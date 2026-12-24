# chanind-goodfire/tabicl-v2-bsfs

## Resumen

TabICLv2 BSFs (block-sparse featurizers) es un conjunto de cuatro featurizers dispersos por bloques entrenados sobre las activaciones del modelo TabICLv2 de jingang, un transformer de clasificacion tabular por in-context learning (ICL). Cada featurizer aprende a representar cada fila de una tabla como un vector disperso de 512 dimensiones a partir del flujo residual de un bloque transformer concreto del modelo base.

El modelo resuelve un problema de interpretabilidad y analisis de representaciones: extraer caracteristicas dispersas y legibles de las activaciones internas de TabICLv2 para entender como el modelo codifica la informacion tabular. La arquitectura de cada featurizer combina atomos agrupados en bloques de 4 con una compuerta top-k por bloques (BatchTopK sobre bloques), con una anchura total de 4.096 dimensiones (1.024 bloques x 4 atomos) y una activacion L0 de 8 bloques por fila.

Es relevante ahora porque los modelos fundacionales tabulares basados en in-context learning estan ganando adopcion, y herramientas como estos featurizers permiten auditar sus representaciones internas, algo poco habitual en la familia de modelos TabICL. El repositorio ocupa aproximadamente 0,1 GB y contiene los pesos en formato `safetensors` junto con un `config.json` por cada carpeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer sobre flujo residual de transformer (atomos en bloques de 4, BatchTopK por bloques) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE; activacion L0 = 8 bloques por fila) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (uso sobre representaciones numericas, no texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (+ config.json) |

## Arquitectura y entrenamiento

Cada featurizer es un autoencoder disperso por bloques entrenado sobre la salida de un bloque transformer de TabICLv2. Concretamente, se entrena sobre el flujo residual a la salida de un bloque ICL del modelo (`tabicl-classifier-v2-20260212.ckpt` y `tabicl-regressor-v2-20260212.ckpt`), tomando un vector de 512 dimensiones por cada fila de la tabla. La codificacion dispersa usa bloques de 4 atomos con una compuerta top-k sobre bloques (BatchTopK), de modo que cada fila activa como maximo 8 bloques (L0 = 8) sobre una anchura de 4.096 dimensiones (1.024 bloques x 4 atomos).

Los cuatro featurizers publicados son: `clf_icl11_test_a4096_gs4_l8` (clasificador, salida del bloque ICL 11, el ultimo, sobre filas de test), `reg_icl11_test_a4096_gs4_l8` (regresor, bloque 11, filas de test), `clf_icl8_a4096_gs4_l8` (clasificador, bloque 8, todas las filas) y `reg_icl5_a4096_gs4_l8` (regresor, bloque 5, todas las filas). La entrada se escala con un `activation_scale` fijo por featurizer (almacenado en `config.json` y como `input_scale` en `model.safetensors`): se codifica `x / activation_scale` y se multiplica la salida del decodificador por `activation_scale` para volver al espacio de activaciones de TabICL.

## Capacidades

- Extraccion de caracteristicas dispersas por fila tabular a partir de activaciones internas de TabICLv2.
- Representacion de cada fila como vector de 512 dimensiones derivado de una codificacion dispersa de 4.096 dimensiones con L0 = 8 bloques.
- Analisis de representaciones internas de un modelo de clasificacion y otro de regresion tabular (bloques 5, 8 y 11).
- Codificacion y decodificacion reversible en el espacio de activaciones mediante el factor `activation_scale`.
- Soporte de multiples bloques transformer y dominios (filas de test o todas las filas, segun el featurizer).
- No dispone de generacion de texto, razonamiento linguistico, tool calling, capacidades de agentes ni multilingues textuales.

## Casos de uso

- Interpretabilidad de modelos tabulares: usar el featurizer para identificar que caracteristicas del flujo residual de TabICLv2 activan cada bloque disperso y asi auditar el comportamiento del modelo base.
- Analisis de saliency en clasificacion tabular: mapear las representaciones de filas de test del clasificador a traves de `clf_icl11_test_a4096_gs4_l8` para localizar patrones discriminativos en predicciones concretas.
- Depuracion de regresiones: inspeccionar las activaciones del bloque 5 en el regresor (`reg_icl5_a4096_gs4_l8`) para detectar caracteristicas anomala o sesgadas durante el entrenamiento o la inferencia.
- Extraccion de features dispersas para downstream: aplicar la representacion de 512 dimensiones por fila como entrada de modelos ligeros de analisis o clustering sobre conjuntos tabulares.
- Investigacion sobre diccionarios dispersos (SAE-like): comparar la estructura top-k por bloques de estos featurizers con otros diccionarios dispersos sobre modelos tabulares fundacionales.
- Monitoreo de deriva en produccion: codificar filas nuevas con los featurizers por bloque para observar cambios en los patrones de activacion respecto a un conjunto de referencia.
- Educacion y documentacion: ilustrar con ejemplos reales como se estructura el flujo residual de un transformer ICL tabular en bloques interpretables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa aproximadamente 0,1 GB, por lo que cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos cientos de MB de VRAM libre; no requiere A100, H100 ni similares.
- Cabe en GPU consumer: si, practicamente en cualquier modelo actual (RTX 3090, RTX 4090, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: carga directa de los `safetensors` con la libreria de Python del usuario (no se especifica framework concreto en la model card); compatibles con cualquier runtime que lea safetensors.
- Latencia y throughput estimados: no disponible, aunque al tratarse de featurizers de 4.096 dimensiones sobre vectores de 512 el coste por fila es muy bajo.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension | Dispersidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabICLv2 BSFs (este) | Featurizer disperso sobre TabICLv2 | 4.096 (L0 = 8 bloques de 4) | Block-sparse BatchTopK | no disponible | Hugging Face (repo 0,1 GB) |
| jingang/TabICL | Modelo base transformer ICL | no disponible | no aplica | no disponible | Hugging Face |
| Otros featurizers/SAE sobre tabulares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion. Debe verificarse en el repositorio antes de integrarlo en produccion.
- Los featurizers estan especificamente entrenados sobre activaciones de TabICLv2 (checkpoints `tabicl-classifier-v2-20260212.ckpt` y `tabicl-regressor-v2-20260212.ckpt`) y no son portables a otros modelos sin reentrenamiento.
- La escala de entrada (`activation_scale`) es fija por featurizer; aplicar una escala incorrecta invalida la representacion.
- Cada featurizer corresponde a un bloque y un dominio de filas (test o todos); usar la combinacion equivocada puede degradar la calidad de la representacion.
- No son modelos de proposito general: no generan texto, no responden preguntas, no soportan tool calling ni agentes.
- El autor no proporciona metricas de reconstruccion, fidelidad o utilidad; cualquier evaluacion de rendimiento debe hacerse por parte del usuario.
- No hay informacion sobre sesgos del modelo base ni sobre el dataset tabular empleado para entrenar los featurizers.
- El repositorio indica 0 descargas y 0 likes en el momento de la consulta, lo que impide inferir adopcion o validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chanind-goodfire/tabicl-v2-bsfs
- Modelo base TabICL: https://huggingface.co/jingang/TabICL
