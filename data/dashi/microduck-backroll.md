# dashi/microduck-backroll

## Resumen

`dashi/microduck-backroll` es una política de control por refuerzo (reinforcement learning) entrenada para el robot bípedo de bajo coste microduck de Pollen Robotics. El modelo implementa una habilidad episódica concreta: una voltereta hacia atrás completa sobre la espalda que termina con el robot de pie sobre ambos pies, con una duración de 2,5 segundos a 50 Hz. No es un modelo de lenguaje, sino una política de robótica exportada en ONNX y empaquetada bajo el formato de manifiesto de políticas del daemon `microduck`.

La política consume observaciones de 65 dimensiones (incluyendo el ángulo de la boca como última columna) y produce 15 acciones. El normalizador de observaciones está embebido en `policy.onnx`, por lo que se alimenta con observaciones en bruto. Se entrenó con el simulador MuJoCo y el pipeline BAM M6 del repositorio `pollen-robotics/microduck_rl`, y se evaluó en simulador con resultados de 20/20 ensayos superados en tres configuraciones distintas (engranajes metálicos, engranajes plásticos y desplazamiento del centro de masas de 15 mm).

El modelo es relevante como ejemplo de política robótica reproducible y de bajo coste computacional: el repositorio ocupa 0,0 GB, se despliega en el robot vía `robotctl` y demuestra una metodología de entrenamiento y evaluación documentada con métricas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal no especificada en detalle) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política episódica de 2,5 s a 50 Hz) |
| Tipos de cuantizacion | no disponible (exportado en ONNX; el normalizador está embebido) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

Se trata de una política de control episódica para el robot microduck, con espacio de observación de 65 dimensiones y espacio de acción de 15 dimensiones, ejecutada a 50 Hz. El modelo está exportado a ONNX con el normalizador de observaciones integrado, de modo que la política recibe observaciones sin procesar. El paquete incluye `manifest.json` conforme al schema 2 del manifiesto de políticas del daemon microduck.

El entrenamiento se realizó con el pipeline de reinforcement learning de `pollen-robotics/microduck_rl`, en la rama `backroll`, commit `5b46fc9f0`, con la tarea `Mjlab-BackRoll-Flat-MicroDuck` y el checkpoint 1999. El entorno de simulación es MuJoCo en CPU con la configuración BAM M6 (`scene.xml`, `kp_fw=200`, retardo de comando de 3-6 pasos, boca en reposo del daemon a -5 grados, `mouth_owner=policy`). El bundle de entrenamiento está disponible en `hf://dashi/microduck-training/bundles/microduck_backroll/local-0b4f9c9525_1999`. No se detalla en la información disponible el algoritmo de RL empleado, el número de tokens o episodios de entrenamiento, ni la composición del dataset de demostraciones (si la hubiera).

## Capacidades

- Ejecución de una habilidad episódica concreta: voltereta hacia atrás sobre la espalda con aterrizaje de pie sobre ambos pies.
- Duración fija de 2,5 segundos a 50 Hz, con retorno automático a una pose de pie al finalizar.
- Control de la boca del robot como parte del espacio de observación (última columna, ángulo en radianes desde HOME, rango de -0,087 cerrada a 0,524 abierta).
- Robustez ante variaciones de hardware: evaluada con engranajes metálicos, engranajes plásticos y desplazamiento del centro de masas de 15 mm.
- Integración directa con el daemon `robotctl` mediante el comando `robotctl policy add backroll dashi/microduck-backroll`.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Demostración de acrobacias en robots bípedos de bajo coste: la política permite que el microduck ejecute una voltereta hacia atrás completa y se levante solo, útil para exhibiciones, vídeos de producto y validación de hardware.
- Investigación en reinforcement learning para robótica: el modelo sirve como referencia reproducible, con tarea, commit, checkpoint y bundle de entrenamiento documentados, para comparar algoritmos o afinar hiperparámetros en `microduck_rl`.
- Validación de robustez de hardware: las evaluaciones con engranajes metálicos, plásticos y desplazamiento del centro de masas permiten comprobar si una unidad física concreta tolera la política antes de desplegarla.
- Pruebas de estrés mecánico: la voltereta implica aceleraciones pico de hasta 19,8 m/s² en el eje z, lo que permite evaluar la resistencia de articulaciones, engranajes y estructura bajo cargas repetidas.
- Integración en pipelines de control con `robotctl`: la política se añade al daemon y se invoca como comando (`robotctl robot do backroll`), lo que facilita incluirla en secuencias de comportamiento o en pruebas automatizadas de robots.
- Benchmark de simulación a realidad: al estar evaluada en MuJoCo con retardos de comando de 3-6 pasos y condiciones de boca específicas, sirve como caso de estudio para medir la brecha sim-to-real en robots de bajo coste.

## Benchmarks y rendimiento

| Evaluación | Resultados |
|---|---|
| `metal_gears_20_trials` | 20/20 superados; giro medio 360,2 grados; de pie a los 0,80 s; deriva lateral 0,011 m; pico \|a_z\| 16,9 m/s² |
| `plastic_gears_20_trials` | 20/20 superados; giro medio 360,0 grados; de pie a los 0,82 s; deriva lateral 0,010 m; pico \|a_z\| 19,8 m/s² |
| `metal_gears_com_shift_15mm_20_trials` | 20/20 superados; giro medio 359,1 grados; de pie a los 0,81 s; deriva lateral 0,021 m; pico \|a_z\| 19,1 m/s² |

Todas las evaluaciones se realizaron en simulador (CPU MuJoCo + BAM M6). No se han publicado resultados de benchmarks en hardware físico en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política se ejecuta en ONNX, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se requiere GPU; la evaluación se realizó en CPU con MuJoCo.
- Cabe en cualquier equipo capaz de ejecutar el daemon `robotctl` y una inferencia ONNX ligera; también en el propio robot o en un equipo de control cercano.
- Opciones de despliegue: daemon `robotctl` (`sudo robotctl policy add backroll dashi/microduck-backroll` y `robotctl robot do backroll`); inferencia ONNX con cualquier runtime compatible (no se especifica cuál en la información disponible).
- Latencia y throughput estimados: no disponibles; la política está diseñada para ejecutarse a 50 Hz (periodo de 20 ms) durante 2,5 segundos por episodio.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No obstante, dentro del ecosistema microduck existirían otras políticas de habilidades (por ejemplo, otras tareas del repositorio `pollen-robotics/microduck_rl`), pero no se han proporcionado datos de ellas para establecer una comparativa cuantitativa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dashi/microduck-backroll | no disponible | no aplica (episódica, 2,5 s) | 20/20 en tres configuraciones de simulador | no disponible | Hugging Face |
| Alternativas microduck | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; no se puede asumir uso comercial sin consultar al autor.
- El modelo está entrenado y evaluado únicamente en simulador (MuJoCo + BAM M6); no hay resultados publicados en hardware físico, por lo que la brecha sim-to-real es desconocida.
- La política es episódica y específica para una sola habilidad (voltereta hacia atrás); no es un controlador generalista ni reutilizable para otras tareas sin reentrenamiento.
- Depende de condiciones de entorno muy concretas: retardos de comando de 3-6 pasos, boca en reposo a -5 grados y `mouth_owner=policy`; desviaciones en estas condiciones podrían degradar el rendimiento.
- No hay información sobre sesgos, alucinación ni comportamiento ante fallos fuera de las condiciones evaluadas (por ejemplo, superficies no planas o perturbaciones externas).
- El tamaño del repositorio (0,0 GB) y el reducido número de descargas (23) sugieren un proyecto incipiente; no hay garantía de mantenimiento ni soporte.
- No se especifica el algoritmo de entrenamiento ni el número de episodios, lo que dificulta reproducir el entrenamiento con garantías.

## Enlaces

- Hugging Face: https://huggingface.co/dashi/microduck-backroll
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: https://github.com/pollen-robotics/microduck_rl
- Bundle de entrenamiento: hf://dashi/microduck-training/bundles/microduck_backroll/local-0b4f9c9525_1999
