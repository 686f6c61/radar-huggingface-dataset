# brightertiger/repostal-large

## Resumen

repostal-large es un modelo de etiquetado de tokens (token classification) especializado en el parseo de direcciones postales: recibe texto libre y devuelve las partes de la dirección etiquetadas (número de portal, calle, código postal, ciudad, provincia, país, etc.). Lo desarrolla brightertiger y se distribuye como parte del proyecto repostal, una alternativa open source a libpostal. Está construido sobre el checkpoint multilingüe microsoft/mdeberta-v3-base, afinado para la tarea y exportado a ONNX con cuantización int8 en las capas de atención y proyecciones, manteniendo las capas feed-forward en coma flotante.

Dentro de la familia repostal, este es el modelo orientado a precisión: es el profesor del que se destiló repostal-small, el modelo por defecto. Frente a este último es más preciso en texto ruidoso y generado, pero aproximadamente 12 veces más lento y seis veces más grande. Su relevancia actual radica en que ofrece una precisión claramente superior a libpostal en direcciones con ruido (OCR, transliteración, truncamientos) y en direcciones reales, a costa de un coste computacional mucho mayor.

El bundle pesa 524 MB, se ejecuta en CPU mediante ONNX Runtime y no es un checkpoint de transformers: los ficheros (model.onnx, tokenizer.json, repostal.json) forman un paquete propio del formato repostal. La licencia de los pesos es CC-BY-4.0 y el modelo base es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mDeBERTa-v3-base) con cabeza de token classification, exportado a ONNX |
| Parametros totales | no disponible (modelo base mDeBERTa-v3-base; el bundle pesa 524 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 en la mayor parte de la red, capas feed-forward en coma flotante |
| Idiomas soportados | multilingüe (entrenado con datos de direcciones de múltiples países) |
| Licencia | CC-BY-4.0 (pesos); modelo base MIT; paquete y código de entrenamiento MIT |
| Formato de pesos | ONNX (bundle repostal formato 1: model.onnx, tokenizer.json, repostal.json) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia DeBERTa-v3 en su variante multilingüe (mDeBERTa-v3-base), con una cabeza de clasificación de tokens que asigna una de las 20 etiquetas del conjunto de libpostal a cada token: house, category, near, house_number, road, unit, level, staircase, entrance, po_box, postcode, suburb, city_district, city, island, state_district, state, country_region, country y world_region. La exportación a ONNX con cuantización int8 selectiva (feed-forward en float) permite inferencia en CPU con un equilibrio entre tamaño y precisión.

El ajuste fino se realizó sobre los ficheros de entrenamiento publicados por libpostal: Senzing v1.2.0 (2025, 60 % del mix por peso) y la release de 2017 (15 %), más direcciones generadas a partir de datos de Overture y GeoNames (10 %), con ruido de tecleo que preserva las etiquetas. Las direcciones de validación nunca se usan en entrenamiento. Las fuentes subyacentes son OpenStreetMap (ODbL), OpenAddresses (mayoritariamente CC-BY), GeoPlanet y GeoNames (CC-BY); los ficheros de Senzing están enlazados desde un repositorio Apache-2.0 sin licencia explícita en los propios ficheros. El checkpoint se seleccionó por precisión de token sobre las primeras 2.000 filas del conjunto de test clean.

## Capacidades

- Parseo de direcciones postales: segmenta y etiqueta texto libre en las 20 categorías del esquema de libpostal.
- Robustez ante ruido: maneja confusiones de caracteres tipo OCR, transliteración, truncamientos, palabras intercambiadas y unidas.
- Multilingüe: cubre direcciones de múltiples países y sistemas de escritura, con etiquetas adaptadas a convenciones locales (por ejemplo, barrios de ciudades japonesas o coreanas).
- Procesamiento por lotes: la función parse_batch paraleliza direcciones en todos los núcleos disponibles.
- Ejecución en CPU: pensado para desplegarse sin GPU mediante ONNX Runtime.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Normalización de direcciones en pipelines de datos: limpiar y estructurar direcciones de formularios, CRM o bases de datos antes de geocodificarlas, aprovechando su alta precisión en texto limpio (97,94 % de acierto en los cuatro campos en el conjunto clean).
- Limpieza de direcciones procedentes de OCR: digitalización de documentos en papel o escaneos donde el texto llega con errores de reconocimiento; el modelo mantiene un 79,86 % de precisión en el conjunto noisy3 frente al 51,92 % de libpostal.
- Enriquecimiento de datos de comercio electrónico: separar calle, portal, código postal y localidad en direcciones de envío introducidas por usuarios de distintos países, para validarlas o cotejarlas con servicios de mensajería.
- Procesamiento de direcciones reales a escala: con 84,19 % de precisión estricta sobre 5.000 lugares reales de 20 países, es adecuado para tareas de deduplicación o consolidación de registros de direcciones.
- Generación de datos sintéticos de direcciones: como profesor en destilación, puede etiquetar grandes volúmenes de direcciones generadas para entrenar modelos más ligeros, como se hizo con repostal-small.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con ONNX Runtime, encaja en servicios contenerizados o funciones serverless donde no hay acelerador disponible, aceptando una latencia mediana de 78,2 ms por dirección en un hilo.
- Análisis de direcciones en investigación urbana o logística: extraer componentes estructurados de direcciones en estudios de movilidad, reparto o planificación, con soporte para lotes en paralelo.

## Benchmarks y rendimiento

Precisión de cuatro campos (ciudad, provincia, país y código postal correctos, en %), comparada con libpostal sobre las mismas filas:

| Modelo | clean | noisy3 | fresh | real (estricto / laxo) |
|---|---:|---:|---:|---:|
| repostal-large | 97,94 | 79,86 | 94,34 | 84,19 / 85,77 |
| libpostal, modelo Senzing | 98,70 | 51,92 | 81,24 | 73,31 / 74,45 |
| libpostal, modelo por defecto | 90,64 | 49,00 | 77,52 | 72,68 / 73,62 |

Parseo completo (todas las palabras etiquetadas correctamente, en %):

| Modelo | clean | noisy3 | fresh |
|---|---:|---:|---:|
| repostal-large | 97,18 | 75,76 | 89,58 |
| libpostal, modelo Senzing | 97,98 | 41,04 | 70,92 |

Tiempo y tamaño, medidos en un núcleo de una VM cloud compartida de 4 núcleos:

| | mediana | p99 | descarga |
|---|---:|---:|---:|
| repostal-large, un hilo | 78,2 ms | 198,0 ms | 524 MB |
| libpostal (modelo Senzing) | 0,18 ms | 0,43 ms | no disponible |

Con 5.000 filas por conjunto de validación, el intervalo de muestreo al 95 % es de aproximadamente ±0,4 puntos en clean y ±1,1 en noisy3.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles ni necesarias para el flujo previsto; el despliegue documentado es en CPU.
- Cabe en hardware consumer: sí, en cualquier CPU moderna; el bundle ocupa 524 MB en disco y la inferencia no requiere acelerador.
- Opciones de despliegue: paquete repostal (pip install repostal, con Parser("large")), que descarga y cachea el bundle; ONNX Runtime como runtime subyacente. No es compatible como checkpoint de transformers.
- Latencia y throughput: mediana de 78,2 ms y p99 de 198,0 ms por dirección en un solo hilo; parse_batch reparte las direcciones entre todos los núcleos disponibles para aumentar el throughput.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Precisión real (estricto) | Licencia | Despliegue |
|---|---|---|---|---|---|
| repostal-large | mDeBERTa-v3-base, ONNX int8 | no disponible | 84,19 % | CC-BY-4.0 | CPU, ONNX Runtime |
| repostal-small | destilado de repostal-large | no disponible | no disponible | no disponible | CPU, ONNX Runtime |
| libpostal (modelo Senzing) | parser propio de libpostal | no aplica | 73,31 % | Apache-2.0 (repositorio) | nativo, muy rápido (0,18 ms) |
| libpostal (modelo por defecto) | parser propio de libpostal | no aplica | 72,68 % | Apache-2.0 (repositorio) | nativo, muy rápido |

repostal-large se sitúa como la opción de mayor precisión de la familia repostal, con ventaja clara sobre libpostal en texto ruidoso, generado y real, pero con una latencia dos órdenes de magnitud superior. repostal-small es la alternativa ligera para escenarios donde el coste por dirección importa más que la precisión.

## Limitaciones y advertencias

- Direcciones reales de Japón: 49,0 % estricto frente al 57,5 % de libpostal (1.500 direcciones); en modo laxo, que acepta un barrio como ciudad, sube al 77,5 % frente al 68,8 %.
- Líneas limpias en el formato propio de Senzing: 98,1 % frente al 99,5 % de libpostal, que fue entrenado con esos ficheros.
- Países con puntuaciones bajas en direcciones reales para todos los parsers comparados: Sudáfrica (45,1), Países Bajos (48,3), Reino Unido (68,3), Italia (68,3) y España (70,1).
- El checkpoint se eligió por precisión de token sobre las primeras 2.000 filas del test clean, que permanecen en la puntuación clean, lo que puede introducir un sesgo optimista en esa métrica.
- Riesgo de error en direcciones muy degradadas o de formatos poco representados en el entrenamiento; conviene validar la salida en producción.
- Licencia de los pesos CC-BY-4.0 con obligación de atribución (© OpenStreetMap contributors; OpenAddresses; GeoNames; libpostal; Senzing). La situación legal de pesos entrenados con datos ODbL no está resuelta, lo que supone un riesgo a evaluar para uso comercial.
- No es un checkpoint de transformers: requiere el paquete repostal y su formato de bundle, lo que limita la integración con ecosistemas estándar.
- Latencia elevada frente a libpostal (78,2 ms frente a 0,18 ms por dirección), relevante en servicios de alta concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brightertiger/repostal-large
- Modelo destilado repostal-small: https://huggingface.co/brightertiger/repostal-small
- Repositorio del proyecto repostal: https://github.com/brightertiger/repostal
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
