# moteml/label-spend

## Resumen

`label-spend` es un clasificador de texto en inglés desarrollado por MoteML, primera pieza de su familia Label, orientada a etiquetar filas de datos con categorías estándar en pipelines de datos. El modelo recibe una línea de compra (por ejemplo, `BRG BALL 6204-2RS 20X47X14`) y la asigna a una de 25 categorías de gasto, devolviendo además una puntuación de confianza y una marca de revisión humana para los casos dudosos.

Está construido sobre `sentence-transformers/all-MiniLM-L12-v2` (33 millones de parámetros) y se distribuye como ONNX de unos 40 MB, lo que permite ejecutarlo en CPU de portátil con latencias de aproximadamente 3,5 ms por línea en lote y 11 ms en inferencia individual. Su relevancia radica en que ofrece una alternativa local, sin coste por línea ni envío de datos a terceros, para software de finanzas, cuentas a pagar y compras que necesita clasificar gasto de forma automática.

La licencia es Apache 2.0 y el modelo es solo inglés. El autor declara un 89,6 % de acierto exacto en la categoría correcta sobre 1.618 líneas reales de compras del estado de California, frente al 48,8 % de un modelo generalista de 340 millones de parámetros usado sin entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de sentence-transformers/all-MiniLM-L12-v2, exportado a ONNX |
| Parametros totales | 33 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX de 40 MB) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tarea | text-classification (clasificación de gasto en 25 categorías) |
| Tamano del repositorio | 0,0 GB |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L12-v2`, un encoder transformer de 12 capas y 33 millones de parámetros, y se ajusta para una tarea de clasificación en 25 categorías de gasto. La salida incluye la categoría predicha, una puntuación de confianza y una marca de revisión cuando la confianza cae por debajo de un umbral configurable (`review_below`, ajustable tras la carga, por ejemplo a 0,57).

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El autor sí publica el conjunto de evaluación `moteml/label-spend-bench`, con líneas reales de compras del estado de California y de contratos federales, además de ficheros de estilo empresarial generados por distintos modelos grandes sobre industrias no vistas durante el entrenamiento. El umbral de revisión permite calibrar el equilibrio entre automatización y precisión: las líneas por encima del umbral se etiquetan sin revisión y las demás se derivan a una persona.

## Capacidades

- Clasificación de texto en inglés en una de 25 categorías de gasto (compras, cuentas a pagar, procurement).
- Devuelve puntuación de confianza por predicción, utilizable para enrutar casos dudosos a revisión humana.
- Umbral de revisión configurable (`review_below`) para ajustar el compromiso entre volumen automatizado y exactitud.
- Ejecución local en CPU sin claves de API ni coste por línea; los datos de compra no salen de la máquina.
- Procesamiento por lotes con latencias de aproximadamente 4 ms por línea y 11 ms en modo individual.
- Interfaz mediante el paquete `moteml` (Python) y comando de línea de comandos `moteml label spend`.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de líneas de gasto en cuentas a pagar: el modelo asigna cada línea de factura o pedido a una de las 25 categorías y marca las de baja confianza para revisión, reduciendo el trabajo manual en equipos de finanzas.
- Análisis de gasto (spend analysis) en compras públicas o privadas: permite agregar automáticamente miles de líneas heterogéneas en categorías homogéneas para informes de gasto por proveedor, departamento o periodo.
- Enriquecimiento de datos en pipelines ETL: integrado como paso de clasificación tras la lectura de ficheros de compras, etiqueta cada fila antes de cargarla en el ERP o en el almacén de datos.
- Detección de líneas anómalas o no clasificables: la confianza baja y la marca de revisión permiten identificar entradas como `MISC` o `PO 77812 LINE 3` que requieren intervención humana.
- Automatización en software de procurement: el modelo se embebe en aplicaciones de compras para sugerir la categoría de gasto al usuario mientras introduce una línea, con latencias de milisegundos en CPU.
- Procesamiento conforme a privacidad de datos: al ejecutarse localmente sin API externa, es adecuado para entornos con requisitos de confidencialidad sobre datos de compras y proveedores.
- Clasificación por lotes desde línea de comandos: `moteml label spend purchases.csv --column description --out labeled.csv` permite etiquetar ficheros completos en una sola pasada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Test | Lineas | Acierto global | Etiquetadas sin revision | Acierto entre esas |
|---|---|---|---|---|
| Lineas de estilo empresarial, industrias no vistas (media de 4 ficheros) | 1.917 | 76,4 % | 43,2 % | 95,1 % |
| Lineas reales de compras del estado de California | 1.618 | 89,6 % | 59,1 % | 98,7 % |
| Lineas reales de contratos federales, etiquetas limpias | 1.649 | 89,8 % | 57,6 % | 99,4 % |
| Lineas federales revisadas una a una | 266 | 81,2 % | 48,9 % | 96,2 % |

Comparativa con alternativas gratuitas, misma máquina, solo CPU, medida el 2026-12-04:

| Modelo | Tamano | Criterio | Estilo empresarial | California | Federal | ms por linea |
|---|---|---|---|---|---|---|
| label-spend 0.3.0 | 40 MB, 33M parametros | categoria exacta de 25 | 76,4 % | 89,6 % | 89,8 % | 3,5 |
| label-spend 0.3.0 | 40 MB, 33M parametros | criterio laxo, 14 grupos | 91,0 % | 94,6 % | 94,8 % | 3,5 |
| spendcoder-distilroberta | 82M parametros | criterio laxo, 14 grupos | 57,0 % | 60,4 % | 57,4 % | 10,6 |
| GLiNER2.5-small, sin entrenamiento | 74M parametros | categoria exacta de 25 | 37,3 % | 29,5 % | 34,4 % | 59,4 |
| GLiNER2.5-Decide, sin entrenamiento | 340M parametros | categoria exacta de 25 | 53,7 % | 48,8 % | 48,1 % | 189,4 |

Desglose por generador de los ficheros de estilo empresarial:

| Escrito por | Lineas | Acierto global | Etiquetadas sin revision | Acierto entre esas | Lineas basura marcadas |
|---|---|---|---|---|---|
| ChatGPT | 510 | 70,6 % | 26,3 % | 98,5 % | 97,5 % de 40 |
| DeepSeek | 491 | 81,5 % | 54,4 % | 95,5 % | 100,0 % de 16 |
| Gemini | 510 | 77,5 % | 44,9 % | 92,6 % | 100,0 % de 40 |
| Grok | 406 | 76,1 % | 47,3 % | 93,8 % | 100,0 % de 24 |

## Requisitos de hardware

- Inferencia en CPU: el modelo está pensado para ejecutarse en CPU de portátil; el repositorio ocupa 40 MB en formato ONNX.
- Latencias declaradas: aproximadamente 11 ms por línea en modo individual y 4 ms por línea en lotes (3,5 ms en la comparativa del autor).
- GPU: no se requiere GPU; no hay datos publicados sobre rendimiento en GPU.
- Despliegue: paquete `moteml` (Python) y línea de comandos `moteml label spend`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Al ser un modelo de 33 millones de parámetros, cabe en cualquier equipo con CPU moderna y memoria RAM convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Criterio | Estilo empresarial | California | Federal | ms por linea | Licencia |
|---|---|---|---|---|---|---|---|
| label-spend 0.3.0 | 33M | categoria exacta de 25 | 76,4 % | 89,6 % | 89,8 % | 3,5 | Apache 2.0 |
| spendcoder-distilroberta | 82M | laxo, 14 grupos | 57,0 % | 60,4 % | 57,4 % | 10,6 | no disponible |
| GLiNER2.5-small | 74M | categoria exacta de 25 | 37,3 % | 29,5 % | 34,4 % | 59,4 | no disponible |
| GLiNER2.5-Decide | 340M | categoria exacta de 25 | 53,7 % | 48,8 % | 48,1 % | 189,4 | no disponible |

Nota del autor: GLiNER2.5 se usó tal cual, sin entrenamiento, con los nombres de las 25 categorías; spendcoder tiene 14 grupos propios y se puntuó de forma laxa, por lo que label-spend se muestra también bajo esa regla (91,0 % / 94,6 % / 94,8 %).

## Limitaciones y advertencias

- Solo soporta inglés; no hay datos sobre otros idiomas.
- El dominio está restringido a clasificación de gasto en 25 categorías; no es un modelo generalista.
- En líneas de estilo empresarial de industrias no vistas el acierto global baja al 76,4 %, y solo el 43,2 % se etiquetan sin revisión.
- El umbral de revisión (`review_below`) debe calibrarse según el coste de error frente al coste de revisión manual.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- Riesgo de alucinación no aplicable como tal, pero sí de clasificación errónea en líneas ambiguas o con abreviaturas poco frecuentes.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta restricciones adicionales ni garantías.
- Al ser un modelo pequeño (33M), la precisión depende fuertemente de la calidad y el formato de la línea de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/label-spend
- Dataset de evaluación: https://huggingface.co/datasets/moteml/label-spend-bench
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
