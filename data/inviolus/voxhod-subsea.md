# inviolus/VoxHOD-Subsea

## Resumen

VoxHOD-Subsea es un detector de basura marina subacuática de tipo TinyML, publicado por el usuario inviolus en Hugging Face. Se distribuye como dos modelos TFLite cuantizados a int8 (74,7 KB y 191 KB) pensados para ejecutarse en microcontroladores como el ESP32 y el ESP32-P4, y forma parte del proyecto VoxHOD, cuyo pipeline de entrenamiento es de código abierto bajo Apache 2.0. El modelo resuelve la detección de restos (debris) en imágenes de fondo marino mediante un mapa de calor de puntos, a partir de recortes de altura completa de 1080×1080 reducidos a 160×160.

La relevancia de esta ficha es doble: por un lado, demuestra que es posible desplegar un detector visual en un dispositivo de kilobytes; por otro, su propia model card documenta de forma transparente las limitaciones del enfoque, con una caída severa de rendimiento al cambiar de sitio (recall del 34,2 % en validación y del 16,7 % en el conjunto de test no visto). Se trata de una versión v0.1-alpha experimental, no de un modelo listo para producción.

El modelo se entrenó sobre el SeaClear Marine Debris Dataset (8.610 imágenes, CC BY 4.0) y fusiona 29 clases heterogéneas de restos en un único detector de puntos. La información disponible no incluye detalles sobre la arquitectura interna de la red, el número de parámetros ni la longitud de contexto (no aplica, al ser un modelo de visión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de visión tipo detector de mapa de calor de puntos (point-heatmap), sin detalles de capas disponibles; empaquetada en TFLite |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de 160×160 píxeles por recorte |
| Tipos de cuantizacion | int8 (QAT, quantisation-aware training) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC BY 4.0 para los pesos (con atribución a SeaClear); Apache 2.0 para el código |
| Formato de pesos | TFLite (`.tflite`) |
| Tamano de los artefactos | 74,7 KB (nano, width=0.5) y 191,0 KB (full, width=1.0) |
| Hardware objetivo | ESP32, ESP32-P4 y microcontroladores similares |
| Dataset de entrenamiento | SeaClear Marine Debris Dataset (8.610 imágenes) |
| Clases | 29 clases de restos subacuáticos fusionadas en un detector de puntos |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (número de capas, tipo de bloques convolucionales o diseño exacto de la cabeza de detección). Lo que sí se documenta es el pipeline: recortes de altura completa de 1080×1080 píxeles reducidos a 160×160, entrenamiento con aumentación específica para entorno subacuático (`VOX_UNDERWATER_AUG=1`) y cuantización int8 con QAT para producir los artefactos TFLite. Existen dos variantes, una "nano" con width=0.5 (74,7 KB) y una "full" con width=1.0 (191 KB).

El entrenamiento se realizó sobre el SeaClear Marine Debris Dataset, con 8.610 imágenes y sin datos de JAMSTEC ni del NC. La flora y fauna marina natural (`plant`, `animal_*`) y el hardware de ROV (`rov_*`) se mantuvieron como negativos duros. La evaluación es de fuga cero entre sitios: entrenamiento en los puertos de Bistrina y Marseille y evaluación en los sitios de isla no vistos de Jakljan, Slano y Lokrum. No se menciona el uso de RLHF ni de DPO, algo esperable en un modelo de visión.

## Capacidades

- Detección de restos subacuáticos mediante mapa de calor de puntos sobre recortes de 160×160 píxeles.
- Discriminación de 29 clases de restos fusionadas en una única salida de detección.
- Uso de negativos duros: distingue flora, fauna y hardware de ROV de la basura real.
- Inferencia en microcontroladores ESP32 y ESP32-P4 gracias al formato TFLite int8.
- Dos perfiles de tamaño (nano y full) para ajustar el compromiso entre precisión y huella de memoria.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Inspección de cascos y muelles con ROV: el modelo puede ejecutarse a bordo de un ROV de bajo consumo para señalar restos en tiempo real, aunque su recall limitado exige revisión humana posterior.
- Boyas y vehículos autónomos de superficie (AUV/USV): la variante nano de 74,7 KB cabe en el firmware de un ESP32 y permite un filtrado previo de fotogramas antes de transmitirlos a tierra.
- Monitorización de puertos y zonas costeras: con recortes de altura completa, se puede desplegar en cámaras sumergidas fijas para generar alertas de acumulación de basura.
- Investigación y docencia en TinyML: sirve como base reproducible (pipeline Apache 2.0) para estudiar el desplazamiento de dominio en detectores ultra pequeños.
- Detección de negativos duros en pipelines de limpieza: al distinguir fauna y hardware de ROV, puede reducir falsos positivos en sistemas de recogida automática.
- Prototipado de sistemas de bajo coste: el tamaño de 191 KB permite incluirlo en placas con memoria muy limitada donde no cabría un detector convencional.

## Benchmarks y rendimiento

Resultados de la model card sobre sitios no vistos (recortes de altura completa 1080×1080 → 160×160, umbral t=0,20):

| Modelo | Tamano | Split (sitios no vistos) | Recall t=0,20 | Precision t=0,20 | FA/recorte | Recall @0,3 FA |
|---|---:|---|---:|---:|---:|---:|
| FN_V11 | 74,7 KB | val (Jakljan + Slano, 2.180 recortes) | 29,7 % | 12,9 % | 3,820 | 5,1 % |
| FN_V11 | 74,7 KB | test (Lokrum, 3.888 recortes) | 16,7 % | 14,5 % | 1,596 | 5,8 % |
| FV_V11 | 191,0 KB | val (Jakljan + Slano, 2.180 recortes) | 34,2 % | 13,2 % | 4,309 | 6,6 % |
| FV_V11 | 191,0 KB | test (Lokrum, 3.888 recortes) | 15,6 % | 13,4 % | 1,645 | 4,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo de visión.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para memoria de microcontrolador. Huella de 74,7 KB (nano) o 191 KB (full) en flash.
- GPU recomendadas: no disponibles; no requiere GPU para inferencia, solo para el entrenamiento (no especificado en la información).
- Cabe en microcontroladores ESP32 y ESP32-P4; también puede ejecutarse en cualquier dispositivo con intérprete TFLite.
- Opciones de despliegue: intérprete TFLite / TensorFlow Lite Micro; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card no incluye comparaciones con otros detectores TinyML de basura marina, por lo que no es posible establecer una comparativa fiable sin inventar cifras.

## Limitaciones y advertencias

- Modelo experimental (v0.1-alpha): el propio autor advierte de que no está listo para producción.
- Desplazamiento de dominio severo: el recall cae del 34,2 % (validación) al 16,7 % (test en Lokrum), lo que indica una generalización muy limitada entre sitios.
- Precisión baja: en torno al 13-14 % a t=0,20, con entre 1,6 y 4,3 falsos positivos por recorte.
- Fusión de 29 clases visualmente no relacionadas en un único detector de puntos, lo que dificulta la discriminación.
- Riesgo de falsos negativos y positivos en entornos distintos a los de entrenamiento (puertos de Bistrina y Marseille).
- Licencia CC BY 4.0 para los pesos: requiere atribución a SeaClear; el código es Apache 2.0.
- No procesa texto ni idiomas; no dispone de tool calling ni capacidades de agente.
- No se documentan sesgos específicos más allá del desplazamiento de dominio entre sitios.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/VoxHOD-Subsea
- Código y pipeline de entrenamiento (Apache 2.0): https://github.com/ErdemWilkinson/VoxHOD
- Dataset SeaClear Marine Debris: https://github.com/tud-amr/seaclear_marine_debris_dataset
