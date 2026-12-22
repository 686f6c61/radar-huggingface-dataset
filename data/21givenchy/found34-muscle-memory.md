# 21givenchy/found34-muscle-memory

## Resumen

found 34 — Muscle Memory (UniBot-V1 Instinct Layer) es una pila de control robótico ligera para manipulación de mesa, desarrollada por el autor 21givenchy para el Unitree UniBot World Challenge. El sistema cubre 32 tareas de manipulación sobre el robot Unitree G1 con manos Dex1, en espacio de control articular (`joint`) y con chunks de acción de tamaño 8. Su propuesta es una "capa de instinto": engramas de fase basados en transformers en bucle (looped transformers) de muy pocos parámetros, supervisión determinista de contacto y una capa de reflejo visual en lazo cerrado.

La relevancia técnica está en que todo el stack corre en CPU: cada engrama tiene aproximadamente 0,8 millones de parámetros y el chunk de acción se resuelve en pocos milisegundos en local. El repo incluye el runtime (`BrainRouter`, cargador de fases/engramas, supervisor de agarre, servo de color), los 32 bundles de tarea, la tabla de enrutamiento lenguaje→tarea, calibraciones por tarea y una política de respaldo ("fallback muscle-memory policy") de 800k parámetros.

El modelo se publica con licencia MIT, sin datos de idiomas declarados y con el repositorio vacío en el momento de la consulta (tamaño de repo 0,0 GB, 0 descargas, 0 likes), por lo que la ficha se basa únicamente en la model card y en el material descrito en ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (4 bucles, embedding de 64) por engrama de fase; 3 engramas por tarea (`phase0_approach`, `phase1_grasp_and_lift`, `phase2_place_and_release`) |
| Parametros totales | Aproximadamente 0,8 millones por engrama; política de respaldo de 800k parámetros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; usa instrucción de lenguaje + 4 frames propioceptivos apilados + RGB `cam_left_high` de 128×128) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el enrutamiento lenguaje→tarea cubre 32 tareas con paráfrasis, sin lista de idiomas declarada) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch); artefactos JSON para manifiestos, calibración y enrutamiento |
| Espacio de control | `joint`: `action.left_arm(7)`, `action.right_arm(7)`, `action.left_gripper(1)`, `action.right_gripper(1)`, `action.pivot(7)` (ceros) |
| Chunk de acción | 8 |
| Protocolo de inferencia | Servidor de política por websocket (`metadata` → `get_action(obs)` → `reset()`) |
| Hardware objetivo | CPU única (edge-ai) |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro capas. Primero, un enrutador lenguaje→tarea que resuelve la frase de instrucción a uno de los 32 bundles de tarea. Segundo, engramas de fase: tres por tarea, cada uno un transformer en bucle con 4 iteraciones y dimensión de embedding 64, entrenados por clonación de comportamiento (behavior cloning) sobre los datasets de tareas del Unitree G1 Dex1; en los bundles reentrenados se añade codificación de parches de visión (128 px en fase 0, 96 px en fases 1 y 2). Tercero, una máquina de estados guiada por señales de cierre/medida de las pinzas que transita `PRE_CONTACT → CONTACT_VERIFIED → PLACE_AND_RELEASE`, con escalado por temporizador ciego cuando no se verifica contacto y un presupuesto de liberación tras transporte verificado. Cuarto, un servo de color en lazo cerrado para la tarea T06 ColorArrangement: detección HSV de bloques rojo/verde/amarillo sobre el mismo frame RGB, coasting de velocidad durante la oclusión de la pinza, ranuras calibradas al 25/50/75 % del espacio de trabajo, guiado acotado en espacio articular, liberación solo dentro de la tolerancia de ranura, guardas de reagarre y deriva, y confirmación explícita de subobjetivo visual.

No se detallan en la información disponible el número de tokens ni la composición del dataset de entrenamiento, ni si hubo RLHF o DPO. Sí se documenta una auditoría de supervisor sobre los registros de vuelo guardados: 10 tareas en las que el supervisor nunca vio una orden de cierre (inertes), 3 tareas con cierres pero cero agarres verificados, 6 con desajuste de escala entre anchura calibrada y medida, 9 con fases de entrenamiento divididas por percentiles (fronteras de agarre/liberación mal etiquetadas) y 13 que aún ejecutan engramas de fase 1/2 sin visión. Tras la auditoría se recalibraron las 32 tareas (`close_cmd_max` por partición 2-means de las órdenes observadas, `open_cmd`, `verified_frames=6`, `max_stall_width=4.8`, puerta de anchura desactivada a la espera de recalibración). La causa raíz del fallo previo en T06 fue un `close_cmd_max=0.5` frente a órdenes de pinza en el rango 1,15–4,75, lo que impedía que `closing` se disparase y que las fases avanzaran solo por temporizadores; también se corrigieron `gap_on` no aplicado en el detector de contacto, el techo de estancamiento (2,0 → 4,8), la escala de comandos de recuperación/aproximación (0,56 → comando de apertura de la tarea) y los `verified_frames` por tarea.

## Capacidades

- Manipulación robótica bimanual en espacio articular para el robot Unitree G1 con manos Dex1, con chunks de acción de 8 pasos.
- Enrutamiento de instrucciones en lenguaje natural a 32 tareas de mesa, con tabla de paráfrasis (`router_index.json`).
- Ejecución de fases de tarea: aproximación, agarre y elevación, colocación y liberación.
- Supervisión determinista de contacto mediante señales de comando y medida de pinza, con escalado por temporizador ciego y presupuesto de liberación verificado.
- Percepción visual limitada: codificación de parches en engramas reentrenados y detección HSV de bloques de color para T06 ColorArrangement.
- Servo visual en lazo cerrado con coasting ante oclusión, ranuras calibradas, guiado articular acotado y guardas de reagarre/deriva.
- Servidor de política compatible con la interfaz websocket oficial UniBot-V1, validado contra la plantilla incluida.
- Ejecución en CPU con latencia de milisegundos de un dígito por chunk de acción en local.
- No se declaran capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling, agentes multi-paso, audio ni modo de pensamiento.

## Casos de uso

- Competición Unitree UniBot World Challenge: el stack implementa directamente las 32 tareas de mesa del reto sobre G1 + Dex1 con el protocolo websocket oficial, de modo que puede desplegarse como política de participación sin adaptar el transporte.
- Control de manipulación en robot de borde con CPU: al residir en CPU y usar engramas de ~0,8M parámetros, permite ejecutar agarres y colocaciones en un G1 sin GPU dedicada, con latencia de milisegundos por chunk.
- Recolección y colocación de objetos por color: el servo HSV de T06 sirve para ordenar bloques rojo/verde/amarillo en ranuras calibradas, con liberación condicionada a la tolerancia de ranura y confirmación visual del subobjetivo.
- Auditoría offline de políticas de agarre: `scripts/audit_supervisor.py` reproduce todos los registros de vuelo guardados por el supervisor y permite detectar tareas inertes, agarres no verificados y desajustes de calibración antes de un despliegue en vivo.
- Calibración automática por tarea: el procedimiento de partición 2-means sobre órdenes observadas para fijar `close_cmd_max`, junto con `open_cmd` y `verified_frames`, sirve como método reproducible para ajustar el umbral de cierre en tareas nuevas.
- Detección de bloques en imágenes de cámara: `scripts/color_blocks.py` procesa un frame PNG y devuelve la detección de bloques de color, útil como componente de percepción en pipelines de manipulación.
- Monitorización y captura de episodios: las herramientas de live monitor y de captura/archivo de vídeo permiten generar filmstrips, MP4 de episodio y JSONL por paso para depurar políticas de clonación de comportamiento.
- Integración con el validador oficial: el servidor `serve_brain.py` puede comprobarse contra `example/run_client.py` del template de UniBot, lo que facilita pruebas de integración antes de enviar una submission.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son los de la tarea T06 ColorArrangement en vivo contra el evaluador real del G1 (100 puntos: rojo a la derecha 30, verde en el centro 30, amarillo a la izquierda 40):

| Ejecución | Puntuación con puerta visual | Notas |
|---|---|---|
| Pre-fix (03:01 UTC) | 0–30 / 100 | La heurística informaba 100/100; `holds=0`; fases avanzando solo por temporizadores ciegos |
| Post-fix, mejores episodios | 100 / 100 (2 ejecuciones) | Rojo a la derecha, verde en el centro y amarillo a la izquierda verificados |
| Post-fix, típico | 60 / 100 (4 ejecuciones) | Rojo y verde colocados; amarillo aún asentándose u ocluido |
| Post-fix, peor | 30 / 100 (1 ejecución) | Solo rojo a la derecha confirmado |
| Último episodio completo | 60 / 100 | Rojo correcto, verde correcto, amarillo en progreso |

## Requisitos de hardware

- Inferencia en CPU únicamente; no se requiere GPU. El autor indica ~0,8M parámetros por engrama y latencia de milisegundos de un dígito por chunk de acción en local.
- VRAM estimada: 0 GB (ejecución en CPU). No se proporcionan cifras de memoria RAM ni de huella de los 32 bundles completos.
- GPU recomendadas: no aplica; el diseño es edge-ai y CPU-resident.
- Cabe en cualquier GPU de consumo, aunque no es el objetivo de despliegue declarado.
- Opciones de despliegue: servidor websocket propio (`python -m unibot.serve_brain 8765`) compatible con la interfaz oficial UniBot-V1; dependencias declaradas: `torch`, `numpy`, `pillow`, `websockets`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: solo se declara "single-digit ms per action chunk locally"; no hay cifras de throughput ni de latencia por paso del evaluador.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas de clonación de comportamiento para manipulación robótica en robots humanoides de borde) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El repositorio aparece vacío en el momento de la consulta (tamaño de repo 0,0 GB, 0 descargas, 0 likes): no se pueden verificar los artefactos descritos en la model card.
- La auditoría del supervisor revela defectos estructurales no resueltos: 10 tareas con supervisor inerte, 3 sin agarres verificados, 6 con desajuste de escala de anchura y 9 con fronteras de fase mal etiquetadas por división de percentiles.
- 13 de las 32 tareas siguen ejecutando engramas de fase 1/2 sin visión, por lo que su percepción depende solo de propiocepción y temporizadores.
- La puerta de anchura quedó desactivada a la espera de recalibración; las ganancias de la auditoría son mecánicas de detección, no de calidad de agarre en vivo.
- El rendimiento en vivo de T06 es variable: entre 30 y 100 sobre 100 según el episodio, con 60 como caso típico.
- La percepción visual es limitada: RGB de 128×128, codificación de parches solo en bundles reentrenados y detección HSV restringida a bloques de color en T06.
- No hay información sobre sesgos, idiomas soportados, número de tokens de entrenamiento ni sobre riesgos de alucinación (el modelo no genera texto libre).
- Licencia MIT: permite uso comercial y modificación, pero no se documentan avisos adicionales sobre los datasets de terceros (Unitree G1 Dex1) ni sobre el código de `unitreerobotics/unibot_submission` incluido en `third_party/`.
- El sistema está acoplado a la interfaz y al espacio de control del Unitree G1 con Dex1; no se declara portabilidad a otros robots.
- Los resultados presentados provienen del propio autor y no de una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/21givenchy/found34-muscle-memory
- Repositorio del proyecto: https://github.com/palontologist/unibot-muscle-memory
- Plantilla oficial de submission UniBot: https://github.com/unitreerobotics/unibot_submission (referenciada en la model card como `unitreerobotics/unibot_submission`)
- Paper referenciado en los tags: arXiv:2611.21938 (sin URL completa en la información disponible)
- Informe de auditoría del supervisor: `docs/supervisor-audit-20261222.md` (ruta interna del repositorio, sin URL pública en la información disponible)
