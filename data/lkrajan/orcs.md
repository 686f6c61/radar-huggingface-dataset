# lkrajan/orcs

## Resumen

ORCS (Oracle Robot Control Synthesis) es una familia de políticas de control para robots humanoides entrenadas mediante aprendizaje por refuerzo. El repositorio `lkrajan/orcs` de Hugging Face publica los checkpoints validados por comportamiento de la versión v0.1.2 del proyecto ORCS, desarrollado por el autor `lkrajan` sobre el código abierto del repositorio GitHub `lok-i/orcs`. No se trata de un modelo de lenguaje, sino de políticas actor-crítico entrenadas con PPO en el simulador MuJoCo mediante la librería RSL-RL, destinadas a tareas de locomoción y manipulación corporal (dodge, escalada, cruce de ventanas, patada de bicicleta).

La release incluye seis checkpoints: cinco políticas `-AdaptSonic` construidas sobre los pesos del modelo base SONIC, y una política `Orcs-BicycleKick-AdaptSuperMimic` con un LoRA de rango 16 sobre la base congelada SuperMimic. Cada fichero `.pt` contiene el checkpoint completo de RSL-RL (actor, crítico, estado del optimizador, iteración y metadatos), aunque la inferencia solo carga el actor. No se distribuyen exportaciones ONNX en esta versión.

El interés actual reside en que ORCS publica políticas de control humanoide con procedencia trazable (ficheros `provenance.json`, checksums SHA-256 y revisiones inmutables) y con licencia NVIDIA Open Model License para los checkpoints que incorporan SONIC. El tamaño del repositorio es de 0,4 GB y la licencia global es `nvidia-open-model-license`, con la excepción del checkpoint BicycleKick, sujeto además a la licencia del dataset BONES-SEED.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico para RL (PPO) sobre modelo base SONIC o SuperMimic; LoRA de rango 16 en los casos EgoHTR y BicycleKick |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control robótico, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints `.pt` de PyTorch; sin GGUF ni ONNX en la release) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | NVIDIA Open Model License (checkpoints `-AdaptSonic`); BicycleKick sujeto además a BONES Motion Capture Dataset License Agreement; código ORCS bajo BSD-3-Clause |
| Formato de pesos | `.pt` (checkpoint completo de RSL-RL: actor, crítico, optimizador, iteración y metadatos) |

## Arquitectura y entrenamiento

Las políticas se entrenan con PPO usando RSL-RL sobre el simulador MuJoCo. Los checkpoints `-AdaptSonic` incorporan pesos del modelo base SONIC y se adaptan a tareas concretas: `Orcs-Dodge-AdaptSonic` (7.500 iteraciones, sin dataset de movimiento externo), `Orcs-PerLoco-Grail-AdaptSonic` (14.999 iteraciones), `Orcs-PerLoco-OmRe-AdaptSonic` (10.500 iteraciones), `Orcs-PerLoco-EgoHtr-AdaptSonic` (9.999 iteraciones) y `Orcs-Uolm-AdaptSonic` (19.999 iteraciones). Las tareas PerLoco y UOLM requieren sus datasets y assets correspondientes de movimiento, terreno u objetos.

El checkpoint `Orcs-BicycleKick-AdaptSuperMimic` es una política LoRA de rango 16 sobre la base congelada SuperMimic, entrenada con 1.500 actualizaciones PPO y sin pesos SONIC. La política EgoHTR se entrenó con 10.000 actualizaciones PPO, con un annealing de fase inicial que termina en la actualización 7.000, y cubre ascenso rocoso con apoyo de manos y cruce de ventanas. Los datos de referencia de EgoHTR provienen de *EgoHTR: Egocentric 4D Demonstrations of Human Terrain Traversal* (Alex Brandes y coautores, ETH Zurich, 2026), con datos procesados bajo CC-BY-4.0. El checkpoint BicycleKick requiere que el usuario construya su propia referencia a partir de una copia de BONES-SEED; el movimiento no se distribuye.

## Capacidades

- Control de locomoción humanoide en simulación MuJoCo: políticas de caminar y desplazarse sobre terrenos definidos por los datasets de cada tarea.
- Tarea de esquiva (`Dodge`): política entrenada sin dataset de movimiento externo, 7.500 iteraciones.
- Escalada y cruce de ventanas (`EgoHTR 03 + 05`): ascenso rocoso con apoyo de manos y cruce de ventanas mediante una única política LoRA de rango 16.
- Tareas PerLoco (`Grail`, `OmRe`, `EgoHtr`) y UOLM: control sobre terrenos, movimientos u objetos según los datasets correspondientes.
- Patada de bicicleta (`BicycleKick`): imitación de movimiento sobre la base SuperMimic, con referencia construida por el usuario.
- Reproducción determinista: checkpoints completos con iteración y metadatos, verificados por SHA-256 y revisiones fijadas.
- No soporta tool calling, agentes, generación de texto, visión ni capacidades multilingües: es un modelo de control motor, no un modelo de lenguaje.

## Casos de uso

- Investigación en control humanoide: reproducir los resultados de las políticas publicadas en MuJoCo con RSL-RL, usando los checkpoints validados y los scripts de `play` del repositorio ORCS para comparar iteraciones y configuraciones.
- Evaluación de técnicas de adaptación: comparar el rendimiento de políticas `-AdaptSonic` frente a la adaptación LoRA de rango 16 de EgoHTR y BicycleKick, midiendo el coste de adaptación (1.500-10.000 actualizaciones PPO) frente al ajuste completo.
- Estudio de transferencia de movimiento: emplear la política BicycleKick con referencias propias construidas desde BONES-SEED para analizar cómo la calidad de la referencia afecta a la imitación sobre una base congelada.
- Docencia y demostraciones: ejecutar `play Orcs-Dodge-AdaptSonic --agent release --viewer native` para mostrar control humanoide en tiempo real sin necesidad de acceso a W&B ni de datasets externos.
- Benchmarking de simulación: usar los checkpoints como línea base reproducible (checksums y revisiones fijadas) en comparativas de algoritmos de RL para robótica.
- Validación previa a hardware: probar las políticas en simulación antes de cualquier despliegue físico, tal como exige la model card, para tareas de esquiva o escalada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el número de iteraciones de entrenamiento por checkpoint y no incluye métricas de recompensa, éxito de tarea ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,4 GB y los checkpoints son ficheros `.pt` de RSL-RL, pero no se especifica el tamaño de los tensores del actor.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; al ser políticas de control de tamaño reducido es plausible que quepan en GPU de consumo, pero no hay dato oficial.
- Opciones de despliegue: ORCS con RSL-RL sobre MuJoCo; visores `native` y `viser`; no se incluyen exportaciones ONNX en esta release.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de control humanoide con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Son modelos de control robótico de propósito especial: la model card exige validarlos en simulación antes de cualquier uso sobre hardware físico.
- El alcance demostrado de EgoHTR se limita a dos escenarios revisados; el rendimiento en terrenos no revisados o en hardware físico no está establecido.
- Las tareas PerLoco y UOLM requieren datasets y assets externos (movimiento, terreno, objetos); sin ellos las políticas no son reproducibles.
- BicycleKick requiere que el usuario construya la referencia desde su propia copia de BONES-SEED; el movimiento no se distribuye.
- Licencia: los checkpoints `-AdaptSonic` se rigen por la NVIDIA Open Model License; BicycleKick está además sujeto a la BONES Motion Capture Dataset License Agreement, cuyas condiciones sobre modelos entrenados aplican al checkpoint. El código ORCS es BSD-3-Clause, pero los modelos, datasets y assets externos conservan sus propios términos.
- No se distribuyen exportaciones ONNX, lo que limita el despliegue en runtimes que no sean RSL-RL/PyTorch.
- No hay datos publicados de sesgos, alucinación ni rendimiento multilingüe porque no es un modelo de lenguaje; esas categorías no aplican.

## Enlaces

- Hugging Face: https://huggingface.co/lkrajan/orcs
- Repositorio ORCS: https://github.com/lok-i/orcs
- Paper EgoHTR: https://arxiv.org/abs/2607.13472
- Dataset EgoHTR: https://huggingface.co/datasets/leggedrobotics/egohtr
- Discusión de movimientos retargeted (PR #14): https://huggingface.co/datasets/l-k-r/retargeted_motions/discussions/14
- Assets (PR #58): https://github.com/drcl-deploy/assets/pull/58
- Licencia NVIDIA Open Model License: https://huggingface.co/lkrajan/orcs/blob/v0.1.0/LICENSES/NVIDIA-OPEN-MODEL-LICENSE.txt
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Bones Studio: https://bones.studio/
