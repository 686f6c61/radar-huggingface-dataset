# moteml/spend

## Resumen

MoteML label-spend 0.3.0 es un modelo de clasificación de texto en inglés, desarrollado por MoteML, que asigna líneas de compra (descripciones de productos o servicios en pedidos y facturas) a una de 25 categorías de gasto. Forma parte de la familia Label de MoteML, orientada a etiquetar filas de datos con categorías estándar dentro de pipelines de datos (junto a las familias Read y Match). Está pensado para software de finanzas, cuentas a pagar y compras que necesita ordenar líneas de gasto para análisis de spend.

El modelo se construye sobre sentence-transformers/all-MiniLM-L12-v2 y se distribuye en formato ONNX con un tamaño aproximado de 40 MB y 33 millones de parámetros. Su propuesta principal es la eficiencia: funciona en CPU de portátil con unos 3,5-11 ms por línea según el modo de inferencia, sin coste por línea ni necesidad de API externa, de modo que los datos de compra permanecen en la máquina del usuario. Devuelve una categoría, una puntuación de confianza y una marca de revisión humana para las líneas dudosas, con un umbral configurable (`review_below`).

Es relevante ahora porque ofrece una alternativa ligera y de licencia Apache 2.0 a modelos generales de clasificación zero-shot (como GLiNER) y a clasificadores más pesados, con métricas publicadas sobre datos reales del sector público estadounidense (contratos federales y compras del estado de California) y sobre líneas sintéticas de estilo empresarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de sentence-transformers/all-MiniLM-L12-v2, exportado a ONNX |
| Parametros totales | 33 millones (aproximadamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribucion en ONNX; el detalle de cuantizacion no se especifica) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,0 GB (aproximadamente 40 MB segun la model card) |
| Numero de categorias | 25 categorias de gasto |
| Pipeline | text-classification |
| Libreria | onnx |
| Modelo base | sentence-transformers/all-MiniLM-L12-v2 |

## Arquitectura y entrenamiento

El modelo parte de sentence-transformers/all-MiniLM-L12-v2, un encoder transformer compacto de 12 capas y 33 millones de parámetros, y se exporta a ONNX para inferencia en CPU. Sobre esa base se ha entrenado una cabeza de clasificación que mapea la descripción de una línea de compra a una de 25 categorías de gasto, devolviendo además una confianza calibrada que permite decidir qué líneas requieren revisión humana.

Los datos de entrenamiento proceden de fuentes públicas en dominio público: 705.444 descripciones distintas de adjudicaciones de contratos federales de EE. UU. del año fiscal 2025 (USAspending.gov), etiquetadas a partir del Product and Service Code federal agregado en 25 categorías; 133.060 líneas de pedidos de agencias estatales de California entre 2012 y 2015, cuyos códigos UNSPSC se mapearon a las mismas 25 categorías; y 43.977 líneas de estilo empresarial generadas sintéticamente (la model card se interrumpe en este punto, por lo que no se detalla el resto de la composición). No se especifican en la información disponible detalles sobre el procedimiento de ajuste fino, funciones de pérdida ni calibración de la confianza.

## Capacidades

- Clasificación de texto en inglés: asigna una línea de compra a una de 25 categorías de gasto (por ejemplo, suministros de oficina, equipamiento industrial y MRO, operaciones de instalaciones, hardware y software de TI, alquiler de equipos, suministros médicos y de laboratorio, mantenimiento e instalación de equipos).
- Puntuación de confianza por predicción, con umbral configurable (`review_below`) para derivar a revisión humana las líneas dudosas.
- Detección de líneas no clasificables o basura (por ejemplo, "MISC" o números sueltos), que se marcan para revisión.
- Inferencia en CPU sin API externa, con coste por línea nulo y datos que permanecen en local.
- Procesamiento por lotes y modo línea a línea.
- Interfaz de línea de comandos para etiquetar ficheros completos (`moteml label spend purchases.csv --column description --out labeled.csv`).
- No dispone de capacidades de generación de texto, razonamiento multi-paso, tool calling, visión ni audio: es un clasificador, no un modelo generativo.
- Capacidad multilingüe: no; únicamente inglés.

## Casos de uso

- Clasificación de líneas de pedido en cuentas a pagar: el modelo recibe la descripción de cada línea de un pedido o factura y la asigna a una de las 25 categorías de gasto, permitiendo construir informes de spend por categoría sin intervención manual en la mayoría de las líneas. Es adecuado por su coste nulo por línea y su velocidad (3,5 ms por línea en lotes).
- Análisis de gasto en compras públicas o corporativas: permite agregar automáticamente cientos de miles de descripciones históricas (contratos, pedidos) en categorías homogéneas para detectar concentración de proveedores o desviaciones de gasto, aprovechando que el modelo se entrenó con datos de contratos federales y estatales reales.
- Enrutamiento con revisión humana en flujos de aprobación: gracias al umbral `review_below`, las líneas con confianza alta se aprueban o etiquetan automáticamente y las dudosas se envían a un revisor, reduciendo la carga manual (en las pruebas publicadas, alrededor del 43-59 % de las líneas se etiquetan sin revisión con una precisión del 95-99 % entre las confiables).
- Integración en software de gestión de compras o ERP: el modelo se distribuye en ONNX y se carga con `pip install moteml`, por lo que puede embeberse en un servicio interno o en una aplicación de escritorio sin dependencias de nube ni claves de API, manteniendo los datos de compra en la infraestructura del cliente.
- Limpieza y normalización de datos históricos: para organizaciones que migran datos de compras de sistemas antiguos con descripciones heterogéneas, el modelo etiqueta las líneas y marca las que no puede clasificar, facilitando la conciliación con códigos estándar (UNSPSC u otros) antes de la migración.
- Detección de líneas anómalas o basura en facturas: el modelo marca con confianza baja descripciones como "MISC", números sueltos o referencias internas ("PO 77812 LINE 3"); en las pruebas con líneas sintéticas, marcó entre el 97,5 % y el 100 % de las líneas basura según el generador, lo que resulta útil para controles de calidad previos al pago.
- Clasificación en entornos con recursos limitados: al ejecutarse en CPU de portátil con 40 MB de peso, es viable en estaciones de trabajo sin GPU, portátiles de auditores o contenedores pequeños en el borde, donde modelos de cientos de millones de parámetros serían inviables por latencia (por ejemplo, GLiNER2.5-Decide tarda 189,4 ms por línea frente a 3,5 ms).

## Benchmarks y rendimiento

La model card publica resultados sobre cuatro conjuntos de prueba. "Etiquetado sin revisión" es la proporción de líneas que el modelo considera seguras con el ajuste por defecto; "correcto entre esas" es la precisión sobre esas líneas confiables.

| Prueba | Lineas | Correcto global | Etiquetado sin revision | Correcto entre esas |
|---|---|---|---|---|
| Lineas de estilo empresarial, industrias no vistas (4 ficheros, media) | 1.917 | 76,4 % | 43,2 % | 95,1 % |
| Lineas reales de compradores del estado de California | 1.618 | 89,6 % | 59,1 % | 98,7 % |
| Lineas reales de contratos federales, etiquetas limpias | 1.649 | 89,8 % | 57,6 % | 99,4 % |
| Lineas federales revisadas una a una | 266 | 81,2 % | 48,9 % | 96,2 % |

Desglose de los ficheros de estilo empresarial por generador:

| Generado por | Lineas | Correcto global | Etiquetado sin revision | Correcto entre esas | Lineas basura marcadas |
|---|---|---|---|---|---|
| ChatGPT | 510 | 70,6 % | 26,3 % | 98,5 % | 97,5 % de 40 |
| DeepSeek | 491 | 81,5 % | 54,4 % | 95,5 % | 100,0 % de 16 |
| Gemini | 510 | 77,5 % | 44,9 % | 92,6 % | 100,0 % de 40 |
| Grok | 406 | 76,1 % | 47,3 % | 93,8 % | 100,0 % de 24 |

Comparativa con alternativas gratuitas, misma máquina y solo CPU (medido el 2026-12-04):

| Modelo | Tamano | Evaluacion | Estilo empresarial | California | Federal | ms por linea |
|---|---|---|---|---|---|---|
| label-spend 0.3.0 | 40 MB, 33M parametros | exacta, 25 categorias | 76,4 % | 89,6 % | 89,8 % | 3,5 |
| label-spend 0.3.0 | 40 MB, 33M parametros | permisiva, 14 grupos amplios | 91,0 % | 94,6 % | 94,8 % | 3,5 |
| spendcoder-distilroberta | 82M parametros | permisiva, 14 grupos amplios | 57,0 % | 60,4 % | 57,4 % | 10,6 |
| GLiNER2.5-small, sin entrenar | 74M parametros | exacta, 25 categorias | 37,3 % | 29,5 % | 34,4 % | 59,4 |
| GLiNER2.5-Decide, sin entrenar | 340M parametros | exacta, 25 categorias | 53,7 % | 48,8 % | 48,1 % | 189,4 |

Ajuste del umbral `review_below`:

| `review_below` | Empresarial: etiquetado | Correcto | California: etiquetado | Correcto | Federal: etiquetado | Correcto |
|---|---|---|---|---|---|---|
| 0,4214 | 78,7 % | 85,2 % | 87,5 % | 94,6 % | 87,7 % | 94,5 % |
| 0,5171 | 64,9 % | 89,7 % | 78,9 % | 96,7 % | 78,5 % | 96,6 % |
| 0,5729 | 58,0 % | 91,6 % | 74,0 % | 97,3 % | 72,3 % | 97,8 % |
| 0,6928 (por defecto) | 43,2 % | 95,1 % | 59,1 % | 98,7 % | 57,6 % | 99,4 % |

## Requisitos de hardware

- Inferencia en CPU: el modelo está pensado para ejecutarse en CPU; la model card indica que funciona en un portátil con unos 11 ms por línea de forma individual y unos 4 ms por línea en lotes (la tabla comparativa mide 3,5 ms por línea).
- Memoria: el repositorio ocupa aproximadamente 40 MB (peso del modelo ONNX), por lo que el consumo de memoria es reducido y no requiere VRAM dedicada.
- GPU: no se especifican GPU recomendadas ni requisitos de VRAM; el modelo está orientado a CPU y no se documenta su rendimiento en GPU.
- Compatibilidad con GPU de consumo: no se indica; al distribuirse en ONNX, podría ejecutarse con proveedores de ejecución ONNX Runtime, pero no hay datos publicados de latencia en GPU.
- Opciones de despliegue: paquete `moteml` (`pip install moteml`, `moteml.load("label-spend")`), ejecución como librería Python o mediante la CLI `moteml label spend`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de clasificador.
- Latencia y throughput: 11 ms por línea en modo individual y 4 ms por línea en lotes (3,5 ms por línea en la comparativa), medidos en CPU. No se especifica el modelo de CPU utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Rendimiento (exacto, 25 categorias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| moteml/spend (label-spend 0.3.0) | 33M | 40 MB | No disponible | 76,4 % empresarial / 89,6 % California / 89,8 % federal | Apache 2.0 | Hugging Face, ONNX, paquete moteml |
| spendcoder-distilroberta | 82M | No disponible | No disponible | 57,0 % / 60,4 % / 57,4 % (evaluacion permisiva, 14 grupos) | No disponible | No disponible |
| GLiNER2.5-small (sin entrenar) | 74M | No disponible | No disponible | 37,3 % / 29,5 % / 34,4 % | No disponible | Uso zero-shot sin ajuste |
| GLiNER2.5-Decide (sin entrenar) | 340M | No disponible | No disponible | 53,7 % / 48,8 % / 48,1 % | No disponible | Uso zero-shot sin ajuste |

Notas: spendcoder-distilroberta utiliza 14 grupos amplios propios, por lo que se evalúa con regla permisiva; bajo la misma regla, label-spend 0.3.0 obtiene 91,0 % / 94,6 % / 94,8 %. GLiNER2.5 se usó tal cual, con los nombres de las 25 categorías y sin entrenamiento; sus creadores indican que puede ajustarse con pocos ejemplos, algo que no se probó. No se dispone de datos de contexto ni de licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés; las descripciones en otros idiomas no están soportadas.
- Rendimiento inferior en vocabulario empresarial no visto: en líneas de estilo empresarial de industrias no presentes en el entrenamiento, la precisión global baja al 76,4 % y solo el 43,2 % se etiqueta sin revisión con el umbral por defecto.
- Dependencia de la revisión humana: con el ajuste por defecto, entre el 40 % y el 57 % de las líneas se derivan a revisión; bajar el umbral aumenta la cobertura pero reduce la precisión (hasta 85,2 % en estilo empresarial con `review_below` = 0,4214).
- Riesgo de clasificación errónea en líneas ambiguas o basura: descripciones como "MISC" o referencias internas reciben categorías con confianza baja; el modelo las marca, pero no las rechaza, por lo que el flujo debe gestionar la revisión.
- Sesgos de los datos de entrenamiento: los datos proceden de contratos federales de EE. UU. y compras del estado de California; el esquema de 25 categorías refleja esa agregación y puede no encajar con taxonomías corporativas o de otros países.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: la model card está incompleta en la sección de entrenamiento (se corta en la descripción de las líneas sintéticas), no se documenta la longitud máxima de entrada, la calibración de la confianza ni el rendimiento en GPU; conviene validar el umbral `review_below` con datos propios antes de desplegar.
- El modelo es un clasificador cerrado de 25 categorías: no genera explicaciones, no admite nuevas categorías sin reentrenamiento y no realiza razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/spend
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- Fuente de datos federales: https://www.usaspending.gov
- Paquete Python: `pip install moteml` (no se proporciona URL del repositorio en la información disponible)
