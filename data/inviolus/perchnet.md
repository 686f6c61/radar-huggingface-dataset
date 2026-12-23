# inviolus/PerchNet

## Resumen

PerchNet es un modelo de segmentación de imagen ultraligero (TinyML) desarrollado por el usuario inviolus para la detección de zonas seguras de aterrizaje en drones autónomos de búsqueda y rescate. Dada una imagen cenital RGB de 160x160 píxeles y un vector de 5 dimensiones con información solar y de altitud, el modelo genera un mapa de seguridad de 40x40 celdas que clasifica cada zona como suelo seguro, obstáculo (roca o arbusto) o peligro por sombra o pendiente pronunciada.

La relevancia de PerchNet radica en que ejecuta inferencia INT8 completa sobre microcontroladores ESP32-P4 y ESP32-S3 mediante `esp-tflite-micro`, con modelos de entre 33,5 y 47,3 KB de tamaño y 9.995 a 18.395 parámetros. La versión v0.2 incorpora modulación FiLM condicionada por la elevación solar y la altitud, lo que permite al modelo adaptar su detección de sombras y obstáculos según la geometría de iluminación real. Está pensado para la fase de aproximación final a menos de 10-15 metros sobre el nivel del suelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional ligera para segmentación de imagen con modulación FiLM (PerchNet-FiLM); variante Nano sin FiLM (PerchNet-Nano) |
| Parametros totales | 18.395 (FiLM v0.2); 9.995 (Nano v0.2); 14.251 (Baseline v0.1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de imagen 160x160x3 + vector de 5 dimensiones) |
| Tipos de cuantizacion | INT8 (cuantización completa, operadores nativos TFLite Micro) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | TFLite (`.tflite`), estático batch=1 |
| Tamano del modelo | 47,3 KB (FiLM), 33,5 KB (Nano), 39,3 KB (Baseline) |
| Entrada | Imagen RGB 160x160x3 + vector solar/altitud de 5 dimensiones `[sin(az), cos(az), sin(el), cos(el), clip(alt_m/15, 0, 1)]` |
| Salida | Mapa de seguridad 40x40x3 (3 clases: suelo seguro, obstáculo roca/arbusto, peligro por sombra o pendiente) |
| Operadores TFLite Micro | CONV_2D, DEPTHWISE_CONV_2D, RESIZE_NEAREST_NEIGHBOR, CONCATENATION, FULLY_CONNECTED, LOGISTIC, MUL, ADD |
| Hardware objetivo | ESP32-P4 (FiLM), ESP32-S3 (Nano) |

## Arquitectura y entrenamiento

PerchNet es una red convolucional compacta diseñada para segmentación semántica por celdas sobre microcontroladores. La variante FiLM incorpora capas de modulación Feature-wise Linear Modulation condicionadas por el vector de 5 dimensiones que codifica el azimut solar, la elevación solar y la altitud normalizada. Esta modulación permite que la red ajuste dinámicamente su sensibilidad a sombras proyectadas en función de la geometría solar real, algo crítico cuando el dron opera con sol bajo (sombras largas) o alto (sombras cortas). La variante Nano prescinde de FiLM para reducir el cómputo y el tamaño en microcontroladores con menos recursos.

El entrenamiento de la versión v0.2 se realizó sobre texturas aéreas reales de terreno mediterráneo y kárstico procedentes de los conjuntos HERIDAL, SARD y Serbia (5.542 fotografías), con una división estricta a nivel de imagen de 70/15/15 sin fugas. Los datos se aumentaron con obstáculos 3D proyectados mediante ray-casting físico y sombras direccionales calculadas como `L = H / tan(el)`, además de negativos difíciles (parches de suelo oscuro o nubes etiquetados como seguros, y rocas bajo cielo cubierto sin sombra etiquetados como obstáculo). El entrenamiento empleó una pérdida asimétrica de falso-seguro de 6,5x a 7,5x y checkpointing orientado a seguridad G2, ejecutado con dos semillas independientes (42 y 101). El autor indica explícitamente que los modelos no están certificados para vuelo hasta ser validados con grabaciones reales etiquetadas de zonas de aterrizaje cenitales.

## Capacidades

- Segmentación semántica de imagen en tres clases por celda: suelo seguro, obstáculo (roca o arbusto) y peligro por sombra o pendiente pronunciada.
- Inferencia INT8 completa con operadores nativos de `esp-tflite-micro`, sin necesidad de operadores personalizados.
- Modulación condicionada por geometría solar y altitud (solo en la variante FiLM): el modelo adapta su detección de sombras y obstáculos según el ángulo de elevación solar y la altura sobre el suelo.
- Detección de zonas de aterrizaje seguras mediante una ventana de 4x4 celdas sobre el mapa de salida de 40x40.
- Ejecución en microcontroladores ESP32-P4 y ESP32-S3 con modelos de menos de 48 KB.
- Entrada de imagen fija de 160x160x3 píxeles RGB y vector de metadatos de 5 dimensiones.
- No dispone de capacidades de generación de texto, tool calling, agentes ni procesamiento de lenguaje natural.

## Casos de uso

- Aterrizaje autónomo de drones de búsqueda y rescate: el modelo clasifica el terreno bajo el dron en la fase de aproximación final (menos de 10-15 metros sobre el nivel del suelo) y localiza una ventana de 4x4 celdas segura para posarse. Su tamaño de 33,5-47,3 KB permite ejecutarlo a bordo en el propio microcontrolador del dron sin enlace de radio.
- Nodos de sensado en red de 360 grados: la variante Nano (33,5 KB) está pensada para nodos ESP32-S3 con recursos limitados que transmiten o procesan mapas de seguridad locales en una flota distribuida.
- Detección de obstáculos en entornos kársticos y mediterráneos: el modelo está entrenado con texturas reales de HERIDAL, SARD y Serbia, por lo que reconoce rocas, arbustos y pendientes propias de esos terrenos.
- Planificación de zonas de aterrizaje con iluminación variable: la modulación FiLM permite al modelo ajustar la detección de sombras cuando el sol está bajo (sombras largas que pueden confundirse con obstáculos) o alto (sombras cortas), algo relevante en operaciones que se prolongan durante horas.
- Integración en pipelines de visión embebida con TFLite Micro: al usar exclusivamente operadores nativos de `esp-tflite-micro` y cuantización INT8 estática con batch=1, el modelo se integra directamente en firmware de ESP32 sin necesidad de conversiones adicionales.
- Investigación en TinyML y seguridad de modelos: el autor publica métricas de falsos seguros críticos, checkpointing orientado a seguridad y ablaciones de sensibilidad solar, lo que lo convierte en un caso de estudio para evaluación de riesgos en modelos de percepción embebidos.

## Benchmarks y rendimiento

Los resultados publicados se evalúan sobre un conjunto de test sintético de 300 escenas con sombras generadas por ray-casting.

| Modelo | mIoU (3 clases) | Recall de peligro | Falso-seguro crítico (<=5%) | Precisión pad 4x4 | Puertas G1/G2/G3 |
|---|---:|---:|---:|---:|:---:|
| PerchNet-FiLM v0.2 (47,3 KB) | 79,5% | 96,1% | 3,88% | 100,0% (300/300) | P/P/P |
| PerchNet-Nano v0.2 (33,5 KB) | 71,8% | 95,3% | 4,72% | 99,7% (299/300) | P/P/P |
| PerchNet-Baseline v0.1 (39,3 KB) | 78,9% | 91,5% | 8,46% | 100,0% (300/300) | P/F/P |

Ablación de sensibilidad solar (escenas con sol bajo `el=15°`, comparando vector real frente a vector corrupto `el=60°`):

| Modelo | `el=15°` + meta real (recall / falso-seguro) | `el=15°` + meta errónea `el=60°` (recall / falso-seguro) | Sensibilidad FiLM |
|---|---:|---:|---|
| PerchNet-Baseline | 94,2% / 5,76% | 94,2% / 5,76% | 0,0 pts (ciego al ángulo solar) |
| PerchNet-FiLM v0.2 | 97,9% / 2,15% | 87,4% / 12,59% | -10,4 pts recall / 5,9x más falso-seguro |
| PerchNet-Nano v0.2 | 97,6% / 2,40% | 89,5% / 10,47% | -8,1 pts recall / 4,4x más falso-seguro |

## Requisitos de hardware

- Inferencia en microcontrolador: ESP32-P4 (variante FiLM, 47,3 KB) y ESP32-S3 (variante Nano, 33,5 KB), con `esp-tflite-micro` y operadores INT8 nativos.
- Memoria: los modelos ocupan entre 33,5 y 47,3 KB en INT8, con entrada de 160x160x3 píxeles y salida de 40x40x3 celdas.
- No requiere GPU para inferencia en producción; el despliegue objetivo es en microcontrolador.
- Para pruebas en escritorio puede ejecutarse con el intérprete TFLite de TensorFlow en Python (el ejemplo de la model card usa `tf.lite.Interpreter`).
- No se han publicado datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto/Entrada | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| PerchNet-FiLM v0.2 | 18.395 | 47,3 KB | Imagen 160x160x3 + vector 5D | MIT | Hugging Face (`inviolus/PerchNet`) |
| PerchNet-Nano v0.2 | 9.995 | 33,5 KB | Imagen 160x160x3 + vector 5D | MIT | Hugging Face (`inviolus/PerchNet`) |
| PerchNet-Baseline v0.1 | 14.251 | 39,3 KB | Imagen 160x160x3 + vector 5D | MIT | Hugging Face (`inviolus/PerchNet`) |

No se dispone de información sobre modelos comparables de terceros en la documentación proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que los modelos no están certificados para vuelo hasta ser validados con grabaciones reales etiquetadas de zonas de aterrizaje cenitales.
- Las métricas publicadas se evalúan sobre un conjunto de test sintético de 300 escenas con sombras generadas por ray-casting, no sobre datos reales etiquetados de vuelo.
- El modelo está entrenado con texturas aéreas de HERIDAL, SARD y Serbia (terreno mediterráneo y kárstico); su generalización a otros entornos geográficos o tipos de vegetación no está documentada.
- La variante Baseline (sin FiLM) es ciega al ángulo solar: su rendimiento no cambia cuando se le proporciona una elevación solar incorrecta, lo que implica que no ajusta la detección de sombras a la geometría de iluminación real.
- La variante FiLM depende de que el vector de metadatos solares sea correcto: con una elevación solar errónea (`el=60°` en escenas de `el=15°`), el recall de peligro cae 10,4 puntos y el falso-seguro crítico se multiplica por 5,9.
- El falso-seguro crítico (clasificar como seguro una zona peligrosa) es la métrica de riesgo principal; aunque las versiones v0.2 lo reducen por debajo del 5%, sigue siendo un riesgo residual en producción.
- La entrada está fijada a 160x160x3 píxeles y batch=1; no admite resoluciones variables ni procesamiento por lotes.
- No se han publicado datos de latencia, throughput ni consumo energético en la información disponible.
- El repositorio tiene 0,0 GB de tamaño declarado y 189 descargas; no se dispone de información sobre el mantenimiento futuro del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/PerchNet
- Archivos de modelo citados en la model card: `models/perchnet_film_int8.tflite`, `models/perchnet_nano_int8.tflite`, `models/perchnet_baseline_int8.tflite`
- Configuración: `config.json` en el repositorio
- Overlays cualitativos: `overlays/film/` y `overlays/nano/` en el repositorio
