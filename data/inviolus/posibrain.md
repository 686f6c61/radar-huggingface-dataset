# inviolus/Posibrain

## Resumen

Flâneur (anteriormente Posibrain) es una política de navegación y exploración autónoma para microcontroladores de la clase ESP32, desarrollada por Erdem Aslan y publicada bajo licencia Apache 2.0. No es un modelo de lenguaje: es una red neuronal convolucional pequeña entrenada con PPO (reinforcement learning) en simulación para que un dron busque a una persona desaparecida en un bosque o pantano de 1 km x 1 km sin saber dónde está. El agente debe decidir entre moverse, escanear, cambiar de altitud o emitir un informe de posición, gestionando un compromiso real entre cobertura (altitud alta) y precisión de detección (altitud baja, con el dosel forestal ocultando personas).

La relevancia está en su tamaño y despliegue: 52.420 parámetros en coma flotante que se cuantizan a int8 completo en 60,2 KB, ejecutándose en la SRAM interna de un ESP32-P4 en 1,655 ms por inferencia con un arena de 12,0 KB. Existe además una variante "nano" de anchura 0,5 con 13.656 parámetros y 21,2 KB en int8, que corre en 0,888 ms. El modelo se distribuye en formato TFLite (int8) y está pensado para robótica de bajo consumo, no para generación de texto ni tareas de NLP.

El autor es explícito sobre el alcance: todo el entrenamiento y la evaluación se hacen en simulador, las velocidades y probabilidades de detección son supuestos del simulador, y el modelo aún no se ha volado en un dron real. Los resultados se comparan contra reglas heurísticas ajustadas (barrido de tipo cortacésped), no contra otros modelos de RL, y el propio autor documenta los experimentos fallidos (multi-dron, cabeza de probabilidad de éxito, poda).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pequeña (parche local del mapa + máscara global explorada + vector escalar) con política PPO |
| Parametros totales | 52.420 (modelo principal); 13.656 (variante nano, anchura 0,5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre observaciones por paso) |
| Tipos de cuantizacion | int8 completo (I/O int8); pesos float en entrenamiento |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (int8), float para la versión sin cuantizar |
| Espacio de acciones | 12 acciones discretas: 8 direcciones de movimiento, escanear, subir altitud, bajar altitud, reportar |
| Entorno | Bosque/pantano procedural, 1 km x 1 km, celdas de 10 m |
| Latencia medida | 1,655 ms (60,2 KB int8) y 0,888 ms (21,2 KB nano) en ESP32-P4 rev v1.3 |
| Memoria en dispositivo | 12,0 KB arena (modelo principal), 10,9 KB arena (nano) |

## Arquitectura y entrenamiento

La política es una CNN pequeña que combina tres entradas: un parche local del mapa, una máscara global de lo ya explorado y un vector de escalares (estado del dron, batería, etc.). Se entrena con PPO en TensorFlow sobre GPU (WSL Ubuntu), mientras el simulador corre en CPU con numba. El entorno genera un terreno nuevo y una posición aleatoria de la persona en cada episodio, de modo que el agente no puede memorizar ubicaciones. La recompensa proviene principalmente de un informe correcto (posición a menos de 50 m de la persona), con penalización por falsas alarmas (los pájaros generan detecciones falsas) y un pequeño coste energético por segundo.

La innovación técnica principal no está en la arquitectura sino en el ciclo completo de cuantización y despliegue: entrenamiento en simulación, cuantización a int8 completo con I/O int8, y medición real de latencia y RAM en una placa ESP32-P4. El autor documenta también una recalibración del simulador: la primera versión no modelaba bien el compromiso de altitud (una regla simple de "volar alto" alcanzaba el 93,5%), por lo que se añadió una penalización dependiente del dosel forestal. El checkpoint de la primera calibración queda marcado como superado en `results/runs/t1_1km`.

## Capacidades

- Navegación autónoma y exploración en un mapa 2D de 1 km x 1 km con celdas de 10 m.
- Gestión explícita del compromiso de altitud: altitud alta da mayor franja de cobertura pero el dosel oculta personas; altitud baja es precisa pero estrecha.
- Detección de personas con informes de posición y penalización por falsas alarmas.
- Gestión de batería con coste energético por segundo.
- Selección entre 12 acciones discretas, incluyendo escaneo en hover y reporte.
- Adaptación a terreno y posición de objetivo aleatorios en cada episodio (entrenado para generalizar, no para memorizar).
- Ejecución en microcontrolador con presupuesto de RAM y latencia medidos.
- No soporta tool calling, agentes multi-paso, multilingüismo, visión genérica, audio ni modo de razonamiento: es una política de control, no un modelo generativo.

## Casos de uso

- Búsqueda y rescate en exteriores: el dron despega desde una esquina conocida con batería llena y debe localizar a una persona sin pista previa; el modelo decide la ruta y emite un informe cuando cree haberla encontrado, con la ventaja de ejecutarse en el propio microcontrolador sin enlace de radio.
- Exploración de terreno desconocido: la máscara global explorada permite cubrir zonas no visitadas de forma dirigida, útil en misiones de cartografía rápida o inspección de áreas forestales.
- Patrullaje de perímetros: sustituyendo el objetivo de búsqueda por una ruta de vigilancia, la política puede reutilizarse como cerebro de patrulla de bajo consumo en drones de interior o invernadero.
- Robótica educativa y de prototipado: con 21,2 KB en int8 y 0,888 ms en ESP32-P4, sirve como ejemplo reproducible de RL en TinyML para cursos y talleres, con código y pesos abiertos.
- Investigación en RL aplicado a sistemas embebidos: el repositorio incluye los experimentos fallidos (multi-dron, cabeza de probabilidad, poda) y las curvas de evaluación, lo que lo hace útil como referencia metodológica para estudiar qué no funcionó y por qué.
- Despliegue en enjambres o flotas pequeñas: aunque el multi-dron no funcionó en el simulador (2 drones al 58,1%, 4 drones al 0%), el modelo individual puede integrarse como componente de un sistema mayor donde la coordinación la resuelva un planificador externo.
- Prototipos de dron autónomo de bajo coste: al correr en SRAM interna de un ESP32-P4 sin necesidad de GPU ni acelerador externo, encaja en plataformas con restricciones severas de potencia y peso.

## Benchmarks y rendimiento

Evaluación en 2.000 episodios de test con semillas 2.000.000+, intervalos de confianza Wilson al 95%, checkpoints elegidos con semillas distintas (1.000.000+). Una sola ejecución de entrenamiento por configuración, por lo que la varianza entre ejecuciones no está medida.

| Política | Tasa de éxito (IC 95%) | Tamano int8 |
|---|---|---|
| Vuelo aleatorio | 27,4% (25,5 - 29,4) | - |
| Barrido cortacésped, altitud media (regla) | 74,9% (72,9 - 76,7) | - |
| Barrido cortacésped, altitud alta (mejor regla) | 80,6% (78,8 - 82,3) | - |
| Flâneur float (52.420 params) | 84,2% (82,5 - 85,7) | - |
| Flâneur int8 completo (1,655 ms, 12,0 KB arena) | 83,2% (81,5 - 84,8) | 60,2 KB |
| Flâneur nano anchura 0,5, float (13.656 params) | 82,0% (80,2 - 83,6) | - |
| Flâneur nano anchura 0,5, int8 completo (0,888 ms, 10,9 KB arena) | 80,7% (78,9 - 82,4) | 21,2 KB |

Lectura del autor: la política float supera a la mejor regla en unos 3,6 puntos, con intervalos que apenas se separan (82,5 frente a 82,3); la cuantización int8 pierde alrededor de 1 punto, dentro del ruido; la red nano de media anchura queda a la par de la regla con menos de 22 KB. La comparación con la regla es significativa según McNemar con p = 0,003 según la model card.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo no requiere GPU para inferencia.
- Despliegue objetivo: ESP32-P4 rev v1.3 con 12,0 KB de arena para el modelo principal y 10,9 KB para el nano.
- Latencia medida en dispositivo: 1,655 ms (60,2 KB int8) y 0,888 ms (21,2 KB nano).
- Cabe en cualquier microcontrolador con SRAM suficiente; no requiere GPU de escritorio ni servidor.
- Opciones de despliegue: TFLite Micro / intérprete TFLite para el formato int8; el entrenamiento y la evaluación en simulación requieren TensorFlow y numba en CPU/GPU.
- Throughput: no disponible más allá de la latencia por inferencia medida.
- No se han publicado requisitos para despliegue en servidor ni para versiones float en producción.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros modelos de RL para TinyML con los que comparar parámetros, contexto, rendimiento, licencia y disponibilidad. La comparación incluida en la model card es contra reglas heurísticas (vuelo aleatorio y barrido cortacésped), no contra otros modelos.

## Limitaciones y advertencias

- Todo el entrenamiento y la evaluación son en simulación: batería, velocidad, probabilidades de detección, pantano y pájaros son supuestos del simulador, no mediciones reales.
- El modelo no se ha volado en un dron real; la latencia y la RAM sí están medidas en hardware, pero el comportamiento en vuelo no está validado.
- Una sola ejecución de entrenamiento por configuración: la varianza entre ejecuciones no está medida y la evaluación durante el entrenamiento oscila decenas de puntos entre checkpoints.
- La ventaja sobre la mejor regla es pequeña (3,6 puntos) y los intervalos de confianza apenas se separan; un resumen justo es "ligeramente mejor que una regla ajustada en este simulador".
- El multi-dron falló: 2 drones alcanzan 58,1% frente al 80,1% de la regla y 4 drones puntúan 0% tras el reescalado de costes.
- La cabeza de probabilidad de éxito está mal calibrada (Brier 0,285 frente a 0,179 de un predictor constante) y empeoró la política (77,2% float); el repositorio no ofrece probabilidades calibradas.
- La poda estructurada a anchura 0,5 no superó el entrenamiento desde cero (74,1% tras 300 iteraciones frente a 82,0% con 800), aunque los presupuestos no son iguales.
- No hay acción de "volver a casa" en el mapa Terra (`env_offshore.py` impone una reserva RTH, Terra no).
- No hay radar, sonido ni sensores térmicos modelados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en entornos reales; el aviso de la model card debe citarse al reutilizar los pesos.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/inviolus/Posibrain
- Hugging Face (versión Flâneur): https://huggingface.co/inviolus/Flaneur
- GitHub: https://github.com/ErdemWilkinson/Flaneur
- Licencia y aviso: ficheros `LICENSE` y `NOTICE` en el repositorio de GitHub
