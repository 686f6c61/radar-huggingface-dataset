# Antinet/gauge-reader

## Resumen

Gauge reader es un modelo de vision por computador de tipo keypoint detection desarrollado por Antinet, orientado a la lectura automatica de agujas en manometros analogicos a partir de fotografias tomadas con una camara fija. Se trata de un fine-tuning de facebook/dinov2-small (22,77 millones de parametros) acompanado de una cabeza decodificadora ligera que predice mapas de calor para cinco puntos clave: centro y punta de la aguja, y primera, media y ultima marca de la escala. El usuario marca la escala una sola vez y el modelo localiza la aguja en cada nueva captura.

El entrenamiento combina unos 22.000 manometros generados proceduralmente con 115 manometros recortados de fotografias reales del conjunto publico gauge-u2lwv (Roboflow 100). El proyecto se publica como experimental: se ha evaluado sobre 31 manometros en fotografias independientes, no en un entorno industrial, y el autor advierte explicitamente de que no debe usarse para decisiones de seguridad. Su relevancia actual radica en que demuestra un flujo completo y reproducible (marcado manual de escala, inferencia y verificacion por doble recorte) para la digitalizacion de instrumentacion analogica en plantas, barcos, trenes o instalaciones industriales sin necesidad de abrir el instrumento ni sustituir la instrumentacion existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2-small, ViT-S/14) con decodificador ligero para estimacion de mapas de calor de 5 puntos clave |
| Parametros totales | 22.768.677 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; ventana de entrada no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Sobre el backbone DINOv2-small se anade un decodificador ligero que produce mapas de calor para cinco puntos: centro y punta de la aguja, y primera, media y ultima marca de la escala. El lector utiliza la punta de la aguja y toma la escala del fichero de configuracion generado por el usuario. Un dial inclinado se modela como una imagen afin de un circulo, transformando los puntos detectados en una posicion sobre la escala. La inferencia se realiza en dos recortes por fotografia para detectar discrepancias y emitir la etiqueta `CHECK`.

Los datos de entrenamiento son unos 22.000 manometros generados por codigo propio con caras, agujas, iluminacion, desenfoque y angulos de vision aleatorios, mas 115 manometros extraidos de fotografias del conjunto publico gauge-u2lwv (Roboflow 100). No se documenta el numero de tokens, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO (no aplicables a un modelo de vision). El proceso de fine-tuning se describe como un ajuste supervisado de deteccion de puntos clave.

## Capacidades

- Localizacion de la aguja y de las marcas de escala en fotografias de manometros analogicos mediante deteccion de puntos clave.
- Calibracion manual asistida: el usuario marca con clics centro, primera, media y ultima marca, y asigna valores.
- Conversion de la posicion angular a valor numerico sobre la escala marcada.
- Verificacion por doble recorte con emision de aviso `CHECK` cuando dos vistas de la aguja discrepan, la aguja no es clara o la camara parece haberse movido.
- Procesamiento por lotes desde linea de comandos con salida CSV (`read_gauge.py --csv`).
- Deteccion parcial de la escala sin marcas manuales (aproximadamente 30 de 31 fotos en la prueba independiente, pero no fiable).
- Sin soporte de tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues: es estrictamente un detector de puntos clave.

## Casos de uso

- Mantenimiento predictivo industrial: capturas periodicas de manometros de presion, temperatura o nivel en salas de calderas y lineas de proceso, integrando `read_gauge.py` en un cron o en un pipeline de adquisicion para registrar series temporales sin sensores adicionales.
- Digitalizacion de instrumentacion heredada: conversion de manometros analogicos de maquinaria antigua (locomotoras de vapor, motores marinos, bancos de pruebas) en datos numericos sin modificar el equipo.
- Inspeccion remota con camara fija: instalando la camara una vez frente al cuadro de mandos, la calibracion de escala se realiza una unica vez y las lecturas siguientes son automaticas.
- Auditoria y trazabilidad: generacion de ficheros CSV con lecturas por foto y marcas `CHECK` para revision humana, util en inventarios de instalaciones donde se exige evidencia documental.
- Prototipado en investigacion de vision industrial: empleo del modelo como linea base de deteccion de puntos clave sobre datos sinteticos, sirviendo `synanthropic` como referencia de generacion procedural.
- Priorizacion de alertas con verificacion humana: senalizacion automatica de manometros fuera de rango aproximado en rondas de inspeccion, redirigiendo las marcas `CHECK` a revision manual.
- Educacion y demostracion: lectura del ejemplo incluido (`example_drawing.jpg`, que marca aproximadamente 1,39 sobre una escala de 0 a 3) como caso didactico de vision por computador aplicada.

## Benchmarks y rendimiento

Error expresado como porcentaje de la escala completa, con la escala marcada manualmente:

| Prueba | Dentro del 2 % | Dentro del 5 % | Error tipico |
|---|---:|---:|---:|
| Fotografias independientes, 31 manometros | 26 de 31 | 28 de 31 | 0,4 % |
| De estas, aguja alejada del cero | 9 de 12 | 11 de 12 | No disponible |
| Manometros renderizados, 700 imagenes | 100 % | 100 % | 0,3 % |

Los tres fallos documentados en el conjunto independiente corresponden a un marcador rojo de limite junto a la aguja, un manometro roto y un manometro antiguo desenfocado con cola en forma de media luna; en los dos ultimos la lectura se hizo desde el extremo equivocado de la aguja, con un error superior al 60 % de la escala. La comprobacion por doble recorte senala los tres casos, con una falsa alarma entre las 28 lecturas correctas.

Sin marcas manuales de escala, el modelo acerto dentro del 5 % en 30 de las 31 fotografias independientes y en el 83 % de los renderizados; baja al 59 % cuando la escala cubre menos de un tercio del circulo.

No se han publicado comparaciones con otros modelos de deteccion de puntos clave o de lectura de manometros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 0,1 GB para los pesos mas la memoria temporal de activaciones del ViT-S/14, que depende de la resolucion de entrada (no especificada). Cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: ninguna especifica. Al tratarse de un ViT-small de 22,77 millones de parametros, GPUs como RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas; tambien funcional en CPU.
- Cabe en GPU consumer: si, en todas las gamas actuales. El tamano del repositorio es de 0,1 GB.
- Opciones de despliegue: el autor proporciona scripts propios (`setup_page.py`, `read_gauge.py`, `model.py`) sobre safetensors; no consta soporte listo para vLLM, TGI o Ollama. El modelo puede exportarse a ONNX o TensorRT por su arquitectura estandar de vision, aunque no se documenta en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han encontrado modelos comparables publicados de lectura de manometros analogicos ni comparativas en la informacion disponible. Como referencia estructural puede mencionarse el modelo base del que deriva:

| Modelo | Parametros | Tarea | Licencia | Estado |
|---|---|---|---|---|
| Antinet/gauge-reader | 22.768.677 | Deteccion de puntos clave en manometros analogicos | Apache 2.0 | Experimental, 0 descargas |
| facebook/dinov2-small | No disponible en la informacion | Backbone de vision auto-supervisado | Apache 2.0 | Modelo base, ampliamente utilizado |

## Limitaciones y advertencias

- Estado experimental: no usar para decisiones de seguridad; solo probado sobre 31 manometros en fotografias independientes, no en entorno de fabrica.
- Una segunda aguja o marcador de limite (por ejemplo, mano de consigna o limite rojo) puede perturbar la lectura o confundirse con la aguja principal.
- No soporta escalas irregulares, manometros con dos agujas, escalas en sentido antihorario ni displays digitales.
- Fotografias muy cercanas con angulo pronunciado pueden leerse mal; se recomienda fotografiar de frente.
- Si la camara o el manometro se mueven, hay que volver a marcar la escala.
- La comprobacion `CHECK` no detecta todos los errores: la doble vista mitiga pero no elimina el riesgo de fallo silencioso.
- La deteccion automatica de escala sin marcas es poco fiable y pierde precision en escalas cortas (59 % dentro del 5 % cuando la escala ocupa menos de un tercio del circulo).
- Las lecturas de referencia de las fotografias de prueba fueron generadas por un asistente de IA y no verificadas por personas ni instrumentos.
- Riesgo de licencias en los datos de entrenamiento: las 115 fotografias reales provienen de gauge-u2lwv (Roboflow 100), con marcado CC BY 4.0 en la pagina del conjunto, pero muchas llevan marcas de agua de agencias de fotos de stock y el autor no ha verificado los derechos. Tenerlo en cuenta antes de cualquier uso comercial.
- La licencia Apache 2.0 cubre codigo y pesos, pero no emite declaracion alguna sobre derechos de las fotografias de terceros utilizadas en entrenamiento.
- Sesgos: no se documentan analisis de sesgo; el conjunto sintetico (22.000 generados) domina ampliamente frente a los 115 reales, lo que puede sesgar el rendimiento hacia manometros con aspecto similar a los renderizados.

## Enlaces

- Hugging Face: https://huggingface.co/Antinet/gauge-reader
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Conjunto de datos de manometros renderizados: https://huggingface.co/datasets/Synanthropic/reading-analog-gauge
- Conjunto de datos gauge-u2lwv (Roboflow 100): https://huggingface.co/datasets/LibreYOLO/gauge-u2lwv
