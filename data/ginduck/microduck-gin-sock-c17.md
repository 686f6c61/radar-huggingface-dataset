# GinDuck/microduck-gin-sock-c17

## Resumen

microduck-gin-sock-c17 es una política de control por refuerzo (reinforcement learning) para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario GinDuck en Hugging Face. No es un modelo de lenguaje: es una política perpetua que genera una marcha (gait) a 50 Hz a partir de observaciones de 61 dimensiones y produce 14 acciones de control articular. Se distribuye como un fichero ONNX con el normalizador de observaciones embebido, de modo que el robot puede alimentarla con observaciones en crudo.

El modelo está pensado para cargarse en una ranura de política del daemon del robot mediante el comando `robotctl policy load` y ejecutarse de forma indefinida hasta que se le indique lo contrario. La model card reporta un tiempo compuesto de 4,781 s en la réplica local, con resultados por semilla de [4,64; 5,095; 4,675; 4,68; 4,815] s, y atribuye parte de la secuencia a los trabajos previos de rumezhak y jrubiosainz.

Su relevancia es acotada pero concreta: forma parte del ecosistema Microduck Arena, un entorno de competición de políticas de locomoción, y sirve como ejemplo reproducible de entrenamiento RL con el repositorio `pollen-robotics/microduck_rl`. El tamaño del repositorio es de 0,0 GB según Hugging Face, coherente con un artefacto ONNX de política pequeña, aunque el dato exacto de parámetros no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX (arquitectura de red no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX) |
| Idiomas soportados | no aplica (control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La model card no describe la topología interna de la red (capas, anchura, función de activación). Lo que sí especifica es la interfaz: observación de 61 dimensiones, 14 acciones y frecuencia de control de 50 Hz, con el normalizador de observaciones integrado dentro del propio `policy.onnx`, por lo que la política consume observaciones sin preprocesar. El artefacto se acompaña de un `manifest.json` que sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, en la rama `talent-3` y el commit `debcfcae0`. La model card indica que las semillas 2 a 5 reproducen la política `microduck-sock-heist-composite-v10` de rumezhak (run `01M7N0C6V63JMP4M9FM2G1`), mientras que la semilla 1 corresponde a la secuencia `microduck-sock-counter-s5` de jrubiosainz (run `01M7JVJ71N7BABY0M9RMCZ`) tras un ascenso de cola propio. La red de respaldo (fallback net) es propia. No se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO, algo que en este dominio no aplica.

## Capacidades

- Locomoción continua del microduck: genera una marcha perpetua que se ejecuta hasta que se detiene explícitamente.
- Control a 50 Hz con 14 acciones articulares a partir de 61 observaciones por paso.
- Reproducción de secuencias compuestas: combina tramos de políticas previas (heist composite y sock counter) con un ascenso de cola propio.
- Normalización de observaciones integrada: acepta observaciones en crudo sin pipeline de preprocesado externo.
- Carga directa en el robot mediante `robotctl policy load` en una ranura de política.
- Compatibilidad con el manifiesto de políticas microduck (esquema 2) para integración con el daemon.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es una política de control motor, no un modelo generativo.

## Casos de uso

- Locomoción autónoma en el microduck: cargar la política en una ranura y dejar que el robot camine de forma continua durante sesiones de prueba o demostración, ya que la política está diseñada para ejecutarse de forma indefinida.
- Reproducción de resultados en la Microduck Arena: usar las semillas documentadas para replicar el tiempo compuesto de 4,781 s y comparar con otras políticas del leaderboard.
- Base para experimentos de RL con `microduck_rl`: partir de la rama `talent-3` y el commit indicado para entrenar variantes y comparar curvas de aprendizaje.
- Evaluación de políticas compuestas: estudiar cómo se encadenan tramos de políticas distintas (heist composite y sock counter) con un ascenso de cola propio para construir comportamientos más largos.
- Integración en pipelines de simulación a realidad: validar en la réplica local el tiempo reportado antes de desplegar en hardware físico mediante el daemon.
- Docencia y divulgación en robótica: ejemplo compacto de política ONNX con manifiesto estandarizado para explicar el flujo observación-acción en un cuadrúpedo de bajo coste.

## Benchmarks y rendimiento

La model card reporta únicamente el tiempo compuesto de la tarea en la réplica local, no métricas estándar de benchmarks de IA.

| Metrica | Resultado |
|---|---|
| Tiempo compuesto (réplica local) | 4,781 s |
| Resultados por semilla | 4,64 s; 5,095 s; 4,675 s; 4,68 s; 4,815 s |
| Frecuencia de control | 50 Hz |
| Dimensiones de observación / acción | 61 / 14 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks equivalentes en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y el formato ONNX, se trata de un artefacto muy pequeño que probablemente quepa en memoria de cualquier dispositivo con ONNX Runtime.
- GPU recomendadas: no disponible. La inferencia a 50 Hz sugiere que la política puede ejecutarse en CPU del propio robot o en hardware embebido, aunque la model card no lo confirma.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del artefacto es altamente probable, pero no está documentado.
- Opciones de despliegue: ONNX Runtime (formato `policy.onnx`) y el daemon `robotctl` del microduck mediante `policy load`.
- Latencia y throughput estimados: no disponible; el único dato temporal es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Tiempo compuesto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-gin-sock-c17 (GinDuck) | Política RL ONNX | 61 / 14 | 4,781 s | no disponible | Hugging Face |
| microduck-sock-heist-composite-v10 (rumezhak) | Política RL | no disponible | no disponible | no disponible | Hugging Face |
| microduck-sock-counter-s5 (jrubiosainz) | Política RL | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a las políticas citadas en la propia model card, de las que solo se conocen los identificadores de run y la relación de reutilización. No se dispone de parámetros, contexto ni rendimiento detallado de las alternativas.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede confirmar el uso comercial ni la redistribución del artefacto.
- El rendimiento reportado (4,781 s) procede de la réplica local del autor; no hay validación independiente en hardware físico ni en otras réplicas.
- La política depende de la interfaz exacta del microduck (61 observaciones, 14 acciones, 50 Hz); cambios en el firmware o en la definición de observaciones pueden invalidarla.
- El normalizador está embebido en el ONNX: alimentar observaciones ya normalizadas produciría un comportamiento incorrecto.
- No hay información sobre sesgos, robustez ante perturbaciones, terreno o condiciones de iluminación; en robótica, el sobreajuste a la réplica de simulación es un riesgo habitual.
- El número de descargas (34) y de likes (0) es bajo, lo que limita la evidencia de uso en producción.
- No es un modelo de lenguaje: no debe evaluarse con métricas de generación de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-c17
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- Microduck Arena / QuackPack: https://www.imundo.ch/quackpack/
- Política de referencia de rumezhak: run `01M7N0C6V63JMP4M9FM2G1` (`microduck-sock-heist-composite-v10`)
- Política de referencia de jrubiosainz: run `01M7JVJ71N7BABY0M9RMCZ` (`microduck-sock-counter-s5`)
