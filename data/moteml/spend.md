# moteml/spend

## Resumen

MoteML spend 0.3.0 es un clasificador de texto especializado en lineas de compra (purchase lines) para software de finanzas, cuentas por pagar y compras. Desarrollado por moteml, toma una descripcion de linea de compra como `BRG BALL 6204-2RS 20X47X14` y la asigna a una de 25 categorias de gasto (spend categories), devolviendo ademas una puntuacion de confianza y una marca para las lineas que requieren revision humana.

El modelo parte de `sentence-transformers/all-MiniLM-L12-v2` como base y se distribuye en formato ONNX con un peso de aproximadamente 40 MB y 33 millones de parametros. Esta disenado para ejecutarse en CPU de portatil, con una latencia de unos 11 ms por linea en inferencia individual y unos 4 ms por linea en lotes, sin necesidad de clave de API ni coste por linea, manteniendo los datos de compra en la maquina local.

Su relevancia radica en que aborda una tarea concreta y costosa en el ambito financiero (la categorizacion de gasto para analisis de spend) con un modelo pequeno, ligero y de licencia Apache 2.0, entrenado sobre datos publicos de contratacion federal estadounidense y estatal de California. Solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de all-MiniLM-L12-v2), exportado a ONNX |
| Parametros totales | 33 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el tamano de 40 MB sugiere cuantizacion, pero no se especifica) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del repo | 0.0 GB (segun Hugging Face) |
| Etiquetas de categoria | 25 categorias de gasto |
| Latencia | ~11 ms/linea individual, ~4 ms/linea en lotes (CPU) |

## Arquitectura y entrenamiento

El modelo se construye sobre `sentence-transformers/all-MiniLM-L12-v2`, un transformer encoder de 12 capas y 33 millones de parametros, exportado a ONNX para inferencia en CPU. La tarea es de clasificacion de texto en 25 categorias de gasto, con salida de confianza por linea y un umbral configurable (`review_below`) por debajo del cual la linea se marca para revision humana.

El entrenamiento combina tres fuentes: 705.444 descripciones distintas de compras de contratos federales de EE. UU. del ano fiscal 2025 (USAspending.gov, dominio publico), cuyas etiquetas provienen del Product and Service Code federal agregado a 25 categorias; 133.060 lineas de ordenes de compra de agencias estatales de California entre 2012 y 2015 (dominio publico), con codigos UNSPSC mapeados a las mismas 25 categorias; y 43.977 lineas de estilo empresarial generadas por un modelo grande abierto (Qwen3.8-27B, Apache 2.0) simulando empresas de 121 industrias, conservando solo aquellas en las que el modelo generador volvio a predecir la misma categoria al mostrarsela sin etiqueta. No se detalla si hubo RLHF o DPO; el proceso descrito es de entrenamiento supervisado con filtrado de datos sinteticos.

## Capacidades

- Clasificacion de lineas de compra en 25 categorias de gasto (spend classification).
- Salida de puntuacion de confianza por linea.
- Marcado automatico de lineas dudosas para revision humana mediante umbral configurable (`review_below`).
- Procesamiento por lotes y por linea con latencia baja en CPU.
- Etiquetado de ficheros completos desde linea de comandos (`moteml spend purchases.csv --column description --out labeled.csv`).
- Deteccion de lineas no clasificables o basura (por ejemplo `MISC` o numeros sueltos) mediante la marca de revision.
- Capacidad multilingue: no disponible; solo ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Analisis de gasto (spend analysis) en software financiero: el modelo clasifica automaticamente cada linea de compra en una de las 25 categorias, permitiendo agregar el gasto por categoria sin intervencion manual y con latencia de milisegundos por linea.
- Cuentas por pagar (accounts payable): integrado en el flujo de alta de facturas, asigna categoria a cada linea entrante y envia a revision solo las lineas con confianza baja, reduciendo el trabajo manual segun el umbral configurado (por ejemplo, con `review_below` 0.6928 se revisa el 43,2 % en lineas de estilo empresarial con un 95,1 % de acierto entre las no revisadas).
- Procesamiento por lotes de ficheros historicos: mediante el comando `moteml spend`, se puede etiquetar un CSV completo de compras para migraciones o auditorias, manteniendo los datos en local sin coste por linea.
- Clasificacion de compras del sector publico: entrenado sobre datos federales y estatales de California, es adecuado para categorizar lineas de contratacion publica con una precision reportada de en torno al 90 % en lineas reales de ese dominio.
- Enriquecimiento de datos en pipelines de procurement: el modelo puede ejecutarse en CPU dentro de un pipeline ETL para etiquetar descripciones antes de cargarlas en un data warehouse, sin dependencia de servicios externos ni claves de API.
- Deteccion de lineas anomalas o incompletas: la marca de revision identifica descripciones como `MISC`, `PO 77812 LINE 3` o numeros sueltos, que pueden derivarse a un humano o a un proceso de limpieza de datos.
- Clasificacion en entornos con restricciones de privacidad: al ejecutarse localmente en CPU y sin API, es apto para organizaciones que no pueden enviar datos de compras a servicios en la nube.

## Benchmarks y rendimiento

Resultados reportados en la model card (precision global, porcentaje etiquetado sin revision y acierto entre las lineas no revisadas):

| Test | Lineas | Acierto global | Etiquetado sin revision | Acierto entre no revisadas |
|---|---|---|---|---|
| Lineas estilo empresarial, industrias no vistas (media de 4 ficheros) | 1.917 | 76,4 % | 43,2 % | 95,1 % |
| Lineas reales de compradores del estado de California | 1.618 | 89,6 % | 59,1 % | 98,7 % |
| Lineas reales de contratos federales, etiquetas limpias | 1.649 | 89,8 % | 57,6 % | 99,4 % |
| Lineas federales revisadas una a una | 266 | 81,2 % | 48,9 % | 96,2 % |

Desglose por generador en los ficheros de estilo empresarial:

| Generador | Lineas | Acierto global | Etiquetado sin revision | Acierto entre no revisadas | Lineas basura marcadas |
|---|---|---|---|---|---|
| ChatGPT | 510 | 70,6 % | 26,3 % | 98,5 % | 97,5 % de 40 |
| DeepSeek | 491 | 81,5 % | 54,4 % | 95,5 % | 100,0 % de 16 |
| Gemini | 510 | 77,5 % | 44,9 % | 92,6 % | 100,0 % de 40 |
| Grok | 406 | 76,1 % | 47,3 % | 93,8 % | 100,0 % de 24 |

Comparativa con alternativas gratuitas (misma maquina, solo CPU, medida el 2026-12-04):

| Modelo | Tamano | Evaluacion | Estilo empresarial | California | Federal | ms/linea |
|---|---|---|---|---|---|---|
| spend 0.3.0 | 40 MB, 33M parametros | exacta, 25 categorias | 76,4 % | 89,6 % | 89,8 % | 3,5 |
| spend 0.3.0 | 40 MB, 33M parametros | laxa, 14 grupos | 91,0 % | 94,6 % | 94,8 % | 3,5 |
| spendcoder-distilroberta | 82M parametros | laxa, 14 grupos | 57,0 % | 60,4 % | 57,4 % | 10,6 |
| GLiNER2.5-small, sin entrenamiento | 74M parametros | exacta, 25 categorias | 37,3 % | 29,5 % | 34,4 % | 59,4 |
| GLiNER2.5-Decide, sin entrenamiento | 340M parametros | exacta, 25 categorias | 53,7 % | 48,8 % | 48,1 % | 189,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo (40 MB, 33M parametros, ONNX) esta pensado para ejecutarse en CPU.
- GPU recomendadas: no aplica; no se reportan requisitos de GPU.
- Cabe en GPU consumer: si, aunque el diseno objetivo es CPU de portatil.
- Opciones de despliegue: paquete `moteml` (`pip install moteml`), con API Python (`moteml.load("spend")`) y CLI (`moteml spend purchases.csv --column description --out labeled.csv`); el formato ONNX permite otros runtimes ONNX.
- Latencia y throughput: aproximadamente 11 ms por linea en inferencia individual y 4 ms por linea en lotes; en la comparativa se reportan 3,5 ms por linea en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Categorias | Acierto (estilo empresarial / California / Federal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moteml/spend 0.3.0 | 33M | 25 exactas (14 laxas) | 76,4 % / 89,6 % / 89,8 % | Apache 2.0 | Hugging Face, paquete `moteml` |
| spendcoder-distilroberta | 82M | 14 grupos | 57,0 % / 60,4 % / 57,4 % | no disponible | no disponible |
| GLiNER2.5-small (sin entrenamiento) | 74M | cualquiera (25 en la prueba) | 37,3 % / 29,5 % / 34,4 % | no disponible | no disponible |
| GLiNER2.5-Decide (sin entrenamiento) | 340M | cualquiera (25 en la prueba) | 53,7 % / 48,8 % / 48,1 % | no disponible | no disponible |

Nota: GLiNER2.5 es un modelo general de clasificacion con etiquetas arbitrarias, usado tal cual sin ajuste; spendcoder dispone de 14 grupos amplios propios y se evaluo de forma laxa. La comparativa se midio en CPU el 2026-12-04.

## Limitaciones y advertencias

- Solo soporta ingles; las descripciones en otros idiomas no estan cubiertas.
- Entrenado principalmente con datos de contratacion publica de EE. UU. (federal y California); el rendimiento en industrias no vistas baja al 76,4 % de acierto global en lineas de estilo empresarial.
- Riesgo de clasificacion incorrecta en descripciones ambiguas o incompletas; el modelo mitiga esto marcando lineas para revision, pero el umbral debe ajustarse al coste relativo de errores y trabajo manual.
- Las lineas marcadas para revision no son necesariamente erroneas: en el umbral por defecto, el 43,2 % de las lineas de estilo empresarial se derivan a revision.
- No se documentan sesgos especificos; al depender de codigos de compra publicos, puede heredar sesgos de categorizacion de esas fuentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar el cumplimiento de las condiciones de los datos de entrenamiento de origen publico.
- El modelo base es `sentence-transformers/all-MiniLM-L12-v2`; no se especifican la longitud de contexto ni los tipos de cuantizacion, lo que limita la planificacion de despliegues con entradas largas.
- No dispone de tool calling, agentes ni capacidades multimodales; su uso esta acotado a clasificacion de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/spend
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- Fuente de datos federales: https://www.usaspending.gov
- Script de comparativas citado en la model card: `models/spend/3_baselines/rivals.py` (no se proporciona URL)
- Paquete Python: `pip install moteml` (no se proporciona URL del repositorio)
