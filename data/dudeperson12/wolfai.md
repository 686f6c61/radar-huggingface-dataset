# DudePerson12/WolfAI

## Resumen

WolfAI es un agente de aprendizaje por refuerzo e imitación desarrollado por DudePerson12 para jugar al primer nivel (E1M1) de Wolfenstein 3D de forma autónoma. No es un modelo de lenguaje: se trata de una red convolucional recurrente (CNN-GRU) de 1.433.429 parámetros entrenada desde inicialización aleatoria, que recibe únicamente fotogramas RGB de 96×96 del juego, su acción anterior y su estado recurrente, sin acceso al mapa ni a información oculta.

El modelo resuelve un problema acotado y verificable: completar el nivel E1M1 original con política autónoma en distintas dificultades. Según la model card, en evaluación held-out en CPU con dificultad fácil completa 15 de 36 intentos con un mejor tiempo de 42,46 s, y en dificultad normal 1 de 24 intentos con 46,57 s. El autor es explícito al señalar que no hay reclamación de resultados a nivel mundial ni de generalización a mapas no vistos.

Su relevancia es la de un artefacto de investigación reproducible y de tamaño reducido: incluye pesos completos en Safetensors (no adaptadores), exportación de fichero único de 2.872.050 bytes, curvas de pérdida, log de entrenamiento y procedencia de datos. La licencia GPL-2.0 y la dependencia de ficheros WL1 legales del juego original condicionan su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + GRU (red convolucional recurrente) |
| Parametros totales | 1.433.429 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: fotogramas 96×96 RGB + accion previa + estado recurrente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-2.0 |
| Formato de pesos | safetensors (sharded, con `model.safetensors.index.json`) y exportacion de fichero unico de 2.872.050 bytes |

## Arquitectura y entrenamiento

La política es una CNN-GRU entrenada desde inicialización aleatoria. La entrada del actor se limita a fotogramas RGB de 96×96, la acción previa y el estado recurrente; no hay acceso al mapa, reproducción de entradas guionizadas ni manipulación del tiempo durante la evaluación de la política. El bundle incluye un puente determinista de inicialización que corrige la dependencia del reloj de pared en el reset del actor (la submission original de Kaggle no estaba parcheada).

El entrenamiento combinó imitación y rollouts con corrección del profesor: un profesor guionizado sobre el motor original generó 50.245 transiciones en 64 episodios, tras lo cual se exploraron seis rondas de rollouts del modelo con corrección del profesor. El checkpoint seleccionado es la ronda 2 (última), tras 7.206 actualizaciones del optimizador y 2.038.154 presentaciones de transiciones de entrenamiento (incluyendo repeticiones), con una puntuación de 13/20 en el panel de selección. No se ejecutó PPO. La sesión completa de Kaggle registró 35m49s en una asignación de dos T4, con una sola T4 para el modelo; las etapas de entrenamiento sumaron 14m17s, de los cuales 6m32s corresponden a las etapas que llevaron a los pesos seleccionados.

## Capacidades

- Control autónomo del agente en el nivel E1M1 de Wolfenstein 3D a partir de píxeles.
- Percepción visual directa: procesa fotogramas RGB de 96×96 sin estado del motor ni mapa.
- Memoria recurrente: mantiene estado GRU entre pasos para integrar información temporal.
- Acciones deterministas con temperatura 0 y modo greedy para evaluación.
- Ejecución de benchmark por lotes con semillas y límite de pasos configurables (por ejemplo, 36 ejecuciones, 12 workers, semilla 220, límite 1.600 pasos).
- Reproducción de partidas grabadas (`wolfai replay`).
- Modo espectador con pausa (espacio) y ajuste de velocidad (+/-) en WSLg.
- Regeneración de datos de entrenamiento mediante el profesor (`python -m wolfai.teacher`).
- No soporta tool calling, function calling, agentes multi-paso genéricos, multilingüismo ni modalidades de audio o texto.

## Casos de uso

- Investigación en aprendizaje por imitación: usar el profesor guionizado y las 50.245 transiciones para reproducir el pipeline de imitación más corrección y comparar variantes de entrenamiento.
- Evaluación reproducible de agentes en entornos retro: el comando `wolfai benchmark` permite lanzar paneles con semillas fijas y límite de pasos, útil para comparar checkpoints de forma controlada.
- Estudio de generalización y sobreajuste: analizar la brecha entre el panel de selección (13/20) y los resultados held-out (15/36 en fácil, 1/24 en normal) para documentar fallos de generalización en un mapa único.
- Docencia en RL visual: el tamaño reducido (1,4 M de parámetros) y la entrada de 96×96 permiten ejecutar experimentos en CPU y explicar CNN-GRU, estado recurrente y evaluación con semillas.
- Reproducción de partidas y depuración de políticas: el comando `wolfai replay` con el fichero `normal-replay.json` permite inspeccionar paso a paso una ejecución registrada de 3.260 tics de juego.
- Desarrollo de entornos puente deterministas: el parche del puente que fija la inicialización del actor en el reset sirve como referencia para eliminar no determinismo dependiente del reloj en entornos de RL.
- Análisis de eficiencia energética y de cómputo: con 14m17s de entrenamiento en una T4, es un caso práctico para medir coste de entrenamiento frente a rendimiento en tareas acotadas.

## Benchmarks y rendimiento

| Evaluacion (E1M1 original) | Limpiezas autonomas | Mejor tiempo | Tiempo mediano en exitos |
|---|---:|---:|---:|
| Held-out CPU, facil, semillas 220–255 | 15/36 | 42,46 s | 47,26 s |
| Held-out CPU, normal, semillas 220–243 | 1/24 | 46,57 s | 46,57 s |
| Kaggle mixed-seed, facil | 29/100 | 42,06 s | 46,06 s |
| Kaggle normal, IDs de semilla solapados | 3/24 | 45,66 s | 48,57 s |

Las pruebas held-out en CPU usaron acciones greedy, un límite de 1.600 pasos por intento y el puente de inicialización determinista del bundle. Los paneles de Kaggle comparten IDs de semilla potencialmente usados en entrenamiento y no son holdouts limpios. Todas las evaluaciones usan el mismo mapa original, no mapas no vistos. El récord humano de 16 s en E1M1 con ECWolf se cita solo como contexto: dificultad, cronometraje y port no son comparables. La ejecución normal registrada (semilla 242) se reprodujo exactamente en 3.260 tics de juego en el puente parcheado.

## Requisitos de hardware

- Inferencia en CPU: el modelo es viable en CPU; la model card indica que se puede instalar una build de PyTorch para CPU si no se desean dependencias de GPU.
- Entrenamiento de referencia: una única NVIDIA T4 para el modelo, dentro de una asignación de dos T4 en Kaggle; las etapas de entrenamiento sumaron 14m17s.
- VRAM estimada: no disponible de forma explícita; con 1,4 M de parámetros y pesos en safetensors, la huella es del orden de megabytes, muy por debajo de cualquier GPU consumer.
- GPU consumer: cabe en cualquier GPU consumer moderna; no se especifican modelos concretos recomendados.
- Despliegue: paquete Python instalable con `pip install -e '.[spectator]'`, compilación con `bash scripts/build.sh` y ejecución mediante la CLI `wolfai` (comandos `play`, `benchmark`, `replay`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el benchmark usa 12 workers y un límite de 1.600 pasos por intento, pero no se publican cifras de pasos por segundo.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card no compara con otros agentes de Wolfenstein 3D ni con políticas de RL para entornos retro, y no se dispone de métricas de terceros para establecer una comparación rigurosa de parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en el nivel E1M1 original; no hay evidencia de generalización a mapas no vistos ni a otros episodios.
- Rendimiento muy dependiente de la dificultad: 15/36 en fácil frente a 1/24 en normal en los paneles held-out en CPU.
- Los paneles de Kaggle no son holdouts limpios porque comparten IDs de semilla potencialmente usados en entrenamiento; no deben interpretarse como medida de generalización.
- El autor descarta explícitamente cualquier reclamación de récord mundial o de resultados continuos en el Episodio 1; la comparación con el récord humano de 16 s no está emparejada en dificultad, cronometraje ni port.
- Requiere ficheros WL1 legales de Wolfenstein 3D v1.4 no incluidos en el repositorio; no se redistribuyen activos del juego ni datasets de gameplay de terceros.
- Dependencia de un parche del puente para fijar la inicialización del actor en el reset; la submission original de Kaggle no estaba parcheada, lo que puede afectar a la reproducibilidad de resultados previos.
- Licencia GPL-2.0: cualquier distribución de obras derivadas debe cumplir sus términos; conviene revisar obligaciones de copyleft antes de uso comercial.
- Sin datos publicados sobre sesgos, tasas de alucinación (no aplica a un agente de control) ni comportamiento fuera del dominio del juego.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes multi-paso genéricos ni capacidades multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DudePerson12/WolfAI
- Récord humano de referencia en E1M1 (ECWolf, speedrun.com): https://www.speedrun.com/wolf3d/runs/ydxj770z
- Curvas de pérdida incluidas en el repo: `loss.svg`
- Log de entrenamiento incluido en el repo: `training.log`
- Procedencia de datos incluida en el repo: `DATASETS.md`
- Script de Kaggle y ajustes: directorio `kaggle/` del repositorio
