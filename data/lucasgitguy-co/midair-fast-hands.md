# Lucasgitguy-co/midair-fast-hands

## Resumen

Midair fast hands es una red neuronal minúscula de 226.365 parámetros diseñada para el seguimiento de manos en tiempo real entre dos inferencias consecutivas de MediaPipe Hand Landmarker. Desarrollada por Lucas Van De Weerd (Lucasgitguy-co), resuelve el problema de la latencia en dispositivos lentos: cuando MediaPipe tarda varios fotogramas en devolver una detección, esta red predice el movimiento de los 21 puntos de la mano en los fotogramas intermedios. Se integra como la opción "Hand tracking: Fast" en la aplicación Midair (antes llamada Air strings).

La red opera sobre recortes en escala de grises de 64x64 píxeles centrados en la mano y sobre las coordenadas previas de los puntos, y produce un desplazamiento estimado junto con una medida de incertidumbre por punto. Con solo 0,9 MB en formato ONNX, está pensada para ejecutarse en navegador (mediante `fast.js`) y en dispositivos de recursos limitados, donde el coste computacional de MediaPipe resulta prohibitivo fotograma a fotograma.

Su relevancia radica en que demuestra que una red de menos de un megabyte puede reducir el error de seguimiento en manos con retardo de forma sustancial (de 0,62 a 0,20 palmos de error medio en dedos con retardo de móvil), superando incluso a la estimación por flujo óptico en imágenes borrosas, a un coste de entrenamiento de solo 12.000 pasos en un MacBook Air M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional pequeña (detalles internos no disponibles; entrada con dos recortes 64x64 y vectores de puntos) |
| Parametros totales | 226.365 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión por fotograma, no secuencial) |
| Tipos de cuantizacion | No disponible (pesos en ONNX y PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | MIT (los datos de entrenamiento mantienen su propia licencia) |
| Formato de pesos | ONNX (`fast-hands.onnx`, 0,9 MB) y PyTorch (`fast-hands.pt`) |

## Arquitectura y entrenamiento

La red recibe como entrada dos recortes en escala de grises de 64x64 píxeles (forma `n, 2, 64, 64`, valores 0 a 1): el de la última imagen con respuesta de MediaPipe y el actual. Cada recorte es un cuadrado de 3,2 palmos alrededor de los puntos de la mano, con los dedos hacia arriba. Además, recibe un vector `points` de forma `n, 84` con los 21 puntos de la respuesta previa y los 21 puntos de un fotograma antes, normalizados entre -1 y 1, y produce `moves` de forma `n, 63`: el desplazamiento de cada punto en medios cuadrados y el logaritmo de la incertidumbre por punto en palmos. El preprocesado (recortes, `squareOf`, `into`) se implementa en `fast.js` para ejecución en navegador.

El entrenamiento utilizó 148 vídeos de 37 personas del conjunto IPN Hand (CC BY 4.0), con los puntos corregidos de IPN HandS (también CC BY 4.0), reservando 5 personas para validación. Se realizaron 12.000 pasos de 128 ejemplos en un MacBook Air M4, con aumentos de datos consistentes en cambios de iluminación, ruido, desenfoque y manos reflejadas. No se documenta el uso de RLHF, DPO ni técnicas de alineación, al tratarse de un modelo de regresión de puntos.

## Capacidades

- Predicción del desplazamiento de los 21 puntos de la mano entre dos detecciones de MediaPipe Hand Landmarker.
- Estimación de incertidumbre por punto (logaritmo de la duda en palmos).
- Funcionamiento en navegador mediante `fast.js` (generación de recortes y ejecución del modelo ONNX).
- Inferencia en dispositivos de bajos recursos: 0,9 MB de pesos, 226.365 parámetros.
- Relleno de fotogramas intermedios cuando la respuesta de MediaPipe llega con retardo (hasta 5 fotogramas en móvil según los experimentos).
- No realiza detección de manos por sí mismo: requiere una detección previa de MediaPipe.
- No dispone de tool calling, capacidades de agente, multilingües ni modo de razonamiento.

## Casos de uso

- Seguimiento de manos en navegador con latencia reducida: integrar `fast.js` y `fast-hands.onnx` en una aplicación web que use MediaPipe Hand Landmarker para interpolar los fotogramas entre detecciones y mantener una tasa de actualización visual fluida en equipos modestos.
- Realidad aumentada en móvil: usar la red para predecir la posición de los dedos durante los fotogramas de retardo de MediaPipe (hasta 5 fotogramas en iPhone según las pruebas), manteniendo la superposición de elementos AR alineada con la mano.
- Interfaces gestuales en dispositivos embebidos: desplegar el modelo ONNX (0,9 MB) en placas con poca memoria para suavizar el seguimiento de manos junto a un detector externo, reduciendo el error de punta de dedo de 0,62 a 0,20 palmos en condiciones de retardo de móvil.
- Control de presentaciones o demos interactivas: emplear los puntos predichos para mover un cursor o activar gestos en tiempo real cuando el detector principal no puede ejecutarse en cada fotograma.
- Investigación en seguimiento de puntos: usar el modelo como línea base ligera para experimentos de interpolación de landmarks, comparando su error (0,16-0,24 palmos) frente a flujo óptico (0,20-0,43 palmos).
- Filtrado de gestos con incertidumbre: aprovechar la salida de logaritmo de duda por punto para descartar o ponderar gestos poco fiables en aplicaciones de reconocimiento de gestos.
- Prototipado educativo: el repositorio incluye `prepare-fast.py`, `train-fast.py` y `export-fast.py`, lo que permite reproducir el pipeline completo desde vídeos hasta el modelo exportado en un portátil (MacBook Air M4, 12.000 pasos).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 13 personas distintas, con los puntos verificados de VERA-Hand. Error medio de punta de dedo en anchuras de palma:

| Escenario | Air strings 4.0 | Flujo óptico | Esta red |
|---|---|---|---|
| Retardo de móvil, 9.784 manos | 0,62 | 0,30 | 0,20 |
| Retardo de móvil, manos borrosas | 1,02 | 0,43 | 0,24 |
| Retardo de Mac, 10.284 manos | 0,26 | 0,20 | 0,16 |
| Retardo de Mac, manos borrosas | 0,43 | 0,29 | 0,21 |

Se excluyeron las manos que MediaPipe no detectó justo antes: 8 % en el escenario de móvil y 4 % en el de Mac. En imágenes nítidas, el flujo óptico obtiene resultados equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB (pesos de 0,9 MB en ONNX más buffers de entrada de dos recortes 64x64 por muestra).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU y en navegador. Cualquier GPU consumer (RTX 4090, RTX 3060, integradas) es sobrada.
- Cabe en cualquier GPU consumer y en dispositivos móviles o embebidos.
- Opciones de despliegue: ONNX Runtime (incluido en navegador vía `fast.js`), PyTorch (`fast-hands.pt` con la clase `Net` de `train-fast.py`), integración con el pipeline de MediaPipe en la aplicación Midair.
- Latencia y throughput: no se ha medido el tiempo de inferencia en teléfono; el retardo de móvil se imitó en un Mac. El entrenamiento completo (12.000 pasos de 128 ejemplos) se realizó en un MacBook Air M4.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Midair fast hands | 226.365 | Interpolación de 21 puntos de mano entre detecciones | MIT | Hugging Face, ONNX y PyTorch |
| MediaPipe Hand Landmarker | No disponible | Detección y landmarks de mano por fotograma | No disponible en la información | Google AI Edge |
| Flujo óptico (método clásico) | No aplica | Estimación de movimiento entre fotogramas | No aplica | Implementaciones abiertas |

Frente a MediaPipe Hand Landmarker, esta red no detecta manos por sí misma y depende de una detección previa; su ventaja es el coste (0,9 MB) y su función específica de rellenar fotogramas intermedios cuando MediaPipe llega tarde. Frente al flujo óptico, obtiene menor error en manos borrosas (0,24 frente a 0,43 palmos con retardo de móvil) y resultados equivalentes en imágenes nítidas (0,16 frente a 0,20 con retardo de Mac).

## Limitaciones y advertencias

- Necesita que la mano haya sido detectada previamente por MediaPipe; no puede encontrar una mano por sí misma.
- Es menos exacta que MediaPipe en la distancia entre pulgar e índice: los pellizcos juzgados con sus puntos empeoraron (36 de 130 vistos con 32 extra, frente a 43 con 15 extra), por lo que Midair toma esos datos de MediaPipe.
- En imágenes nítidas, el flujo óptico obtiene resultados equivalentes; la ventaja aparece con desenfoque y retardo.
- El retardo de móvil se imitó en un Mac; no se ha medido el tiempo de inferencia real en teléfono.
- Se excluyeron de la evaluación las manos no detectadas justo antes por MediaPipe (8 % en móvil, 4 % en Mac), lo que puede sesgar los resultados en escenarios con detecciones intermitentes.
- Licencia MIT para el modelo, pero los datos de entrenamiento (IPN Hand e IPN HandS, CC BY 4.0) mantienen su propia licencia y sus condiciones de atribución.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta; no hay pipeline declarado en Hugging Face ni idiomas especificados.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/midair-fast-hands
- Repositorio Midair: https://github.com/Gitguy268/midair
- MediaPipe Hand Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker
- Dataset IPN Hand: https://gibranbenitez.github.io/IPN_Hand/
- Puntos verificados VERA-Hand: https://github.com/GibranBenitez/VERA-Hand
