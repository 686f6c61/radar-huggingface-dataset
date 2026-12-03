# AlainSIA/microduck-kniebeuge

## Resumen

`AlainSIA/microduck-kniebeuge` es una política de control entrenada por refuerzo para el robot cuadrúpedo de bajo coste Microduck de Pollen Robotics. No es un modelo de lenguaje ni un modelo fundacional: es una política neuronal de fase que ejecuta una sentadilla (kniebeuge en alemán) desde una postura erguida sobre dos patas y vuelve a subir, manteniendo los pies planos y el tronco vertical. Se publica como un grafo ONNX que mapea una observación de 61 dimensiones a 14 acciones a 50 Hz, con la normalización de entradas incorporada en el propio fichero.

El modelo está pensado para ocupar el slot `ground_pick` del stack de control de Microduck, sustituyendo la política oficial de ese hueco mediante el comando `robotctl policy load`. Es una política de fase, no una habilidad invocable de forma normal, y el autor advierte explícitamente de que no es una política oficial de Pollen y de que solo se ha validado en simulación, nunca en hardware real. La relevancia es acotada pero concreta: sirve como ejemplo reproducible de cómo entrenar una tarea propia sobre el framework `microduck_rl` usando trabajos de Hugging Face con una sola GPU A10G.

El repositorio es minúsculo (0,0 GB reportados, con pesos ONNX, un manifiesto, un vídeo de previsualización y el código fuente de entrenamiento). La licencia Apache-2.0 facilita su reutilización y modificación, aunque la ausencia de pruebas en robot físico limita seriamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control por refuerzo (phase policy), exportada a ONNX |
| Parametros totales | no disponible (no se publica el recuento de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye ONNX float, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`), con `manifest.json` asociado |

Datos operativos adicionales:

| Parametro | Valor |
|---|---|
| Frecuencia de control | 50 Hz |
| Dimension de observacion | `[1, 61]` |
| Dimension de accion | `[1, 14]` |
| Periodo del reloj de fase | 4,0 s |
| Duracion del episodio | 2,8 s (termina en fase 0,7) |
| Slot objetivo | `ground_pick` |
| Entorno de entrenamiento | `Mjlab-Kniebeuge-Flat-MicroDuck` (mjlab) |
| Hardware de entrenamiento | 1× NVIDIA A10G en Hugging Face Jobs |
| Iteraciones de entrenamiento | 1500 (~65 min) |

## Arquitectura y entrenamiento

La política es una red neuronal que consume una observación de 61 valores y emite 14 acciones de posición a 50 Hz. El comando de control no es una instrucción semántica sino un reloj de fase codificado como `[cos 2πφ, sin 2πφ, 0]` en los slots de twist, con un periodo de 4,0 s. La ejecución se divide en cuatro tramos de fase: descenso (0,00–0,30), mantenimiento en el punto bajo (0,30–0,40), subida (0,40–0,675) y permanencia de pie (0,675–1,00). El episodio termina en la fase 0,7.

El entrenamiento se realizó sobre una tarea propia, `Mjlab-Kniebeuge-Flat-MicroDuck`, construida sobre el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `0daab16`), reutilizando el enfoque de fase de las tareas `ground_pick` y `roller_crouch`. La función de recompensa es propia y combina un objetivo de altura de tronco que sigue la fase, una recompensa compuesta (altura × verticalidad × pose objetivo) y penalizaciones, por ejemplo por pies no planos o por sentarse. El entrenamiento se ejecutó en Hugging Face Jobs con una NVIDIA A10G durante 1500 iteraciones (~65 minutos) tras una prueba de humo corta. El código fuente está en `training/` con comentarios en alemán: `kniebeuge_mdp.py` y `microduck_kniebeuge_env_cfg.py` van a `src/mjlab_microduck/tasks/`, y `test_kniebeuge_cfg.py` a `tests/`.

## Capacidades

- Ejecución de una sentadilla completa desde postura erguida sobre dos patas y retorno a la vertical, con los pies planos y el tronco erguido.
- Seguimiento de un reloj de fase externo con periodo fijo de 4,0 s y cuatro tramos definidos.
- Control de cuerpo completo con 14 acciones de posición a 50 Hz sobre el robot Microduck.
- Integración en el stack `robotctl` mediante carga en el slot `ground_pick`.
- Exportación ONNX autónoma con normalizador incorporado, lista para inferencia sin preprocesado adicional.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Demostración educativa de entrenamiento por refuerzo: el repositorio incluye la tarea, la recompensa y la configuración completas, lo que permite reproducir el pipeline en Hugging Face Jobs con una sola A10G y estudiar cómo se diseña una política de fase.
- Prueba de concepto en simulación: validar el comportamiento de una sentadilla en MuJoCo antes de invertir en una política oficial o en pruebas de hardware, usando el vídeo de previsualización como referencia.
- Base para transferencia a hardware: sirve como punto de partida para quien quiera adaptar la política al modelo de servos BAM XL330 y añadir robustez frente a ruido, empujones y suelo irregular, tareas que el autor deja explícitamente sin hacer.
- Sustitución del slot `ground_pick` en entornos controlados: permite experimentar con una política alternativa de ese hueco en el stack `robotctl`, siempre en suelo plano y con supervisión cercana.
- Referencia para diseño de recompensas compuestas: el esquema altura × verticalidad × pose objetivo con penalizaciones por pies no planos o por sentarse es reutilizable en otras tareas de locomoción del mismo robot.
- Benchmark interno de simulación: las métricas publicadas (altura de tronco, profundidad de sentadilla, inclinación máxima, caídas) permiten comparar futuras políticas del mismo slot con una línea base concreta.
- Docencia en robótica de bajo coste: ilustra el ciclo completo desde la definición de una tarea mjlab hasta la exportación ONNX y la carga en un robot Microduck simulado.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos únicamente en simulación (MuJoCo 3.17 en CPU sobre macOS, con servos de posición MuJoCo estándar en lugar del modelo BAM XL330 usado en entrenamiento, colisiones de cuerpo completo, suelo plano, sin ruido ni empujones, tres sentadillas consecutivas):

| Metrica | Valor |
|---|---|
| Altura de tronco de pie | 116,9 mm |
| Altura de tronco en el punto bajo | 86,7 mm |
| Profundidad de sentadilla | 30,2 mm |
| Inclinacion maxima del tronco | 1,3° |
| Caidas | 0 / 3 |
| Pies | permanecen planos (comprobacion visual) |

No se han publicado resultados de benchmarks en la informacion disponible más allá de estas métricas de simulación. No hay comparación con políticas oficiales de Pollen ni con otras políticas del mismo slot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el recuento de parámetros no se publica. Por la dimensión de entrada (61) y salida (14) y el tamaño del repositorio (0,0 GB), se trata de una red de tamaño muy reducido que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; la inferencia a 50 Hz es viable en CPU. Para reentrenamiento, el autor usó una NVIDIA A10G durante ~65 minutos con 1500 iteraciones.
- Cabe en GPU consumer: sí, con margen amplio; también en CPU para inferencia.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo) y el stack `robotctl` de Microduck mediante `robotctl policy load ground_pick AlainSIA/microduck-kniebeuge`. No se publican artefactos para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles de forma explícita; el modelo opera a 50 Hz, lo que fija un presupuesto de 20 ms por paso de control.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `AlainSIA/microduck-kniebeuge` | Política RL de fase para Microduck (slot `ground_pick`) | no disponible | no aplica (obs. de 61 dims) | 0/3 caídas en simulación, profundidad 30,2 mm | Apache-2.0 | Hugging Face, ONNX |
| Política oficial `ground_pick` de `pollen-robotics/microduck_rl` | Política RL oficial | no disponible | no aplica | no disponible en la información proporcionada | no disponible | Repositorio de Pollen Robotics |
| Tarea `roller_crouch` de `microduck_rl` | Política RL oficial (enfoque de fase similar) | no disponible | no aplica | no disponible en la información proporcionada | no disponible | Repositorio de Pollen Robotics |

No se dispone de datos comparativos de rendimiento entre estas políticas en la información proporcionada. La comparación se limita a la categoría funcional (políticas de control para el mismo robot y el mismo slot).

## Limitaciones y advertencias

- No es una política oficial de Pollen Robotics; el autor lo declara explícitamente.
- Solo se ha probado en simulación; nunca se ha ejecutado en un robot físico.
- La robustez no está evaluada: no se han probado ruido, empujones ni suelo irregular.
- Los resultados se midieron con servos de posición MuJoCo estándar, no con el modelo BAM XL330 usado durante el entrenamiento, lo que introduce una discrepancia entre entrenamiento y evaluación.
- Al ser una política de fase, no puede añadirse como habilidad normal mediante `policy add`; requiere reemplazar el slot `ground_pick`.
- El periodo de fase es fijo (4,0 s) y el episodio termina a los 2,8 s, sin adaptación dinámica a perturbaciones.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la política puede producir acciones fuera de distribución ante observaciones no vistas en entrenamiento.
- Sesgos conocidos: no disponibles; el entrenamiento se limita a suelo plano y a la morfología concreta del Microduck.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación, pero debe conservarse el aviso de licencia y no se ofrece garantía alguna.
- Para producción: no usar en hardware real sin una validación previa exhaustiva en simulación con el modelo de servos real y pruebas graduales en suelo plano con supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlainSIA/microduck-kniebeuge
- Repositorio base `microduck_rl`: https://github.com/pollen-robotics/microduck_rl
- Proyecto Microduck de Pollen Robotics: https://github.com/pollen-robotics/microduck
- Vídeo de previsualización (simulación): https://huggingface.co/AlainSIA/microduck-kniebeuge/resolve/main/media/preview.mp4
- Código fuente de entrenamiento: https://huggingface.co/AlainSIA/microduck-kniebeuge/tree/main/training
- Manifiesto del modelo: https://huggingface.co/AlainSIA/microduck-kniebeuge/blob/main/manifest.json
