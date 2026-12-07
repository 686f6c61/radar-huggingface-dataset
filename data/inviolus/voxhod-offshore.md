# inviolus/VoxHOD-Offshore

## Resumen

VoxHOD-Offshore es un detector de objetos TinyML especializado en la detección de nadadores y personas en el agua a partir de imágenes aéreas capturadas por drones. Lo desarrolla el autor independiente inviolus como variante marítima del proyecto VoxHOD de Erdem Aslan, y está pensado para despliegue en microcontroladores de la familia ESP32, en concreto el ESP32-P4. El modelo resuelve el problema de la búsqueda y rescate en mar abierto (search-and-rescue, SAR) sobre hardware de muy bajo consumo, tratando embarcaciones, motos de agua, boyas y reflejos solares como negativos duros para reducir falsos positivos.

Técnicamente es una red convolucional anchor-free con arquitectura de mapa de calor (heat-only) que transforma una entrada de 160×160 píxeles en una salida de 40×40×1. Se distribuye en formato TFLite con cuantización int8 y en dos tamaños principales: 74.7 KB (Nano) y 191 KB (Flagship). El modelo se entrena desde cero sobre el dataset público SeaDronesSee, de dominio público (CC0 1.0), lo que elimina cualquier restricción de datos no comerciales.

Su relevancia actual radica en demostrar que la detección de personas en el agua con precisión cercana al 90 % de recall es viable en un microcontrolador de 360 MHz con un presupuesto de memoria de unos 212 KB y latencias de 155 ms por tesela, habilitando drones de rescate autónomos de bajo coste sin conexión a la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN anchor-free con salida de mapa de calor (heat-only), 160×160 → 40×40×1 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | int8 (full-integer), SIMD-aligned en la variante Pico |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 (pesos); código y pipeline Apache 2.0; dataset SeaDronesSee CC0 1.0 |
| Formato de pesos | TFLite (.tflite) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura convolucional compacta de tipo anchor-free que produce únicamente un mapa de calor de 40×40×1 a partir de teselas de 160×160 píxeles, sin ramas de regresión de cajas delimitadoras. Esta simplicidad reduce el coste computacional y de memoria, lo que permite su ejecución en microcontroladores. Se ofrecen varias variantes: `FN_BASE` (74.7 KB), `FV_SOUP_V2` y `FV_HSD_S3` (191 KB), y `PICO_KD` (55.0 KB, con ancho `w=0.375` alineado a SIMD).

El entrenamiento se realizó desde cero sobre el dataset SeaDronesSee, de dominio público. La variante Flagship `FV_SOUP_V2` emplea destilación de conocimiento con tres profesores y promediado de pesos (soup), mientras que la variante Pico se destila directamente desde `FV_SOUP_V2`. Los resultados se reportan con intervalos de confianza sobre tres semillas (S1/S2/S3). El modelo trata explícitamente barcos, motos de agua, boyas y reflejos solares como negativos duros durante el entrenamiento.

## Capacidades

- Detección de nadadores y personas en el agua en imágenes aéreas de dron.
- Discriminación de negativos duros: embarcaciones, motos de agua, boyas y reflejos solares.
- Detección de nadadores pequeños (8–16 px) con recall superior al 96 %.
- Inferencia en dispositivo en microcontroladores ESP32-P4 (360 MHz) con 155.36 ms por tesela en la variante Nano.
- Ejecución en pila triple de firmware junto a otros modelos TinyML (Flâneur y Voice Hat A).
- No soporta tool calling, agentes ni procesamiento de lenguaje; es exclusivamente un detector visual.

## Casos de uso

- Búsqueda y rescate marítimo con drones: el modelo se embarca en un dron equipado con ESP32-P4 para detectar nadadores en tiempo real sobre teselas de 160×160, permitiendo barridos autónomos de zonas de naufragio sin conexión a la nube.
- Vigilancia de playas y zonas de baño: integrado en cámaras aéreas fijas o drones de patrulla, alerta sobre personas en apuros tratando bañistas, boyas y embarcaciones como negativos duros para minimizar falsas alarmas.
- Monitorización de competiciones acuáticas: detección de nadadores en aguas abiertas para seguimiento y seguridad de participantes en pruebas de larga distancia.
- Sistemas de alerta temprana en puertos y costas: despliegue en boyas o plataformas con microcontrolador para detectar personas caídas al agua en zonas de atraque.
- Drones de bajo coste para ONG y protección civil: al requerir solo 74.7 KB de modelo y 211.9 KB de arena, cabe en hardware económico y de bajo consumo, ideal para flotas de rescate con presupuesto limitado.
- Investigación en TinyML marítimo: sirve como referencia reproducible (código Apache 2.0, dataset CC0) para experimentos de destilación y cuantización en detección aérea.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test no visto de SeaDronesSee (4,512 teselas, 755 nadadores, IC de 3 semillas):

| Modelo | Tamaño | FA/tesela @80 % Rec | Recall @0.3 FA | Nadadores pequeños (8–16 px) |
|---|---:|---:|---:|---:|
| `voxhod_offshore_fv_soup_v2_int8.tflite` | 191.0 KB | 0.089 | 90.7 % | 98.3 % |
| `voxhod_offshore_fv_hsd_s3_int8.tflite` | 191.0 KB | 0.099 | 89.5 % | 98.3 % |
| `FV_HSD` media 3 semillas | 191.0 KB | 0.124 ± 0.022 | 88.1 ± 1.3 % | 98.2 ± 0.6 % |
| `voxhod_offshore_fn_base_int8.tflite` | 74.7 KB | 0.185 | 86.1 % | 97.0 % |
| `FN_BASE` media 3 semillas | 74.7 KB | 0.208 ± 0.032 | 84.0 ± 1.8 % | 96.5 ± 0.6 % |
| `voxhod_offshore_v1_pico_kd_int8.tflite` | 55.0 KB | 0.185 | 84.6 % | 96.2 % |

El modelo Flagship alcanza 60.2 % de precisión a 80 % de recall y 81.3 % de recall a 0.1 FA/tesela. El modelo Pico logra 72.3 % de recall a 0.1 FA/tesela, 1.7 puntos por encima del Nano de 74.7 KB.

## Requisitos de hardware

- VRAM/RAM: no aplica GPU; requiere 211.9 KB de arena en el ESP32-P4 para la variante Nano.
- Hardware objetivo: ESP32-P4 rev v1.3 a 360 MHz; también ejecutable en otros microcontroladores con soporte TFLite Micro.
- No requiere GPU de escritorio para inferencia; para entrenamiento o conversión se recomienda una GPU convencional (no especificada).
- Despliegue: TFLite / TensorFlow Lite Micro; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: 155.36 ms por tesela en la variante Nano de 74.7 KB sobre ESP32-P4 a 360 MHz. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Recall @0.3 FA | Nadadores pequeños | Licencia | Despliegue |
|---|---:|---:|---:|---|---|
| VoxHOD-Offshore Flagship (este) | 191.0 KB | 90.7 % | 98.3 % | Apache 2.0 | TFLite / ESP32 |
| VoxHOD-Offshore Nano (este) | 74.7 KB | 86.1 % | 97.0 % | Apache 2.0 | TFLite / ESP32 |
| VoxHOD-Offshore Pico (este) | 55.0 KB | 84.6 % | 96.2 % | Apache 2.0 | TFLite / ESP32 |
| VoxHOD original (Erdem Aslan) | no disponible | no disponible | no disponible | Apache 2.0 | TFLite |

No se dispone de datos de benchmarks de modelos competidores comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre SeaDronesSee; puede degradarse en condiciones de iluminación, oleaje o aguas distintas a las del dataset.
- Diseñado para imágenes aéreas de dron; no está validado para cámaras terrestres o submarinas.
- Salida solo de mapa de calor, sin cajas delimitadoras; requiere post-procesado para localizar instancias.
- Riesgo de falsos positivos ante objetos brillantes o reflectantes no vistos en entrenamiento, pese al uso de negativos duros.
- No procesa lenguaje ni soporta tool calling; no es un modelo multimodal.
- La latencia de 155 ms por tesela limita la cadencia en barridos de alta resolución; requiere planificación de teselado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del código base VoxHOD y citar el dataset CC0.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/VoxHOD-Offshore
- Repositorio de código y pipeline: https://github.com/ErdemWilkinson/VoxHOD
- Dataset SeaDronesSee: https://huggingface.co/datasets/dronefreak/SeaDronesSee
