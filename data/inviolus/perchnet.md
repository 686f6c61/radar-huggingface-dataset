# inviolus/PerchNet

## Resumen

PerchNet es una familia de modelos de segmentacion de imagen para TinyML desarrollada por el usuario inviolus, disenada para identificar zonas seguras de aterrizaje en drones de busqueda y rescate equipados con microcontroladores ESP32-P4 y ESP32-S3. El modelo recibe una imagen RGB cenital de 160x160 pixeles junto con un vector de cinco dimensiones que codifica la posicion solar (azimut y elevacion) y la altitud, y produce un mapa de seguridad de 40x40 celdas clasificando cada region como suelo seguro, obstaculo (roca o arbusto) o zona de riesgo por sombra o pendiente pronunciada.

La relevancia de PerchNet radica en su extrema eficiencia: las dos variantes principales ocupan 47,3 KB (PerchNet-FiLM, 18.395 parametros) y 33,5 KB (PerchNet-Nano, 9.995 parametros) en cuantizacion completa INT8, lo que permite inferencia local en microcontroladores sin conexion a la nube. La version v0.2 incorpora mecanismos FiLM (Feature-wise Linear Modulation) que permiten al modelo modular sus predicciones de peligro segun el angulo solar, una innovacion clave para distinguir sombras proyectadas por obstaculos reales de zonas oscuras del terreno.

El proyecto se enmarca en la flota autonoma Mother V5-lite / Scout v2 / Nano v2 y esta liberado bajo licencia MIT. Los modelos se distribuyen en formato TFLite con operaciones nativas de esp-tflite-micro, lo que facilita su despliegue directo en hardware embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional ligera con modulacion FiLM (PerchNet-FiLM) o sin FiLM (PerchNet-Nano); operaciones CONV_2D, DEPTHWISE_CONV_2D, RESIZE_NEAREST_NEIGHBOR, CONCATENATION, FULLY_CONNECTED, LOGISTIC, MUL, ADD |
| Parametros totales | 18.395 (PerchNet-FiLM v0.2); 9.995 (PerchNet-Nano v0.2); 14.251 (PerchNet-Baseline v0.1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija de 160x160x3 RGB mas vector de 5 dimensiones) |
| Tipos de cuantizacion | INT8 completa (full-int8) |
| Idiomas soportados | No aplica (modelo de segmentacion de imagen, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | TFLite (.tflite), estatico batch=1, compatible con esp-tflite-micro |

## Arquitectura y entrenamiento

PerchNet es una red convolucional disenada especificamente para segmentacion semantica de bajo coste computacional en microcontroladores. La variante FiLM incorpora capas de modulacion Feature-wise Linear Modulation que condicionan las activaciones intermedias con el vector de metadatos solares y de altitud, permitiendo que el modelo ajuste dinamicamente su sensibilidad a sombras segun la geometria de iluminacion. La variante Nano prescinde de esta modulacion para reducir el conteo de parametros y el coste de inferencia en el ESP32-S3.

El entrenamiento se realizo sobre texturas aereas reales de terreno karstico mediterraneo procedentes de los conjuntos HERIDAL, SARD y Serbia (5.542 fotografias) con una division estricta 70/15/15 a nivel de imagen para evitar fugas de datos. Los obstaculos y sombras direccionales se generaron mediante ray-casting fisico 3D con la formula L = H / tan(el), y se incluyeron negativos duros como parches de suelo oscuro o nubes etiquetados como seguros y rocas sin sombra en condiciones de cielo cubierto etiquetados como obstaculo. El entrenamiento utilizo una funcion de perdida asimetrica de false-safe con un factor de 6,5x a 7,5x, junto con checkpointing de seguridad priorizando la metrica G2, y se ejecutaron dos semillas independientes (seed=42 y seed=101) con cuatro ejecuciones que superaron las puertas G1/G2/G3 de forma independiente.

## Capacidades

- Segmentacion semantica de imagen en tres clases: suelo seguro, obstaculo (roca o arbusto) y zona de riesgo por sombra o pendiente pronunciada.
- Generacion de mapa de seguridad de 40x40 celdas a partir de una entrada RGB de 160x160 pixeles.
- Condicionamiento por geometria solar y altitud mediante vector de 5 dimensiones (sin azimut, cos azimut, sin elevacion, cos elevacion, altitud normalizada).
- Modulacion dinamica de la sensibilidad a sombras segun el angulo de elevacion solar (solo en la variante FiLM).
- Inferencia completamente local en microcontroladores ESP32-P4 y ESP32-S3 mediante esp-tflite-micro con operaciones INT8 nativas.
- Salida con logits en crudo (safe_logit_offset = 0.0) que permite aplicar argmax directo para la clasificacion por celda.
- Capacidad de identificar una zona de aterrizaje segura de 4x4 celdas (precision del 100% en FiLM y 99,7% en Nano sobre el conjunto de test).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Aterrizaje autonomo de drones de busqueda y rescate: el modelo procesa fotogramas cenitales en tiempo real a bordo de un ESP32-P4 o ESP32-S3 para identificar una zona de aterrizaje segura de 4x4 celdas, con una precision del 100% (FiLM) o 99,7% (Nano) en el conjunto de test, eliminando la dependencia de enlaces de comunicacion con estaciones base.
- Navegacion en entornos con iluminacion variable: gracias al condicionamiento FiLM por elevacion solar, el modelo ajusta su deteccion de sombras proyectadas por obstaculos reales frente a zonas oscuras del terreno, manteniendo una tasa de falsos seguros criticos por debajo del 5% incluso con angulos solares bajos.
- Operaciones de busqueda y rescate en terreno karstico mediterraneo: el modelo ha sido entrenado con texturas aereas reales de HERIDAL, SARD y Serbia, lo que lo hace adecuado para misiones en entornos rocosos y con vegetacion arbustiva donde los metodos genericos de vision fallan.
- Despliegue en enjambres de nodos 360 grados: la variante Nano (33,5 KB) cabe en el ESP32-S3 de nodos perifericos de la flota Nano v2, permitiendo que multiples unidades compartan la misma logica de evaluacion de zonas de aterrizaje sin necesidad de un procesador central.
- Validacion previa al aterrizaje en aproximaciones finales de 10 a 15 metros AGL: el modelo esta disenado para el tramo final de aproximacion, donde la resolucion de 160x160 pixeles y el mapa de 40x40 celdas proporcionan la granularidad suficiente para distinguir rocas, arbustos y pendientes.
- Integracion en pipelines de vision embebida con TensorFlow Lite: al utilizar operaciones nativas de esp-tflite-micro y un formato estatico batch=1, el modelo se integra directamente en el firmware del dron sin necesidad de conversiones adicionales ni runtime de alto nivel.
- Prototipado rapido de sistemas de aterrizaje seguro en investigacion: la licencia MIT y el reducido tamano del repositorio facilitan la reutilizacion y adaptacion del modelo en proyectos academicos de robotica aerea.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 300 escenas con sombras sinteticas generadas por ray-casting:

| Modelo | Tamano INT8 | Parametros | mIoU (3 clases) | Recall de peligro | False-Safe critico (<=5%) | Precision pad 4x4 | Puertas G1/G2/G3 |
|---|---|---|---|---|---|---|---|
| PerchNet-FiLM v0.2 | 47,3 KB | 18.395 | 79,5% | 96,1% | 3,88% | 100,0% (300/300) | P/P/P |
| PerchNet-Nano v0.2 | 33,5 KB | 9.995 | 71,8% | 95,3% | 4,72% | 99,7% (299/300) | P/P/P |
| PerchNet-Baseline v0.1 | 39,3 KB | 14.251 | 78,9% | 91,5% | 8,46% | 100,0% (300/300) | P/F/P |

Prueba de sensibilidad FiLM con escenas de sol bajo (el=15 grados) evaluadas con metadatos correctos frente a metadatos corruptos (el=60 grados):

| Modelo | el=15 con metadatos correctos (Recall / False-Safe) | el=15 con metadatos erroneos el=60 (Recall / False-Safe) | Sensibilidad FiLM |
|---|---|---|---|
| PerchNet-Baseline (sin FiLM) | 94,2% / 5,76% | 94,2% / 5,76% | 0,0 puntos (ciego al angulo solar) |
| PerchNet-FiLM v0.2 | 97,9% / 2,15% | 87,4% / 12,59% | -10,4 puntos recall / 5,9x mas false-safe |
| PerchNet-Nano v0.2 | 97,6% / 2,40% | 89,5% / 10,47% | -8,1 puntos recall / 4,4x mas false-safe |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo ocupa 47,3 KB (FiLM) o 33,5 KB (Nano) en memoria INT8, disenado para ejecutarse en microcontroladores sin GPU.
- GPU recomendadas: no requiere GPU; el objetivo son los microcontroladores ESP32-P4 (FiLM) y ESP32-S3 (Nano).
- Cabe en consumer GPU: si, aunque su proposito es la inferencia embebida; puede ejecutarse en cualquier CPU o GPU mediante el interprete TFLite de TensorFlow.
- Opciones de despliegue: esp-tflite-micro (runtime nativo para ESP32), TensorFlow Lite Interpreter en Python para validacion, y cualquier runtime compatible con TFLite.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Entrada: imagen RGB de 160x160x3 pixeles mas vector de 5 dimensiones en float32 (cuantizado internamente a INT8 por el interprete).
- Salida: mapa de 40x40x3 celdas con logits por clase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / Entrada | mIoU | False-Safe critico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PerchNet-FiLM v0.2 | 18.395 | 160x160x3 + vector 5D | 79,5% | 3,88% | MIT | Hugging Face |
| PerchNet-Nano v0.2 | 9.995 | 160x160x3 + vector 5D | 71,8% | 4,72% | MIT | Hugging Face |
| PerchNet-Baseline v0.1 | 14.251 | 160x160x3 + vector 5D | 78,9% | 8,46% | MIT | Hugging Face |

No se dispone de datos sobre modelos comparables de terceros en la informacion proporcionada. Las tres variantes de PerchNet comparten la misma tarea y formato, y la comparativa interna muestra que FiLM mejora el mIoU en 12,1 puntos y reduce el false-safe critico 3,7 veces respecto a v0.1, mientras que Nano sacrifica 7,7 puntos de mIoU a cambio de un 29% menos de tamano.

## Limitaciones y advertencias

- Estado honesto v0.2-synth-pretrain: los modelos fueron entrenados con sombras sinteticas generadas por ray-casting y evaluados sobre un conjunto de test sintetico; no estan certificados para vuelo hasta ser validados con footage real etiquetado de zonas de aterrizaje cenitales.
- Las metricas presentadas corresponden al conjunto de test de 300 escenas con sombras sinteticas, no a condiciones reales de vuelo.
- La precision del 100% (FiLM) y 99,7% (Nano) en el pad 4x4 se refiere al conjunto de test sintetico y puede degradarse en entornos no representados en el entrenamiento.
- El modelo esta especializado en terreno karstico mediterraneo (HERIDAL, SARD, Serbia); su generalizacion a otros tipos de terreno, biomas o condiciones atmosfericas no esta validada.
- La variante Baseline (sin FiLM) muestra una tasa de false-safe critico del 8,46%, por encima del umbral del 5%, y no supera la puerta G2; no se recomienda su uso en produccion.
- La variante Nano presenta un mIoU 7,7 puntos inferior a FiLM y un false-safe critico ligeramente mayor (4,72% frente a 3,88%), lo que debe tenerse en cuenta en misiones donde la seguridad sea critica.
- La entrada esta fija a 160x160x3 pixeles y el vector de metadatos a 5 dimensiones; no admite resoluciones superiores ni entradas sin informacion solar.
- No dispone de capacidades de texto, razonamiento ni interaccion multimodal; es exclusivamente un modelo de segmentacion de imagen.
- El repositorio tiene 0,0 GB de tamano y 107 descargas en el momento de la consulta, lo que indica un proyecto reciente con validacion limitada por parte de la comunidad.
- Aunque la licencia es MIT, el uso en drones comerciales o certificados requiere validacion adicional segun la normativa aeronautica aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/PerchNet
- Modelo FiLM: https://huggingface.co/inviolus/PerchNet/blob/main/models/perchnet_film_int8.tflite
- Modelo Nano: https://huggingface.co/inviolus/PerchNet/blob/main/models/perchnet_nano_int8.tflite
- Modelo Baseline: https://huggingface.co/inviolus/PerchNet/blob/main/models/perchnet_baseline_int8.tflite
- Configuracion: https://huggingface.co/inviolus/PerchNet/blob/main/config.json
- Overlays cualitativos: https://huggingface.co/inviolus/PerchNet/tree/main/overlays
