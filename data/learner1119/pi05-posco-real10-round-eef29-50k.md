# learner1119/pi05-posco-real10-round-eef29-50k

## Resumen

pi05-posco-real10-round-eef29-50k es una política robótica de una sola tarea derivada de Pi0.5 (LeRobot 0.4.4, `pi05`), publicada por el usuario learner1119. El modelo aprende a ejecutar una maniobra concreta de manipulación bimanual: coger con el brazo y la mano izquierdos el saggar redondo y depositarlo sobre la bandeja izquierda. Está entrenado sobre datos de teleoperación reales grabados a 10 fps en el entorno FFW SH5 de POSCO (fecha 12-09), no sobre datos simulados.

El interés de esta ficha es acotado: no se trata de un modelo de propósito general, sino de un checkpoint de política para un robot específico, con una definición de estado y acción muy particular (eef29) y un pipeline de inferencia que depende de la cinemática inversa del modelo `rim_v6` para devolver consignas articulares. Con 7,5 GB en safetensors y 50 000 pasos de entrenamiento sobre una NVIDIA B200, es material de referencia para quien replique el experimento o evalúe el comportamiento de Pi0.5 en tareas de manipulación real.

La información pública disponible es escasa: la model card describe el dataset, la formulación de estado/acción y los hiperparámetros, pero no incluye licencia, idiomas, benchmarks ni pipeline declarado. Todo lo que sigue se limita a lo que el autor documenta, marcando como "no disponible" lo que no consta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pi0.5 (implementación `pi05` de LeRobot 0.4.4, partiendo de `lerobot/pi05_base`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (tokenizador con 200 tokens según la model card) |
| Tipos de cuantización | no disponible (entrenado en bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model` de LeRobot con sus pre/post-procesadores) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `lerobot/pi05_base` con la implementación `pi05` de LeRobot 0.4.4. La política consume observaciones multimodales (cámaras de cabeza y de muñeca activa) y produce acciones en el espacio eef29: la pose del sitio de la palma activa (lpalm/rpalm) en `arm_base_link` como xyz más las dos primeras filas de la matriz de rotación R (9 dimensiones), calculadas por cinemática directa sobre el modelo `rim_v6` ffw_sh5 (de las articulaciones medidas para el estado y de las comandadas para la acción), junto con las 20 articulaciones de la mano activa. En inferencia, las consignas articulares se recuperan mediante la cinemática inversa de `rim_v6`.

El entrenamiento usa chunk de 30, normalización por cuantiles, batch 32, learning rate 2,5e-5 con decaimiento coseno durante 50 000 pasos, precisión bf16, estado y acción rellenados (padding) a 32 dimensiones, tokenizador de 200 tokens y semilla 42. Se guarda un checkpoint cada 10 000 pasos y todo el entrenamiento se ejecutó en una única NVIDIA B200. El dataset son los episodios redondos de `learner1119/261209-POSCO-merge-10fps-sim-text` a 10 fps, excluyendo 8 episodios reservados (uno de cada 10 de la tarea) para seleccionar el checkpoint por error de acción. No se documentan detalles sobre RLHF, DPO ni composición adicional del dataset.

## Capacidades

- Generación de políticas de acción para manipulación robótica bimanual en una tarea concreta: coger el saggar redondo con el brazo y la mano izquierdos y colocarlo en la bandeja izquierda.
- Procesamiento de observaciones multimodales: cámara de cabeza y cámara de la muñeca activa.
- Producción de acciones en espacio cartesiano de efector final (eef29) con conversión a consignas articulares mediante IK (`rim_v6`).
- Control de mano de 20 articulaciones junto con la pose de la palma.
- Predicción por chunks de 30 acciones.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento; es una política de imitación, no un modelo conversacional.

## Casos de uso

- Automatización de una celda de manipulación POSCO: el modelo ejecuta de forma autónoma la secuencia de recogida y depósito del saggar redondo, sustituyendo la teleoperación en la fase concreta para la que fue entrenado.
- Evaluación de Pi0.5 en datos reales: sirve como referencia para medir cómo se comporta `pi05_base` tras fine-tuning con 50 000 pasos y chunk 30 sobre teleoperación a 10 fps.
- Replicación de experimentos: al documentarse dataset, hiperparámetros y semilla, permite reproducir el entrenamiento en una B200 y comparar curvas de error de acción entre checkpoints (10k, 20k, 30k, 40k, 50k).
- Selección de checkpoint por error de acción: el conjunto reservado de 8 episodios permite validar qué checkpoint generaliza mejor antes de desplegar en el robot.
- Integración en pipelines LeRobot: al guardarse como carpeta `pretrained_model` con pre/post-procesadores, se puede cargar directamente con la API de LeRobot para inferencia o para continuar el entrenamiento.
- Estudio de representaciones de acción: la formulación eef29 (xyz + dos filas de R + 20 articulaciones de mano) es útil para investigar espacios de acción híbridos cartesiano-articulares en manipulación con manos diestras.
- Base para nuevas tareas en el mismo entorno: el checkpoint puede servir de inicialización para otras maniobras del mismo robot y mismas cámaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona que se reservaron 8 episodios (uno de cada 10 de la tarea) para elegir el checkpoint por error de acción, pero no se proporcionan los valores de dicho error ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 7,5 GB en safetensors y el entrenamiento se hizo en bf16, por lo que la inferencia en bf16 requiere del orden de la decena de GB, aunque el autor no lo especifica.
- GPU recomendadas: el autor solo documenta el entrenamiento en una NVIDIA B200; no se indican GPU recomendadas para inferencia.
- ¿Cabe en GPU de consumo? No disponible; no se documenta.
- Opciones de despliegue: LeRobot 0.4.4 (carga de la carpeta `pretrained_model` con sus pre/post-procesadores) e IK `rim_v6` para convertir acciones eef29 en consignas articulares. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-posco-real10-round-eef29-50k | no disponible | no disponible | Política de una tarea (saggar redondo) | no disponible | Hugging Face (0 descargas, 0 likes) |
| lerobot/pi05_base | no disponible | no disponible | Modelo base Pi0.5 de LeRobot | no disponible en la información | Hugging Face (modelo base citado) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de parámetros de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo se ha entrenado para la maniobra del saggar redondo con el brazo izquierdo; no generaliza a otras tareas ni a otros objetos sin reentrenamiento.
- Dependencia fuerte del entorno: requiere el robot FFW SH5, el modelo cinemático `rim_v6`, las cámaras de cabeza y muñeca y la definición eef29 exacta; cualquier cambio en la cinemática o en la configuración de cámaras invalida las acciones.
- Dataset limitado: los datos provienen de los episodios redondos de un único dataset de teleoperación a 10 fps, con 8 episodios reservados; no se documenta diversidad de condiciones, iluminación u objetos.
- Riesgo de sobreajuste a la distribución de teleoperación: al ser imitación sobre pocas horas de datos, es esperable degradación ante variaciones no vistas (posición inicial, oclusiones, cambios de mesa).
- Licencia no disponible: no consta permiso de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de éxito en el robot ni comparación con alternativas.
- Idiomas y contexto no aplicables o no documentados: no es un modelo de lenguaje y no se declara ninguna capacidad lingüística.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/pi05-posco-real10-round-eef29-50k
- Dataset citado: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-10fps-sim-text
- Modelo base: https://huggingface.co/lerobot/pi05_base
- LeRobot (repositorio): no disponible en la información proporcionada
- Paper de Pi0.5: no disponible en la información proporcionada
- Demos o blogs: no disponible en la información proporcionada
