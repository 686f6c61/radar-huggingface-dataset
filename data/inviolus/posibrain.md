# inviolus/Posibrain

## Resumen

Flâneur (anteriormente Posibrain) es una política de navegación y búsqueda en reinforcement learning diseñada para ejecutarse en microcontroladores de la clase ESP32. El modelo lo desarrolla Erdem Aslan y se distribuye bajo licencia Apache 2.0. Resuelve un problema de TinyML: dotar a un dron de bajo coste de capacidad de exploración autónoma en un entorno simulado de bosque y pantano de 1 km x 1 km, sin conocer de antemano la ubicación de la persona a rescatar.

La arquitectura es una CNN pequeña que combina un parche local del mapa, una máscara global de zonas exploradas y un vector de escalares, entrenada con PPO en TensorFlow sobre GPU. El modelo completo tiene 52.420 parámetros y se cuantiza a int8 con un tamaño de 60,2 KB; existe además una variante "nano" de anchura 0,5 con 13.656 parámetros y 21,2 KB en int8. En una placa ESP32-P4 real (rev v1.3) el modelo completo ejecuta en 1,655 ms con 12,0 KB de arena de memoria, y la variante nano en 0,888 ms con 10,9 KB.

Su relevancia actual radica en que demuestra que una política RL entrenada desde cero en simulación puede superar ligeramente a una regla heurística bien ajustada (84,2 % float frente a 80,6 % de la mejor regla) dentro de un presupuesto de memoria y cómputo propio de un microcontrolador, un régimen donde la mayoría de modelos de IA no caben.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pequeña (parche local del mapa + máscara global explorada + vector de escalares), entrenada con PPO |
| Parametros totales | 52.420 (versión completa); 13.656 (versión nano, anchura 0,5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el "contexto" es el estado del mapa y los escalares de observación) |
| Tipos de cuantizacion | Full-int8 (entrada/salida int8); también se evalúa en float |
| Idiomas soportados | No disponible (el modelo no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (int8), float para evaluación |

## Arquitectura y entrenamiento

El agente es una CNN pequeña que recibe tres entradas: un parche local del mapa, una máscara global de zonas ya exploradas y un vector de escalares (batería, altitud, etc.). Se entrena con PPO (Proximal Policy Optimization) en TensorFlow sobre GPU (WSL Ubuntu), mientras el simulador corre en CPU con numba. El entorno es un mundo de bosque/pantano generado proceduralmente, de 1 km x 1 km con celdas de 10 m, con nueva topografía y nueva ubicación aleatoria de la persona en cada episodio.

El agente dispone de 12 acciones: movimiento en 8 direcciones, escaneo (hover), subir altitud, bajar altitud y "report". La recompensa principal proviene de un report correcto (posición a menos de 50 m de la persona); las falsas alarmas (los pájaros generan detecciones falsas) se penalizan, y hay un pequeño coste energético por segundo. La altitud es un compromiso real: a gran altitud el barrido es amplio pero el dosel del bosque oculta mucho más a las personas; a baja altitud es preciso pero estrecho. No se menciona RLHF ni DPO (no aplica a un agente RL).

## Capacidades

- Navegación autónoma y exploración en un mapa procedural de 1 km x 1 km con celdas de 10 m.
- Búsqueda de una persona sin pista previa de su ubicación, partiendo de la esquina "home" con batería completa.
- Gestión del compromiso de altitud (barrido amplio vs. precisión) como parte de la política aprendida.
- Detección y descarte de falsas alarmas (pájaros que generan detecciones falsas).
- Emisión de un "report" cuando estima que está a menos de 50 m de la persona.
- Ejecución en microcontrolador ESP32 (P4, C6) con cuantización int8 completa.
- No dispone de tool calling, ni capacidades multilingües, ni visión, ni audio, ni modo de razonamiento: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Búsqueda y rescate en exteriores: el dron explora un área de 1 km x 1 km sin conocer la posición de la persona y emite un report cuando está a menos de 50 m; el modelo cabe en 60,2 KB y corre en 1,655 ms en un ESP32-P4, lo que permite operar en hardware de bajo coste y bajo consumo.
- Exploración de terreno desconocido: la política aprende a gestionar la máscara de zonas exploradas y a cubrir el mapa de forma eficiente, superando a un barrido en franjas ajustado (84,2 % frente a 80,6 %).
- Vigilancia y patrulla con misión intercambiable: según la model card, la misión (búsqueda y rescate, exploración, patrulla) es intercambiable, por lo que el mismo cerebro embebido puede reentrenarse o reconfigurarse para otras tareas de cobertura.
- Integración en drones de bajo coste con ESP32: al ejecutarse en SRAM interna del ESP32-P4 (12,0 KB de arena para la versión completa; 10,9 KB para la nano), es viable en placas sin acelerador externo.
- Prototipado de políticas RL en simulación antes de volar: el simulador en CPU con numba permite entrenar y evaluar miles de episodios (se reportan 2.000 episodios de test con seeds 2.000.000+) antes de desplegar en hardware real.
- Investigación en TinyML y RL embebido: el repositorio conserva deliberadamente los experimentos fallidos (multi-dron, cabeza de probabilidad de éxito, poda), lo que lo convierte en material de referencia para estudiar qué no funciona en este régimen de recursos.
- Evaluación de cuantización int8 en políticas de control: el modelo reporta la pérdida de rendimiento al cuantizar (84,2 % float frente a 83,2 % int8, aproximadamente 1 punto, dentro del ruido), útil como caso de estudio de cuantización en agentes RL.

## Benchmarks y rendimiento

Resultados en test held-out (seeds 2.000.000+, 2.000 episodios, intervalos de confianza de Wilson al 95 %). Los checkpoints se eligieron en seeds distintas (1.000.000+). Una sola ejecución de entrenamiento por configuración, por lo que la varianza entre ejecuciones no está medida.

| Política | Tasa de éxito (IC 95 %) | Tamano int8 |
|---|---|---|
| Vuelo aleatorio | 27,4 % (25,5 - 29,4) | - |
| Barrido en franjas, altitud media (regla) | 74,9 % (72,9 - 76,7) | - |
| Barrido en franjas, altitud alta (mejor regla) | 80,6 % (78,8 - 82,3) | - |
| Flâneur, float (52.420 params) | 84,2 % (82,5 - 85,7) | - |
| Flâneur, full-int8 I/O (1,655 ms, 12,0 KB arena en ESP32-P4) | 83,2 % (81,5 - 84,8) | 60,2 KB |
| Flâneur nano anchura 0,5, float (13.656 params) | 82,0 % (80,2 - 83,6) | - |
| Flâneur nano anchura 0,5, full-int8 I/O (0,888 ms, 10,9 KB arena en ESP32-P4) | 80,7 % (78,9 - 82,4) | 21,2 KB |

Lectura de los resultados según el autor: la política float supera a la mejor regla en unos 3,6 puntos, pero los intervalos de confianza apenas se separan (82,5 frente a 82,3), por lo que la conclusión justa es "ligeramente mejor que una regla ajustada en este simulador". La cuantización int8 pierde aproximadamente 1 punto, dentro del ruido. La red de media anchura (nano) está a la par de la regla con menos de 22 KB. El autor señala que una versión anterior del benchmark comparaba contra una regla débil (barrido a altitud media, 74,4 %) y que una regla simple de "volar alto" puntuaba 93,5 % en la primera calibración del simulador, lo que mostró que no había un compromiso real de altitud; recalibró con una penalización del dosel dependiente de la altitud y los números anteriores son los del simulador corregido. La ejecución de la primera calibración se conserva en `results/runs/t1_1km` y está marcada como superada.

Experimentos fallidos documentados por el autor: multi-dron (2 y 4 drones) no resuelto (2 drones alcanzan 58,1 % frente a 80,1 % de la regla; 4 drones puntúan 0 %); cabeza de probabilidad de éxito mal calibrada (Brier 0,285 frente a 0,179 de un predictor constante) y empeora la política (77,2 % float); la poda estructurada a anchura 0,5 no supera al entrenamiento desde cero (74,1 % tras 300 iteraciones de fine-tuning frente a 82,0 % con 800 iteraciones desde cero, con presupuestos no iguales).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo corre en SRAM interna del microcontrolador. En ESP32-P4 (rev v1.3) la versión completa int8 usa 12,0 KB de arena y la nano 10,9 KB.
- GPU recomendadas: no disponible para inferencia (el despliegue objetivo es un microcontrolador). El entrenamiento se realizó en GPU con TensorFlow sobre WSL Ubuntu, sin especificar modelo de GPU.
- Cabe en consumer GPU: sí, trivialmente; también cabe en microcontroladores ESP32-P4 y ESP32-C6.
- Opciones de despliegue: TFLite (formato de pesos del repo); el simulador de entrenamiento/evaluación corre en CPU con numba. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: 1,655 ms por inferencia para la versión completa int8 y 0,888 ms para la nano, medidos en ESP32-P4 real (rev v1.3). No se reporta throughput en otros dispositivos.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de la misma categoría en la información disponible. El propio autor compara contra reglas heurísticas (barrido en franjas a altitud media y alta) y contra vuelo aleatorio, que son los únicos baselines reportados. No hay datos de otros modelos TinyML de navegación RL para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenamiento y evaluación en simulación: la batería, la velocidad, las probabilidades de detección, el pantano y los pájaros son suposiciones del simulador. El modelo no ha volado todavía en un dron real.
- Las mediciones de velocidad y RAM sí son reales, pero sobre una placa ESP32-P4 (rev v1.3), no sobre un dron en vuelo.
- Una sola ejecución de entrenamiento por configuración: la varianza entre ejecuciones no está medida y la evaluación durante el entrenamiento oscila decenas de puntos entre checkpoints.
- La ventaja sobre la mejor regla heurística es pequeña (3,6 puntos, con intervalos de confianza que apenas se separan), por lo que no debe asumirse una superioridad robusta.
- Multi-dron no resuelto: con 2 drones la política alcanza 58,1 % frente a 80,1 % de la regla, y con 4 drones puntúa 0 %.
- La cabeza de probabilidad de éxito no está calibrada (Brier 0,285 frente a 0,179 de un predictor constante); el repositorio no ofrece probabilidades calibradas.
- La poda estructurada no supera al entrenamiento desde cero, aunque el autor advierte que los presupuestos no son iguales y es un negativo débil.
- No hay acción de "return home" en el mapa Terra: `env_offshore.py` impone una reserva RTH, pero Terra no.
- No hay datos de idiomas ni de sesgos: el modelo no procesa lenguaje, por lo que las categorías de sesgo lingüístico y alucinación no aplican en el sentido habitual; el riesgo análogo es una detección falsa o un report erróneo, que el entrenamiento penaliza pero no elimina.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes (ver `LICENSE` y `NOTICE` del repositorio).

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/Posibrain
- Hugging Face (nombre actual): https://huggingface.co/inviolus/Flaneur
- GitHub: https://github.com/ErdemWilkinson/Flaneur
