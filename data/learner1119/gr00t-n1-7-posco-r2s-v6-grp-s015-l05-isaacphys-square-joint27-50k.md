# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-isaacphys-square-joint27-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-isaacphys-square-joint27-50k` es un checkpoint de política robótica de una sola tarea derivado de GR00T N1.7 (NVIDIA GR00T-N1.7-3B), un modelo fundacional visuomotor de tipo VLA (vision-language-action) para manipulación con brazos y manos robóticas. El autor, `learner1119`, lo ha entrenado para una tarea concreta: coger con el brazo y la mano derechos una "square saggar" y depositarla sobre la bandeja derecha.

El modelo toma como entrada observaciones de cámara (cabeza y muñeca activa, renderizadas en Isaac Lab con domain randomization) y un estado conjunto de 27 articulaciones (7 del brazo y 20 de la mano), y produce como salida objetivos absolutos de articulación con un horizonte de acción de 30 pasos. El entrenamiento parte del VLM congelado de GR00T N1.7-3B y añade una cabeza de acción entrenada durante 50.000 pasos con learning rate 1e-4 y batch 32 sobre una NVIDIA B200.

Su relevancia es la de un ejemplo reproducible de ajuste fino de un modelo fundacional robótico sobre datos sintéticos generados en Isaac Sim PhysX y aumentados con bandas gaussianas alrededor de la trayectoria planificada (sigma 0,15 rad, escala de longitud 0,5 s), con evaluación en layouts reales reservados. No es un modelo de propósito general: es un artefacto de investigación de una tarea y un robot específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLM congelado + cabeza de acción; vision-language-action) |
| Parametros totales | 3B (modelo base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visuomotor, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 42,9 GB |
| Horizonte de accion | 30 pasos |
| Espacio de estado/accion | joint27: 7 articulaciones de brazo + 20 de mano, objetivos absolutos |
| Entradas de camara | cabeza + muñeca activa (render Isaac DR) |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000) |
| Semilla | 42 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7: un backbone VLM (congelado durante el ajuste) que procesa observaciones visuales y de estado, acoplado a una cabeza de acción que predice secuencias de objetivos de articulación con horizonte 30. La configuración usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con `modality.json` depositado en `meta/` del dataset.

Los datos de entrenamiento proceden de `MP_Isaac_DR_GRP v6`: episodios de MP v6 ejecutados con una banda gaussiana aleatoria alrededor de la trayectoria planificada (sigma 0,15 rad, escala de longitud 0,5 s, con banda lejana y banda cercana al agarre), etiquetados con el comando ejecutado. Los layouts son `layout_real_v6.json` (sha256 961b7a1b...), con bandejas y la saggar recogida en el marco del brazo. Los mismos comandos se ejecutan de nuevo en Isaac Sim PhysX (de donde se toman estados y poses de objetos) y se renderizan en Isaac Lab con domain randomization; la acción es idéntica a la de los datos MuJoCo v6. Se incluyen los episodios cuadrados de los layouts compartidos (`meta/episodes.jsonl`, `real_episode`) y se reservan 10 layouts reales por tarea para evaluación. El ajuste se hizo con lr 1e-4, batch 32, VLM congelado, 50.000 pasos y semilla 42, en una NVIDIA B200.

## Capacidades

- Predicción de acciones visuomotoras para manipulación con brazo y mano derechos en una tarea concreta (square saggar a bandeja derecha).
- Control de 27 articulaciones en espacio conjunto con objetivos absolutos (7 de brazo + 20 de mano).
- Planificación de secuencias de acción con horizonte de 30 pasos.
- Procesamiento de observaciones visuales de dos cámaras (cabeza y muñeca activa).
- Robustez ante variaciones de dominio aprendidas mediante domain randomization en Isaac Lab.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de política robótica, no un asistente de texto.

## Casos de uso

- Investigación en políticas robóticas de una tarea: sirve como checkpoint de referencia para reproducir el ajuste fino de GR00T N1.7 sobre datos sintéticos Isaac Sim con bandas gaussianas de aumento.
- Evaluación de sim-to-real: los 10 layouts reales reservados permiten medir la transferencia de la política entrenada en simulación a configuraciones reales de bandejas y saggar.
- Generación de datos de aumento: la receta (banda gaussiana sigma 0,15 rad, escala 0,5 s) puede reutilizarse para entrenar políticas más robustas en tareas de pick-and-place.
- Benchmarking de modelos fundacionales robóticos: permite comparar GR00T N1.7 ajustado frente a otras políticas en la misma tarea y espacio de acción joint27.
- Integración en pipelines de simulación Isaac Lab/PhysX: el checkpoint puede cargarse en el entorno de entrenamiento para validar cierres de bucle de control con horizonte 30.
- Estudio de congelación del VLM: al mantener el backbone congelado, sirve para analizar cuánto rendimiento se obtiene solo con la cabeza de acción y datos sintéticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 42,9 GB en safetensors, lo que sugiere pesos en precisión alta (el modelo base es de 3B parámetros más la cabeza de acción); el tamaño exacto de VRAM para inferencia no está disponible.
- Entrenamiento realizado en una NVIDIA B200; no se documenta hardware de inferencia.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.); con 3B parámetros sería viable en cuantizaciones bajas, pero no hay datos confirmados.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; al ser un modelo visuomotor GR00T, el despliegue típico sería mediante el stack de GR00T/Isaac, no documentado en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gr00t-n1.7-posco-...-50k) | 3B (base) | no disponible | Pick-and-place de una tarea (square saggar) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo fundacional VLA generalista | no disponible en la informacion | Hugging Face (modelo base) |
| Otras políticas robóticas (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Manipulación de una tarea | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible; el único punto de referencia claro es el modelo base GR00T N1.7-3B del que deriva.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo robot (brazo y mano derechos): no generaliza a otras tareas ni a otras morfologías sin reentrenamiento.
- Entrenado principalmente con datos sintéticos (Isaac Sim/Isaac Lab); el rendimiento en el mundo real depende de los 10 layouts reservados y no se reportan métricas.
- Licencia no disponible: no se puede confirmar el uso comercial; además, hereda las restricciones del modelo base nvidia/GR00T-N1.7-3B, que tampoco se detallan aquí.
- Riesgo de alucinación en el sentido de acciones fuera de distribución ante observaciones visuales no vistas; no hay evaluación de seguridad ni de fallos.
- Sin datos de benchmarks, latencia ni requisitos de VRAM: no apto para producción sin validación propia.
- Repositorio con 0 descargas y 0 likes: artefacto de investigación sin soporte de la comunidad.
- El tamaño de 42,9 GB implica un coste de almacenamiento y carga considerable para un modelo de 3B.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-isaacphys-square-joint27-50k
- Modelo base citado en la model card: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
