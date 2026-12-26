# DenRakEiw/microduck-sockrates-v10-4608

## Resumen

`sockrates-v10-4608` es una política de control para el robot bípedo microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo y empaquetada en ONNX. La publica el usuario DenRakEiw como un remix de `alinalabaz/microduck-sock-heist-tape-v14` y está pensada exclusivamente para simulación: la propia model card indica que no debe usarse en un robot real. Su entrada es de 61 dimensiones, su salida consta de 14 acciones y se ejecuta a 50 Hz como política perpetua.

Se trata de una entrada de competición ("arena entry") cuyo objetivo es completar el recorrido de "sock heist" en el menor tiempo posible. La política combina cinco cintas de acción fijas, una por cada semilla oficial, seleccionadas según la pose inicial reconocida; los tiempos declarados van de 4,485 s (semilla 3) a 4,920 s (semilla 2). Si el arranque no coincide con ninguna de esas poses, el modelo recurre a una red antigua propia denominada `songkran-duck_6027`.

Es relevante ahora por su carácter de ejemplo muy específico de ingeniería neuronal orientada a robótica de simulación: no es un modelo de lenguaje ni un modelo generalista, sino un artefacto de control con pesos ONNX y un manifiesto de política. El repositorio no contiene documentación de arquitectura, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para el robot microduck; 61-D de observación, 14 acciones, 50 Hz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política perpetua sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con `manifest.json` conforme al esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

No se detalla la arquitectura de la red (capas, número de parámetros ni tipo de bloque), solo que se exporta a `policy.onnx` y que el normalizador de observaciones está integrado en ese archivo, de modo que la política consume observaciones sin procesar. La inferencia se produce a 50 Hz y el modelo se comporta como una política perpetua: genera una acción continua salvo que se le indique lo contrario.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, con una exportación desde un checkout con cambios sin confirmar. La card describe el proceso como una búsqueda y adaptación de trayectorias ("action tapes") sobre runs previos de la comunidad: la semilla 1 se toma sin cambios de `alinalabaz/microduck-sock-heist-tape-v14` (4,495 s); la semilla 5 también se hereda de `tape-v14` (4,650 s); la semilla 2 (4,920 s) introduce una primera etapa nueva derivada de `dafrost22/microduck-rosscomp-shuffle-v1` y `alinalabaz/microduck-sprint-tape-v5`, que hace que el pato se detenga unos 7 cm más adelante en la luz roja; las semillas 3 y 4 (4,485 s y 4,490 s) provienen de runs propios de "Sockrates v8" iniciados desde `rumezhak/microduck-sock-heist-composite-v20`. No se mencionan datos de entrenamiento (tokens, datos sintéticos, RLHF/DPO) ni hiperparámetros de la búsqueda.

## Capacidades

- Control locomotor de un robot bípedo microduck en simulación, con 61 dimensiones de observación y 14 acciones a 50 Hz.
- Ejecución de cinco trayectorias cerradas (una por semilla oficial), seleccionadas por reconocimiento de la pose de arranque.
- Política perpetua: mantiene la marcha hasta recibir una orden contraria.
- Recuperación ante arranques no reconocidos mediante la red antigua `songkran-duck_6027`, que camina en lugar de ejecutar una cinta.
- Carga en un robot o simulador mediante `robotctl policy load <slot> DenRakEiw/microduck-sockrates-v10-4608`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni llamada a herramientas (tool calling): es una política de control motriz.
- No se declaran capacidades multilingües ni modo de pensamiento ("thinking").

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: sirve como referencia reproducible de una política que compite contra baselines en la arena de "sock heist", con cinco semillas documentadas y tiempos medibles.
- Evaluación de técnicas de "tape search" sobre políticas previas: permite auditar cómo la combinación de trayectorias heredadas y una búsqueda propia mejora el tiempo de la semilla 2 o de las semillas 3 y 4 respecto a sus modelos base.
- Simulación rápida en bucle cerrado: al estar exportada a ONNX con el normalizador integrado, se puede ejecutar sin dependencias pesadas dentro de un entorno de simulación a 50 Hz.
- Desarrollo de esquemas de manifiesto para políticas microduck: el `manifest.json` sigue el esquema 2 del repositorio del daemon y sirve de ejemplo para implementar cargadores de slots.
- Comparación de métodos de inicio (deep-crouch frente a sprint de 2 m): la card documenta explícitamente el ajuste de la pose inicial y su efecto sobre el punto de frenado, útil como caso de estudio en control de marcha.
- Pruebas de robustez del daemon de microduck: verificar la carga de políticas, el reconocimiento de poses iniciales y el fallback a una red previa cuando el arranque no coincide.
- Docencia en robótica bípeda: ejemplo compacto de contrato observación/acción (61/14 a 50 Hz) y de empaquetado de una política de RL en un archivo ONNX.

## Benchmarks y rendimiento

La card no publica métricas ni tablas de benchmarks, solo los tiempos declarados de cada semilla oficial, que se recogen a continuación como datos de referencia del propio autor:

| Semilla | Tiempo declarado | Origen |
|---|---|---|
| 1 | 4,495 s | Tomada sin cambios de `alinalabaz/microduck-sock-heist-tape-v14` |
| 2 | 4,920 s | Nueva aquí: primera etapa adaptada de `dafrost22/microduck-rosscomp-shuffle-v1` y `alinalabaz/microduck-sprint-tape-v5` |
| 3 | 4,485 s | Run propio de "Sockrates v8" iniciado en `rumezhak/microduck-sock-heist-composite-v20` |
| 4 | 4,490 s | Run propio de "Sockrates v8" iniciado en `rumezhak/microduck-sock-heist-composite-v20` |
| 5 | 4,650 s | Tomado de `tape-v14` (mejora `tape-v13` del autor sobre su propio run de "Sockrates v5") |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio figura como 0,0 GB y no se indican parámetros; una política de 61 entradas y 14 salidas a 50 Hz es compatible con ejecución en CPU, pero ningún dato de tamaño lo confirma en la información disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución mediante el demonio de microduck con el comando `sudo robotctl policy load <slot> DenRakEiw/microduck-sockrates-v10-4608`; pesos en `policy.onnx` con normalizador incluido y manifiesto `manifest.json` (esquema 2). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: la política está diseñada para funcionar a 50 Hz en bucle cerrado; no se publican mediciones de latencia ni de rendimiento.

## Comparativa con modelos similares

| Modelo | Relación | Tiempo declarado | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-sockrates-v10-4608` | Esta ficha | 4,485 s a 4,920 s según semilla | no disponible | ONNX | Hugging Face |
| `alinalabaz/microduck-sock-heist-tape-v14` | Modelo base (finetune); su semilla 1 marca 4,495 s y su semilla 5 marca 4,650 s | 4,495 s y 4,650 s en las semillas citadas | no disponible | no disponible | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v20` | Origen de las semillas 3 y 4 | no disponible en la información proporcionada | no disponible | no disponible | Hugging Face |
| `dafrost22/microduck-rosscomp-shuffle-v1` | Origen de la pose de arranque de la semilla 2 | no disponible en la información proporcionada | no disponible | no disponible | Hugging Face |
| `alinalabaz/microduck-sprint-tape-v5` | Origen de la entrada de sprint de 2 m usada en la semilla 2 | no disponible en la información proporcionada | no disponible | no disponible | Hugging Face |

Los demás modelos citados en la card (`alinalabaz/microduck-sock-heist-tape-v11`, `tape-v12`, `tape-v13`, `rumezhak/microduck-sock-heist-composite-v18` y `composite-v19`, `jrubiosainz/sock-heist-tide-fe6ff63f` y `jrubiosainz/sock-heist-tide2-815928ba`) son ascendientes declarados de las trayectorias, sin datos de rendimiento comparables en la información disponible.

## Limitaciones y advertencias

- La model card indica explícitamente que la política es "simulation only, not for a real robot": no está validada para ejecución física.
- Licencia no disponible: no se especifican términos de uso, redistribución ni uso comercial; debe consultarse con el autor antes de reutilizarla.
- La política solo reproduce trayectorias cerradas vinculadas a poses de arranque concretas; fuera de esas poses iniciales depende de una red anterior (`songkran-duck_6027`), con comportamiento distinto al declarado.
- No se documenta la arquitectura ni el número de parámetros, lo que impide estimar coste computacional o riesgos de sobreajuste a la simulación.
- El entrenamiento se exportó desde un checkout con cambios sin confirmar: puede haber diferencias entre el código del repositorio en el commit `6c0b5d452` y la política final.
- Los tiempos declarados proceden del propio autor y no están verificados por benchmarks independientes; la selección de la cinta se basa en reconocimiento de la pose inicial, con posible ambigüedad entre arranques parecidos.
- El modelo depende de múltiples contribuciones de terceros cuyos autores pueden objetar el uso (la card abre discusión para ello); los derechos de las trayectorias heredadas no están especificados.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas no aplican a una política de control motriz y no se documentan de otra forma.
- El repositorio aparece sin descargas ni likes y con tamaño de 0,0 GB en el momento de la consulta; puede tratarse de una publicación muy reciente o incompleta.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/DenRakEiw/microduck-sockrates-v10-4608
- Modelo base: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v14
- Repositorio de microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- Modelos ascendientes citados: https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1, https://huggingface.co/rumezhak/microduck-sock-heist-composite-v20, https://huggingface.co/alinalabaz/microduck-sprint-tape-v5, https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v11
- Paper, blog y demo: no disponibles en la información proporcionada.
