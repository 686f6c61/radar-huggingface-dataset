# inviolus/Flaneur

## Resumen

Flâneur (anteriormente Posibrain) es una política de navegación y exploración autónoma para drones, desarrollada por Erdem Aslan y publicada bajo licencia Apache 2.0. No es un modelo de lenguaje: es una red neuronal convolucional pequeña entrenada con PPO (reinforcement learning) en un simulador de bosque y pantano de 1 km x 1 km, y cuantizada a int8 completo para ejecutarse en un microcontrolador ESP32-P4. El modelo resuelve el problema de la búsqueda y el rescate autónomos en entornos con restricciones de energía, vegetación y falsos positivos (pájaros), sin conocer de antemano la ubicación de la persona a rescatar.

La red tiene 52.420 parámetros en su configuración completa y ocupa 60,2 KB en formato int8, con una variante "nano" de 13.656 parámetros y 21,2 KB. La entrada combina un parche local del mapa, una máscara global de exploración y un vector de escalares; la salida son 12 acciones discretas (8 direcciones de movimiento, escaneo, subir, bajar y reportar). El contexto no es un contexto textual: es la ventana de observación del mapa y el estado de la batería.

Su relevancia actual radica en que demuestra que una política RL entrenada desde cero puede superar a una regla heurística ajustada en un simulador concreto (84,2% frente a 80,6% de éxito) y ejecutarse en tiempo real en hardware de menos de 1 dólar de clase ESP32, abriendo la puerta a la robótica autónoma de bajo consumo. El autor es explícito sobre las limitaciones: no se ha volado en un dron real, el entrenamiento y la evaluación son en simulación y varias extensiones (multi-dron, cabeza de probabilidad de éxito, poda) fallaron.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN pequeña (parche local + máscara global + vector escalar) con política PPO |
| Parámetros totales | 52.420 (completo); 13.656 (nano, ancho 0,5) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación del mapa de 1 km x 1 km con celdas de 10 m) |
| Tipos de cuantización | int8 completo (I/O int8); versión float de referencia |
| Idiomas soportados | no disponible (no aplica; no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (librería `tflite`), pesos int8 y float |
| Tamaño en disco | 60,2 KB (completo int8); 21,2 KB (nano int8) |
| Acciones | 12 discretas: 8 direcciones, escaneo, subir, bajar, reportar |
| Entorno de entrenamiento | Simulador de bosque/pantano 1 km x 1 km, celdas de 10 m, generación procedural |

## Arquitectura y entrenamiento

La política es una CNN pequeña que recibe tres entradas: un parche local del mapa alrededor del dron, una máscara global de las zonas ya exploradas y un vector de escalares (batería, altitud, estado). Se entrena con PPO en TensorFlow sobre GPU (WSL Ubuntu), mientras el simulador corre en CPU con numba. El entrenamiento es desde cero, sin inicialización a partir de otro modelo, y el autor reporta una sola ejecución por configuración, por lo que la varianza entre ejecuciones no está medida; la evaluación durante el entrenamiento oscila decenas de puntos entre checkpoints.

El entorno modela un compromiso real de altitud: volar alto da un barrido más ancho pero la copa de los árboles oculta más a las personas; volar bajo es preciso pero estrecho. La recompensa proviene principalmente de un reporte correcto (posición a menos de 50 m de la persona), con penalización por falsas alarmas (los pájaros generan detecciones falsas) y un coste energético por segundo. Una calibración inicial del simulador no tenía este compromiso (una regla simple de "volar alto" alcanzaba el 93,5%), por lo que el autor recalibró con una penalización de copa dependiente de la altitud; los resultados publicados corresponden al simulador corregido.

## Capacidades

- Navegación autónoma y exploración de un mapa de 1 km x 1 km sin conocer la posición del objetivo.
- Toma de decisiones con 12 acciones discretas, incluyendo gestión de altitud y reporte final.
- Gestión implícita de la batería y del coste energético por segundo.
- Discriminación de falsos positivos (pájaros) frente a detecciones reales, con penalización de falsas alarmas.
- Ejecución en tiempo real en microcontrolador ESP32-P4: 1,655 ms por inferencia (completo) y 0,888 ms (nano).
- Variante nano de 21,2 KB con rendimiento casi equivalente a la regla heurística.
- No soporta tool calling, function calling, agentes multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.
- No soporta visión, audio ni modo de razonamiento explícito; la percepción es el mapa simulado, no sensores reales.

## Casos de uso

- Búsqueda y rescate en bosque o pantano: el dron parte de una esquina conocida con batería llena y debe localizar a una persona y reportar su posición a menos de 50 m; el modelo gestiona la altitud para equilibrar cobertura y precisión.
- Exploración de terreno desconocido con restricción energética: la política incorpora el coste por segundo y la batería en el estado, adecuada para misiones de patrulla con presupuesto de energía fijo.
- Despliegue en hardware de bajo coste: al ocupar 60,2 KB int8 y ejecutarse en 1,655 ms en un ESP32-P4, permite dotar de autonomía básica a drones de menos de 1 dólar de cómputo sin conexión a la nube.
- Prototipado de robótica de enjambre (con reservas): aunque el multi-dron falló en las pruebas del autor, la política individual sirve como base para experimentos de coordinación con reglas externas de separación (40 m entre drones).
- Investigación en RL aplicado a sistemas empotrados: el repositorio incluye los resultados negativos (multi-dron, cabeza de probabilidad, poda) y las ejecuciones descartadas, útil como referencia metodológica.
- Evaluación de compromisos de altitud en simulación: el simulador corregido permite estudiar políticas de barrido con copa de árbol dependiente de la altitud antes de transferir a un dron real.
- Detección de falsos positivos en misiones de rescate: el modelo aprende a no reportar pájaros, un comportamiento relevante para sistemas de alerta temprana con sensores ruidosos.

## Benchmarks y rendimiento

Evaluación en test reservado: semillas 2.000.000+, 2.000 episodios, intervalos de confianza Wilson al 95%. Los checkpoints se eligieron en semillas distintas (1.000.000+).

| Política | Tasa de éxito (IC 95%) | Tamaño int8 |
|---|---|---|
| Vuelo aleatorio | 27,4% (25,5 - 29,4) | - |
| Barrido "lawn-mower", altitud media (regla) | 74,9% (72,9 - 76,7) | - |
| Barrido "lawn-mower", altitud alta (mejor regla) | 80,6% (78,8 - 82,3) | - |
| Flâneur float (52.420 params) | 84,2% (82,5 - 85,7) | - |
| Flâneur int8 completo (1,655 ms, arena 12,0 KB en ESP32-P4) | 83,2% (81,5 - 84,8) | 60,2 KB |
| Flâneur nano ancho 0,5, float (13.656 params) | 82,0% (80,2 - 83,6) | - |
| Flâneur nano ancho 0,5, int8 completo (0,888 ms, arena 10,9 KB) | 80,7% (78,9 - 82,4) | 21,2 KB |

El autor señala que la política float supera a la mejor regla en unos 3,6 puntos, pero los intervalos de confianza apenas se separan (82,5 frente a 82,3), por lo que la conclusión honesta es "ligeramente mejor que una regla ajustada en este simulador". La cuantización int8 pierde aproximadamente 1 punto, dentro del ruido. La red nano de medio ancho está a la par de la regla con menos de 22 KB.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en microcontrolador, no en GPU.
- Memoria en dispositivo: arena de 12,0 KB (modelo completo int8) y 10,9 KB (nano int8) en ESP32-P4.
- Hardware medido: ESP32-P4 rev v1.3, con latencias de 1,655 ms (completo) y 0,888 ms (nano) por inferencia.
- Cabe en microcontroladores de clase ESP32; no requiere GPU de escritorio ni servidor.
- Opciones de despliegue: TFLite (formato de pesos publicado), con el código del repositorio de GitHub para integración en firmware.
- Latencia y throughput: 1,655 ms por inferencia en el modelo completo y 0,888 ms en el nano, medidos en placa real; no se reporta throughput agregado.
- Nota: el autor indica que aún no se ha volado en un dron real; las cifras de velocidad y RAM son medidas en placa, no en vuelo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (políticas RL para microcontroladores en búsqueda y rescate) en la documentación proporcionada. La comparación más directa que ofrece el autor es contra reglas heurísticas en el mismo simulador:

| Alternativa | Tipo | Tasa de éxito (IC 95%) | Tamaño | Licencia |
|---|---|---|---|---|
| Flâneur float | RL (PPO) | 84,2% (82,5 - 85,7) | 60,2 KB int8 | Apache 2.0 |
| Flâneur int8 | RL (PPO) | 83,2% (81,5 - 84,8) | 60,2 KB | Apache 2.0 |
| Flâneur nano int8 | RL (PPO) | 80,7% (78,9 - 82,4) | 21,2 KB | Apache 2.0 |
| Barrido altitud alta (regla) | Heurística | 80,6% (78,8 - 82,3) | - | - |
| Barrido altitud media (regla) | Heurística | 74,9% (72,9 - 76,7) | - | - |
| Vuelo aleatorio | Aleatorio | 27,4% (25,5 - 29,4) | - | - |

## Limitaciones y advertencias

- Entrenamiento y evaluación exclusivamente en simulación: batería, velocidad, probabilidades de detección, pantano y pájaros son suposiciones del simulador.
- No se ha volado en un dron real; el rendimiento en vuelo es desconocido.
- Una sola ejecución de entrenamiento por configuración: la varianza entre ejecuciones no está medida y la evaluación oscila decenas de puntos entre checkpoints.
- La ventaja sobre la mejor regla heurística es pequeña (3,6 puntos) y los intervalos de confianza apenas se separan; no debe interpretarse como una superioridad robusta.
- El multi-dron falló: 2 drones alcanzan 58,1% frente al 80,1% de la regla, y 4 drones puntúan 0%; no está resuelto.
- La cabeza de probabilidad de éxito está mal calibrada (Brier 0,285 frente a 0,179 de un predictor constante), por lo que el repositorio no ofrece probabilidades calibradas.
- La poda estructurada a ancho 0,5 no supera el entrenamiento desde cero (74,1% tras 300 iteraciones frente a 82,0% con 800), aunque los presupuestos no son iguales.
- No hay acción de "volver a casa" en el mapa Terra; el autor lo señala explícitamente.
- No hay radar, sonido ni térmica: la percepción se limita al mapa simulado.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes multi-paso, y no tiene capacidades multilingües.
- Licencia Apache 2.0: permite uso comercial, pero el autor incluye un archivo NOTICE que debe conservarse; conviene revisar las condiciones del repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/Flaneur
- GitHub: https://github.com/ErdemWilkinson/Flaneur
- Repositorio de resultados y ejecuciones descartadas: rutas `results/runs/t1_1km`, `t2_2dron`, `t3_4dron`, `t2b_2dron`, `t3b_4dron` en el repositorio de GitHub
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
