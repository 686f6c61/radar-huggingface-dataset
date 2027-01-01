# jrubiosainz/microduck-game-sprinter-ppo

## Resumen

`jrubiosainz/microduck-game-sprinter-ppo` es una política de control entrenada con refuerzo (PPO) para el robot bípedo Microduck en simulación, presentada como participante del evento Sprint de 2 m de la Microduck Arena. Parte de la política de referencia de Pollen Robotics (`pollen-robotics/microduck-sprint-2m-reference`) y la reentrena con PPO íntegramente en CPU dentro del simulador de la propia Arena (MuJoCo 3.10.0, runner versión 4), sin GPU, sin datos nuevos y sin cómputo de pago.

La red mantiene la forma de la referencia (61 → 512 → 256 → 128 → 14 con activaciones ELU) y su normalizador de entradas congelado. El resultado es una política que completa los 200 primeros seeds del circuito oficial en 1.177 s de media, con 200/200 finalizaciones y cero caídas, y 1.172 s en el conjunto oficial de seeds 1–5.

Su relevancia es acotada pero clara: demuestra que es viable afinar políticas de locomoción de referencia con PPO en CPU y presupuestos mínimos dentro de un simulador público competitivo. No obstante, la política ignora la velocidad comandada y no ha recibido aleatorización sim-to-real, por lo que es estrictamente un artefacto de simulación y no debe cargarse en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected (MLP): 61 → 512 → 256 → 128 → 14, activación ELU; política entrenada con PPO sobre la referencia de Pollen Robotics |
| Parametros totales | No disponible (pesos en `policy.onnx`; el tamaño del repositorio es de 0,1 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de control; observación de 61 dimensiones por paso a 50 Hz) |
| Tipos de cuantizacion | No disponible (exportado a ONNX en precisión nativa; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (la referencia base no declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`), más `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política es un perceptrón multicapa de cuatro capas (61 → 512 → 256 → 128 → 14) con activaciones ELU, heredado de la política de referencia `pollen-robotics/microduck-sprint-2m-reference` (revisión `3e59e802`, `policy.onnx` con sha256 `adbc1594ccfc…`). El normalizador de entradas de la referencia se mantiene congelado y está integrado en el propio grafo ONNX, de modo que la entrada es la observación cruda de 61 dimensiones y la salida son 14 acciones a 50 Hz. Dentro del grafo se escriben valores fijos en los 13 slots de comando de la observación (velocidad frontal 0,55 m/s, velocidad lateral nula, velocidad angular de guiñada, cabeza y cuerpo), lo que hace que el twist comandado externamente sea ignorado.

El entrenamiento encadena varias fases de PPO sobre distintos circuitos: 375 iteraciones sobre `sprint-2m` (run r1), 3.075 iteraciones sobre `hill-climb-1m5` repartidas en tres runs (h1, h2 y h4, con ramificaciones a partir de checkpoints intermedios) y 1.025 iteraciones finales sobre `sprint-2m` (run s2) con crítico nuevo. En varios runs las primeras iteraciones solo entrenan el crítico. La recompensa combina avance frontal mientras corre el reloj de carrera, penalizaciones pequeñas por velocidad lateral, tasa de guiñada, deriva hacia las paredes y caídas, y en los runs h4 y s2 una bonificación puntual al cruzar la línea equivalente a correr a 1,5 m/s por cada paso restante antes del horizonte de 2,5 s. Se usaron entre 96 y 192 copias paralelas del circuito, con 64 pasos de control por iteración y la perturbación de inicio propia de la Arena. No hubo GPU, ni datos nuevos, ni RLHF/DPO; el entrenamiento fue exclusivamente RL con PPO.

## Capacidades

- Locomoción bípeda en simulación: la política ejecuta una marcha o carrera que completa el circuito Sprint de 2 m de la Microduck Arena en torno a 1,17 s.
- Estabilidad en el circuito oficial: 200/200 finalizaciones y 0 caídas sobre los seeds 1–200, con peor tiempo de 1,24 s y p90 de 1,20 s.
- Robustez a ruido de observación: con ruido gaussiano σ = 1e-4 y σ = 1e-3 sobre todas las observaciones, completa 20/20 ejecuciones por condición con tiempos entre 1,168 s y 1,180 s.
- Control a 50 Hz con observación de 61 dimensiones y acción de 14 dimensiones.
- Inferencia vía ONNX (`obs [1, 61]` → `actions [1, 14]`) con el normalizador integrado en el grafo.
- No soporta tool calling, ni function calling, ni agentes, ni multilingüismo.
- No responde a comandos de velocidad: la velocidad comandada se sustituye por un comando interno fijo de 0,55 m/s.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Participación en la Microduck Arena (evento Sprint de 2 m): la política está preparada para evaluarse con `arena score --event sprint-2m` sobre los seeds oficiales 1–5, donde obtiene 1,172 s y 5/5 finalizaciones. Es su caso de uso principal y documentado.
- Estudio de robustez de políticas de locomoción: el autor documenta barridos con ruido gaussiano en la observación (σ = 1e-4 y σ = 1e-3) que sirven como banco de pruebas para medir sensibilidad a errores de redondeo entre máquinas.
- Reproducción de entrenamiento RL en CPU: el repositorio documenta un procedimiento completo (fases PPO, número de iteraciones, número de copias paralelas, comando interno a 0,55 m/s) que permite reproducir el pipeline con MuJoCo 3.10.0 y el runner v4 sin GPU.
- Referencia para metodologías de fine-tuning con PPO sobre políticas base congeladas: el uso de crítico nuevo, primeras iteraciones dedicadas al crítico y ramificación entre checkpoints es un patrón reutilizable en otros entornos de locomoción simulada.
- Base de comparación entre políticas en el simulador: al ser una entrada del evento con tiempos por seed (1,14–1,18 s), permite contrastar estrategias de entrenamiento frente a otras entradas del mismo evento.
- Investigación sobre redes de bajo coste computacional: un MLP de 512–256–128 con salida de 14 acciones que logra 200/200 finalizaciones demuestra que no hace falta un modelo grande ni datos adicionales para este tipo de tarea.
- Benchmark de laboratorio de decoupling entre mando y ejecución: el barrido de 21 velocidades comandadas entre 0,20 y 1,20 m/s documenta que la política produce siempre 1,14 s, útil como ejemplo de política que ignora la entrada de comando para comparar con políticas que sí la respetan.

## Benchmarks y rendimiento

| Evaluación (runner de la Arena) | Puntuación (no finalizar = 50 s) | Media de finalizadores | Finalizaciones |
|---|---|---|---|
| Seeds 1–5 (conjunto oficial) | 1,172 s | 1,172 s (peor 1,18) | 5/5 |
| Seeds 1–200 | 1,177 s | 1,177 s (p90 1,20; peor 1,24) | 200/200, 0 caídas |
| Seeds 1–5 con ruido σ = 1e-4, 4 ejecuciones por seed | 1,168–1,172 s (rango) | — | 20/20 |
| Seeds 1–5 con ruido σ = 1e-3, 4 ejecuciones por seed | 1,176–1,180 s (rango) | — | 20/20 |

Resultado de `arena score --event sprint-2m` sobre el archivo publicado: con 21 velocidades comandadas entre 0,20 y 1,20 m/s, todas devuelven 1,14 s (se evalúa a 0,20 m/s). Desglose por seed: seed 1, 1,14 s; seeds 2–5, 1,18 s. Puntuación global: 1,172 s, 5/5 finalizaciones.

## Requisitos de hardware

- Inferencia en CPU: el entrenamiento se realizó íntegramente en CPU dentro del simulador; la política es un MLP pequeño (61 → 512 → 256 → 128 → 14) exportado a ONNX, por lo que la inferencia es viable en cualquier CPU sin GPU.
- VRAM estimada: no aplica; el modelo no requiere GPU y el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no se documentan ni se requieren; el autor indica explícitamente "No GPU".
- ¿Cabe en GPU de consumo? Sí, con total holgura; la política es de tamaño reducido y no necesita aceleración gráfica.
- Opciones de despliegue: ejecución mediante el runner de la Microduck Arena y el runtime ONNX (`policy.onnx`, entrada `obs [1, 61]`, salida `actions [1, 14]`, 50 Hz), junto con `manifest.json` (esquema 2 del manifiesto de políticas microduck generado con `microduck_rl`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras específicas; el control se ejecuta a 50 Hz dentro de la simulación. El autor advierte de que los tiempos locales pueden diferir en unas centésimas de segundo respecto de la máquina de la Arena.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / observación | Rendimiento en Sprint 2 m | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-game-sprinter-ppo` | No disponible (MLP 61 → 512 → 256 → 128 → 14) | Observación de 61 dims a 50 Hz | 1,172 s en seeds 1–5; 200/200 finalizaciones en seeds 1–200; 0 caídas | No disponible | Hugging Face, ONNX + `manifest.json` |
| `pollen-robotics/microduck-sprint-2m-reference` (base) | No disponible (misma arquitectura) | Observación de 61 dims | No disponible en la información proporcionada | No disponible | Hugging Face |
| Otras entradas de la Microduck Arena | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No hay en la información disponible datos comparativos de benchmarks con otras políticas del mismo evento ni con modelos de otras categorías.

## Limitaciones y advertencias

- Ignora por completo la velocidad comandada: el comando interno fijo (0,55 m/s) se escribe en los 13 slots de comando de la observación dentro del grafo, por lo que cualquier twist solicitado externamente no tiene efecto.
- Nunca se detiene por sí sola: al no responder al comando, no es adecuada para tareas que requieran parada o regulación de velocidad.
- Solo simulación: ha sido entrenada sin aleatorización sim-to-real. El autor advierte explícitamente de que no debe cargarse en un Microduck físico.
- Sensibilidad computacional: el autor señala que la marcha es caótica y que diferencias de redondeo en coma flotante entre máquinas pueden amplificarse; los tiempos locales pueden variar unas centésimas respecto de la Arena.
- Restricciones de licencia: no hay licencia declarada en este repositorio ni en la referencia base; el uso comercial queda sin cobertura legal explícita y debe consultarse antes de cualquier despliegue.
- Riesgo de sobreajuste al circuito: el entrenamiento se realizó sobre circuitos concretos (`sprint-2m` y `hill-climb-1m5`) y el checkpoint seleccionado (`it01025`) se eligió según el seed oficial y 20 seeds retenidos; el rendimiento fuera de esos circuitos no está documentado.
- Especialización extrema: es una política de control, no un modelo de lenguaje; no tiene capacidades de generación de texto, código, visión ni tool calling.
- Riesgo de alucinación: no aplica en el sentido habitual de un modelo de lenguaje; el riesgo análogo es la caída o el error de locomoción, mitigado por los resultados de 0 caídas sobre seeds 1–200.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jrubiosainz/microduck-game-sprinter-ppo
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Pollen Robotics (organización en Hugging Face): https://huggingface.co/pollen-robotics
