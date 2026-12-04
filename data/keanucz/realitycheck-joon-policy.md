# keanucz/realitycheck-joon-policy

## Resumen

`realitycheck-joon-policy` es un conjunto de pesos de política robótica publicado por el usuario `keanucz` (equipo "robot go brrrr") para el hackathon Reality Check celebrado en Londres los días 28 y 29 de noviembre de 2026. No se trata de un modelo de lenguaje ni de un modelo fundacional descargado: son checkpoints entrenados localmente para tareas concretas de manipulación robótica (colocar una arandela sobre un perno vertical, introducir una tuerca en su alojamiento, ensamblar arandela y perno, y dejar un perno en posición vertical). El repositorio no contiene ningún checkpoint de modelo fundacional, sino pesos específicos por tarea junto con modelos auxiliares de percepción.

El paquete combina varios especialistas guiados por cámara (`act.pt`, `ring_act.pt`, `wrist.pt`, `m30_pose.pt`, `m36_pose.pt`) con artefactos de calibración y geometría (`size.npz`, `landmarks.npz`, `stack_pose.npz`, `stack_goal.npz`, `face_scan.npz`, `inference.json`) y dos modelos de percepción entrenados por otros miembros del equipo: un detector de piezas de 14 clases (`rc_v1/part_seg.pt`) y un modelo de keypoints de utillaje (`rc_v1/fixture_pose.pt`).

La relevancia es acotada: se publica exclusivamente para su evaluación en el citado hackathon y no constituye un artefacto pensado para uso general. El repositorio ocupa 0.0 GB según Hugging Face, no registra descargas ni likes, y la información técnica disponible en la model card es mínima. Todos los pesos se entrenaron sobre renders de simulador del paquete de concursantes facilitado por los organizadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (políticas de robótica por tarea; se desconoce la familia concreta de cada checkpoint) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de política robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other |
| Formato de pesos | checkpoints PyTorch (`.pt`) y arrays NumPy (`.npz`); configuración en `inference.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de ninguno de los checkpoints. Por la nomenclatura (`act.pt`, `ring_act.pt`) es plausible que al menos parte de las políticas sigan el esquema ACT (Action Chunking with Transformers), habitual en manipulación robótica, pero el autor no lo confirma y no debe asumirse. Los ficheros `m30_pose.pt` y `m36_pose.pt` parecen modelos de estimación de pose, y `wrist.pt` un especialista asociado a la cámara de muñeca. El detector `rc_v1/part_seg.pt` cubre 14 clases de piezas y `rc_v1/fixture_pose.pt` estima keypoints del utillaje.

El entrenamiento se realizó sobre renders de simulador procedentes del paquete de concursantes de los organizadores. No se especifican número de episodios, tokens, composición del dataset, ni si hubo ajuste por refuerzo o preferencias. Tampoco se documenta ninguna innovación técnica (decodificación especulativa, atención lineal, etc.). Los pesos se corresponden con la rama `joon-3939e2d` del repositorio GitHub del equipo.

## Capacidades

- Manipulación robótica de precisión en cuatro tareas de ensamblaje: arandela sobre perno vertical, tuerca en alojamiento, secuencia arandela-perno y perno en posición vertical.
- Políticas guiadas por cámara (visión integrada en el bucle de control, según la descripción "camera-guided specialists").
- Detección de piezas en 14 clases mediante `rc_v1/part_seg.pt`.
- Estimación de pose de utillaje mediante keypoints con `rc_v1/fixture_pose.pt`.
- Estimación de pose adicional a partir de los checkpoints `m30_pose.pt` y `m36_pose.pt`.
- Calibración y geometría de escena mediante los ficheros `.npz` (tamaños, landmarks, poses de apilado, objetivo de apilado, escaneo de cara).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso genérico, capacidades multilingües ni modos de pensamiento.

## Casos de uso

- Evaluación en el hackathon Reality Check: los pesos se publican para que los jueces reproduzcan y puntúen las políticas del equipo en las tareas de ensamblaje definidas por la organización.
- Reproducción de resultados del equipo: con la rama `joon-3939e2d` del repositorio y los ficheros `inference.json` y `.npz` se puede reconstruir el pipeline de inferencia empleado en la competición.
- Investigación en manipulación de precisión simulada: las políticas de inserción de arandela y tuerca sirven como referencia para estudiar ensamblaje fino en entornos renderizados.
- Segmentación de piezas en pipelines de percepción robótica: `rc_v1/part_seg.pt` puede reutilizarse como detector de 14 clases en configuraciones de picking con piezas similares.
- Estimación de pose de utillaje: `rc_v1/fixture_pose.pt` es útil para tareas de localización de fijaciones en una celda de trabajo.
- Estudio comparativo de especialistas frente a políticas generalistas: al no incluir ningún checkpoint fundacional, el paquete permite analizar el rendimiento de políticas entrenadas por tarea en dominios simulados.
- Base para transferencia sim-to-real experimental: los pesos entrenados sobre renders pueden servir de punto de partida para ajuste fino con datos reales, aunque no hay evidencia publicada de que funcione.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB, lo que sugiere checkpoints pequeños, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible. Por el tamaño aparente, es probable que quepan en GPU de consumo, pero el autor no lo especifica.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: el autor remite al repositorio GitHub `keanucz/realitycheck-policy` (rama `joon-3939e2d`) y al fichero `inference.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| realitycheck-joon-policy | Políticas robóticas por tarea + percepción | no disponible | no aplica | other | Hugging Face (repo de 0.0 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Artefacto específico de hackathon: los pesos se publican únicamente para su evaluación en el Reality Check (Londres, 28-29 de noviembre de 2026) y no están pensados para uso general.
- Sin modelo fundacional: el paquete no incluye ningún checkpoint base descargable, por lo que no puede emplearse como modelo de propósito general.
- Entrenamiento solo en simulador: no hay evidencia de validación en hardware real ni de transferencia sim-to-real.
- Documentación mínima: se desconocen arquitectura, número de parámetros, datos de entrenamiento y métricas.
- Licencia "other": no se especifican los términos exactos, por lo que el uso comercial queda sin autorización explícita y requiere consulta al autor.
- Idiomas: no aplica; no es un modelo de lenguaje, por lo que no procede evaluar sesgos lingüísticos ni alucinación textual.
- Riesgo de sobreajuste al utillaje y a las piezas concretas del concurso: los modelos de pose y segmentación están entrenados sobre renders del pack de los organizadores.
- Sin métricas publicadas: no es posible estimar fiabilidad, tasa de éxito ni robustez frente a variaciones de iluminación o cámara.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/keanucz/realitycheck-joon-policy
- Repositorio del código: https://github.com/keanucz/realitycheck-policy (rama `joon-3939e2d`)
