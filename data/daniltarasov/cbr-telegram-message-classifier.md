# DanilTarasov/cbr-telegram-message-classifier

## Resumen

El modelo `DanilTarasov/cbr-telegram-message-classifier` es un clasificador multietiqueta en ruso construido sobre `ai-forever/ruBert-base` (12 capas, dimensión oculta 768). Lo desarrollan Danil M. Tarasov y Gleb E. Noskov, de la HSE University de Moscú, y su función es determinar cuáles de los cinco mensajes de política del Banco de Rusia (vigentes en el ciclo 2023-2024) aborda un post de Telegram en ruso. Es uno de los dos clasificadores que sustentan el working paper *Three Hours of Echo: Policy-Message Alignment around Bank of Russia Decisions on Telegram*.

El modelo resuelve un problema de medición concreta: cuantificar de forma agregada y descriptiva la frecuencia con la que los canales de Telegram rusos reproducen los mensajes de comunicación del banco central. Cada una de las cinco etiquetas tiene un umbral de trabajo calibrado (entre 0,80 y 0,95) y la salida es una probabilidad independiente por etiqueta mediante activación sigmoide, no una clasificación exclusiva.

Con 178.311.173 parámetros totales y un repositorio de 0,7 GB, es un modelo compacto y desplegable en hardware modesto. Su relevancia es acotada y especializada: no es un modelo de propósito general, sino una herramienta de investigación económica aplicada al análisis de comunicación monetaria en redes sociales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), 12 capas, hidden size 768 |
| Parametros totales | 178.311.173 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors; cuantizacion a FP16/INT8 posible via herramientas estandar) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT estándar heredado de `ai-forever/ruBert-base`, con una cabeza de clasificación de cinco salidas y activación sigmoide para clasificación multietiqueta. La longitud máxima de entrada es de 512 tokens. El entrenamiento emplea entropía cruzada binaria con `pos_weight` igual a la raíz cuadrada del ratio de clase, con tope de 15, durante 4 épocas, learning rate 2e-5 y weight decay 0,01; el mejor checkpoint se selecciona por macro PR-AUC de validación.

Los datos de entrenamiento proceden de 66.180 posts de 95 canales grandes de Telegram entre junio de 2023 y agosto de 2024, tomados de franjas alrededor de las decisiones de tipos y de fechas sonda intermedias. De ellos, 28.051 fueron etiquetados por modelos de lenguaje Claude bajo un codebook fijo (etiquetas plateadas o *silver labels*), y 3.433 contienen al menos un mensaje (positivos: 1.219, 506, 1.302, 648 y 738 para t1-t5). Los posts rechazados por el prefiltro entran como negativos débiles con peso 0,2. El split es de 52.946 posts de entrenamiento y 13.234 de test, estratificado por combinación de etiquetas con semilla 42, reservando un 15% del entrenamiento para validación.

## Capacidades

- Clasificación multietiqueta de texto en ruso: asigna probabilidad independiente a cada uno de los cinco mensajes de política del Banco de Rusia.
- Detección de los mensajes t1 (tipos altos durante un periodo prolongado), t2 (objetivo de inflación del 4% sin revisión), t3 (el ahorro compensa por tipos reales positivos), t4 (inflación impulsada por la demanda) y t5 (fin de las hipotecas subvencionadas masivas).
- Umbrales de trabajo calibrados por etiqueta: 0,80, 0,85, 0,90, 0,93 y 0,95 respectivamente.
- Procesamiento de textos de hasta 512 tokens, adecuado para posts de Telegram.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Capacidad monolingüe: solo ruso.

## Casos de uso

- Medición académica de la alineación de mensajes: el modelo permite contar de forma agregada cuántos posts de canales rusos de Telegram reproducen cada mensaje del banco central en una ventana temporal, como insumo descriptivo del working paper citado.
- Monitorización de comunicación monetaria: un banco central o un think tank puede rastrear la difusión de sus mensajes clave en redes sociales y detectar qué ideas calan y cuáles no.
- Análisis de sentimiento y encuadre en estudios económicos: combinado con el clasificador de dirección `wairado/post_direction_notator`, permite construir series temporales de alineación alrededor de las decisiones de tipos.
- Filtrado de corpus para investigación: seleccionar subconjuntos de posts que abordan mensajes concretos (por ejemplo, t5 sobre hipotecas subvencionadas) para análisis cualitativo posterior.
- Periodismo económico y seguimiento de fuentes: identificar rápidamente qué canales de Telegram están amplificando los mensajes del regulador en momentos de decisión.
- Docencia y divulgación: ilustrar cómo se propaga el discurso de política monetaria en redes sociales con datos clasificados de forma reproducible.

## Benchmarks y rendimiento

Los resultados publicados miden la concordancia con etiquetas plateadas (generadas por modelos de lenguaje) en los 4.280 posts de test que pasan el prefiltro, aplicando los umbrales de trabajo. Los propios autores advierten que los umbrales se eligieron sobre esa misma muestra, por lo que no constituyen un test independiente.

| Mensaje | Positivos plateados | Predichos | Correctos | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| t1 tipos altos prolongados | 239 | 261 | 211 | 0,808 | 0,883 | 0,844 |
| t2 objetivo del 4% | 96 | 69 | 44 | 0,638 | 0,458 | 0,533 |
| t3 el ahorro compensa | 251 | 165 | 103 | 0,624 | 0,410 | 0,495 |
| t4 inflación por demanda | 123 | 97 | 61 | 0,629 | 0,496 | 0,555 |
| t5 fin de hipotecas subvencionadas | 142 | 137 | 119 | 0,869 | 0,838 | 0,853 |
| Media micro | 851 | 729 | 538 | 0,738 | 0,632 | 0,681 |
| Media macro | | | | 0,714 | 0,617 | 0,656 |

El macro PR-AUC sin umbral sobre la misma muestra es 0,685, y el F1 de "algún mensaje" es 0,769. Eliminar del test los textos que repiten un texto de entrenamiento cambia el F1 como máximo en 0,02.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en FP32 (178 millones de parámetros), y por debajo de 0,4 GB en FP16 o INT8.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; una NVIDIA T4, L4 o RTX 3060 es más que suficiente. También funciona en CPU con latencia aceptable.
- Cabe holgadamente en GPU de consumo: RTX 3050, RTX 4060, GTX 1660 y similares.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el modelo declara compatibilidad con endpoints), y exportación a ONNX o cuantización INT8 mediante herramientas estándar.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y procesamiento por lotes eficiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbr-telegram-message-classifier | 178 M | 512 tokens | Clasificación multietiqueta de mensajes del Banco de Rusia en ruso | MIT | Hugging Face |
| ai-forever/ruBert-base | ~178 M | 512 tokens | Modelo base BERT en ruso, sin fine-tuning específico | no disponible en la informacion | Hugging Face |
| wairado/post_direction_notator | no disponible | no disponible | Codificación de alineación de dirección de posts (clasificador complementario del mismo paper) | no disponible | Hugging Face |
| BERT multilingüe base | ~178 M | 512 tokens | Clasificación de texto genérica multilingüe | Apache 2.0 | Hugging Face |

La comparación directa con clasificadores genéricos no es significativa porque este modelo está especializado en cinco etiquetas concretas de un periodo y un emisor determinados; su valor está en la calibración de umbrales y en el corpus de entrenamiento específico, no en un rendimiento general superior.

## Limitaciones y advertencias

- Evaluado contra etiquetas generadas por modelos de lenguaje (plateadas), no contra verdad humana; la calidad real frente a anotación humana no está medida.
- Recall bajo para t2, t3 y t4 (0,41-0,50): los recuentos de estos mensajes pierden parte de los posts relevantes, lo que sesga a la baja las frecuencias.
- El split es aleatorio dentro de las franjas etiquetadas; no se ha probado el rendimiento en decisiones de tipos no vistas en entrenamiento.
- Los mensajes pertenecen al ciclo de endurecimiento 2023-2024; no debe aplicarse a otros periodos ni a otros bancos centrales sin nuevas etiquetas.
- El modelo es monolingüe (ruso) y está atado a un codebook muy específico; fuera de ese contexto sus salidas carecen de sentido.
- Los umbrales se calibraron sobre la misma muestra de evaluación, por lo que las métricas publicadas son de concordancia en la muestra de selección de umbrales, no de un test independiente.
- Licencia MIT: permite uso comercial y modificación, pero conviene citar el working paper y verificar las condiciones de los datos originales, que no se redistribuyen.
- Riesgo de alucinación bajo en la tarea de clasificación, pero las probabilidades cercanas a los umbrales pueden generar falsos positivos o negativos; se recomienda revisar manualmente los casos límite en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanilTarasov/cbr-telegram-message-classifier
- Modelo base: https://huggingface.co/ai-forever/ruBert-base
- Clasificador complementario: https://huggingface.co/wairado/post_direction_notator
- Código y datos: https://github.com/DanilTarasov-Git/cbr-telegram-messages
- Archivo Zenodo: https://doi.org/10.5281/zenodo.24711783
- Working paper (SSRN): Tarasov, D. M., & Noskov, G. E. (2026). Three Hours of Echo: Policy-Message Alignment around Bank of Russia Decisions on Telegram.
