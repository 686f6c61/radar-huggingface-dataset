# inviolus/Flaneur

## Resumen

Flâneur (anteriormente Posibrain) es una política de aprendizaje por refuerzo para navegación y búsqueda autónoma en microcontroladores de la clase ESP32. Lo desarrolla Erdem Aslan y se distribuye bajo licencia Apache 2.0. El modelo resuelve un problema de robótica embebida: dotar a un dron de bajo coste de una política de exploración y búsqueda de personas en entornos forestales y pantanosos sin depender de conexión a la nube ni de hardware de altas prestaciones.

La red es una CNN pequeña (52.420 parámetros en su versión completa; 13.656 en la variante nano de anchura 0,5) entrenada con PPO en simulación y cuantizada a int8 completo. El artefacto int8 ocupa 60,2 KB (21,2 KB la nano) y se ejecuta en la SRAM interna de un ESP32-P4 en 1,655 ms (0,888 ms la nano), con un arena de memoria de 12,0 KB (10,9 KB la nano). La relevancia actual reside en que demuestra que una política de RL entrenada desde cero puede superar ligeramente a una regla de barrido ajustada a mano en un presupuesto de decenas de kilobytes, algo poco habitual en el espacio TinyML.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN pequeña (parche de mapa local + máscara global explorada + vector escalar), entrenada con PPO |
| Parámetros totales | 52.420 (versión completa); 13.656 (nano, anchura 0,5) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es un mapa local y un vector de estado) |
| Tipos de cuantización | int8 completo con E/S int8 (full-int8 I/O); también versión float |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (int8) y float |
| Tamaño del artefacto int8 | 60,2 KB (completa); 21,2 KB (nano) |
| Framework de entrenamiento | TensorFlow (GPU, WSL Ubuntu); simulador en CPU con numba |
| Pipeline HF | reinforcement-learning |

## Arquitectura y entrenamiento

La política es una CNN de 52.420 parámetros que recibe un parche de mapa local, una máscara global de lo ya explorado y un vector escalar de estado (batería, altitud, detecciones). Se entrenó con PPO en un simulador de bosque y pantano de 1 km x 1 km con celdas de 10 m, generado proceduralmente en cada episodio, con ubicación aleatoria de la persona y sin pista inicial sobre su posición. Las acciones son 12: movimiento en 8 direcciones, escaneo en estacionario, subir y bajar altitud, y reporte. La recompensa proviene principalmente de un reporte correcto (posición a menos de 50 m de la persona), con penalización por falsas alarmas (los pájaros generan detecciones falsas) y un coste energético por segundo.

La innovación técnica destacable es la cuantización a int8 completo con E/S int8, que permite ejecutar la política íntegramente en la SRAM interna de un ESP32-P4 con un arena de 12,0 KB. La altitud es una variable de decisión con compromiso real: a mayor altitud el barrido cubre más franja pero el dosel forestal oculta a las personas; a menor altitud la detección es precisa pero estrecha. No se especifican en la información disponible el número de tokens ni la composición del dataset, por no tratarse de un modelo de lenguaje.

## Capacidades

- Navegación y exploración autónoma en un mapa procedural de 1 km x 1 km con celdas de 10 m.
- Búsqueda de personas sin pista inicial, partiendo de la esquina de origen con batería completa.
- 12 acciones discretas: 8 direcciones de movimiento, escaneo, subida y bajada de altitud, y reporte.
- Gestión del compromiso de altitud: barrido amplio a gran altura frente a detección precisa a baja altura.
- Filtrado de falsas alarmas (pájaros) mediante penalización en la recompensa.
- Gestión de energía con coste por segundo y batería limitada.
- Ejecución en microcontrolador ESP32-P4 (y etiquetas para ESP32-C6) con inferencia en 1,655 ms (completa) y 0,888 ms (nano).
- No dispone de tool calling, agentes multi-paso, capacidades multilingües ni modo de razonamiento, por no ser un modelo de lenguaje.

## Casos de uso

- Búsqueda y rescate en entornos forestales: el dron explora un área de 1 km x 1 km sin conocer la posición de la persona y reporta cuando la detecta a menos de 50 m, con una tasa de éxito del 83,2% en int8 según el simulador.
- Patrullaje autónomo de bajo coste: la política se ejecuta en un ESP32-P4 en 1,655 ms por decisión, lo que permite integrarla en drones de precio reducido sin GPU ni conexión a la nube.
- Exploración con restricción energética: el coste por segundo y la batería limitada obligan a la política a equilibrar cobertura y consumo, adecuado para misiones de larga duración donde la autonomía es el cuello de botella.
- Vigilancia con detección de falsos positivos: la penalización por falsas alarmas (pájaros) reduce reportes erróneos, útil en entornos con fauna que genera detecciones espurias.
- Despliegue en variante nano para hardware muy restringido: la versión de 21,2 KB y 0,888 ms cabe en microcontroladores con SRAM mínima y mantiene un 80,7% de éxito en int8, a la par con la regla de barrido ajustada.
- Investigación en TinyML y RL embebido: el repositorio conserva los experimentos fallidos (multi-dron, cabeza de probabilidad de éxito, poda) como referencia reproducible para quienes trabajan en políticas de RL de pocos kilobytes.
- Prototipado de políticas de navegación en simulación: el simulador en CPU con numba permite iterar sobre recompensas y mapas antes de portar la política a hardware real.

## Benchmarks y rendimiento

Evaluación en test retenido: semillas 2.000.000+, 2.000 episodios, intervalos de confianza de Wilson al 95%. Los checkpoints se eligieron en semillas distintas (1.000.000+). Una sola ejecución de entrenamiento por configuración, por lo que la varianza entre ejecuciones no está medida.

| Política | Tasa de éxito (IC 95%) | Tamaño int8 |
|---|---|---|
| Vuelo aleatorio | 27,4% (25,5 - 29,4) | - |
| Barrido tipo cortacésped, altitud media (regla) | 74,9% (72,9 - 76,7) | - |
| Barrido tipo cortacésped, altitud alta (mejor regla) | 80,6% (78,8 - 82,3) | - |
| Flâneur float (52.420 parámetros) | 84,2% (82,5 - 85,7) | - |
| Flâneur full-int8 I/O (1,655 ms, 12,0 KB arena en ESP32-P4) | 83,2% (81,5 - 84,8) | 60,2 KB |
| Flâneur nano anchura 0,5, float (13.656 parámetros) | 82,0% (80,2 - 83,6) | - |
| Flâneur nano anchura 0,5, full-int8 I/O (0,888 ms, 10,9 KB arena en ESP32-P4) | 80,7% (78,9 - 82,4) | 21,2 KB |

La política float supera a la mejor regla en unos 3,6 puntos, con intervalos de confianza que apenas se separan (82,5 frente a 82,3), por lo que la conclusión justa es "ligeramente mejor que una regla ajustada en este simulador". La cuantización int8 pierde alrededor de 1 punto, dentro del ruido. La red de media anchura está a la par con la regla con menos de 22 KB. La comparación con McNemar da p = 0,003 para float frente a la regla.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en SRAM de microcontrolador. Arena de 12,0 KB para la versión completa int8 y 10,9 KB para la nano en ESP32-P4.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizó en GPU con TensorFlow sobre WSL Ubuntu (modelo concreto no disponible).
- Cabe en microcontrolador ESP32-P4 (rev v1.3), con 1,655 ms por inferencia en la versión completa y 0,888 ms en la nano. Etiquetas para ESP32-C6 en la model card, sin mediciones publicadas para ese chip.
- Opciones de despliegue: TFLite (formato del artefacto); no se documentan vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: 1,655 ms por decisión (completa int8) y 0,888 ms (nano int8) medidas en ESP32-P4 rev v1.3. Throughput no disponible.
- El simulador de entrenamiento se ejecuta en CPU con numba.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la información proporcionada. La comparativa interna disponible es frente a reglas heurísticas de barrido en el mismo simulador:

| Alternativa | Tasa de éxito | Tamaño |
|---|---|---|
| Flâneur float | 84,2% | 52.420 parámetros |
| Flâneur int8 | 83,2% | 60,2 KB |
| Regla de barrido a altitud alta | 80,6% | - |
| Regla de barrido a altitud media | 74,9% | - |
| Vuelo aleatorio | 27,4% | - |

## Limitaciones y advertencias

- Entrenamiento y evaluación en simulación: batería, velocidad, probabilidades de detección, pantano y pájaros son suposiciones del simulador. No se ha volado en un dron real.
- La política float solo supera a la mejor regla en unos 3,6 puntos y los intervalos de confianza apenas se separan; la ventaja es marginal.
- Una sola ejecución de entrenamiento por configuración: la varianza entre ejecuciones no está medida y la evaluación durante el entrenamiento oscila decenas de puntos entre checkpoints.
- Multi-dron fallido: con 2 drones se alcanza un 58,1% frente al 80,1% de la regla; con 4 drones la tasa es del 0%. No resuelto.
- Cabeza de probabilidad de éxito mal calibrada: Brier 0,285 frente a 0,179 de un predictor constante, y la política empeora (77,2% float). El repositorio no ofrece probabilidades calibradas.
- La poda estructurada a anchura 0,5 no supera el entrenamiento desde cero (74,1% tras 300 iteraciones de ajuste frente a 82,0% con 800 iteraciones desde cero), aunque los presupuestos no son iguales.
- Sin acción de "volver a casa" en el mapa Terra (`env_offshore.py` impone una reserva RTH; Terra no).
- La calibración inicial del simulador no tenía un compromiso real de altitud (una regla simple de "volar alto" alcanzaba el 93,5%); los resultados citados son de la calibración corregida y la ejecución inicial está marcada como superada.
- Licencia Apache 2.0: permite uso comercial, pero se debe consultar `LICENSE` y `NOTICE` del repositorio.
- No es un modelo de lenguaje: no tiene capacidades multilingües, de generación de texto ni de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/Flaneur
- GitHub: https://github.com/ErdemWilkinson/Flaneur
- Licencia y avisos: `LICENSE` y `NOTICE` en el repositorio de GitHub
- Ejecuciones de referencia en el repositorio: `results/runs/t1_1km` (calibración superada), `results/runs/t2_2dron`, `t3_4dron`, `t2b_2dron`, `t3b_4dron`
- Entorno offshore con reserva RTH: `env_offshore.py` en el repositorio
