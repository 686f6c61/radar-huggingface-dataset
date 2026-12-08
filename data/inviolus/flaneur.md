# inviolus/Flaneur

## Resumen

Flâneur (anteriormente Posibrain) es una política de navegación y exploración autónoma para microcontroladores de la clase ESP32, desarrollada por Erdem Aslan y publicada bajo licencia Apache 2.0. No es un modelo de lenguaje: es una red neuronal convolucional pequeña entrenada con PPO (proximal policy optimization) en un simulador de bosque y pantano de 1 km x 1 km, cuyo objetivo es localizar a una persona desaparecida y reportar su posición dentro de un radio de 50 m. El modelo se distribuye en formato TFLite con cuantización completa a int8, lo que permite ejecutarlo en la SRAM interna de un ESP32-P4.

La red tiene 52.420 parámetros en su versión completa (60,2 KB en int8) y 13.656 parámetros en la variante nano de anchura 0,5 (21,2 KB en int8). En la placa ESP32-P4 (rev v1.3) el modelo completo infiere en 1,655 ms con un arena de 12,0 KB, y la variante nano en 0,888 ms con 10,9 KB. El repositorio de Hugging Face ocupa 0,0 GB y acumula 332 descargas.

El interés del modelo es su naturaleza TinyML de extremo a extremo: aprendizaje por refuerzo desde cero en simulación, cuantización int8 sin pérdida apreciable de rendimiento y despliegue medido en hardware real. El autor advierte explícitamente de que el modelo no se ha volado todavía en un dron real y de que todas las condiciones del simulador (batería, viento, detección, pantano, pájaros) son supuestos del entorno.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN pequeña (parche local del mapa + máscara global de exploración + vector escalar) con cabeza de política PPO |
| Parámetros totales | 52.420 (versión completa); 13.656 (nano, anchura 0,5) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: parche de mapa y vector de estado, sin contexto textual) |
| Tipos de cuantización | int8 completo (entrada/salida int8); versión float de referencia |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (int8 y float); tamaño 60,2 KB (completo int8) y 21,2 KB (nano int8) |

## Arquitectura y entrenamiento

La política es una CNN pequeña que recibe tres entradas: un parche local del mapa, una máscara global de exploración y un vector de escalares de estado. El espacio de acciones tiene 12 elementos: movimiento en 8 direcciones, escaneo (hover), subida de altitud, bajada de altitud y reporte. El entrenamiento se realizó con PPO en TensorFlow sobre GPU (WSL Ubuntu), mientras que el simulador corre en CPU con numba. El mundo se genera de forma procedural: cada episodio tiene un terreno nuevo y una posición aleatoria de la persona; el dron parte de la esquina de origen con batería completa y sin pista sobre la ubicación.

La recompensa principal proviene de un reporte correcto (posición a menos de 50 m de la persona), con penalización por falsas alarmas (los pájaros generan detecciones falsas) y un coste energético por segundo. La altitud es un compromiso real: a mayor altura el barrido es más ancho, pero la copa del bosque oculta a las personas; a baja altura la detección es precisa pero estrecha. Se entrenó una ejecución por configuración, sin medir la varianza entre ejecuciones, y los checkpoints se seleccionaron sobre semillas distintas a las de evaluación.

## Capacidades

- Navegación autónoma y exploración en un mapa 2D de 1 km x 1 km con celdas de 10 m.
- Toma de decisiones con 12 acciones discretas (8 direcciones, escaneo, subida y bajada de altitud, reporte).
- Gestión implícita del compromiso altitud-cobertura-detección aprendida por refuerzo.
- Reporte de posición con criterio de acierto a 50 m y penalización de falsas alarmas.
- Ejecución en microcontrolador con inferencia int8 en 1,655 ms (modelo completo) y 0,888 ms (nano) sobre ESP32-P4.
- No soporta tool calling, función calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento explícito: es una política de control, no un modelo generativo.
- El autor documenta que un cabezal auxiliar de probabilidad de éxito y los experimentos multi-dron (2 y 4 drones) no funcionaron y se conservan en el repositorio como resultados negativos.

## Casos de uso

- Búsqueda y rescate en exteriores: el dron recorre un área boscosa o pantanosa sin pista previa y reporta la posición estimada de una persona; el modelo está entrenado exactamente para esa tarea y cabe en el microcontrolador de a bordo.
- Exploración de terreno desconocido: la máscara global de exploración permite cubrir zonas no visitadas de forma adaptativa, útil en misiones de cartografiado preliminar con drones de bajo coste.
- Patrullaje de perímetros: la política puede reutilizarse como cerebro de patrulla cambiando la recompensa de la tarea, según indica el autor al describir la misión como intercambiable.
- Despliegue en enjambres ligeros: aunque los experimentos multi-dron fallaron en simulación (2 drones al 58,1 %, 4 drones al 0 %), el modelo sirve como base para investigar coordinación con políticas compartidas y separación mínima de 40 m.
- Investigación en TinyML y RL: el par float/int8 y las variantes completa y nano permiten estudiar la pérdida de rendimiento por cuantización (aproximadamente 1 punto) en hardware real medido.
- Prototipado educativo de robótica embebida: el tamaño de 21,2 KB en int8 y la inferencia sub-milisegundo en ESP32-P4 lo hacen adecuado para demostraciones de aprendizaje por refuerzo en placas de bajo coste.
- Validación de simuladores: los resultados negativos documentados (multi-dron, cabezal de probabilidad, poda) sirven como referencia para calibrar entornos de entrenamiento antes de invertir en hardware.

## Benchmarks y rendimiento

Evaluación en test retenido con semillas 2.000.000+, 2.000 episodios e intervalos de confianza de Wilson al 95 %, en un mapa de 1 km con un dron:

| Política | Tasa de éxito (IC 95 %) | Tamaño int8 |
|---|---|---|
| Vuelo aleatorio | 27,4 % (25,5 - 29,4) | - |
| Barrido en franjas, altitud media (regla) | 74,9 % (72,9 - 76,7) | - |
| Barrido en franjas, altitud alta (mejor regla) | 80,6 % (78,8 - 82,3) | - |
| Flâneur float (52.420 parámetros) | 84,2 % (82,5 - 85,7) | - |
| Flâneur int8 completo (1,655 ms, 12,0 KB arena en ESP32-P4) | 83,2 % (81,5 - 84,8) | 60,2 KB |
| Flâneur nano anchura 0,5, float (13.656 parámetros) | 82,0 % (80,2 - 83,6) | - |
| Flâneur nano anchura 0,5, int8 (0,888 ms, 10,9 KB arena en ESP32-P4) | 80,7 % (78,9 - 82,4) | 21,2 KB |

El autor señala que la política float supera a la mejor regla escrita por unos 3,6 puntos, con intervalos de confianza que apenas se separan (82,5 frente a 82,3), y que la cuantización int8 pierde aproximadamente 1 punto, dentro del ruido. Una calibración anterior del simulador, en la que una regla simple de "volar alto" alcanzaba el 93,5 %, fue descartada por no reflejar un compromiso real de altitud; los resultados de esa ejecución se conservan en `results/runs/t1_1km` y están marcados como superados.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en SRAM de microcontrolador (12,0 KB de arena para el completo int8, 10,9 KB para el nano).
- Hardware de referencia medido: ESP32-P4 (rev v1.3), con 1,655 ms por inferencia (completo) y 0,888 ms (nano).
- No requiere GPU para inferencia; el entrenamiento se realizó en GPU con TensorFlow (WSL Ubuntu) y el simulador en CPU con numba.
- Cabe en cualquier microcontrolador con al menos 60,2 KB de almacenamiento para los pesos y 12,0 KB de RAM para el arena (modelo completo).
- Opciones de despliegue: TFLite Micro (formato del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 1,655 ms por inferencia en ESP32-P4 para el modelo completo; el autor no publica throughput agregado ni latencia en otras placas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño int8 | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flâneur (completo) | 52.420 | 60,2 KB | Navegación y exploración autónoma | Apache 2.0 | Hugging Face + GitHub |
| Flâneur nano (anchura 0,5) | 13.656 | 21,2 KB | Navegación y exploración autónoma | Apache 2.0 | Hugging Face + GitHub |
| Regla de barrido en franjas (altitud alta) | no aplica | no aplica | Navegación por regla fija | no aplica | Referencia del propio autor |
| Vuelo aleatorio | no aplica | no aplica | Línea base | no aplica | Referencia del propio autor |

No se dispone de información sobre otros modelos TinyML de navegación autónoma comparables en la documentación proporcionada; la única comparación publicada es contra reglas heurísticas y vuelo aleatorio dentro del mismo simulador.

## Limitaciones y advertencias

- Todos los resultados proceden de simulación: batería, velocidad, probabilidades de detección, pantano y pájaros son supuestos del simulador, no mediciones de campo.
- El modelo no se ha volado en un dron real; el rendimiento en vuelo es desconocido.
- Una sola ejecución de entrenamiento por configuración: la varianza entre ejecuciones no está medida y la evaluación entre checkpoints oscila decenas de puntos.
- La ventaja sobre la mejor regla heurística es pequeña (3,6 puntos) y los intervalos de confianza apenas se separan; un resumen justo es "ligeramente mejor que una regla ajustada en este simulador".
- Los experimentos multi-dron fallaron: 2 drones alcanzan el 58,1 % frente al 80,1 % de la línea base de regla, y 4 drones se quedan en el 0 %.
- El cabezal de probabilidad de éxito no está calibrado (Brier 0,285 frente a 0,179 de un predictor constante) y empeoró la política (77,2 % en float); el repositorio no ofrece probabilidades calibradas.
- La poda estructurada a anchura 0,5 no superó el entrenamiento desde cero (74,1 % tras 300 iteraciones frente a 82,0 % con 800 iteraciones), aunque los presupuestos no son iguales.
- No hay acción de "volver a casa" en el mapa Terra (`env_offshore.py` impone una reserva RTH; Terra no).
- No dispone de radar, sonido ni sensores térmicos.
- Licencia Apache 2.0: permite uso comercial, pero el autor incluye un archivo NOTICE que conviene revisar y citar.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta instrucciones en castellano ni en ningún otro idioma.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/Flaneur
- GitHub: https://github.com/ErdemWilkinson/Flaneur
- Resultados de entrenamiento citados en la model card: `results/runs/t1_1km`, `results/runs/t2_2dron`, `results/runs/t3_4dron`, `results/runs/t2b_2dron`, `results/runs/t3b_4dron`
- Archivos de licencia y aviso legal del repositorio: `LICENSE`, `NOTICE`
