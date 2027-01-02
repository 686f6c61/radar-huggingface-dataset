# lovetech-ai/column-type-detector-base

## Resumen

`lovetech-ai/column-type-detector-base` es un modelo de clasificacion de tipos de columna en tablas, desarrollado por lovetech-ai, que asigna a cada columna de un conjunto tabular una etiqueta semantica entre 73 tipos posibles (correo electronico, codigo postal, precio, latitud, estado de pedido, etc.). Se construye sobre el modelo base `minishlab/potion-base-8M` y se distribuye como ONNX para ejecucion con `onnxruntime`, sin requerir PyTorch.

El modelo resuelve un problema que las bibliotecas de datos no cubren: determinar la semantica de una columna mas alla de su tipo tecnico (por ejemplo, distinguir si una columna de enteros contiene codigos postales, anios o codigos de barras). Acepta valores de celda, encabezados opcionales y columnas vecinas como contexto, y devuelve por columna una de las 73 etiquetas, una de 12 familias amplias, una puntuacion de confianza y un embedding de 256 dimensiones.

Con 19,0 millones de parametros y un peso de unos 18,6 MB en `int8`, esta pensado para integrarse en pipelines de ingesta, catalogacion de datos y perfilado sobre CPU, con un coste de unos 16 ms para una tabla de 20 columnas en un hilo de CPU (27 ms incluyendo el preprocesado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base: `minishlab/potion-base-8M`); tarea de clasificacion tabular |
| Parametros totales | 19.042.132 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8, fp16, fp32 |
| Idiomas soportados | en, de, fr, es, pt, it, nl, pl, sv, tr, ko, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (libreria `onnxruntime`), safetensors |

## Arquitectura y entrenamiento

El modelo parte de `minishlab/potion-base-8M` como backbone congelado y se completa con una cabeza de clasificacion. Los resultados publicados en los evaluadores oficiales WDC SOTAB CTA-91 y VizNet Sato-78 se obtienen con el backbone congelado y una cabeza MLP de dos capas. El modelo consume listas de valores de columna, encabezados opcionales y contexto de columnas vecinas, y produce para cada columna una etiqueta entre 73 tipos, una etiqueta entre 12 familias amplias, una confianza y un embedding de 256 numeros.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card cita dos referencias arXiv en las etiquetas del repositorio (`arXiv:2310.18208` y `arXiv:2104.01785`).

## Capacidades

- Clasificacion semantica de columnas tabulares en 73 tipos finos y 12 familias amplias.
- Inferencia de esquema y anotacion de tipos de columna sobre DataFrames, listas de valores o ficheros CSV.
- Funcionamiento con encabezados ausentes o en varias lenguas: la model card muestra respuestas identicas para una tabla en aleman con y sin encabezados.
- Deteccion de valores numericos que se parecen entre si (codigos postales frente a anios o codigos de barras).
- Rechazo en escenario abierto: puntuacion AUROC de 0,8998 para rechazar columnas que caen en la categoria `other`.
- Salida de embeddings de 256 dimensiones por columna, utiles para busqueda o agrupacion posterior.
- Soporte multilingue declarado para 12 idiomas: en, de, fr, es, pt, it, nl, pl, sv, tr, ko y multilingue.
- Ejecucion en CPU o GPU mediante ONNX Runtime, sin dependencia de PyTorch.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni uso como agente.

## Casos de uso

- Mapeo de CSV subidos por usuarios a un esquema propio: el modelo identifica cada columna entre 73 tipos y permite asociarla automaticamente a los campos del esquema destino antes de validar o cargar.
- Catalogacion y anotacion de data catalogs: a partir de los encabezados opcionales y los valores de muestra, se etiquetan columnas de tablas almacenadas para hacerlas descubribles por tipo y por familia.
- Seleccion de reglas de validacion por columna: al conocer el tipo semantico (codigo postal, precio, fecha, latitud) se pueden aplicar validadores especificos en vez de reglas genericas por dtype.
- Deteccion preliminar de datos personales: el modelo senala columnas que probablemente contienen datos sensibles (correos, telefonos, direcciones) para revision humana; la propia model card advierte de que no debe usarse como unico control, porque omite columnas.
- Perfilado de datos en pipelines de ingesta: al ejecutarse por alrededor de 16-27 ms por tabla de 20 columnas en una sola hebra de CPU, resulta viable procesar bases de datos tabulares grandes en lotes sin GPU.
- Clasificacion con encabezados ausentes o en otro idioma: en ficheros exportados con cabeceras cripticas o en aleman, frances, espanol u otros idiomas declarados, el modelo mantiene la prediccion segun los ejemplos de la model card.
- Enriquecimiento de embeddings para busqueda de tablas: los embeddings de 256 dimensiones por columna permiten agrupar o recuperar columnas similares entre conjuntos de datos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Evaluacion | Metrica | Valor |
|---|---|---|
| RealTableType-Eval (652 tablas reales, 7.939 columnas) | Fine-73 Macro-F1 (INT8 ONNX) | 0,6708 |
| RealTableType-Eval | Fine-73 Micro-F1 (INT8 ONNX) | 0,7293 |
| RealTableType-Eval | Coarse-12 Micro-F1 | 0,8275 |
| RealTableType-Eval | Numeric Lookalikes Macro-F1 (solvable sin encabezado) | 0,8579 |
| RealTableType-Eval | Open-World `other` rejection AUROC | 0,8998 |
| RealTableType-Eval | Real-World ECE (T=1,0, INT8 ONNX) | 0,0933 |
| WDC SOTAB CTA-91 (15.040 columnas test, 91 tipos) | Test All Micro-F1 | 0,8430 |
| WDC SOTAB CTA-91 | Test All Macro-F1 | 0,8124 |
| WDC SOTAB CTA-91 | Missing Values Micro-F1 | 0,8437 |
| WDC SOTAB CTA-91 | Corner Cases Micro-F1 | 0,8037 |
| WDC SOTAB CTA-91 | Format Heterogeneity Macro-F1 | 0,9440 |
| VizNet Sato-78 (32.265 tablas, 72.892 columnas) | 5-Fold CV Micro-F1 | 0,9214 |
| VizNet Sato-78 | 5-Fold CV Macro-F1 | 0,7312 |
| VizNet Sherlock-78 (137.353 columnas test) | Test Micro-F1 | 0,8236 |
| VizNet Sherlock-78 | Test Macro-F1 | 0,7869 |

No se han publicado en la informacion disponible comparaciones numericas frente a otros modelos en estas mismas pruebas.

## Requisitos de hardware

- Inferencia en CPU sin GPU: el modelo esta orientado a CPU con `onnxruntime`; la version `int8` ocupa aproximadamente 18,6 MB.
- Memoria: tamano de pesos de unos 18,6 MB en `int8`, con variantes `fp16` y `fp32` disponibles; el consumo de RAM adicional depende del lote y de la longitud de las columnas procesadas, no disponible como cifra concreta.
- Latencia: alrededor de 16 ms para una tabla de 20 columnas en una sola hebra de CPU, o 27 ms incluyendo el preprocesado, segun la model card.
- GPU: no se detallan requisitos ni modelos recomendados (A100, H100, RTX 4090 u otros); el modelo soporta ejecucion en GPU via ONNX Runtime.
- Caben en cualquier GPU de consumo, y en equipos sin GPU, por su tamano inferior a 20 MB.
- Despliegue: `onnxruntime` con las dependencias `numpy`, `tokenizers` y `huggingface_hub`; el ejemplo de la model card usa un fichero `predictor.py` descargado del repositorio con `hf download`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Existe una variante `tiny` (enlace en la model card) de aproximadamente un tercio del tamano, con alrededor de un punto menos de precision.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica alternativa referenciada es la variante del mismo autor:

| Modelo | Parametros | Tamano | Precision relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lovetech-ai/column-type-detector-base` | 19,0 M | ~18,6 MB (int8) | Referencia | Apache-2.0 | Hugging Face |
| `lovetech-ai/column-type-detector-tiny` | No disponible | Aproximadamente un tercio del base | Aproximadamente un punto por debajo | No disponible en la informacion | Hugging Face |

No se han identificado en la informacion disponible otros modelos de deteccion de tipo de columna con los que comparar parametros, contexto, rendimiento y disponibilidad.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y figuran sin verificar.
- La precision en tipos finos es modesta: 0,6708 de Macro-F1 y 0,7293 de Micro-F1 en 73 tipos sobre tablas reales, aunque sube a 0,8275 de Micro-F1 en las 12 familias amplias.
- El ECE de 0,0933 indica descalibracion apreciable de las confianzas en datos reales con la version `int8`; conviene calibrar o tratar la confianza con cautela.
- La model card advierte de que el modelo omite columnas al senalar posibles datos personales, por lo que no debe usarse como unico control en ese caso.
- No se documentan sesgos concretos ni tasas de alucinacion en la informacion disponible; al ser un clasificador, el riesgo principal es la asignacion erronea de tipo, no la generacion de texto.
- No hay datos sobre el comportamiento con columnas vacias, muy largas o con mezcla de tipos dentro de una misma columna, salvo las metricas de valores ausentes y casos limite del conjunto SOTAB.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- El modelo se distribuye con una libreria `onnxruntime` y un script `predictor.py`; no consta soporte oficial en servidores de inferencia estandar.
- El repositorio muestra 0 descargas y 0 "likes" en el momento de la consulta, lo que indica ausencia de adopcion o validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/column-type-detector-base
- Variante `tiny`: https://huggingface.co/lovetech-ai/column-type-detector-tiny
- Modelo base: https://huggingface.co/minishlab/potion-base-8M
- Referencia arXiv 1: https://arxiv.org/abs/2310.18208
- Referencia arXiv 2: https://arxiv.org/abs/2104.01785
- Conjunto de evaluacion WDC SOTAB CTA-91: no disponible como enlace en la informacion proporcionada
- Conjunto de evaluacion VizNet Sato-78 y Sherlock-78: no disponible como enlace en la informacion proporcionada
- Repositorio de codigo: no disponible como enlace en la informacion proporcionada
- Demo: no disponible como enlace en la informacion proporcionada
