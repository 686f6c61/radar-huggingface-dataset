# Lucasgitguy-co/air-strings-pinch

## Resumen

Air strings pinch es un detector de gestos de pinza (contacto entre pulgar e índice) implementado como una red neuronal de 529 parámetros que se ejecuta en JavaScript sin dependencias. Lo desarrolla Lucasgitguy-co (Lucas Van De Weerd) y forma parte del instrumento de navegador Air strings, donde el gesto de pinza controla la interacción. No es un modelo generativo: consume los 21 puntos de mano que entrega MediaPipe Hand Landmarker y devuelve una puntuación entre 0 y 1 que indica si hay pinza.

Su relevancia está en su coste: la model card reporta unos 2 microsegundos por mano en un Mac, con pesos serializados en JSON o como script, lo que permite ejecutar detección de gestos en tiempo real dentro del navegador sin paquetes ni backend. La entrada se compone de 23 características normalizadas respecto al tamaño de la palma (distancias, huecos pulgar-índice a distintos retardos y velocidades), de modo que el detector es invariante a escala, posición, rotación y lateralidad de la mano.

Se distribuye con licencia MIT y fue entrenado únicamente con grabaciones de una persona, lo que acota su fiabilidad en otros usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) de 3 capas: 23 entradas, capas ocultas de 16 y 8 neuronas con activación tanh, salida única con sigmoide |
| Parametros totales | 529 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; usa una ventana temporal de 360 ms de puntos de mano (características a 0, 90, 180 y 270 ms) |
| Tipos de cuantizacion | No disponible (los pesos se publican en JSON y JavaScript, en precisión nativa) |
| Idiomas soportados | No disponible (modelo de visión/gestos, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | JSON (`pinch-net.json`) y script JavaScript (`pinch-net.js`) |

## Arquitectura y entrenamiento

El modelo es un perceptrón multicapa pequeño: 23 características de entrada, capas ocultas de 16 y 8 unidades con tanh y una salida con sigmoide. Las características derivan de los 21 puntos de MediaPipe Hand Landmarker: hueco entre pulgar e índice en el instante actual y en los retardos de 90, 180 y 270 ms, distancias internas de la mano y velocidades, todas expresadas como fracciones del tamaño de la palma. El código `pinch.js` transforma los puntos en esas 23 características y ejecuta la red.

El entrenamiento se hizo con grabaciones de una sola persona (Mac y teléfono), con puntos de mano en lugar de imágenes: pinzas siguiendo un tono, cerca y lejos, arrastres, y también reposo, conversación, saludos, alcances y balanceos sin pinza. Se usó la primera mitad de cada grabación con 30 versiones ligeramente distintas y augmantación con puños, dedos doblados y pulgares separados inventados. El script de entrenamiento solo requiere Node y tarda unos segundos. No hay constancia de RLHF ni DPO, por tratarse de un clasificador supervisado.

## Capacidades

- Detección binaria de pinza pulgar-índice con salida continua de confianza (0 a 1).
- Normalización respecto a la palma: invariante a tamaño, posición, rotación en la imagen y mano izquierda o derecha.
- Integración temporal mediante características a cuatro instantes (0, 90, 180 y 270 ms) dentro de una ventana de 360 ms.
- Ejecución en JavaScript sin paquetes, tanto en Node (`example.js`) como en el navegador (`AirPinch`).
- Criterio de histéresis sugerido en la aplicación objetivo: cuenta pinza por encima de 0,8 y la suelta por debajo de 0,3.
- No tiene capacidades de generación de texto, código, matemáticas, visión de imágenes, tool calling, agentes ni multimodalidad; usa como entrada las salidas de MediaPipe, no píxeles.

## Casos de uso

- Instrumento musical en el navegador (Air strings): el detector convierte cada pinza en un evento de control para tocar notas, con histeresis 0,8/0,3 para evitar parpadeo.
- Control gestual de interfaz web: activar botones o deslizadores con la mano frente a la cámara usando MediaPipe en el cliente y este modelo para el disparo.
- Demos creativas de baja latencia: dada la ejecución en JavaScript puro y el coste reportado de ~2 µs por mano, es adecuado para animaciones interactivas a 60 fps o más.
- Prototipado de datos de mano en Node: `example.js` y el formato JSON permiten inspeccionar y ajustar la detección sin infraestructura de ML.
- Detección ligera en el borde: al no requerir backend ni GPU, se puede incrustar en páginas estáticas o aplicaciones Electron.
- Segmentación temporal de eventos (pulsos de pinza) en grabaciones de puntos de mano procedentes de MediaPipe.

## Benchmarks y rendimiento

La model card publica resultados sobre la segunda mitad de las grabaciones propias (unos tres minutos) y sobre puntos derivados de HaGRID v2 (fotos de otras personas, usados para elegir entradas, no para entrenamiento).

| Métrica (grabaciones propias) | Air strings 3.0 | Reglas ajustadas | Esta red |
|---|---|---|---|
| Pinzas detectadas | 56 de 62 | 60 de 62 | 60 de 62 |
| Pinzas detectadas sin haber pinza | 9 en 57 s | 7 en 57 s | 2 en 57 s |
| Arrastres perdidos | 0 de 6 | 0 de 6 | 1 de 6 |

Una pinza cuenta desde 700 ms antes de su tono; con una ventana de 350 ms, la primera fila sería 52, 54 y 54.

| Métrica (HaGRID v2 vía MediaPipe) | Hueco por debajo de 0,25 palma | Esta red |
|---|---|---|
| Signos OK vistos como pinza | 523 de 533 | 532 de 533 |
| Otros gestos vistos como pinza | 40 de 9234 | 15 de 9234 |

## Requisitos de hardware

- VRAM: no aplica; el modelo pesa 529 parámetros y ejecuta en CPU.
- GPU recomendadas: ninguna; la model card reporta ~2 µs por mano en un Mac.
- Cabe en cualquier dispositivo capaz de ejecutar MediaPipe Hand Landmarker; el cuello de botella es la extracción de puntos, no la red.
- Despliegue: JavaScript puro en navegador (cargar `pinch-net.js` y `pinch.js`, usar `AirPinch`) o Node (`require('./pinch.js')`).
- Latencia y throughput: ~2 µs por mano por inferencia según la model card; el coste total dependerá del paso de MediaPipe.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Air strings pinch | MLP en JS | 529 parámetros | 21 puntos de MediaPipe | MIT | Hugging Face + repositorio GitHub |
| Air strings 3.0 | Reglas/DSP en la propia app | No aplica | Puntos de mano | No disponible | Código de Air strings |
| Reglas ajustadas | Reglas | No aplica | Puntos de mano | No disponible | No disponible como artefacto |

No se dispone de otros modelos comparables de detección de pinza en la información proporcionada.

## Limitaciones y advertencias

- Todas las grabaciones en movimiento las hizo una sola persona; el rendimiento con otros usuarios en movimiento no está validado.
- La grabación de teléfono presenta unas cuatro falsas pinzas por minuto, todas durante conversación con gestos de mano; el objetivo de como máximo una falsa pinza por minuto solo se cumple en la grabación de Mac.
- Los dedos apuntando directamente a la cámara son difíciles de detectar para MediaPipe y, en consecuencia, para este modelo.
- Los resultados sobre HaGRID v2 proceden de fotos estáticas (no movimiento) y se usaron para elegir las entradas, no para entrenar.
- Un arrastre de seis no se detectó en la red frente a cero en los enfoques basados en reglas.
- Licencia MIT: permite uso comercial y modificación con atribución (© Lucas Van De Weerd).
- No es un modelo generativo: cualquier uso fuera de detección de pinza a partir de puntos de mano requiere adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/air-strings-pinch
- Repositorio Air strings: https://github.com/Gitguy268/air-strings
- Script de entrenamiento: https://github.com/Gitguy268/air-strings/blob/32a995e/scripts/train-pinch.js
- MediaPipe Hand Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker
- Dataset derivado de HaGRID v2: https://huggingface.co/datasets/zhouxzh/portable-hagridv2-mediapipe-hand
