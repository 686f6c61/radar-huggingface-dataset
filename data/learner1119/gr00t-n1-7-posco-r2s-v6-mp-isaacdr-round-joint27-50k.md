# learner1119/gr00t-n1.7-posco-r2s-v6-mp-isaacdr-round-joint27-50k

## Resumen

El modelo `gr00t-n1.7-posco-r2s-v6-mp-isaacdr-round-joint27-50k` es una política robótica de una sola tarea (one-task policy) publicada por el usuario `learner1119` en Hugging Face. Se trata de un checkpoint de la familia GR00T N1.7, orientado al control de un brazo robótico con mano para la manipulación de un objeto concreto: trasladar un saggar redondo (un tipo de bandeja o recipiente industrial) con el brazo y la mano izquierdos hasta la bandeja izquierda. El nombre del repositorio codifica el contexto: variante POSCO v6, comparación entre TP, MP y GRP, datos de motion planning en real2sim con MuJoCo, renderizado con domain randomization en Isaac Lab y un espacio de acciones de 27 articulaciones en modo joint.

El modelo se ha entrenado durante 50.000 pasos (con checkpoints cada 10.000) sobre una NVIDIA B200, partiendo de episodios generados mediante planificación de movimiento en un gemelo digital MuJoCo construido a partir de layouts y estados iniciales reales. Las imágenes de entrenamiento se re-renderizaron en Isaac Lab con domain randomization, manteniendo estados y acciones idénticos a los del dataset MuJoCo v6. El repositorio ocupa 12,6 GB y contiene pesos en formato safetensors.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un modelo fundacional de propósito general, sino un artefacto de investigación en robótica con una única tarea, sin licencia declarada, sin idiomas declarados y sin métricas publicadas. Cualquier evaluación de su idoneidad para producción debe hacerse con cautela y verificando directamente el repositorio y el código de entrenamiento asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de la familia GR00T N1.7, política visuomotora para control robótico; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; el modelo consume observaciones de cámara y estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado / accion | joint, 27 articulaciones (según el nombre del repo: `joint27`) |
| Camaras de entrada | cabeza + muñeca activa (render Isaac DR) |
| Pasos de entrenamiento | 50.000, checkpoint cada 10.000 |
| Hardware de entrenamiento | 1x NVIDIA B200 |
| Tamano del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo más allá de identificarlo como un checkpoint de GR00T N1.7. Por el contexto (política visuomotora con entradas de cámara de cabeza y muñeca, estado y acción en espacio de articulaciones de 27 dimensiones), se trata de un modelo de política para control robótico, no de un transformer de lenguaje. No se especifican el número de parámetros, la composición de capas ni si incorpora mecanismos de atención lineal u otras innovaciones.

El entrenamiento se realizó sobre el dataset `posco_square_round_tray_mp_real2sim_isaac_dr_v6`: episodios generados mediante planificación de movimiento en un modelo MuJoCo real2sim construido a partir de layouts y estados iniciales reales, con cada mano planificada con su propio brazo. Las imágenes se re-renderizaron en Isaac Lab con domain randomization, manteniendo estados y acciones idénticos a los del dataset MuJoCo v6. Se usaron los layouts v6 (fichero `layout_real_v6.json`, sha256 `961b7a1b...`) y los episodios redondos de los layouts de entrenamiento compartidos (`meta/episodes.jsonl real_episode`), reservando 10 layouts reales por tarea como conjunto de validación. No se documenta el uso de RLHF, DPO ni de aprendizaje por refuerzo.

## Capacidades

- Ejecución de una única tarea de manipulación: trasladar el saggar redondo con el brazo y la mano izquierdos hasta la bandeja izquierda.
- Control en espacio de articulaciones (joint) con 27 dimensiones de estado y acción.
- Percepción visual a partir de dos cámaras: cabeza y muñeca activa, con imágenes renderizadas con domain randomization durante el entrenamiento.
- Generalización esperada a variaciones de layout dentro del conjunto de layouts v6 (no verificada con métricas publicadas).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües, modo thinking, visión general, audio ni ninguna capacidad propia de un LLM.
- No se documenta capacidad de aprendizaje few-shot ni de adaptación a nuevas tareas.

## Casos de uso

- Investigación en manipulación robótica real2sim: usar el checkpoint como punto de partida para reproducir el pipeline de planificación en MuJoCo, renderizado con domain randomization en Isaac Lab y entrenamiento de política, evaluando la transferencia sim-a-real en la tarea del saggar redondo.
- Benchmark interno de políticas one-task: comparar esta política (variante MP) con las variantes TP y GRP mencionadas en la model card sobre los 10 layouts reales reservados por tarea, midiendo tasa de éxito y precisión de agarre.
- Generación de datos sintéticos de manipulación: emplear el modelo como generador de trayectorias en simulación para aumentar el dataset de entrenamiento de otras políticas, dado que las acciones están en espacio joint de 27 dimensiones.
- Estudio de domain randomization: analizar el efecto del renderizado Isaac DR sobre la robustez de la política frente a cambios de iluminación, texturas y posiciones de cámara, comparando con el dataset MuJoCo sin DR.
- Prototipado en laboratorio con un brazo de 27 articulaciones: desplegar la política en un banco de pruebas con cámara de cabeza y cámara de muñeca para validar el pipeline de inferencia antes de integrarlo en una celda industrial.
- Docencia y formación en robótica: utilizar el repositorio como ejemplo completo de un flujo real2sim con planificación de movimiento, renderizado fotorrealista y entrenamiento de políticas, dado que el checkpoint y los metadatos de episodios están publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 12,6 GB en safetensors, lo que da una cota inferior orientativa del espacio en memoria para cargar los pesos, pero no se especifica el consumo real durante la inferencia.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, pero no se documentan requisitos de inferencia.
- ¿Cabe en GPU de consumo? No disponible; sin conocer el número de parámetros ni el formato de despliegue no puede confirmarse.
- Opciones de despliegue: no disponible. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no aplican a una política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-mp-isaacdr-round-joint27-50k | no disponible | no aplica | Manipulación one-task (saggar redondo) | no disponible | Hugging Face, 0 descargas |
| Variantes TP y GRP del mismo pipeline POSCO v6 | no disponible | no aplica | Misma tarea, distinto método de generación de datos | no disponible | No verificada en la información disponible |
| GR00T N1.7 base (familia) | no disponible | no aplica | Política fundacional visuomotora | no disponible | No verificada en la información disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación distintas del traslado del saggar redondo a la bandeja izquierda.
- Sin licencia declarada: no puede asumirse permiso de uso comercial; es necesario contactar con el autor o consultar el repositorio asociado antes de cualquier despliegue productivo.
- Sin métricas publicadas: no hay tasas de éxito, errores de agarre ni evaluaciones en los 10 layouts reales reservados, por lo que el rendimiento real es desconocido.
- Riesgo de sobreajuste al dominio simulado: aunque se aplicó domain randomization en Isaac Lab, no se documenta validación en hardware real.
- Dependencia del pipeline real2sim: los resultados dependen de la fidelidad del modelo MuJoCo y de los layouts v6; cambios en la geometría, masas o fricción pueden degradar la política.
- Sin idiomas ni capacidades de lenguaje: no debe evaluarse como un LLM ni usarse para tareas de texto.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- Fecha de creación futura en los metadatos (2026-12-13): conviene verificar la integridad y procedencia del artefacto antes de confiar en él.
- No se documentan sesgos, alucinaciones ni limitaciones de contexto en el sentido habitual de los LLM; las advertencias aplicables son las propias de un modelo de política robótica.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-isaacdr-round-joint27-50k
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
