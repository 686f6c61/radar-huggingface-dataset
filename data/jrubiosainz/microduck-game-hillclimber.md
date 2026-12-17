# jrubiosainz/microduck-game-hillclimber

## Resumen
Microduck game hillclimber es una política de control robótico (no un modelo de lenguaje) desarrollada por el usuario jrubiosainz como participación en la prueba de subida de 1,5 m de la Microduck Arena de Pollen Robotics. Se trata de un ajuste fino (fine-tune) de la política de referencia `pollen-robotics/microduck-sprint-2m-reference`, entrenada adicionalmente con PPO en CPU dentro del propio simulador de la Arena (MuJoCo 3.10.0, runner versión 4).

La red mantiene la arquitectura de la referencia: un perceptrón multicapa de 61 entradas, capas ocultas de 512, 256 y 128 neuronas con activación ELU, y 14 salidas de acciones a 50 Hz. El resultado es una política que completa el circuito de subida en 0,980 s sobre las semillas oficiales, con 200/200 finalizaciones y 0 caídas en las semillas 1-200.

Su relevancia es acotada: sirve como referencia reproducible de entrenamiento por refuerzo en CPU sin GPU ni datos nuevos, y como ejemplo de política exportada a ONNX con normalizador integrado. No es un modelo de propósito general ni apto para un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) 61 → 512 → 256 → 128 → 14 con activación ELU |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; observación de 61 valores por paso a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (schema 2) |
| Entrada / salida | `obs` [1, 61] → `actions` [1, 14] |
| Frecuencia de control | 50 Hz |
| Modelo base | pollen-robotics/microduck-sprint-2m-reference (revisión `3e59e802`) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento
La política es un MLP de cuatro capas (61 → 512 → 256 → 128 → 14) con activación ELU, heredado de la referencia de Pollen Robotics, cuyo normalizador de entrada se mantiene congelado y queda integrado en el grafo ONNX. El entrenamiento se realizó con PPO en CPU, sin GPU, sin datos nuevos y sin cómputo de pago, dentro del runner y la física de la Microduck Arena (MuJoCo 3.10.0, runner versión 4).

La cadena de entrenamiento encadena varias ejecuciones: 375 iteraciones de PPO sobre sprint-2m (run r1), 3075 iteraciones sobre hill-climb-1m5 (runs h1, h2 y h4, con ramificaciones desde checkpoints intermedios), 350 iteraciones sobre sprint-2m (run s2) y 4425 iteraciones sobre hill-climb-1m5 (runs h5 y h5b). La recompensa premia el avance hacia delante mientras corre el reloj de carrera, con penalizaciones pequeñas por velocidad lateral, tasa de giro, deriva hacia las paredes y caída; en las ejecuciones h4, s2, h5 y h5b un episodio termina al cruzar la línea, con una bonificación única equivalente a la recompensa de correr a 1,5 m/s por cada paso restante hasta el horizonte de 2,5 s. Se usaron 96 copias paralelas del circuito (192 en r1, 144 en h1), 64 pasos de control por iteración y la perturbación de inicio propia de la Arena.

El checkpoint seleccionado es `it04425`, de la ejecución h5b. La política escribe un comando interno fijo (velocidad de avance 0,55 m/s, velocidad lateral nula, tasa de giro, cabeza y cuerpo) en los 13 slots de comando de la observación dentro del grafo, por lo que ignora la velocidad ordenada.

## Capacidades
- Control locomotor en simulación: completar el circuito de subida de 1,5 m de la Microduck Arena.
- Ejecución a 50 Hz con observaciones brutas de 61 valores y salida de 14 acciones.
- Ignora el comando de velocidad: mantiene un ritmo propio y no se detiene por sí sola.
- Robustez a ruido de observación: con σ = 1e-04 y σ = 1e-03 (4 ejecuciones por semilla, semillas 1-5) completa 20/20 en ambos casos, con tiempos entre 0,980 y 0,988 s y entre 0,980 y 0,992 s respectivamente.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión ni audio.
- No dispone de modo de pensamiento ni de decodificación especulativa.

## Casos de uso
- Evaluación reproducible de políticas de locomoción en simulación: la política sirve como línea base en la Microduck Arena, con un tiempo de 0,980 s sobre las semillas oficiales 1-5 y 200/200 finalizaciones en las semillas 1-200.
- Estudio de robustez numérica: las filas de ruido gaussiano (σ = 1e-04 y 1e-03) permiten medir cómo la marcha caótica amplifica diferencias de redondeo entre máquinas.
- Referencia para entrenamiento por refuerzo en CPU: documenta una cadena completa de PPO con 96-192 copias paralelas del circuito, útil para reproducir el flujo sin GPU.
- Integración en pipelines de simulación con ONNX Runtime: el archivo `policy.onnx` expone `obs` [1, 61] → `actions` [1, 14] a 50 Hz con el normalizador integrado, lo que simplifica el despliegue en el runner de la Arena.
- Verificación de manifiestos de política: `manifest.json` sigue el schema 2 del manifiesto de microduck, generado con el código de publicación `microduck_rl` de Pollen, por lo que sirve para validar herramientas de publicación.
- Análisis del efecto de la selección de checkpoints: la cadena de ejecuciones (r1 → h1 → h2 → h4 → s2 → h5 → h5b) y la elección de `it04425` como checkpoint tardío no presentado antes permiten estudiar estrategias de selección.

## Benchmarks y rendimiento

| Ejecución local (runner de la Arena) | Puntuación (no finalizar = 60 s) | Media de finalizadores | Finalizados |
|---|---|---|---|
| Semillas 1-5 (conjunto oficial) | 0,980 s | 0,980 s (peor 1,00) | 5/5 |
| Semillas 1-200 | 0,993 s | 0,993 s (p90 1,02, peor 1,06) | 200/200, 0 caídas |
| Semillas 1-5 con ruido σ = 1e-04, 4 ejecuciones por semilla | 0,980-0,988 s (rango) | — | 20/20 |
| Semillas 1-5 con ruido σ = 1e-03, 4 ejecuciones por semilla | 0,980-0,992 s (rango) | — | 20/20 |

La orden `arena score --event hill-climb-1m5` sobre este archivo recorre 18 velocidades ordenadas entre 0,15 y 1,00 m/s y obtiene 0,98 s en todas ellas, ya que el comando se ignora; la puntuación se evalúa a 0,15 m/s. Por semilla: semilla 1 → 0,98 s; semilla 2 → 0,98 s; semilla 3 → 0,96 s; semilla 4 → 1,00 s; semilla 5 → 0,98 s. Puntuación final: 0,980 s, 5/5 finalizados. Los tiempos locales son indicativos: la máquina de la Arena puede diferir en unas centésimas de segundo.

## Requisitos de hardware
- VRAM estimada: no aplica; el modelo es una política MLP pequeña exportada a ONNX y el entrenamiento se realizó íntegramente en CPU.
- GPU recomendadas: no se requiere GPU; no hay datos de GPU recomendadas en la información disponible.
- Cabe en cualquier CPU; el repositorio ocupa 0,1 GB.
- Opciones de despliegue: ONNX Runtime (entrada `obs` [1, 61], salida `actions` [1, 14], 50 Hz) y el runner de la Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras de latencia; el control se ejecuta a 50 Hz y el entrenamiento usó 96-192 copias paralelas del circuito con 64 pasos de control por iteración.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Contexto | Rendimiento en hill-climb-1m5 | Licencia |
|---|---|---|---|---|---|
| jrubiosainz/microduck-game-hillclimber | MLP 61 → 512 → 256 → 128 → 14 (ELU), ONNX | 61 → 14 a 50 Hz | no aplica | 0,980 s en semillas 1-5; 200/200 en semillas 1-200 | no disponible |
| pollen-robotics/microduck-sprint-2m-reference | MLP de referencia para sprint-2m | 61 → 14 | no aplica | no disponible | el repositorio base no declara licencia propia |
| Otras entradas de la Microduck Arena | no disponible | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias
- No apta para un robot real: la política ignora el comando de velocidad, siempre corre hacia delante a su propio ritmo y nunca se detiene por sí sola; solo se ha ejecutado en simulación y se entrenó sin aleatorización sim-to-real. No debe cargarse en un Microduck físico.
- Sesgos conocidos: no se documentan sesgos adicionales; el comportamiento está sesgado por diseño a un comando interno fijo de 0,55 m/s.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje).
- Limitaciones de contexto o idioma: no aplica; la entrada es una observación de 61 valores y no hay soporte lingüístico.
- Restricciones de licencia: la licencia no está disponible; el repositorio base de Pollen Robotics tampoco declara licencia propia, por lo que el uso comercial queda sin claridad legal.
- Caveats para producción: los tiempos locales pueden diferir en unas centésimas de segundo respecto a la máquina de la Arena; la marcha es caótica y amplifica diferencias de redondeo entre máquinas, por lo que se recomienda validar con ruido de observación; el checkpoint seleccionado es tardío y no se presentó antes a la evaluación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-hillclimber
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Organización Pollen Robotics: https://huggingface.co/pollen-robotics
