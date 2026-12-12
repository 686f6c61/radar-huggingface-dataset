# gojiberries/parsernaam

## Resumen

Parsernaam es un modelo especializado en el análisis de nombres de persona: clasifica un nombre de un solo token como `first` o `last`, y un nombre de varios tokens como `first_last` o `last_first`. Lo desarrollan Rajashekar Chintalapati y Gaurav Sood, y se distribuye como paquete Python (`parsernaam>=0.4.0`) con pesos en formato SafeTensors. No es un modelo generativo ni un LLM: es un clasificador tabular de dos LSTMs a nivel de carácter, entrenado para resolver un problema muy concreto de limpieza y normalización de datos.

La relevancia es práctica: en pipelines de datos (registros electorales, bases de clientes, deduplicación, CRM) los campos de nombre llegan en formatos inconsistentes y con frecuencia hay que separar nombre propio y apellido, o detectar el orden. Parsernaam 0.4 ofrece una alternativa reproducible y con licencia MIT, con una evaluación honesta que incluye comparación frente a baselines de frecuencia y frente a versiones históricas del propio paquete.

El modelo es deliberadamente pequeño: dos LSTM de 128 unidades ocultas y 2 capas, longitud de secuencia 47, vocabulario a nivel de carácter. Su ámbito es el inglés y los nombres de registro estadounidenses (Florida para entrenamiento, Carolina del Norte para transferencia geográfica).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos LSTM a nivel de carácter (2 capas, 128 unidades ocultas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 47 caracteres (entrada más larga se trunca) |
| Tipos de cuantizacion | no disponible (pesos SafeTensors en precisión de entrenamiento) |
| Idiomas soportados | inglés (datos de registro de EE. UU.); escrituras nativas no soportadas |
| Licencia | MIT |
| Formato de pesos | SafeTensors |

## Arquitectura y entrenamiento

Dos LSTMs a nivel de carácter resuelven dos tareas: una clasifica nombres de un solo token como `first` o `last`; la otra determina el orden de nombres compuestos (`first_last` o `last_first`). Se usan secuencias empaquetadas y el estado en el último carácter real. El vocabulario reserva el índice 0 para padding, el 1 para desconocido y empieza en 2 para los caracteres. El entrenamiento usó Adam, parada temprana por pérdida de validación, semilla 20260929 y backend MPS; la mejor época fue la 1 para nombres simples y la 2 para ordenación. No se aplicó calibración posterior.

Los datos provienen de los campos de nombre y apellido de registros de votantes de Florida de principios de 2022 (sin datos de la India ni listas del Census). La normalización comparte en entrenamiento e inferencia: casefold Unicode, mayúsculas, descomposición NFKD, eliminación de acentos, filtrado a letras ASCII, apóstrofos, guiones y espacios, colapso de espacios y capitalización tipo title case. Los registros se asignaron a train/validación/calibración/test en proporciones 80/10/5/5 mediante hashes normalizados de apellido, con apellidos disjuntos entre particiones (los nombres propios pueden solaparse). Se muestrearon 400.000 registros del conjunto de entrenamiento. El baseline de frecuencia usa los 12.222.850 registros válidos de Florida asignados a entrenamiento, más que las LSTM.

## Capacidades

- Clasificación de nombres de un solo token en `first` o `last`.
- Determinación del orden en nombres de varios tokens: `first_last` o `last_first`.
- Salida por fila con un diccionario que incluye `name`, `type` y `prob`, preservando la entrada original.
- Normalización robusta de mayúsculas, acentos y caracteres no ASCII en la entrada.
- Predicciones y puntuaciones idénticas ante variantes de capitalización.
- Entradas inválidas, en blanco o solo en escrituras no latinas devuelven `unknown` con puntuación cero.
- Verificación de integridad: el paquete fija un commit de Hugging Face y comprueba hashes SHA-256 de los artefactos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Limpieza de bases de datos de clientes: separar nombre y apellido en un DataFrame con `parse_names` antes de cargar en un CRM, usando la etiqueta `first`/`last` por token.
- Deduplicación de registros: normalizar y comparar nombres con la misma lógica de casefold y eliminación de acentos que usa el modelo, reduciendo falsos negativos por variantes tipográficas.
- Enriquecimiento de formularios: detectar si un usuario ha introducido "García López, Juan" o "Juan García López" y reordenar automáticamente el campo.
- Pipelines de datos electorales o censales: procesar lotes de registros con campos de nombre inconsistentes y obtener una etiqueta `first`/`last` por token con probabilidad asociada.
- Preprocesamiento para modelos de matching: generar una forma canónica del nombre antes de alimentar un sistema de entity resolution o de búsqueda difusa.
- Análisis de calidad de datos: usar las puntuaciones y el ECE reportado para monitorizar la fiabilidad de la clasificación en nuevos lotes y detectar deriva geográfica o de formato.
- Integración en ETL reproducible: el pin de commit y la verificación de hashes permiten fijar la versión del modelo en producción y auditar cambios.

## Benchmarks y rendimiento

El model-index oficial no declara resultados. La model card incluye una evaluación propia sobre registros de Carolina del Norte (transferencia geográfica), con entrada en mayúsculas tal cual:

| Tarea | Mayoría | Lookup de frecuencia FL | Paquete original | Inferencia antigua corregida | Pesos publicados |
|---|---|---|---|---|---|
| Nombres simples ponderados por registro | 50,0% | 84,9% | 54,2% | 80,9% | 90,9% |
| Nombres simples distintos | 41,4% | 66,9% | 51,2% | 87,3% | 79,6% |
| Ordenación de nombres | 50,0% | 87,1% | 53,2% | 98,4% | 96,2% |

ECE de los pesos publicados: 0,008 para nombres simples ponderados por registro, 0,084 para nombres distintos y 0,003 para ordenación (diez bandas de puntuación). En nombres distintos de NC con soporte en el lookup, el baseline de frecuencia alcanza 92,0% frente al 81,3% del modelo publicado. Los informes agregados incluyen precisión por banda, Brier score, log loss, desgloses por soporte, número de palabras, capitalización e intervalos bootstrap.

## Requisitos de hardware

- VRAM estimada: mínima; el modelo son dos LSTM pequeñas (128 unidades, 2 capas) y cabe holgadamente en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en Apple Silicon vía MPS (el entrenamiento usó MPS).
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en entornos sin GPU.
- Despliegue: paquete Python `parsernaam` sobre pandas; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de secuencia de 47 caracteres, la latencia por fila es del orden de microsegundos a milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Parsernaam 0.4 | 2 LSTM carácter, clasificación de nombres | 47 caracteres | MIT | Hugging Face + paquete pip | 90,9% / 79,6% / 96,2% en NC |
| Lookup de frecuencia FL (baseline) | Tabla de frecuencias | no aplica | no disponible | Incluido en la evaluación | 84,9% / 66,9% / 87,1% en NC |
| Paquete original parsernaam (histórico) | Pesos PyTorch históricos | no disponible | MIT | Revisión inmutable en HF | 54,2% / 51,2% / 53,2% en NC |
| Inferencia antigua corregida | Pesos históricos con inferencia fija | no disponible | MIT | Reproducción en la evaluación | 80,9% / 87,3% / 98,4% en NC |

No se dispone de comparación con bibliotecas externas de parsing de nombres (por ejemplo, `probablepeople` o `nameparser`) en la información proporcionada.

## Limitaciones y advertencias

- Las cuatro etiquetas no representan todas las convenciones de nombres; nombres compuestos y nombres que sirven tanto de nombre propio como de apellido pueden confundir al modelo.
- Los datos de entrenamiento son de Florida (2022) y la evaluación de transferencia es de Carolina del Norte; no hay evaluación de calidad con nombres indios ni de otras regiones.
- Las escrituras nativas no están soportadas; la normalización puede eliminar caracteres no admitidos en entradas de escritura mixta.
- El truncamiento a 47 caracteres puede perder información en nombres largos.
- Las puntuaciones son salidas crudas del modelo, no garantías calibradas; el ECE para nombres distintos (0,084) es notablemente peor que para el resto.
- El modelo no infiere etnia, ciudadanía, religión, género, elegibilidad ni identidad; no debe ser la única entrada en decisiones con consecuencias.
- La evaluación histórica del paquete original tenía solapamiento entre train y test, por lo que sus cifras no sostienen afirmaciones de calidad en held-out.
- Licencia MIT permite uso comercial, pero no se distribuyen registros crudos ni filas de muestra con enlace a la fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gojiberries/parsernaam
- Pipeline de entrenamiento: https://github.com/appeler/parsernaam/tree/4f49908137b18239bfc89e18ef4192da2a0d4b55/training
- Evaluación (resumen): evaluation/summary.md (en el repositorio del modelo)
- Evaluación (calibración): evaluation/calibration.csv
- Evaluación (métricas): evaluation/metrics.csv
- Evaluación (JSON): evaluation/evaluation.json
