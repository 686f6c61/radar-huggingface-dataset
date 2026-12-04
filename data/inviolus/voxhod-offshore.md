# inviolus/VoxHOD-Offshore

## Resumen

VoxHOD-Offshore es un detector de objetos en formato TensorFlow Lite (int8) diseñado para ejecutarse en microcontroladores y dispositivos de borde de muy bajos recursos, concretamente en la familia ESP32 (incluido el ESP32-P4). Lo desarrolla el autor de Hugging Face "inviolus" sobre la arquitectura VoxHOD de Erdem Aslan, y su tarea especifica es la deteccion de nadadores y personas en el agua a partir de imagenes aereas captadas por drones en entornos maritimos y de aguas abiertas, tratando embarcaciones, motos de agua, boyas y reflejos solares como negativos duros.

El modelo resuelve un problema de busqueda y rescate (search-and-rescue) en el mar con hardware de coste minimo: en lugar de requerir una GPU, el modelo cabe en 74,7 KB (variante Nano) o 191 KB (variante flagship) y se ejecuta en un ESP32-P4 real a 155,36 ms por tesela. La arquitectura es un detector ancla-libre (anchor-free) que procesa una entrada de 160x160 pixeles y produce un mapa de calor de 40x40x1, es decir, una unica clase de salida basada en heatmap.

La relevancia actual radica en que demuestra que la deteccion de personas en el agua puede desplegarse en el propio dron o en balizas de bajo consumo sin depender de conectividad ni de servidores, con resultados de recall competitivos (90,7% de recall a 0,3 falsos positivos por tesela en la variante flagship) sobre el conjunto de test SeaDronesSee.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector anchor-free basado en heatmap, entrada 160x160, salida 40x40x1 (una clase) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | int8 (TensorFlow Lite) |
| Idiomas soportados | no disponible (modelo sin capacidades linguisticas) |
| Licencia | Apache 2.0 (pesos); datos de entrenamiento SeaDronesSee CC0 1.0 |
| Formato de pesos | TFLite (.tflite), int8 |

## Arquitectura y entrenamiento

VoxHOD-Offshore emplea la misma arquitectura que VoxHOD: un detector ancla-libre que transforma una imagen de 160x160 pixeles en un mapa de calor de 40x40x1, con una unica clase (persona en el agua) y sin cajas delimitadoras explicitas, lo que reduce drasticamente el coste computacional y el tamano del modelo. Se distribuye en dos familias: una variante Nano de 74,7 KB y variantes flagship de 191 KB, ambas cuantizadas a int8 para ejecucion en microcontroladores.

El entrenamiento se realizo desde cero sobre el dataset publico SeaDronesSee (CC0 1.0, sin datos restringidos ni licencias no comerciales). La model card describe el uso de destilacion de conocimiento con tres profesores ("3-teacher self-distilled", variantes FV_HSD) y de un "soup" de pesos (fv_soup_v2) para la variante flagship. Los resultados se reportan con intervalos de confianza sobre tres semillas (S1/S2/S3). No se especifica en la informacion disponible el numero de tokens ni la composicion detallada del dataset mas alla de su procedencia.

## Capacidades

- Deteccion de nadadores y personas en el agua en imagenes aereas de dron.
- Deteccion de objetos pequenos: recall del 98,3% en nadadores de 8 a 16 pixeles (variante flagship).
- Tratamiento de negativos duros: embarcaciones, motos de agua, boyas y reflejos solares se modelan como falsos positivos a evitar.
- Inferencia en microcontrolador: ejecucion en ESP32-P4 a 360 MHz en 155,36 ms por tesela (variante Nano, arena de 211,9 KB).
- Salida basada en heatmap (40x40x1) que permite localizar picos de deteccion sin post-proceso de cajas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision para deteccion.

## Casos de uso

- Busqueda y rescate maritimo con drones: el modelo se embarca en el propio dron o en una estacion de tierra para detectar nadadores en tiempo real sobre teselas de imagen aerea, sin necesidad de enviar video a un servidor.
- Vigilancia de playas y zonas de bano: procesamiento continuo de imagenes de camaras aereas para alertar de personas en el agua fuera de zonas seguras, con la ventaja de ejecutarse en hardware de bajo consumo.
- Balizas y boyas inteligentes: integracion en dispositivos ESP32 alimentados por bateria o panel solar que monitorizan una zona de agua y emiten alertas locales.
- Monitorizacion de instalaciones offshore: deteccion de personas caidas al agua o nadadores no autorizados en plataformas, parques eolicos marinos o acuicultura.
- Filtrado previo en pipelines de vision: uso como primera etapa de bajo coste que descarta teselas sin personas antes de invocar un modelo mayor en un servidor, reduciendo ancho de banda y computo.
- Investigacion en TinyML: referencia reproducible (codigo y pipeline Apache 2.0) para experimentar con destilacion de profesores multiples y weight soup en deteccion ancla-libre sobre microcontroladores.
- Docencia y prototipado: ejemplo de despliegue int8 en ESP32 con firmware de triple pila (junto a Flâneur y Voice Hat A) para demostrar coexistencia de varios modelos en un solo dispositivo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test no visto de SeaDronesSee (4.512 teselas, 755 nadadores, IC de 3 semillas), segun la model card:

| Modelo | Tamano | FA/tesela @80% Rec | Recall @0,3 FA | Nadadores pequenos (8-16 px) | Notas |
|---|---:|---:|---:|---:|---|
| voxhod_offshore_fv_soup_v2_int8.tflite | 191,0 KB | 0,089 | 90,7% | 98,3% | Flagship (60,2% Prec @80% Rec, 81,3% Rec @0,1 FA) |
| voxhod_offshore_fv_hsd_s3_int8.tflite | 191,0 KB | 0,099 | 89,5% | 98,3% | Mejor semilla unica HSD (<0,10 FA) |
| FV_HSD media 3 semillas (S1/S2/S3) | 191,0 KB | 0,124 ± 0,022 | 88,1 ± 1,3% | 98,2 ± 0,6% | Destilacion con 3 profesores |
| voxhod_offshore_fn_base_int8.tflite | 74,7 KB | 0,185 | 86,1% | 97,0% | Nano (155,36 ms en ESP32-P4) |
| FN_BASE media 3 semillas (S1/S2/S3) | 74,7 KB | 0,208 ± 0,032 | 84,0 ± 1,8% | 96,5 ± 0,6% | Nano base, IC de 3 semillas |

Benchmark en dispositivo (ESP32-P4 rev v1.3, 360 MHz): la variante Nano de 74,7 KB ejecuta una tesela en 155,36 ms con una arena de 211,9 KB, dentro de un firmware de triple pila que incluye Flâneur (60,2 KB, 1,652 ms) y Voice Hat A (177,6 KB, 630,46 ms / 4 s).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en GPU; el modelo int8 ocupa 74,7 KB (Nano) o 191 KB (flagship) en memoria del dispositivo.
- Memoria de trabajo: arena de 211,9 KB reportada para la variante Nano en ESP32-P4.
- GPU recomendadas: no necesarias; el modelo esta pensado para microcontroladores. Para evaluacion en escritorio basta con CPU mediante el interprete TensorFlow Lite.
- Cabe en cualquier ESP32 con suficiente RAM y en la familia ESP32-P4; tambien puede ejecutarse en Raspberry Pi u otros dispositivos de borde con TFLite.
- Opciones de despliegue: interprete TensorFlow Lite (TensorFlow Lite Micro para microcontroladores), con integracion en firmware propio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: 155,36 ms por tesela en ESP32-P4 a 360 MHz para la variante Nano; no se reporta throughput para la variante flagship en dispositivo.

## Comparativa con modelos similares

| Modelo | Tamano | Entrada / salida | Recall @0,3 FA | Licencia | Despliegue |
|---|---|---:|---:|---|---|
| VoxHOD-Offshore flagship (soup v2) | 191 KB | 160x160 / 40x40x1 | 90,7% | Apache 2.0 | ESP32 / TFLite |
| VoxHOD-Offshore Nano | 74,7 KB | 160x160 / 40x40x1 | 86,1% | Apache 2.0 | ESP32 / TFLite |
| VoxHOD (original, autor Erdem Aslan) | no disponible | 160x160 / 40x40x1 | no disponible | Apache 2.0 | ESP32 / TFLite |
| Detectores genericos de objetos en TFLite (p. ej. SSD MobileNet) | varios MB | variable | no disponible | variable | movil / borde |

La informacion disponible no incluye resultados comparativos frente a detectores genericos de objetos, por lo que la comparacion cuantitativa con alternativas fuera de la familia VoxHOD no esta disponible.

## Limitaciones y advertencias

- Modelo de vision especifico para personas en el agua desde imagen aerea; no es un modelo de lenguaje ni soporta tareas generales.
- Entrenado unicamente sobre SeaDronesSee; puede degradarse en condiciones de iluminacion, oleaje, camuflaje o aguas turbias no representadas en el dataset.
- La salida es un heatmap de una sola clase; no distingue entre nadador, persona flotando o parte de una embarcacion mas alla de lo aprendido como negativos duros.
- Riesgo de falsos positivos ante reflejos solares, espuma u objetos flotantes no vistos en entrenamiento.
- No se reportan sesgos demograficos ni de otro tipo, pero el dataset puede no ser representativo de todas las poblaciones y condiciones.
- Licencia Apache 2.0 permite uso comercial; los datos de entrenamiento son CC0 1.0, sin restricciones no comerciales.
- El rendimiento en dispositivo se ha medido en ESP32-P4 a 360 MHz; en otros microcontroladores la latencia puede ser mayor.
- No se dispone de informacion sobre calibracion, versionado de datos ni evaluacion en dominios distintos a SeaDronesSee.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inviolus/VoxHOD-Offshore
- Codigo y pipeline de entrenamiento (VoxHOD, Erdem Wilkinson): https://github.com/ErdemWilkinson/VoxHOD
- Dataset SeaDronesSee: https://huggingface.co/datasets/dronefreak/SeaDronesSee
