# darshanvss/cubecheck-3x3

## Resumen

CubeCheck 3x3 es un conjunto de redes neuronales ligeras desarrolladas por darshanvss que verifican si un cubo de Rubik (y otros puzles tipo twisty) está correctamente mezclado a partir de una única vista de cámara. El modelo determina si el estado observado coincide con la mezcla declarada, detectando tanto mezclas correctas como movimientos omitidos. Es la base del servicio web check.cubing.in, donde se ejecuta íntegramente en el navegador mediante ONNX Runtime.

El sistema combina dos etapas: una red de detección de esquinas (U-Net pequeña de 2,5 M de parámetros) que localiza el puzle y sus esquinas visibles, y una red lectora de pegatinas (CNN de 0,72 M de parámetros con dos capas transformer) que clasifica cada pegatina visible en uno de seis colores o como cubierta. El repositorio cubre cubos de 2x2 a 7x7, además de skewb, pyraminx y FTO en fase experimental desde la versión v0.3.0.

La relevancia del modelo reside en su enfoque de despliegue en el borde: los ficheros ONNX ocupan entre 2,9 MB y 10 MB por red, lo que permite inferencia en tiempo real en un navegador sin backend. Está orientado a la comunidad de speedcubing y a la validación automática de mezclas en competiciones WCA. La licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos etapas: U-Net pequeña para detección de esquinas + CNN con red de posición y 2 capas transformer para lectura de pegatinas |
| Parametros totales | Finder/refiner: 2,5 M cada uno; reader: 0,72 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 256x256 y recortes de 24 px por pegatina) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos PyTorch y ONNX en precisión original) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt con weights_only=True) y ONNX (.onnx) |

## Arquitectura y entrenamiento

El sistema se compone de tres redes por puzle. La red `finder` procesa el fotograma completo a 256x256 y predice la presencia del cubo y la posición aproximada de sus siete esquinas visibles. La red `refiner` recibe un recorte a 256x256 y localiza las esquinas con precisión. Ambas son U-Net pequeñas de 2,5 M de parámetros (10 MB en disco). La red `reader` toma las tres caras visibles enderezadas a 24 px por pegatina y clasifica cada una de las 3N² pegatinas en uno de seis colores o como cubierta; combina una CNN pequeña, una red de posición y dos capas transformer, con 0,72 M de parámetros (2,9 MB).

El entrenamiento es exclusivamente sintético: aproximadamente 127.000 renders 3D a 1280x720 de cubos de 2x2 a 7x7 en habitaciones aleatorizadas, sostenidos en mano o sobre mesas, con etiquetas exactas de las siete esquinas y de cada pegatina. Se incluyen mezclas de todas las longitudes, vistas de tres caras, de dos caras y una franja, y efectos de cámara aleatorios agresivos. En la versión v0.2.0 se entrenó con dedos pintados sobre esquinas y aristas completas para mejorar la robustez ante oclusión. Los modelos de skewb, pyraminx y FTO de v0.3.0 se inicializan desde los pesos del cubo y se entrenan por separado. No se documenta uso de RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Detección de la presencia de un cubo o puzle en el fotograma y localización de sus esquinas visibles.
- Lectura y clasificación de pegatinas en seis colores (o cuatro en pyraminx, ocho en FTO) con detección de pegatinas cubiertas por dedos.
- Verificación de mezcla: compara el estado observado con la mezcla declarada y emite veredicto correcto, incorrecto o re-check.
- Detección de movimientos omitidos: identifica si falta un giro respecto a la secuencia declarada.
- Soporte de cubos de 2x2 a 7x7 con un lector único por tamaño.
- Soporte experimental de skewb, pyraminx y FTO desde v0.3.0.
- Ejecución en navegador mediante ONNX Runtime (incluido backend WebGPU).
- No dispone de tool calling, agentes, capacidades multilingües ni generación de texto.

## Casos de uso

- Validación automática de mezclas en competiciones WCA: el modelo comprueba en una sola imagen que el cubo entregado coincide con la mezcla oficial, reduciendo la intervención manual del juez y aportando un registro objetivo.
- Aplicación web de speedcubing en el navegador: check.cubing.in carga solo el modelo ONNX del tamaño correspondiente (2,9 MB el lector, 9,9 MB cada red de esquinas), lo que permite verificar mezclas en dispositivos sin GPU dedicada.
- Entrenamiento personal de speedcubers: el usuario fotografía su cubo tras aplicar una mezcla y el modelo confirma si la ejecución fue correcta, detectando movimientos omitidos con tasas superiores al 90 % en 7x7.
- Arbitraje asistido en torneos locales: integrado en una aplicación móvil, el modelo puede procesar varios fotogramas y exigir consenso entre ellos para emitir un veredicto, reduciendo falsos positivos.
- Investigación en visión artificial aplicada a puzles: el repositorio incluye código de entrenamiento y evaluación que permite reentrenar las redes con datos propios o extenderlas a nuevos puzles.
- Control de calidad en fabricación o venta de puzles: verificación de que un puzle sale de fábrica en estado resuelto o con la mezcla esperada mediante una cámara fija.
- Docencia en visión por computador: ejemplo completo de pipeline de detección de keypoints, clasificación de pegatinas y verificación de estado con modelos de menos de 3 M de parámetros.

## Benchmarks y rendimiento

Resultados publicados en la model card para v0.2.0, sobre renders sintéticos retenidos con efectos de cámara aleatorios agresivos, fotograma único, 300 renders por tamaño:

| Metrica | 2x2 | 3x3 | 4x4 | 5x5 | 6x6 | 7x7 |
|---|---|---|---|---|---|---|
| Mezcla correcta reconocida | 98,7 % | 99,3 % | 100 % | 99,0 % | 96,3 % | 90,3 % |
| Falsa alarma | 0 % | 0,7 % | 0 % | 0 % | 0,7 % | 0,3 % |
| Movimiento omitido detectado | 96,7 % | 100 % | 100 % | 99,0 % | 96,7 % | 90,7 % |
| Movimiento omitido no detectado | 2,0 % | 0 % | 0 % | 0 % | 0,3 % | 0 % |

En 1.000 mezclas completas de 3x3: 99,9 % de acierto sin falsas alarmas y 99,5 % de detección de un movimiento omitido. Con dos caras y una franja visibles, el acierto baja al 86-95 % con 0,3-2,7 % de falsas alarmas. Con dedos ocultando una arista completa, la red c7 reduce el error de localización de esquinas al 4-7 % de la arista (frente al 8-11 % anterior) y las falsas alarmas en 7x7 caen del 19 % al 6 %.

Resultados de v0.3.0 (experimentales), renders sintéticos retenidos, fotograma único:

| Metrica | Skewb | Pyraminx | FTO |
|---|---|---|---|
| Mezcla correcta reconocida | 98,3 % | 96,7 % | 98,3 % |
| Falsa alarma | 0,2 % | 0 % | 0 % |
| Movimiento omitido detectado | 98,4 % | 94,7 % | 98,1 % |

No se han publicado resultados sobre fotografías reales.

## Requisitos de hardware

- Inferencia en CPU: los modelos ONNX (2,9 MB el lector, 9,9 MB cada red de esquinas) se ejecutan en CPU sin GPU dedicada; el sitio web los usa en el navegador.
- VRAM estimada: inferior a 1 GB en todos los casos; los pesos completos de un puzle suman aproximadamente 23 MB en ONNX.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna. Con WebGPU puede acelerarse en navegadores compatibles.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU reciente.
- Opciones de despliegue: ONNX Runtime (navegador y servidor), PyTorch para reentrenamiento o uso desde Python.
- Latencia y throughput: no disponibles de forma explícita; el diseño de modelos de menos de 3 M de parámetros y la ejecución en navegador indican latencias de milisegundos por fotograma en hardware de consumo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de verificación de mezclas de puzles en la documentación proporcionada.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CubeCheck 3x3 (v0.3.0) | 2,5 M (finder/refiner) + 0,72 M (reader) | No aplica | Detección de esquinas y lectura de pegatinas | AGPL-3.0 | Hugging Face y GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético: no se han publicado resultados sobre fotografías reales, lo que introduce riesgo de degradación en condiciones de iluminación, textura o cámara no representadas en los renders.
- Los modelos de skewb, pyraminx y FTO son experimentales y solo han visto un puñado de puzles reales; en orientaciones no habituales la mayoría de vistas se resuelven como re-check.
- El acierto cae en 7x7 (90,3 % en mezcla correcta) y con vistas de dos caras y una franja (86-95 %), por lo que se recomienda consenso entre varios fotogramas.
- Riesgo de falsa alarma bajo pero no nulo (hasta 0,7 % en 3x3 y 6x6); el sistema está diseñado para emitir re-check en caso de duda, no para arbitraje automático sin supervisión.
- Licencia AGPL-3.0: el uso comercial o la integración en servicios de red exige liberar el código derivado bajo la misma licencia; no es adecuada para productos propietarios sin revisión legal.
- No procesa lenguaje ni admite instrucciones textuales; cualquier integración debe gestionar la captura de imagen y la lógica de verificación por separado.
- Sesgos conocidos: no documentados; al ser un modelo de visión sobre objetos geométricos, el sesgo principal es la brecha entre datos sintéticos y reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darshanvss/cubecheck-3x3
- Repositorio de código, entrenamiento y evaluación: https://github.com/darshanvss/cubecheck
- Demo web: https://check.cubing.in
