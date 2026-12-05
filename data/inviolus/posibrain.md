# inviolus/Posibrain

## Resumen

Flâneur (anteriormente Posibrain) es una política de navegación autónoma y exploración para microcontroladores de la clase ESP32, desarrollada por Erdem Aslan y publicada bajo licencia Apache 2.0. No es un modelo de lenguaje: es una red neuronal convolucional pequeña entrenada con PPO (reinforcement learning) en un simulador de bosque y pantano de 1 km x 1 km, cuyo objetivo es localizar a una persona desaparecida y reportar su posición. El modelo se distribuye en formato TFLite con cuantización completa int8, con dos variantes: una red de 52.420 parámetros (60,2 KB) y una variante "nano" de 13.656 parámetros (21,2 KB).

La relevancia del proyecto reside en su escala: demuestra que una política de RL entrenada desde cero en simulación puede ejecutarse en un microcontrolador con SRAM limitada en 1,655 ms (variante completa) o 0,888 ms (nano) sobre una placa ESP32-P4 real. En el benchmark del propio autor, la política float alcanza un 84,2% de éxito frente al 80,6% de la mejor regla heurística ajustada, una mejora de 3,5 puntos con intervalos de confianza de Wilson al 95% que apenas se separan.

El modelo está pensado para escenarios de búsqueda y rescate, exploración y patrullaje con drones autónomos de bajo coste. Es importante señalar que el entrenamiento y la evaluación se realizaron íntegramente en simulación y que, según el autor, aún no se ha volado en un dron real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pequeña (patch local del mapa + máscara global de exploración + vector escalar) con política PPO |
| Parametros totales | 52.420 (completa) / 13.656 (nano, ancho 0.5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la observación es un patch de mapa local más máscara global) |
| Tipos de cuantizacion | Full-int8 (I/O int8); se distribuyen pesos float e int8 |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (int8 y float) |
| Acciones | 12: 8 direcciones de movimiento, escanear (hover), subir altitud, bajar altitud, reportar |
| Entrada | Patch local del mapa, máscara global de exploración, vector escalar de estado |
| Recompensa | Reporte correcto (posición a menos de 50 m de la persona); penalización por falsos positivos (pájaros) y coste energético por segundo |

## Arquitectura y entrenamiento

La política es una CNN compacta que combina tres entradas: un patch local del mapa, una máscara global de exploración y un vector de escalares de estado (batería, altitud, etc.). Se entrena con PPO en TensorFlow sobre GPU (WSL Ubuntu), mientras el simulador se ejecuta en CPU con numba. El entorno es un mundo de bosque/pantano generado proceduralmente, de 1 km x 1 km con celdas de 10 m, con nuevo terreno y nueva posición aleatoria de la persona en cada episodio. El dron parte de la esquina de origen con batería completa y no conoce la ubicación del objetivo.

El diseño incorpora un compromiso real de altitud: volar alto da mayor franja de barrido pero el dosel del bosque oculta a las personas; volar bajo es preciso pero estrecho. El autor recalibró el simulador tras detectar que una regla simple de "volar alto" alcanzaba el 93,5% en la primera calibración, lo que indicaba ausencia de compromiso real de altitud; los resultados publicados corresponden al simulador corregido con penalización dependiente de la altitud. Se entrenó una única ejecución por configuración, por lo que no se mide la varianza entre ejecuciones. No se especifican el número de tokens ni la composición de un dataset, al no tratarse de un modelo de lenguaje.

## Capacidades

- Navegación autónoma y exploración en un entorno simulado de bosque y pantano con obstáculos, amenaza de pájaros y restricción de batería.
- Localización y reporte de una persona desaparecida: la acción de reportar se recompensa si la posición está a menos de 50 m del objetivo.
- Gestión del compromiso de altitud (subir/bajar) para equilibrar cobertura y precisión de detección.
- Exploración con memoria global: mantiene una máscara de zonas ya exploradas para evitar redundancia.
- Ejecución en microcontrolador: inferencia int8 en 1,655 ms (completa) o 0,888 ms (nano) en ESP32-P4 rev v1.3, con arena de 12,0 KB y 10,9 KB respectivamente.
- Cambio de misión declarado por el autor (búsqueda y rescate, exploración, patrullaje), aunque los resultados publicados corresponden a la misión de búsqueda y rescate.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Búsqueda y rescate en zonas forestales: el dron recorre un área de 1 km x 1 km sin conocer la posición del objetivo y reporta cuando estima estar a menos de 50 m; la política supera a un barrido de regla ajustado en el simulador del autor.
- Exploración de bajo coste en microcontroladores: la variante nano de 21,2 KB y 0,888 ms permite integrar la política en placas ESP32-P4 con SRAM limitada, sin necesidad de GPU ni conexión a la nube.
- Patrullaje perimetral: reutilizando la máscara de exploración global, el agente puede cubrir de forma no redundante un área delimitada y reportar detecciones.
- Investigación en TinyML y RL: el repositorio incluye los experimentos fallidos (multi-dron, cabeza de probabilidad de éxito, poda) y los checkpoints, lo que lo convierte en un banco de pruebas reproducible para estudiar PPO en entornos embebidos.
- Prototipado de drones autónomos de bajo presupuesto: la política int8 sirve como base para validar pipelines de percepción-acción en hardware de menos de 5 EUR de clase MCU antes de escalar a plataformas mayores.
- Docencia en sistemas embebidos: el par float/int8 con métricas de latencia y arena medidas en placa real permite ilustrar el impacto de la cuantización en una política de RL.
- Evaluación comparativa de heurísticas: el benchmark con 2.000 episodios y semillas 2.000.000+ sirve para contrastar reglas de barrido contra políticas aprendidas en condiciones controladas.

## Benchmarks y rendimiento

Evaluación en 1 km, 1 dron, 2.000 episodios, semillas 2.000.000+, intervalos de confianza de Wilson al 95%. Los checkpoints se seleccionaron con semillas distintas (1.000.000+).

| Politica | Tasa de exito (IC 95%) | Tamano int8 |
|---|---|---|
| Vuelo aleatorio | 27,4% (25,5 - 29,4) | - |
| Barrido tipo cortacésped, altitud media (regla) | 74,9% (72,9 - 76,7) | - |
| Barrido tipo cortacésped, altitud alta (mejor regla) | 80,6% (78,8 - 82,3) | - |
| Flâneur float (52.420 parámetros) | 84,2% (82,5 - 85,7) | - |
| Flâneur full-int8 I/O (1,655 ms, 12,0 KB arena en ESP32-P4) | 83,2% (81,5 - 84,8) | 60,2 KB |
| Flâneur nano ancho 0.5, float (13.656 parámetros) | 82,0% (80,2 - 83,6) | - |
| Flâneur nano ancho 0.5, full-int8 I/O (0,888 ms, 10,9 KB arena en ESP32-P4) | 80,7% (78,9 - 82,4) | 21,2 KB |

El autor señala que la política float supera a la mejor regla en unos 3,6 puntos, con intervalos que apenas se separan (82,5 frente a 82,3), y que la cuantización int8 pierde aproximadamente 1 punto, dentro del ruido. La red nano de medio ancho queda a la par de la regla por debajo de 22 KB. El experimento multi-dron con 2 drones alcanza un 58,1% (55,0 - 61,1) tras escalar los costes individuales por 1/D, frente al 80,1% de la línea base de regla; con 4 drones la tasa es del 0%. La cabeza de probabilidad de éxito queda mal calibrada (Brier 0,285 frente a 0,179 de un predictor constante) y degrada la política al 77,2% en float.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en microcontrolador, no en GPU.
- GPU recomendadas: no aplica para inferencia. Para entrenamiento, el autor usó GPU con TensorFlow en WSL Ubuntu (modelo concreto no especificado).
- Cabe en microcontroladores: sí, en ESP32-P4 rev v1.3 con arena de 12,0 KB (variante completa) o 10,9 KB (nano). El tamaño del modelo es de 60,2 KB y 21,2 KB respectivamente.
- Opciones de despliegue: TFLite (formato nativo del modelo); el repositorio de GitHub incluye el código de entrenamiento y evaluación en simulación.
- Latencia medida: 1,655 ms (completa) y 0,888 ms (nano) por inferencia en ESP32-P4. Throughput no disponible.
- No se ha validado en vuelo real: el propio autor indica que aún no se ha volado en un dron real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flâneur (inviolus/Posibrain) | 52.420 / 13.656 | No aplica | 84,2% float / 83,2% int8 en simulación 1 km | Apache 2.0 | Hugging Face, TFLite |
| Regla de barrido a altitud alta (línea base del autor) | 0 | No aplica | 80,6% en simulación 1 km | No aplica | Heurística |
| Políticas RL para TinyML de navegación | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (políticas de RL para navegación autónoma en microcontroladores) en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenamiento y evaluación exclusivamente en simulación: batería, velocidad, probabilidades de detección, pantano y pájaros son suposiciones del simulador. No se ha validado en vuelo real.
- Una única ejecución de entrenamiento por configuración: no se mide la varianza entre ejecuciones y la evaluación durante el entrenamiento oscila decenas de puntos entre checkpoints.
- La ventaja frente a la mejor regla heurística es marginal: los intervalos de confianza al 95% apenas se separan (82,5 frente a 82,3).
- El experimento multi-dron falló: 2 drones alcanzan 58,1% frente al 80,1% de la regla, y 4 drones se quedan en 0%. No está resuelto.
- La cabeza de probabilidad de éxito no está calibrada (Brier 0,285 frente a 0,179 de un predictor constante) y empeora la política; el repositorio no ofrece probabilidades calibradas.
- La poda estructurada a ancho 0.5 no supera el entrenamiento desde cero (74,1% frente a 82,0%), aunque los presupuestos no son iguales (300 frente a 800 iteraciones).
- No hay acción de "regreso a casa" en el mapa Terra (el entorno offshore sí impone una reserva RTH).
- No dispone de radar, sonido ni sensores térmicos.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes multi-paso, y no tiene capacidades multilingües.
- La model card está redactada principalmente en inglés y turco; la información en castellano es una adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/Posibrain
- Hugging Face (nuevo nombre): https://huggingface.co/inviolus/Flaneur
- GitHub: https://github.com/ErdemWilkinson/Flaneur
- Licencia Apache 2.0 y NOTICE: incluidos en el repositorio de GitHub
