# inviolus/Posibrain

## Resumen

Flâneur (anteriormente Posibrain) es una política de navegación y búsqueda en miniatura para microcontroladores de la clase ESP32, desarrollada por Erdem Aslan. El modelo resuelve un problema concreto: dotar a un dron de bajo coste de capacidad de exploración autónoma y búsqueda de personas en un entorno forestal simulado, sin depender de conectividad a la nube ni de hardware de altas prestaciones. Se entrena desde cero en simulación mediante aprendizaje por refuerzo (PPO) y se cuantiza a int8 completo, con un tamaño final de 60,2 KB (21,2 KB en la variante nano).

La relevancia actual reside en su enfoque TinyML: demuestra que una política de RL con 52.420 parámetros puede ejecutarse en la SRAM interna de un ESP32-P4 en 1,655 ms y superar ligeramente a una regla heurística ajustada (84,2 % frente a 80,6 % de tasa de éxito en 2.000 episodios de test). No es un modelo de lenguaje ni un transformer generativo: es una red convolucional pequeña con entradas de mapa local, máscara global de exploración y vector escalar, con 12 acciones discretas.

El proyecto se publica bajo licencia Apache 2.0 con código y pesos abiertos, e incluye documentación honesta de los experimentos fallidos (multi-dron, cabeza de probabilidad de éxito, poda). Es relevante para investigadores en robótica de bajo consumo, sistemas embebidos y RL aplicado a simulación, no para casos de uso de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pequeña (parche de mapa local + máscara global explorada + vector escalar), política PPO |
| Parametros totales | 52.420 (variante completa); 13.656 (nano, ancho 0,5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es modelo de lenguaje; entrada es mapa + estado) |
| Tipos de cuantizacion | int8 completo (I/O incluidos); versión float de referencia |
| Idiomas soportados | No disponible (no es modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (int8 y float) |
| Acciones | 12 (8 direcciones, escanear, subir altitud, bajar altitud, reportar) |
| Tamaño int8 | 60,2 KB (completo); 21,2 KB (nano) |
| Latencia en ESP32-P4 | 1,655 ms (completo); 0,888 ms (nano) |
| Arena de memoria | 12,0 KB (completo); 10,9 KB (nano) |

## Arquitectura y entrenamiento

La política es una CNN pequeña que recibe tres entradas: un parche local del mapa, una máscara global de lo explorado y un vector escalar de estado (batería, altitud, etc.). Se entrena con PPO en un simulador de bosque/pantano generado proceduralmente, de 1 km x 1 km con celdas de 10 m, ejecutado en CPU con numba y entrenado en GPU con TensorFlow (WSL Ubuntu). Cada episodio presenta un terreno nuevo y una ubicación aleatoria de la persona a buscar; el dron parte de la esquina base con batería llena y no conoce la posición del objetivo.

La recompensa proviene principalmente de un reporte correcto (posición dentro de 50 m de la persona), con penalización por falsas alarmas (los pájaros generan detecciones falsas) y un coste energético por segundo. La altitud es un compromiso real: alta da mayor cobertura pero el dosel forestal oculta más a las personas; baja es precisa pero estrecha. Se realizó una recalibración del simulador (penalización de dosel dependiente de altitud) tras detectar que una regla simple de "volar alto" alcanzaba el 93,5 % en la primera calibración, lo que evidenciaba ausencia de compromiso real de altitud. Los checkpoints se seleccionaron en semillas distintas (1.000.000+) a las de test (2.000.000+). No se midió varianza entre ejecuciones de entrenamiento (una sola ejecución por configuración).

## Capacidades

- Navegación autónoma y exploración en un mapa forestal/pantano simulado de 1 km x 1 km.
- Búsqueda de personas sin pista previa de ubicación, partiendo de una base conocida.
- Gestión de compromiso de altitud (cobertura amplia frente a precisión de detección).
- Detección de falsos positivos (pájaros) y penalización de falsas alarmas.
- Reporte de posición con criterio de acierto a 50 m.
- Gestión implícita de batería mediante coste energético en la recompensa.
- Ejecución en microcontrolador con cuantización int8 completa (I/O incluidos).
- Variante nano (13.656 parámetros) para presupuestos de memoria muy reducidos.
- No soporta tool calling, function calling, agentes multi-paso, multilingüismo ni modo thinking: no es un modelo de lenguaje.

## Casos de uso

- Búsqueda y rescate en interiores o exteriores acotados: el dron explora un área de 1 km x 1 km sin conocer la posición de la persona y reporta cuando está a menos de 50 m, adecuado para entornos donde no hay cobertura de red y el hardware debe ser de bajo coste.
- Exploración de zonas forestales con dosel: la política aprende a alternar altitud para equilibrar cobertura y visibilidad, útil en inventario forestal o vigilancia de masas arbóreas.
- Patrullaje autónomo de perímetros: las 12 acciones y la máscara de exploración permiten cubrir un área de forma sistemática sin intervención humana, con reporte de anomalías.
- Despliegue en enjambres ligeros de bajo consumo: aunque el multi-dron falló en los experimentos publicados, la variante individual de 21,2 KB es candidata para prototipos de coordinación futura sobre ESP32-C6.
- Investigación en RL aplicado a sistemas embebidos: sirve como banco de pruebas reproducible (simulador con numba, PPO, cuantización int8) para estudiar el compromiso entre tamaño, latencia y tasa de éxito.
- Educación y prototipado TinyML: el modelo cabe en la SRAM interna de un ESP32-P4 (12 KB de arena) y se ejecuta en 1,655 ms, lo que facilita demostraciones en aulas y laboratorios con hardware asequible.
- Validación de pipelines de cuantización: la comparación float (84,2 %) frente a int8 (83,2 %) permite evaluar la pérdida de precisión de la cuantización en políticas de RL, no solo en modelos de visión o lenguaje.

## Benchmarks y rendimiento

Test retenido: semillas 2.000.000+, 2.000 episodios, intervalos de confianza Wilson al 95 %. Una ejecución de entrenamiento por configuración.

| Política | Tasa de éxito (IC 95 %) | Tamaño int8 |
|---|---|---|
| Vuelo aleatorio | 27,4 % (25,5 - 29,4) | - |
| Barrido tipo cortacésped, altitud media (regla) | 74,9 % (72,9 - 76,7) | - |
| Barrido tipo cortacésped, altitud alta (mejor regla) | 80,6 % (78,8 - 82,3) | - |
| Flâneur float (52.420 parámetros) | 84,2 % (82,5 - 85,7) | - |
| Flâneur int8 completo (1,655 ms, 12,0 KB arena en ESP32-P4) | 83,2 % (81,5 - 84,8) | 60,2 KB |
| Flâneur nano ancho 0,5 float (13.656 parámetros) | 82,0 % (80,2 - 83,6) | - |
| Flâneur nano ancho 0,5 int8 (0,888 ms, 10,9 KB arena) | 80,7 % (78,9 - 82,4) | 21,2 KB |

La política float supera a la mejor regla en unos 3,6 puntos, con intervalos que apenas se separan (82,5 frente a 82,3). La cuantización int8 pierde aproximadamente 1 punto, dentro del ruido. La red de medio ancho queda a la par de la regla con menos de 22 KB. El experimento multi-dron falló: 2 drones alcanzan 58,1 % (55,0 - 61,1) frente al 80,1 % de la línea base de regla, y 4 drones puntúan 0 %. La cabeza de probabilidad de éxito quedó mal calibrada (Brier 0,285 frente a 0,179 de un predictor constante) y empeoró la política (77,2 % float). La poda estructurada a ancho 0,5 cae al 24 % antes de fine-tuning y llega al 74,1 % tras 300 iteraciones, frente al 82,0 % de entrenar desde cero en 800 iteraciones (presupuestos no iguales).

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en SRAM interna de microcontrolador (12,0 KB de arena para la variante completa, 10,9 KB para la nano).
- GPU recomendadas: no aplica para inferencia; para entrenamiento se usó GPU con TensorFlow (modelo de 52.420 parámetros, entrenable en GPU de consumo).
- Cabe en consumer GPU: sí, tanto entrenamiento como conversión a TFLite; la inferencia va en ESP32-P4 (rev v1.3) y, según los tags, también en ESP32-C6.
- Opciones de despliegue: TFLite Micro sobre ESP32-P4 y ESP32-C6; el simulador de entrenamiento corre en CPU con numba.
- Latencia medida: 1,655 ms (completo) y 0,888 ms (nano) en ESP32-P4 rev v1.3. Throughput no publicado.
- No se ha volado en un dron real: las velocidades, la batería, las probabilidades de detección, el pantano y los pájaros son suposiciones del simulador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tasa de éxito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flâneur (completo) | 52.420 | Mapa 1 km x 1 km + estado | 84,2 % float / 83,2 % int8 | Apache 2.0 | Hugging Face + GitHub |
| Flâneur nano | 13.656 | Mapa 1 km x 1 km + estado | 82,0 % float / 80,7 % int8 | Apache 2.0 | Hugging Face + GitHub |
| Regla cortacésped altitud alta | 0 (heurística) | Mapa 1 km x 1 km | 80,6 % | No aplica | Referencia en el repo |
| Vuelo aleatorio | 0 | Mapa 1 km x 1 km | 27,4 % | No aplica | Referencia en el repo |

No se dispone de comparación con otras políticas TinyML de RL publicadas en la información proporcionada; las alternativas incluidas son las líneas base del propio autor.

## Limitaciones y advertencias

- Entrenamiento y evaluación exclusivamente en simulación: batería, velocidad, probabilidades de detección, pantano y pájaros son suposiciones del simulador; no se ha volado en un dron real.
- Una sola ejecución de entrenamiento por configuración: no se midió la varianza entre ejecuciones y la evaluación durante el entrenamiento oscila decenas de puntos entre checkpoints.
- La ventaja sobre la mejor regla es marginal (3,6 puntos, intervalos apenas separados); un resumen justo es "ligeramente mejor que una regla ajustada en este simulador".
- El multi-dron no está resuelto: 2 drones al 58,1 % y 4 drones al 0 %; no usar en enjambres en producción.
- La cabeza de probabilidad de éxito no está calibrada (Brier 0,285); el repositorio no ofrece probabilidades fiables.
- La poda no supera el entrenamiento desde cero, aunque los presupuestos no son iguales (300 frente a 800 iteraciones).
- Sin acción de "volver a casa" en el mapa Terra (env_offshore.py impone una reserva RTH; Terra no).
- Sin radar ni sensores de sonido; el agente solo dispone de mapa, máscara de exploración y vector escalar.
- No es un modelo de lenguaje: no soporta tool calling, agentes multi-paso, multilingüismo ni modo thinking; no debe evaluarse con benchmarks de NLP.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza comportamiento fuera del simulador; cualquier despliegue real requiere validación adicional.
- Riesgo de sobreajuste al simulador y a la recalibración del dosel; la primera calibración (con regla "volar alto" al 93,5 %) quedó obsoleta y se conserva en results/runs/t1_1km.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/Posibrain
- Hugging Face (nuevo nombre): https://huggingface.co/inviolus/Flaneur
- GitHub: https://github.com/ErdemWilkinson/Flaneur
- Resultados de experimentos: results/runs/t1_1km, results/runs/t2_2dron, t3_4dron, t2b_2dron, t3b_4dron (en el repositorio)
- Simulador: env_offshore.py (en el repositorio)
