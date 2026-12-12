# learner1119/pi05-posco-real10-round-eef29-clip-50k

## Resumen

pi05-posco-real10-round-eef29-clip-50k es un ajuste fino de la política robótica Pi0.5 (variante `pi05` de LeRobot 0.4.4, partiendo de `lerobot/pi05_base`) publicado por el usuario learner1119. No es un modelo de lenguaje generalista, sino una política de imitación de una sola tarea entrenada sobre teleoperación real con un robot FFW SH5 en el entorno POSCO: concretamente, el agarre y traslado del saggar redondo con el brazo y la mano izquierdos hasta la bandeja izquierda. El repositorio contiene únicamente pesos en formato safetensors (7,5 GB) y no incluye model card con licencia, idiomas ni pipeline declarados.

El modelo resuelve el problema de convertir observaciones multimodales (cámaras de cabeza y muñeca activa, más el estado propioceptivo del robot) en acciones de control de efector final a 10 fps. La representación de estado y acción es un vector eef29: pose del sitio de la palma activa (lpalm/rpalm) en `arm_base_link` como xyz más las dos primeras filas de la matriz de rotación (9 dimensiones), calculada por cinemática directa sobre el modelo `rim_v6 ffw_sh5`, más las 20 articulaciones de la mano activa. En inferencia, los objetivos articulares se recuperan mediante cinemática inversa `rim_v6`.

Su relevancia es acotada pero clara para quien trabaje en manipulación con LeRobot: sirve como referencia de un pipeline completo de ajuste de Pi0.5 sobre datos reales de teleoperación, con chunk de 30 pasos, normalización por cuantiles y un esquema de validación por episodios retenidos. No obstante, al ser un artefacto de una sola tarea y sin documentación de licencia, su uso fuera de ese contexto experimental es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pi0.5 (implementacion `pi05` de LeRobot 0.4.4), politica vision-language-action |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (chunk de accion de 30 pasos; tokenizer con 200 tokens) |
| Tipos de cuantizacion | no disponible (entrenado en bf16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `checkpoint-<step>/` con estructura `pretrained_model` de LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, la implementación de Pi0.5 en LeRobot 0.4.4, y se ajusta como política de imitación de una sola tarea. La entrada combina imágenes de dos cámaras (cabeza y muñeca del brazo activo) con el estado propioceptivo eef29, y la salida es una secuencia de acciones de 30 pasos (chunk 30) en el mismo espacio eef29. El estado y la acción se rellenan (padding) hasta dimensión 32. La normalización es por cuantiles.

El entrenamiento se realizó durante 50.000 pasos con batch 32, learning rate 2,5e-5 con decaimiento coseno, precisión bf16 y semilla 42, sobre una única NVIDIA B200. Se guardó un checkpoint cada 10.000 pasos. Los datos provienen de los episodios redondos del dataset `learner1119/261209-POSCO-merge-10fps-sim-text` a 10 fps, excluyendo 8 episodios retenidos (uno de cada 10 de la tarea) que se usaron para seleccionar el checkpoint según el error de acción. La cinemática directa e inversa se calcula con el modelo `rim_v6 ffw_sh5`: la FK de las articulaciones medidas genera el estado y la FK de las articulaciones comandadas genera la acción; en inferencia, los objetivos articulares se obtienen aplicando la IK `rim_v6` sobre la acción predicha.

## Capacidades

- Generación de acciones de control de efector final para una tarea de manipulación concreta: agarre y traslado del saggar redondo con el brazo y mano izquierdos a la bandeja izquierda.
- Procesamiento multimodal de dos cámaras (cabeza y muñeca activa) junto con estado propioceptivo del robot.
- Predicción de secuencias de acción en chunks de 30 pasos con normalización por cuantiles.
- Conversión de acciones en espacio de efector final a objetivos articulares mediante IK `rim_v6` en inferencia.
- Control de mano antropomórfica de 20 articulaciones junto con la pose de la palma.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento; no aplican a este tipo de política.

## Casos de uso

- Referencia para ajustar Pi0.5 con LeRobot: el repositorio muestra un pipeline completo (dataset a 10 fps, chunk 30, normalización por cuantiles, checkpoints cada 10k pasos) que se puede replicar para otras tareas de manipulación.
- Manipulación de una sola tarea en el robot FFW SH5 en el entorno POSCO: el modelo ejecuta directamente el agarre y traslado del saggar redondo a la bandeja izquierda, lo que permite validar el montaje de cámaras y la cadena FK/IK `rim_v6`.
- Evaluación de esquemas de selección de checkpoint: el uso de 8 episodios retenidos (uno de cada 10) para elegir por error de acción sirve como plantilla de validación en proyectos de imitación con pocos datos.
- Estudio de representaciones eef29: útil para comparar pose de efector final (xyz más dos filas de rotación) frente a espacio articular en políticas VLA.
- Integración en bucle cerrado con cinemática inversa: el modelo predice acciones en espacio de efector final y la IK `rim_v6` las convierte en consignas articulares, un patrón reutilizable en otros robots con cadena cinemática conocida.
- Base para experimentos de generalización: al ser un ajuste de una tarea con datos reales de teleoperación, permite medir la degradación al cambiar posición de objetos, iluminación o punto de vista de las cámaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que la selección de checkpoint se hizo minimizando el error de acción sobre 8 episodios retenidos, sin reportar cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 7,5 GB en safetensors, lo que sugiere que en bf16 los pesos rondan esa cifra y requieren al menos una GPU con 16 GB o más para cargar el modelo completo junto con las cámaras y el preprocesado.
- GPU de entrenamiento documentada: una NVIDIA B200 para 50.000 pasos con batch 32 en bf16.
- GPU recomendadas para inferencia: no disponible; por tamaño de pesos, una RTX 4090 (24 GB) o A100/H100 deberían ser suficientes para cargar el modelo, aunque no se documenta latencia.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas de 24 GB o más, pero no está verificado en la información disponible.
- Opciones de despliegue: LeRobot 0.4.4 con la carpeta `checkpoint-<step>/` y sus pre/post-procesadores; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política VLA de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-posco-real10-round-eef29-clip-50k | no disponible | chunk 30 | Una tarea (saggar redondo a bandeja izquierda) | no disponible | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | Política VLA base, multi-tarea | no disponible en la informacion | Hugging Face |
| Otras políticas de imitación (p. ej. ACT, Diffusion Policy en LeRobot) | no disponible | no disponible | Manipulación de una tarea | varía | LeRobot |

La comparación cuantitativa con alternativas no está disponible: no hay benchmarks publicados ni datos de rendimiento de este ajuste frente a la base u otras políticas.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo ejecuta el agarre y traslado del saggar redondo con el brazo izquierdo a la bandeja izquierda; no generaliza a otras tareas sin reentrenamiento.
- Entrenado sobre un único entorno (POSCO) y un único robot (FFW SH5); cualquier cambio de robot, cámara o calibración invalida las predicciones.
- Dependencia fuerte de la cadena FK/IK `rim_v6 ffw_sh5`: errores en el modelo cinemático o en la calibración de las articulaciones se propagan directamente a la acción.
- Licencia no declarada: no se puede asumir uso comercial; es necesario contactar con el autor antes de cualquier despliegue en producción.
- Sin model card completa: no hay información sobre sesgos, tasa de alucinación (en el sentido de acciones fuera de distribución), idiomas ni pipeline declarado.
- Dataset de entrenamiento pequeño y con solo 8 episodios retenidos para selección de checkpoint; el riesgo de sobreajuste y de varianza alta en la evaluación es considerable.
- Sin benchmarks publicados: no hay evidencia cuantitativa de éxito en la tarea más allá del error de acción en validación.
- Formato de pesos atado a LeRobot 0.4.4: requiere usar los pre/post-procesadores del checkpoint para que la normalización por cuantiles y el padding a 32 sean correctos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/pi05-posco-real10-round-eef29-clip-50k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-10fps-sim-text
- LeRobot (framework): https://github.com/huggingface/lerobot
