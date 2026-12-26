# inviolus/PerchNet

## Resumen

PerchNet es una familia de modelos de segmentacion de imagen disenados para TinyML, desarrollados por Erdem Aslan (inviolus), que predicen un mapa de seguridad de la zona de aterrizaje de un dron a partir de una imagen RGB cenital de 160x160 píxeles. El objetivo es asistir al dron en la aproximacion final (a 10-15 metros sobre el terreno) identificando celdas seguras, obstaculos y zonas peligrosas por pendiente o sombra. La propuesta es relevante por su tamano extremadamente reducido: los pesos completos en INT8 ocupan entre 33,5 y 85,6 KB, lo que permite ejecutar la inferencia en microcontroladores como ESP32-P4 y ESP32-S3 sin acceleradores externos.

La version actual, v0.3-BlindSafe (diciembre de 2026), introduce una cabeza de estimacion solar latente y dropout de metadatos del 60% para eliminar el fallo de la v0.2, en el que una perdida o corrupcion de la informacion solar incrementaba el error critico de falsa seguridad un 5,9x (hasta el 12,59%). El modelo acepta opcionalmente un vector de 5 dimensiones con azimut y elevacion solares y altitud normalizada, y produce un mapa de 40x40x3 clases. Todos los ficheros exportados usan operaciones INT8 nativas de esp-tflite-micro con batch estatico igual a 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN compacta de segmentacion (variantes Nano y FiLM con modulacion condicional); detalles de capas no disponibles |
| Parametros totales | no disponible (tamano de pesos INT8: 33,5 a 85,6 KB segun variante) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 160x160x3 + vector opcional de 5 dimensiones) |
| Tipos de cuantizacion | INT8 completa (QAT, static batch=1, operaciones esp-tflite-micro) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`.tflite`) |

## Arquitectura y entrenamiento

PerchNet procesa una imagen RGB cenital de 160x160 y un vector opcional de 5 dimensiones con `[sin(az), cos(az), sin(el), cos(el), clip(alt_m/15, 0, 1)]`, y devuelve un mapa de 40x40x3 celdas clasificadas como `0=safe_ground`, `1=obstacle_rock_bush` y `2=steep_or_shadow_hazard`. Existen dos variantes: Nano, sin condicionamiento contextual, y FiLM, que aplica modulacion de caracteristicas condicionada por el vector solar y de altitud. La version v0.3-BlindSafe anade una cabeza de estimacion solar latente que permite inferir la iluminacion cuando los metadatos faltan o estan corruptos, y se entrena con un 60% de dropout modalidad `sun_meta=0`, ruido de cuantizacion de camara RGB565 y cuantizacion consciente del entrenamiento (QAT de 18 epocas sobre 140 totales).

Los datos de entrenamiento provienen de imagenes aereas reales del Mediterraneo y karst (HERIDAL y SARD, Serbia; 5.542 fotos) con particion sin fugas 70/15/15, complementadas con obstaculos 3D y sombras generadas mediante ray-casting fisico. Los resultados publicados se miden sobre un conjunto de test sintetico con sombras de 300 escenas (no se reporta validacion en video real de aterrizaje). El entrenamiento se ejecuta con `train_perchnet_v03.py` soportando modo `film` o `nano` y semillas configurables (s101, s42).

## Capacidades

- Segmentacion de imagen cenital en tres clases de seguridad para zonas de aterrizaje.
- Funcionamiento en modo ciego (`meta=0`) sin brujula ni GPS, gracias a la cabeza de autoestimo solar latente de la v0.3.
- Condicionamiento opcional por azimut solar, elevacion solar y altitud normalizada (variantes FiLM).
- Distribucion por clases con umbral de "4x4 Pad" reportado al 99,67-100% para la mayoria de variantes v0.3.
- Ejecucion en microcontroladores ESP32-P4 y ESP32-S3 con `esp-tflite-micro` y operaciones INT8 nativas.
- Compatibilidad con TensorFlow Lite (`.tflite`) e inferencia Python via `tf.lite.Interpreter`.
- No dispone de capacidades de texto, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- **Aterrizaje autonomo de drones de busqueda y rescate en terreno karstico**: el modelo clasifica cada celda de 4x4 pixeles en `safe_ground`, `obstacle_rock_bush` o `steep_or_shadow_hazard`, permitiendo al controlador de vuelo descartar zonas con obstaculos o pendientes durante la aproximacion final a 10-15 m AGL.
- **Integracion en microcontroladores de bajo coste (ESP32-S3 / ESP32-P4)**: con 33,5-85,6 KB de pesos y arenas de 170-373 KB en PSRAM, cabe en plataformas de sub-5 USD sin accelerador neuronal dedicado, a 18,5 FPS (Nano v0.2 en ESP32-S3) o 1,98-2,61 FPS (v0.3 en ESP32-P4).
- **Pipeline combinado con deteccion SAR en el mismo MCU**: el ejemplo reportado combina VoxHOD FN_HSD (deteccion de personas) con PerchNet-Nano v0.3 en 256 KB compartidos y 557,97 ms por ciclo (1,79 Hz), util para drones de busqueda que alternan deteccion y verificacion de zona de aterrizaje.
- **Operacion en modo degradado sin GPS ni brujula**: la cabeza de autoestimo solar latente permite mantener un error de falsa seguridad inferior al 6,84% aunque los metadatos solares falten o esten corruptos, escenario habitual en interiores, bajo dosel o tras perdida de sensores.
- **Verificacion previa a modelos mas grandes**: como filtro de bajo coste para descartar zonas claramente peligrosas antes de invocar segmentadores más pesados en el companion computer.
- **Prototipado academico de TinyML aplicado a robotica aerea**: los scripts `train_perchnet_v03.py` y el zoo de modelos v0.1/v0.2/v0.3 permiten reproducir experimentos de segmentacion con QAT y evaluacion TRUE/BLIND en entornos simulados.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre el conjunto de test sintetico de 300 escenas (TRUE = con metadatos solares correctos; BLIND = `meta=0`):

| Modelo | Tamano | TRUE mIoU | TRUE Hazard Rec | TRUE False-Safe | BLIND mIoU | BLIND False-Safe |
|---|---:|---:|---:|---:|---:|---:|
| PerchNet-FiLM v0.3 (s101) | 85,6 KB | 83,35% | 93,95% | 6,05% | 81,56% | 6,84% |
| PerchNet-FiLM v0.3 (s42) | 85,6 KB | 82,08% | 95,17% | 4,83% | 80,40% | 5,69% |
| PerchNet-Nano v0.3 (s101) | 64,6 KB | 81,08% | 95,31% | 4,69% | 79,53% | 5,35% |
| PerchNet-FiLM v0.2 | 47,3 KB | 79,5% | 96,1% | 3,88% | no disponible (12,59% FS con metadatos erroneos) | — |
| PerchNet-Nano v0.2 | 33,5 KB | 71,8% | 95,3% | 4,72% | no disponible (10,47% FS con metadatos erroneos) | — |
| PerchNet-Baseline v0.1 (sin FiLM) | 39,3 KB | 78,9% | 91,5% | 8,46% | 78,9% | 8,46% |

Rendimiento medido en silicio real:

| Plataforma | Modelo | Arena PSRAM | Latencia media | FPS |
|---|---|---:|---:|---:|
| ESP32-P4 (rev v1.3, 360 MHz, IDF 5.3.5, -O3) | PerchNet-Nano v0.3 (s101) | 215,8 KB | 383,68 ms | 2,61 |
| ESP32-P4 | PerchNet-FiLM v0.3 (s101/s42) | 268,0 KB | 504,68 ms | 1,98 |
| ESP32-P4 | Combinado VoxHOD + PerchNet-Nano v0.3 | 256,0 KB compartidos | 557,97 ms | 1,79 Hz |
| ESP32-S3 N16R8 + OV5640 (240 MHz, IDF 5.3.5, esp-nn 1.6.0) | PerchNet-Nano v0.2 | 170,2 KB | 54,04 ms | 18,5 |
| ESP32-S3 N16R8 + OV5640 | PerchNet-FiLM v0.2 | 373,6 KB | 176,67 ms | 5,66 |

No se dispone de benchmarks comparativos en tareas genericas (MMLU, HumanEval, GSM8K, etc.) al tratarse de un modelo de vision de nicho.

## Requisitos de hardware

- **VRAM/PSRAM**: no requiere GPU; en microcontroladores consume 170,2-373,6 KB de PSRAM como arena de inferencia (ESP32-S3) y 215,8-268,0 KB en ESP32-P4.
- **Flash**: los pesos ocupan 33,5-85,6 KB segun variante.
- **GPU no aplicable**: el modelo esta pensado para ejecucion en microcontrolador o en CPU; en escritorio `tf.lite.Interpreter` funciona en CPU sin requisitos relevantes.
- **Plataformas verificadas**: ESP32-S3 N16R8 con camara OV5640 (240 MHz) y ESP32-P4 rev v1.3 (360 MHz) con ESP-IDF v5.3.5 y esp-nn 1.6.0.
- **Opciones de despliegue**: TensorFlow Lite (`.tflite`) y `esp-tflite-micro`; las operaciones requeridas son INT8 nativas, y v0.3 necesita `AddTanh()` en `MicroMutableOpResolver` por la cabeza de autoestimo solar.
- **Latencia y throughput**: 54,04 ms / 18,5 FPS (Nano v0.2 en ESP32-S3); 176,67 ms / 5,66 FPS (FiLM v0.2 en ESP32-S3); 383,68 ms / 2,61 FPS (Nano v0.3 en ESP32-P4); 504,68 ms / 1,98 FPS (FiLM v0.3 en ESP32-P4).
- **Mediciones v0.3 en ESP32-S3**: pendientes segun la model card.

## Comparativa con modelos similares

No se dispone de datos publicados sobre modelos comparables de segmentacion de zona de aterrizaje en rangos TinyML (<100 KB) que el autor haya evaluado en la misma configuracion. La propia familia permite comparar variantes:

| Modelo | Tamano | TRUE mIoU | False-Safe (TRUE) | BLIND False-Safe | Licencia | Uso en MCU |
|---|---:|---:|---:|---:|---|---|
| PerchNet-FiLM v0.3 | 85,6 KB | 83,35% | 6,05% | 6,84% | Apache 2.0 | Si |
| PerchNet-Nano v0.3 | 64,6 KB | 81,08% | 4,69% | 5,35% | Apache 2.0 | Si |
| PerchNet-FiLM v0.2 | 47,3 KB | 79,5% | 3,88% | 12,59% (meta erronea) | Apache 2.0 | Si |
| PerchNet-Baseline v0.1 | 39,3 KB | 78,9% | 8,46% | 8,46% | Apache 2.0 | Si |

## Limitaciones y advertencias

- **No certificado para vuelo**: el autor indica explicitamente que el modelo no esta flight-certified hasta ser validado con video real etiquetado de aterrizaje cenital y verificacion con ToF/LiDAR descendente.
- **Evaluacion sobre datos sinteticos**: las metricas TRUE/BLIND se miden en un conjunto de 300 escenas sinteticas con sombras ray-cast, no en vuelo real. La generalizacion a otras condiciones de luz, camaras o terrenos es desconocida.
- **Dominio geografico acotado**: entrenamiento con imagenes de HERIDAL y SARD (Mediterraneo/karst, Serbia). El rendimiento en otros biomas (selva, urbano, nieve, desierto) no esta verificado.
- **Riesgo de falsa seguridad**: aunque la v0.3 reduce el error critico de falsa seguridad al 4,69-6,84% en BLIND, sigue siendo un fallo critico en una aplicacion de aterrizaje autonomo; deberia combinarse con sensores adicionales (ToF, LiDAR, altimetro).
- **Entrada muy restringida**: solo acepta imagenes 160x160 RGB normalizadas a [-1, 1] con recorte central desde la camara, sin batch dinamico ni resolucion variable.
- **Rendimiento por debajo de video fluido en ESP32-P4**: 1,98-2,61 FPS significa inferencias cada ~0,4-0,5 s; util para supervision de aterrizaje lento pero insuficiente para control reactivo rapido.
- **Dependencia de operadores**: v0.3 requiere registrar `AddTanh()` en `MicroMutableOpResolver`, y la integracion en firmware distinto de ESP-IDF/esp-tflite-micro puede no ser trivial.
- **Licencia Apache 2.0**: permite uso comercial y modificaciones con atribucion y conservacion de avisos; revisar `LICENSE` y `NOTICE` para obligaciones de redistribucion.
- **Sin benchmarks genericos**: no hay resultados en benchmarks estandar de vision (Cityscapes, ADE20K, etc.), por lo que la comparabilidad externa es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inviolus/PerchNet
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/inviolus/perchnet-demo
- Repositorio GitHub: https://github.com/ErdemWilkinson/PerchNet
- Perfil del autor en Hugging Face: https://huggingface.co/inviolus
- Perfil del autor en GitHub: https://github.com/ErdemWilkinson
