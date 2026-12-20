# JavideuS/f1-follow-line-e2e

## Resumen

`f1-follow-line-e2e` es un conjunto de tres redes neuronales de control visual extremo a extremo (end-to-end) para el ejercicio *End to End Visual Control* de JdeRobot Robotics Academy, en el que un coche de Fórmula 1 simulado en Gazebo debe seguir una línea roja de circuito usando únicamente la imagen de su cámara frontal. El autor, JavideuS, lo publica como práctica de la asignatura Robótica de Servicio (URJC, 2026) bajo licencia Apache 2.0 y en formato ONNX.

La arquitectura es de clonación de comportamiento (behavior cloning): las redes aprenden de un experto que conduce con la misma cámara y producen directamente la velocidad lineal `v` (m/s) y la velocidad angular `w` (rad/s). El modelo final, `pilotnet_gru`, combina un tronco convolucional tipo PilotNet (unos 250 000 parámetros, con batch norm y ELU) con una celda GRU compartida entre parches que aporta memoria temporal, de modo que el coche mantiene el giro cuando la línea desaparece de la vista en curvas cerradas.

El interés práctico reside en que es un ejemplo compacto y reproducible de pipeline completo de conducción autónoma simulada: preprocesado, red, exportación a ONNX con el escalado de píxeles y la conversión de salidas embebidos, y un único `code.py` listo para subir al ejercicio. La entrada es una imagen RGB de 66x200 (recorte del 47 % superior de la cámara de 640x480) y la inferencia se ejecuta a 10 Hz con dos memorias alternas para acomodar los 20 fps de la cámara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo PilotNet + celda GRU (memoria por parches); variantes `resnet18_gru` (ResNet18 preentrenada en ImageNet sin global pooling + GRU) y `pilotnet_baseline` (PilotNet sin memoria) |
| Parametros totales | ~250 000 en `pilotnet_gru`; no disponible para `resnet18_gru` y `pilotnet_baseline` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; memoria temporal mediante estado GRU de dimensión 64 por parche) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX en float32) |
| Idiomas soportados | no disponible (modelo de control visual, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` por carpeta); metadatos `crop` embebidos en el fichero |

Entrada y salida del grafo ONNX:

| | Entrada | Salida |
|---|---|---|
| Todas las variantes | `image`: float32 (1, 3, 66, 200), RGB 0-255 | `vw`: (1, 2), v y w |
| Con memoria | `hidden`: (1, parches, 64), ceros al inicio | `hidden_out`: memoria para la siguiente imagen |

Preprocesado: recortar el 47 % superior de la imagen de cámara de 640x480 (cielo), redimensionar a 200x66 con `INTER_AREA` y convertir BGR a RGB.

## Arquitectura y entrenamiento

`pilotnet_gru` sigue el diseño de PilotNet (Bojarski et al. 2016) con batch normalization y activaciones ELU, y añade una celda GRU compartida por todos los parches de la rejilla convolucional. La memoria se inicializa a cero y se suma a lo que ven las convoluciones, de forma que con memoria vacía la red conduce igual que sin ella. El modelo se entrenó con clips en los que la línea queda oculta durante un instante, para que el coche siga girando cuando la línea sale de la vista en una curva cerrada. En `resnet18_gru` el tronco es una ResNet18 preentrenada en ImageNet a la que se elimina el global pooling para conservar la información espacial de la línea.

Los datos proceden de dos fuentes: el dataset del curso `JdeRobot/e2e-visual-control-combined-dataset` (50 000 imágenes) y un dataset propio con el experto conduciendo Montmeló, Montreal y Nürburgring en ambos sentidos, incluyendo maniobras de recuperación tras salirse de la línea, más vistas generadas sintéticamente (imágenes redibujadas como si el coche se hubiera movido, girado o inclinado, o la carretera curvada, reetiquetadas por el experto). El circuito Simple no aporta ningún dato propio y se usa como test. La aumentación modifica aleatoriamente el aspecto del 80 % de las imágenes (asfalto, colores, formas, manteniendo la línea en su sitio), espeja la mitad y equilibra el ángulo de giro. No se documenta el número de tokens ni el uso de RLHF o DPO, por no tratarse de un modelo de lenguaje.

## Capacidades

- Control visual extremo a extremo: convierte una imagen RGB de cámara en velocidades lineal `v` (m/s) y angular `w` (rad/s).
- Seguimiento de línea roja de circuito en Gazebo sin otros sensores.
- Memoria temporal a corto plazo mediante GRU, que permite mantener el giro cuando la línea desaparece de la vista.
- Recuperación tras desviarse de la línea, aprendida de las maniobras del experto en el dataset propio.
- Generalización a circuitos no vistos (Simple y Mónaco) y a sentido de marcha invertido.
- Inferencia en CPU o GPU vía ONNX Runtime, con un grafo autocontenido que incluye escalado de píxeles y conversión de salidas a unidades físicas.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni procesamiento de audio o vision general más allá de la imagen de cámara.

## Casos de uso

- Ejercicio *End to End Visual Control* de JdeRobot Robotics Academy: se sube `code.py` junto con `model.onnx` y el coche completa vueltas en Gazebo sin calibrar nada más, gracias a que el recorte de entrenamiento viaja en los metadatos del fichero.
- Docencia y prácticas de aprendizaje por imitación: el repositorio incluye tres variantes (baseline, PilotNet+GRU, ResNet18+GRU) que permiten comparar el efecto de la memoria y de un tronco preentrenado sobre el mismo problema y con el mismo código de inferencia.
- Prototipado rápido de conducción autónoma simulada: al ser un ONNX de ~250k parámetros, se puede ejecutar en el propio bucle del simulador a 10 Hz con dos memorias alternas que absorben los 20 fps de la cámara.
- Punto de partida para transferencia a otros circuitos o dominios: el pipeline de aumentación (cambios de aspecto del 80 % de las imágenes, espejado, balanceo de dirección) y las vistas sintéticas reetiquetadas son reutilizables para reentrenar con datos propios.
- Evaluación de robustez en condiciones de oclusión: los clips con la línea oculta permiten estudiar cómo la memoria mantiene el giro en curvas cerradas, como se comprobó en la horquilla de Mónaco.
- Integración en pipelines de robótica basados en ONNX Runtime: el grafo incluye el preprocesado de escala y la conversión a m/s y rad/s, lo que simplifica el despliegue en entornos sin frameworks de deep learning completos.

## Benchmarks y rendimiento

Vueltas en Gazebo con `code.py` tal como se sube. El error es el desplazamiento medio de la línea respecto al centro de la imagen, en la fila situada a tres cuartos de la altura, como fracción de la mitad del ancho (0: centrado, 1: en el borde). El experto es el seguidor de línea del que provienen los datos.

Circuito Simple (nunca visto en entrenamiento). Media de 2 vueltas (baseline: 3, solo sentido horario):

| | Vuelta (s) | Error | Vuelta invertida (s) | Error |
|---|---|---|---|---|
| experto | 90.1 | 0.089 | | |
| `pilotnet_gru` | 90.2 | 0.086 | 94.5 | 0.123 |
| `resnet18_gru` | 89.7 | 0.095 | 91.3 | 0.107 |
| `pilotnet_baseline` | 86.6 | 0.121 | | |

Circuitos de entrenamiento. Una vuelta en cada sentido:

| | Montmeló | invertida | Montreal | invertida | Nürburgring | invertida |
|---|---|---|---|---|---|---|
| experto | 146.2 s, 0.071 | | 246.4 s, 0.058 | | 106.0 s, 0.072 | |
| `pilotnet_gru` | 145.8 s, 0.066 | 145.3 s, 0.062 | 252.5 s, 0.065 | 251.0 s, 0.065 | 106.6 s, 0.075 | 108.0 s, 0.080 |
| `resnet18_gru` | 145.0 s, 0.079 | 147.4 s, 0.078 | 257.7 s, 0.076 | 273.6 s, 0.102 | 108.3 s, 0.092 | 108.0 s, 0.095 |
| `pilotnet_baseline` | 158.1 s, 0.148 | | 324.6 s, 0.185 | | 118.5 s, 0.130 | |

Todas las vueltas se completaron. `pilotnet_gru` iguala el ritmo y la precisión del experto; `resnet18_gru` es igual de rápido pero algo menos preciso.

Mónaco (no está en la página del ejercicio; ejecutado en una copia del simulador, sin datos de entrenamiento de ese circuito): `pilotnet_gru` superó la horquilla en 3 de 3 ejecuciones y completó 1 vuelta (191.3 s); las otras dos ejecuciones perdieron la línea 120 m más tarde. `resnet18_gru` y el baseline perdieron la línea en la horquilla en las 3 ejecuciones. Una versión anterior de PilotNet sin memoria nunca superó la horquilla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~250 000 parámetros en float32 para `pilotnet_gru` el modelo ocupa del orden de 1 MB, por lo que la inferencia cabe en CPU sin GPU dedicada. Para `resnet18_gru` no se publica el tamaño.
- GPU recomendadas: no disponible; no se requiere GPU para el modelo final.
- Cabe en cualquier GPU de consumo, y también en CPU, dado el tamaño reducido del grafo ONNX.
- Opciones de despliegue: ONNX Runtime (usado en el `code.py` del autor), ejecutado dentro del bucle del simulador Gazebo de Robotics Academy.
- Latencia y throughput: la cámara entrega 20 imágenes por segundo y la GRU se entrenó a 10 Hz, con dos memorias alternas que reciben una imagen de cada dos. No se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Memoria temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pilotnet_gru` | PilotNet + GRU | ~250 000 | Sí (GRU) | Apache 2.0 | ONNX en Hugging Face |
| `resnet18_gru` | ResNet18 (sin global pooling) + GRU | no disponible | Sí (GRU) | Apache 2.0 | ONNX en Hugging Face |
| `pilotnet_baseline` | PilotNet del paper | no disponible | No | Apache 2.0 | ONNX en Hugging Face |

No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico del simulador Gazebo y de la tarea de seguimiento de línea roja; no es un modelo de propósito general ni un modelo de lenguaje.
- No se documentan sesgos ni riesgos de alucinación en el sentido habitual, pero sí un riesgo de fallo de control: `resnet18_gru` y el baseline pierden la línea en la horquilla de Mónaco, y `pilotnet_gru` falló en 2 de 3 ejecuciones en ese mismo circuito.
- El baseline puede tener datos del circuito Simple en su dataset del curso, ya que los circuitos de ese dataset no se listan; sus resultados en Simple no son comparables en igualdad de condiciones.
- El rendimiento depende del preprocesado exacto (recorte del 47 % superior, redimensionado a 200x66 con `INTER_AREA`, BGR a RGB) y del uso de dos memorias alternas a 10 Hz; desviarse de ese protocolo puede degradar el comportamiento.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, sin garantía.
- No se publican resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K), solo métricas de conducción en el simulador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JavideuS/f1-follow-line-e2e
- Dataset propio: https://huggingface.co/datasets/JavideuS/f1-follow-line-e2e
- Dataset del curso: https://huggingface.co/datasets/JdeRobot/e2e-visual-control-combined-dataset
- Robotics Academy (JdeRobot): https://jderobot.github.io/RoboticsAcademy/
- Paper de PilotNet (Bojarski et al. 2016): no se incluye enlace en la información proporcionada.
