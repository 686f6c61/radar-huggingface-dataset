# moteml/label-spend

## Resumen

MoteML label-spend 0.3.0 es un clasificador de texto especializado en la categorización de líneas de compra (spend classification) para software de finanzas, cuentas a pagar y procurement. Desarrollado por MoteML como primer modelo de su familia Label, toma una descripción de línea de compra —por ejemplo `BRG BALL 6204-2RS 20X47X14`— y la asigna a una de 25 categorías de gasto, devolviendo además una puntuación de confianza y una marca de revisión manual para los casos dudosos.

El modelo se construye sobre `sentence-transformers/all-MiniLM-L12-v2` (33 millones de parámetros) y se distribuye en formato ONNX con un tamaño de repositorio de 40 MB. Está diseñado explícitamente para ejecutarse en CPU de portátil, con una latencia de aproximadamente 11 ms por línea en inferencia individual y unos 4 ms por línea en lotes. No requiere clave de API ni coste por línea, y los datos de compra permanecen en la máquina del usuario.

Su relevancia radica en que aborda un problema muy concreto de la automatización de cuentas a pagar con un modelo pequeño, desplegable localmente y con licencia Apache 2.0, ofreciendo un mecanismo de abstención (flag de revisión) que permite derivar a un humano las líneas de baja confianza en lugar de forzar una clasificación errónea. Está entrenado exclusivamente con datos en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de sentence-transformers/all-MiniLM-L12-v2) con cabeza de clasificación |
| Parametros totales | 33 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte del encoder `sentence-transformers/all-MiniLM-L12-v2`, un transformer de 12 capas y 33 millones de parámetros, sobre el que se añade una cabeza de clasificación para las 25 categorías de gasto. La inferencia se ejecuta mediante ONNX en CPU, lo que permite despliegues ligeros sin GPU. No se detalla en la información disponible si se aplicaron técnicas de destilación adicionales, RLHF o DPO; el modelo base es un MiniLM, habitualmente destilado, pero este extremo no se confirma en la model card.

El entrenamiento combina tres fuentes de datos: 705.444 descripciones de compra distintas procedentes de adjudicaciones de contratos federales de EE. UU. del ejercicio fiscal 2025 (USAspending.gov, dominio público), con etiquetas derivadas del Product and Service Code federal agregadas en 25 categorías; 133.060 líneas de órdenes de compra de agencias estatales de California entre 2012 y 2015 (dominio público), con códigos UNSPSC mapeados a las mismas 25 categorías; y 43.977 líneas de estilo empresarial generadas por modelos de lenguaje. La información proporcionada se interrumpe en este último punto, por lo que la composición completa del conjunto de datos sintéticos no está disponible.

## Capacidades

- Clasificación de texto en 25 categorías de gasto a partir de descripciones de líneas de compra.
- Salida de puntuación de confianza por predicción y marca de revisión (`flagged for review`) para líneas dudosas.
- Umbral de revisión configurable mediante `review_below` para ajustar el equilibrio entre automatización y precisión.
- Inferencia en CPU con latencia baja (aproximadamente 3,5 ms por línea en los benchmarks reportados).
- Ejecución local sin clave de API ni coste por línea, manteniendo los datos en la máquina.
- Procesamiento por lotes de ficheros CSV mediante línea de comandos (`moteml label spend purchases.csv`).
- Interfaz programática en Python a través del paquete `moteml`.
- Capacidad de abstención: detecta y marca líneas no clasificables o ambiguas (por ejemplo `MISC` o números sueltos).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación automática de cuentas a pagar: el modelo procesa cada línea de factura o pedido y la asigna a una de las 25 categorías de gasto, reduciendo el trabajo manual en equipos de finanzas; su umbral de revisión permite derivar solo las líneas dudosas a un humano.
- Análisis de gasto (spend analysis) en procurement: agregar el gasto por categoría a partir de descripciones heterogéneas de proveedores, aprovechando que el modelo tolera abreviaturas y formatos sucios (`BRG BALL 6204-2RS`, `INV 88213 - hvac filtr`).
- Enriquecimiento de datos en pipelines ETL: integrar el modelo como paso de etiquetado dentro de un flujo que lee ficheros de compra y genera salida etiquetada, gracias a su CLI y a su formato ONNX ligero.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en CPU local sin API externa, es adecuado para organizaciones que no pueden enviar datos de compras a servicios en la nube.
- Triaje de contratos públicos: clasificar líneas de adjudicaciones federales o estatales para reporting y conciliación presupuestaria, dado el entrenamiento sobre datos de USAspending y de agencias de California.
- Preprocesamiento para auditoría: marcar automáticamente las líneas de baja confianza para revisión humana, sirviendo como filtro previo en procesos de control interno o cumplimiento.
- Prototipado rápido en software financiero: incorporar clasificación de gasto en una aplicación de gestión de compras sin infraestructura de GPU ni costes de inferencia por llamada.

## Benchmarks y rendimiento

Resultados reportados en la model card (CPU, medidos el 2026-12-04):

| Test | Líneas | Acierto global | Etiquetadas sin revisión | Acierto entre esas |
|---|---|---|---|---|
| Líneas estilo empresa, industrias no vistas (media de 4 ficheros) | 1.917 | 76,4% | 43,2% | 95,1% |
| Líneas reales de compradores del estado de California | 1.618 | 89,6% | 59,1% | 98,7% |
| Líneas reales de contratos federales, etiquetas limpias | 1.649 | 89,8% | 57,6% | 99,4% |
| Líneas federales revisadas una a una | 266 | 81,2% | 48,9% | 96,2% |

Comparativa con alternativas gratuitas sobre las mismas líneas de test:

| Modelo | Tamaño | Modo de puntuación | Estilo empresa | California | Federal | ms por línea |
|---|---|---|---|---|---|---|
| label-spend 0.3.0 | 40 MB, 33M | exacto, 25 categorías | 76,4% | 89,6% | 89,8% | 3,5 |
| label-spend 0.3.0 | 40 MB, 33M | laxo, 14 grupos | 91,0% | 94,6% | 94,8% | 3,5 |
| spendcoder-distilroberta | 82M | laxo, 14 grupos | 57,0% | 60,4% | 57,4% | 10,6 |
| GLiNER2.5-small, sin entrenamiento | 74M | exacto, 25 categorías | 37,3% | 29,5% | 34,4% | 59,4 |
| GLiNER2.5-Decide, sin entrenamiento | 340M | exacto, 25 categorías | 53,7% | 48,8% | 48,1% | 189,4 |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo (40 MB) se ejecuta en CPU.
- GPU recomendadas: no aplica; el diseño es explícitamente para CPU de portátil.
- Cabe en cualquier equipo consumer: el tamaño de 40 MB y 33 millones de parámetros permite ejecución en portátiles convencionales.
- Opciones de despliegue: formato ONNX, paquete Python `moteml` (`pip install moteml`) y CLI `moteml label spend`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 11 ms por línea en inferencia individual y 4 ms por línea en lotes según la model card; 3,5 ms por línea en los benchmarks comparativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Categorías | Acierto (estilo empresa / California / Federal) | Licencia | Despliegue |
|---|---|---|---|---|---|
| label-spend 0.3.0 | 33M | 25 exactas | 76,4% / 89,6% / 89,8% | Apache 2.0 | ONNX, CPU |
| spendcoder-distilroberta | 82M | 14 grupos | 57,0% / 60,4% / 57,4% (laxo) | no disponible | no disponible |
| GLiNER2.5-small | 74M | 25 (sin entrenar) | 37,3% / 29,5% / 34,4% | no disponible | no disponible |
| GLiNER2.5-Decide | 340M | 25 (sin entrenar) | 53,7% / 48,8% / 48,1% | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta rendimiento en otros idiomas.
- El acierto en líneas de estilo empresarial de industrias no vistas cae al 76,4% global (y solo el 43,2% se etiqueta sin revisión con el umbral por defecto), lo que implica dependencia de revisión humana en dominios alejados de los datos de entrenamiento.
- Riesgo de clasificación errónea en líneas ambiguas o no clasificables; el modelo mitiga esto con el flag de revisión, pero no elimina el error.
- Entrenado principalmente sobre datos de contratación pública de EE. UU. (federal y California), lo que puede introducir sesgos hacia ese vocabulario y esas convenciones de codificación.
- El conjunto de datos sintéticos generado por modelos de lenguaje puede introducir sesgos propios de esos generadores.
- La información sobre el número de tokens de entrenamiento, la longitud de contexto y las técnicas de alineación (RLHF/DPO) no está disponible.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene validar el modelo sobre el dominio propio antes de producción, dado el descenso de precisión en industrias no vistas.
- No se documentan garantías de calibración de la confianza fuera de los conjuntos de evaluación reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/label-spend
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- USAspending.gov (fuente de datos federales): https://www.usaspending.gov
- Paquete Python `moteml` (instalación vía `pip install moteml`, sin URL directa en la información disponible)
