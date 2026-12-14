# inviolus/Flaneur

## Resumen

Flâneur (anteriormente Posibrain) es una política de navegación y búsqueda aprendida por refuerzo, desarrollada por Erdem Aslan y publicada en solitario bajo licencia Apache 2.0. No es un modelo de lenguaje: es una red convolucional pequeña (52.420 parámetros en su variante completa) entrenada desde cero en simulación para que un dron de clase ESP32 explore un terreno boscoso de 1 km x 1 km, localice a una persona desaparecida sin conocer su posición y la reporte. El modelo se distribuye como archivo TFLite cuantizado a int8 de extremo a extremo, con 60,2 KB en su versión completa y 21,2 KB en la variante "nano".

Su relevancia actual es la demostración de que una política de RL útil para robótica autónoma puede caber en la SRAM interna de un microcontrolador: en una placa ESP32-P4 (rev v1.3) la inferencia tarda 1,655 ms con un arena de 12,0 KB, y la variante nano baja a 0,888 ms con 10,9 KB. Frente a la mejor regla heurística escrita a mano (barrido tipo cortacésped a altitud alta, 80,6 % de éxito), la política en coma flotante alcanza 84,2 % y la int8 83,2 %, con intervalos de confianza Wilson al 95 % que apenas se separan.

Conviene subrayar que todos los resultados provienen de un simulador propio (coste energético, velocidad, probabilidades de detección, pantanos y pájaros son supuestos del simulador) y que el modelo no se ha volado todavía en un dron real. La model card documenta además, de forma explícita, tres líneas de trabajo que fracasaron (multi-dron, cabeza de probabilidad de éxito y poda estructurada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pequeña (parche local del mapa + máscara global de explorado + vector escalar), entrenada con PPO |
| Parametros totales | 52.420 (variante completa); 13.656 (variante nano, ancho 0,5) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: parche de mapa, máscara de exploración y vector escalar; no es un modelo de secuencia) |
| Tipos de cuantizacion | int8 completo en entrada y salida (full-int8 I/O); se reportan también pesos en coma flotante |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (int8); repositorio alojado con librería tflite |

## Arquitectura y entrenamiento

La política es una CNN pequeña que recibe tres entradas: un parche local del mapa, una máscara global de las zonas ya exploradas y un vector de escalares de estado. El espacio de acciones tiene 12 elementos: movimiento en 8 direcciones, escaneo (hover), subir altitud, bajar altitud y reportar. El entrenamiento se realizó con PPO en TensorFlow sobre GPU (WSL Ubuntu), mientras que el simulador corre en CPU con numba. El mundo es un bosque o pantano generado proceduralmente de 1 km x 1 km con celdas de 10 m; cada episodio tiene terreno nuevo y una posición aleatoria nueva para la persona.

La recompensa proviene principalmente de un reporte correcto (posición a menos de 50 m de la persona), con penalización de falsas alarmas (los pájaros generan detecciones falsas) y un pequeño coste energético por segundo. La altitud es un compromiso real: a gran altura el barrido cubre más franja pero la copa de los árboles oculta a las personas, mientras que a baja altura la detección es precisa pero estrecha. El autor indica que una calibración anterior del simulador no tenía este compromiso real (una regla simple de "volar alto" alcanzaba 93,5 %), por lo que recalibró con una penalización de copa dependiente de la altitud; los resultados publicados corresponden al simulador corregido y la ejecución antigua queda marcada como superseded.

## Capacidades

- Navegación autónoma y exploración en un entorno simulado de 1 km x 1 km con terreno procedural.
- Búsqueda de un objetivo del que no se conoce la posición, partiendo de la esquina de origen con batería llena.
- Gestión implícita del compromiso de altitud (subir/bajar) según cobertura y ocultación por copa.
- Detección y descarte de falsas alarmas (pájaros) mediante penalización en la recompensa.
- Acción de reporte con criterio de éxito a menos de 50 m del objetivo.
- Gestión de energía: coste por segundo modelado en la recompensa.
- Inferencia en microcontrolador: 1,655 ms y 12,0 KB de arena (completo), 0,888 ms y 10,9 KB (nano) en ESP32-P4.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento tipo thinking: no es un modelo de lenguaje.

## Casos de uso

- Búsqueda y rescate en bosque simulado: la política explora sin pista previa y reporta una posición; es adecuada porque su recompensa está diseñada exactamente para ese criterio de éxito (menos de 50 m) y supera a la mejor regla heurística escrita a mano.
- Validación de políticas de RL en hardware de muy bajo consumo: sirve como banco de pruebas para medir latencia y arena reales en ESP32-P4 antes de portar a otros microcontroladores.
- Prototipado de drones de bajo coste: el tamaño de 60,2 KB (o 21,2 KB en nano) permite integrar la política en la SRAM interna sin memoria externa, lo que abarata la electrónica.
- Investigación en compromisos de altitud: el simulador corregido modela la penalización de copa, de modo que el modelo puede usarse para estudiar políticas que alternan altura frente a barridos fijos.
- Docencia y reproducción de experimentos de RL: el repositorio incluye los runs fallidos (multi-dron, cabeza de probabilidad, poda), lo que lo convierte en material útil para estudiar qué no funcionó y por qué.
- Evaluación comparativa de cuantización: permite medir la pérdida de rendimiento al pasar de coma flotante (84,2 %) a int8 (83,2 %) en una tarea con métrica clara y intervalos de confianza publicados.
- Base para experimentos de multi-dron: aunque el multi-dron falló, los runs documentados (2 drones al 58,1 % frente al 80,1 % de la regla; 4 drones al 0 %) sirven como punto de partida para quien quiera atacar el problema de reparto de recompensa.

## Benchmarks y rendimiento

Evaluación en test retenido: semillas 2.000.000+, 2.000 episodios, intervalos de confianza Wilson al 95 %. Los checkpoints se eligieron con semillas distintas (1.000.000+). Una sola ejecución de entrenamiento por configuración, por lo que no se mide la varianza entre ejecuciones.

| Política | Tasa de éxito (IC 95 %) | Tamano int8 |
|---|---|---|
| Vuelo aleatorio | 27,4 % (25,5 - 29,4) | - |
| Barrido cortacésped, altitud media (regla) | 74,9 % (72,9 - 76,7) | - |
| Barrido cortacésped, altitud alta (mejor regla) | 80,6 % (78,8 - 82,3) | - |
| Flâneur, coma flotante (52.420 parámetros) | 84,2 % (82,5 - 85,7) | - |
| Flâneur, full-int8 I/O (1,655 ms, 12,0 KB arena en ESP32-P4) | 83,2 % (81,5 - 84,8) | 60,2 KB |
| Flâneur nano ancho 0,5, desde cero, coma flotante (13.656 parámetros) | 82,0 % (80,2 - 83,6) | - |
| Flâneur nano ancho 0,5, full-int8 I/O (0,888 ms, 10,9 KB arena en ESP32-P4) | 80,7 % (78,9 - 82,4) | 21,2 KB |

Lectura de los datos según el autor: la política en coma flotante supera a la mejor regla en unos 3,6 puntos, pero los intervalos de confianza solo se separan por poco (82,5 frente a 82,3), por lo que la conclusión honesta es "ligeramente mejor que una regla ajustada en este simulador". La cuantización int8 pierde alrededor de 1 punto, dentro del ruido. La red de medio ancho empata con la regla por debajo de 22 KB. No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en microcontrolador, no en GPU.
- Memoria en dispositivo: 12,0 KB de arena para el modelo completo int8 y 10,9 KB para el nano, medidos en ESP32-P4 rev v1.3.
- Latencia medida en dispositivo: 1,655 ms (completo) y 0,888 ms (nano) en ESP32-P4.
- Hardware objetivo: ESP32-P4 (medido); los tags del repositorio mencionan también ESP32 y ESP32-C6, aunque las mediciones publicadas son solo de P4.
- Cabe en GPU de consumo: sí, pero es irrelevante para el caso de uso; el destino es el microcontrolador.
- Opciones de despliegue: TFLite (librería declarada en el repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput: no disponible más allá de la latencia por inferencia en ESP32-P4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flâneur (completo) | 52.420 | Navegación y búsqueda en mapa de 1 km x 1 km | 84,2 % float / 83,2 % int8 | Apache 2.0 | Hugging Face + GitHub |
| Flâneur nano | 13.656 | Igual, ancho 0,5 | 82,0 % float / 80,7 % int8 | Apache 2.0 | Hugging Face + GitHub |
| Regla cortacésped altitud alta | 0 (heurística) | Igual | 80,6 % | no aplica | escrita a mano en el propio trabajo |
| Regla cortacésped altitud media | 0 (heurística) | Igual | 74,9 % | no aplica | escrita a mano en el propio trabajo |

No se dispone de información sobre otros modelos de RL para microcontrolador comparables en la documentación proporcionada; la comparativa se limita a las líneas base heurísticas del propio trabajo.

## Limitaciones y advertencias

- Todos los resultados proceden de simulación: batería, velocidad, probabilidades de detección, pantanos y pájaros son supuestos del simulador, no mediciones de campo.
- El modelo no se ha volado en un dron real; el rendimiento en vuelo es desconocido.
- Una sola ejecución de entrenamiento por configuración: no se mide la varianza entre ejecuciones y la evaluación durante el entrenamiento oscila decenas de puntos entre checkpoints.
- La ventaja sobre la mejor regla es pequeña y los intervalos de confianza apenas se separan (82,5 frente a 82,3), por lo que la mejora debe interpretarse como marginal.
- Multi-dron no resuelto: 2 drones alcanzan 58,1 % frente al 80,1 % de la regla y 4 drones puntúan 0 % tras el reescalado de costes; la primera versión colapsó.
- La cabeza de probabilidad de éxito no está calibrada (Brier 0,285 frente a 0,179 de un predictor constante) y empeoró la política (77,2 % en coma flotante); el repositorio no ofrece probabilidades calibradas.
- La poda estructurada a ancho 0,5 cae al 24 % antes de ajuste fino y llega al 74,1 % tras 300 iteraciones, frente al 82,0 % del mismo ancho entrenado desde cero en 800 iteraciones; el autor lo califica de negativo débil por presupuestos desiguales.
- No hay acción de "volver a casa" en el mapa Terra (el entorno offshore sí impone una reserva RTH).
- No dispone de radar ni de sonido según la sección de trabajos no realizados.
- No es un modelo de lenguaje: no admite tool calling, agentes multi-paso ni capacidades multilingües, y no debe evaluarse con benchmarks de NLP.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE del autor.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/Flaneur
- GitHub: https://github.com/ErdemWilkinson/Flaneur
- Licencia y avisos: archivos `LICENSE` y `NOTICE` del repositorio de GitHub
- Runs de experimentos fallidos citados en la model card: `results/runs/t1_1km`, `results/runs/t2_2dron`, `results/runs/t3_4dron`, `results/runs/t2b_2dron`, `results/runs/t3b_4dron`
- Entorno offshore con reserva RTH: `env_offshore.py` en el repositorio de GitHub
