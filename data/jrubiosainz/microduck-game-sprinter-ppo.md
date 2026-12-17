# jrubiosainz/microduck-game-sprinter-ppo

## Resumen

`jrubiosainz/microduck-game-sprinter-ppo` es una política de control robótico (no un modelo de lenguaje) publicada en Hugging Face como participante del Sprint de 2 m de la Microduck Arena de Pollen Robotics. Se trata de un fine-tune con PPO de la política de referencia `pollen-robotics/microduck-sprint-2m-reference`, entrenada íntegramente en CPU dentro del simulador propio de la Arena (MuJoCo 3.10.0, runner versión 4), sin GPU ni datos nuevos.

La red mantiene la forma de la referencia (61 → 512 → 256 → 128 → 14 con activaciones ELU) y su normalizador de entrada congelado. El resultado es una política que completa el recorrido de 2 m en 1,160 s sobre las semillas oficiales, con 200/200 finalizaciones y 0 caídas en las semillas 1-200.

Su relevancia es acotada pero clara: demuestra que es posible obtener una política competitiva de locomoción con refuerzo por política proximal (PPO) usando solo CPU y el simulador del entorno de evaluación, sin infraestructura de entrenamiento dedicada. Es un artefacto de simulación, no apto para un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward 61 → 512 → 256 → 128 → 14 con activaciones ELU (política de control) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observación de 61 dimensiones por paso, control a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la política base de Pollen Robotics no declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2 del manifiesto de microduck) |

## Arquitectura y entrenamiento

La política es una red feedforward de cuatro capas (61 entradas, capas ocultas de 512, 256 y 128 neuronas con ELU, y 14 salidas de acción) que hereda la forma de la política de referencia `pollen-robotics/microduck-sprint-2m-reference` (revisión `3e59e802`). El normalizador de entrada se mantiene congelado y está integrado dentro del grafo ONNX, de modo que la entrada es la observación cruda `[1, 61]` y la salida son acciones `[1, 14]` a 50 Hz.

El entrenamiento se realizó con PPO sobre CPU en una cadena de fases: 375 iteraciones sobre sprint-2m (run r1), 3075 iteraciones sobre hill-climb-1m5 repartidas en tres runs encadenados (h1, h2 y h4, con ramificación desde checkpoints intermedios), y finalmente 1300 iteraciones sobre sprint-2m (run s2) partiendo del actor resultante con un crítico nuevo. En varias fases las primeras iteraciones entrenaron solo el crítico. La función de recompensa premia el progreso hacia delante mientras corre el reloj de carrera, con penalizaciones pequeñas por velocidad lateral, velocidad de guiñada, deriva hacia las paredes y caída; en h4 y s2 un episodio también termina al cruzar la línea, con una bonificación única equivalente a la recompensa de correr a 1,5 m/s por cada paso restante hasta el horizonte de 2,5 s. Se usaron 96 copias paralelas del circuito en s2 (192 en r1, 144 en h1, 96 en h2 y h4), con 64 pasos de control por iteración y la perturbación de inicio propia de la Arena.

Un detalle técnico destacable: la política escribe un comando interno fijo (velocidad hacia delante de 0,55 m/s, velocidad lateral, velocidad de guiñada, cabeza y cuerpo a cero) en las 13 ranuras de comando de la observación dentro del propio grafo, por lo que ignora la velocidad ordenada. El checkpoint seleccionado es `it01300`, tardío del run s2, elegido tras obtener 1,160 s en las semillas oficiales 1-5 y completar 20 semillas reservadas (1001-1020) sin caídas.

## Capacidades

- Control de locomoción en simulación: genera acciones de 14 dimensiones a 50 Hz para el robot Microduck en el simulador de la Arena.
- Completado consistente del recorrido sprint-2m: 200/200 finalizaciones y 0 caídas en las semillas 1-200.
- Robustez a ruido de observación: con ruido gaussiano σ = 1e-04 y σ = 1e-03 sobre cada observación, completa 20/20 ejecuciones por configuración con tiempos entre 1,156 s y 1,168 s.
- Ejecución determinista e independiente del comando: el barrido de 21 velocidades ordenadas (0,20–1,20 m/s) produce el mismo tiempo (1,14 s) porque el comando se ignora.
- No dispone de tool calling, agentes, capacidades multilingües, visión, audio ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: la política se carga como participante del evento sprint-2m y se puntúa con `arena score --event sprint-2m`, comparando su tiempo de 1,160 s frente a otras entradas del espacio de la Arena.
- Referencia de línea base para PPO en CPU: sirve como punto de partida para investigar cuánto rendimiento se obtiene con refuerzo por política proximal sin GPU, replicando la cadena r1 → h1 → h2 → h4 → s2.
- Estudio de robustez a ruido numérico: las filas de ruido σ = 1e-04 y σ = 1e-03 permiten analizar cómo la marcha caótica amplifica diferencias de redondeo en coma flotante entre máquinas.
- Validación de pipelines de publicación: el repositorio incluye `manifest.json` (schema 2) generado con el código de publicación `microduck_rl` de Pollen, útil para probar el flujo de empaquetado de políticas.
- Docencia y demostración de ingeniería de recompensas: la función de recompensa (progreso hacia delante, penalizaciones por velocidad lateral, guiñada, deriva y caída, bonificación por cruzar la línea) es un ejemplo concreto de diseño de recompensas para control continuo.
- Integración en pruebas de regresión del simulador: al ser un ONNX de 61 → 14 con normalizador integrado, se puede usar como caso de prueba para verificar que cambios en MuJoCo o en el runner no alteran los tiempos esperados.

## Benchmarks y rendimiento

Resultados publicados en la model card (runner local de la Arena; no finalizar cuenta como 50 s):

| Ejecución local, runner de la Arena | Puntuación | Media de finalizadores | Finalizados |
|---|---|---|---|
| Semillas 1-5 (conjunto oficial) | 1,160 s | 1,160 s (peor 1,18) | 5/5 |
| Semillas 1-200 | 1,165 s | 1,165 s (p90 1,18, peor 1,20) | 200/200, 0 caídas |
| Semillas 1-5 con ruido de observación σ = 1e-04, 4 ejecuciones por semilla | 1,160–1,168 s (rango) | — | 20/20 |
| Semillas 1-5 con ruido de observación σ = 1e-03, 4 ejecuciones por semilla | 1,156–1,164 s (rango) | — | 20/20 |

Salida de `arena score --event sprint-2m` sobre el archivo: barrido de 21 velocidades ordenadas (0,20–1,20 m/s) con 1,14 s en todas ellas; puntuado a 0,20 m/s, semilla 1: 1,14 s; semilla 2: 1,16 s; semilla 3: 1,18 s; semilla 4: 1,16 s; semilla 5: 1,16 s; puntuación total 1,160 s, 5/5 finalizados. Los tiempos locales son indicativos: la máquina de la Arena puede diferir en unas centésimas de segundo.

No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la política es una red de 61 → 512 → 256 → 128 → 14, ejecutable en CPU sin GPU.
- GPU recomendadas: no aplica; el entrenamiento se realizó íntegramente en CPU y la inferencia es viable en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU; el repositorio ocupa 0,0 GB según Hugging Face.
- Opciones de despliegue: runtime ONNX con entrada `obs` `[1, 61]` y salida `actions` `[1, 14]` a 50 Hz; ejecución dentro del runner de la Microduck Arena (MuJoCo 3.10.0, runner versión 4) mediante `arena score --event sprint-2m`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Resultado en sprint-2m | Licencia |
|---|---|---|---|---|
| jrubiosainz/microduck-game-sprinter-ppo | Fine-tune PPO de política de control | 61 → 14 (50 Hz) | 1,160 s en semillas oficiales; 200/200 finalizados | no disponible |
| pollen-robotics/microduck-sprint-2m-reference | Política de referencia base | 61 → 14 | no disponible en la información proporcionada | no disponible (el repo base no declara licencia) |

No se dispone de datos de otras entradas de la Microduck Arena en la información proporcionada.

## Limitaciones y advertencias

- No apta para un robot real: la política ignora la velocidad comandada, siempre corre hacia delante a su propio ritmo y nunca se detiene por sí sola; solo se ha ejecutado en simulación y se entrenó sin ninguna aleatorización sim-to-real. No debe cargarse en un Microduck físico.
- Sesgo de comportamiento: el comando interno fijo (0,55 m/s hacia delante) hace que el barrido de velocidades ordenadas no tenga efecto, lo que invalida su uso en tareas que requieran control de velocidad o parada.
- Riesgo de fragilidad numérica: la marcha es caótica y amplifica diferencias de redondeo en coma flotante entre máquinas; los tiempos pueden variar unas centésimas de segundo según el hardware.
- Licencia no disponible: ni este repositorio ni el modelo base de Pollen Robotics declaran licencia, por lo que el uso comercial queda sin marco legal explícito.
- Ámbito limitado: no es un modelo de lenguaje, no tiene capacidades multilingües ni de razonamiento, y no se han publicado benchmarks frente a alternativas.
- Entrenamiento asistido por herramientas: la model card indica que el fine-tune se construyó con GitHub Copilot.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-sprinter-ppo
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Organización Pollen Robotics: https://huggingface.co/pollen-robotics
