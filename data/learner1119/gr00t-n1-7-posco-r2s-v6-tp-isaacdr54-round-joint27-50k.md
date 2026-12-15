# learner1119/gr00t-n1.7-posco-r2s-v6-tp-isaacdr54-round-joint27-50k

## Resumen

Este repositorio contiene un ajuste fino de la política robótica GR00T N1.7 (base: nvidia/GR00T-N1.7-3B) para una única tarea de manipulación: coger el saggar redondo (una bandeja circular) con el brazo y la mano izquierdos y colocarlo sobre la bandeja izquierda. El autor es learner1119 y el modelo se publica como un checkpoint de 12,6 GB en formato safetensors. No es un modelo de lenguaje generalista, sino una política de control (visión-lenguaje-acción) entrenada para un entorno de laboratorio concreto.

El entrenamiento parte de 50.000 pasos sobre una NVIDIA B200, con el VLM congelado, un horizonte de acción de 30 pasos, tasa de aprendizaje 1e-4 y batch 32, y se guarda un checkpoint cada 10.000 pasos. Los datos provienen de episodios de teleoperación real reproducidos en un modelo MuJoCo real2sim (POSCO v6) y re-renderizados en Isaac Lab con aleatorización de dominio sobre 54 disposiciones redondas compartidas.

Su relevancia es acotada: sirve como referencia reproducible para pipelines de sim2real con GR00T N1.7 y para evaluar la transferencia de datos real2sim con aleatorización de dominio, pero no tiene uso fuera de esa tarea ni datos públicos de rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (base nvidia/GR00T-N1.7-3B, modelo visión-lenguaje-acción) |
| Parámetros totales | no disponible (base de 3B según el nombre del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado/acción | joint27: 7 articulaciones del brazo activo + 20 de la mano activa, objetivos articulares absolutos |
| Horizonte de acción | 30 pasos |
| Cámaras de entrada | cabeza + muñeca del brazo activo (render Isaac DR) |
| Tamaño del repositorio | 12,6 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de GR00T N1.7 sobre la tarea POSCO v6 (TP vs MP vs GRP): colocar el saggar redondo con el brazo y la mano izquierdos sobre la bandeja izquierda. El VLM base se mantiene congelado y se entrena únicamente la parte de política, con horizonte de acción 30 y configuración `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con `modality.json` en el `meta/` del dataset.

Los datos de entrenamiento proceden de episodios de teleoperación real del 12-09 reproducidos en el modelo MuJoCo real2sim `posco_square_round_tray_tp_real2sim_isaac_dr_v6`, con disposiciones v6 (`layout_real_v6.json`, sha256 961b7a1b...). Las imágenes se re-renderizan en Isaac Lab con aleatorización de dominio, manteniendo estado y acción idénticos a los datos MuJoCo v6, y se restringen a las 54 disposiciones redondas que también existen en los datos de física Isaac, más los episodios redondos de las disposiciones compartidas de entrenamiento (`meta/episodes.jsonl real_episode`). Se reservan 10 disposiciones reales por tarea como conjunto de test. El entrenamiento se ejecutó con semilla 42, 50.000 pasos y checkpoint cada 10.000, en una NVIDIA B200.

## Capacidades

- Política de manipulación robótica de una sola tarea: coger el saggar redondo con el brazo y la mano izquierdos y depositarlo sobre la bandeja izquierda.
- Control articular absoluto de 27 articulaciones (7 del brazo + 20 de la mano) con horizonte de acción de 30 pasos.
- Entrada multimodal basada en dos cámaras (cabeza y muñeca del brazo activo) renderizadas con aleatorización de dominio.
- No soporta generación de texto, razonamiento, código, matemáticas ni tool calling: es una política de control, no un asistente conversacional.
- No hay datos sobre capacidades multilingües ni modos especiales (thinking, visión general, audio).

## Casos de uso

- Evaluación de transferencia real2sim: el checkpoint permite medir cuánto generaliza una política entrenada con datos MuJoCo re-renderizados en Isaac Lab a las 10 disposiciones reales reservadas por tarea.
- Reproducción de experimentos de aleatorización de dominio: sirve como referencia para comparar configuraciones DR (iluminación, texturas, posiciones) sobre el mismo conjunto de 54 disposiciones.
- Integración en pipelines de sim2real con GR00T N1.7: el checkpoint se carga como política con horizonte 30 y se evalúa en el entorno Isaac correspondiente antes de desplegar en hardware.
- Estudio de espacios de acción joint27: útil para validar el mapeo de 7 articulaciones de brazo y 20 de mano con objetivos absolutos frente a otras representaciones (por ejemplo, delta de articulaciones).
- Benchmark interno de checkpoints intermedios: al guardarse cada 10.000 pasos, permite analizar la curva de aprendizaje de la política en la tarea concreta.
- Formación y depuración de entornos de simulación: como caso de uso controlado para verificar que el render Isaac Lab y el estado/acción MuJoCo están alineados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,6 GB en safetensors, por lo que la carga completa requiere al menos esa cantidad de memoria más el estado de inferencia; no se especifican cuantizaciones.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; no se indica hardware mínimo de inferencia.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser una política robótica GR00T, el despliegue habitual sería mediante el stack de GR00T N1.7, no documentado aquí).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| learner1119/gr00t-n1.7-posco-r2s-v6-tp-isaacdr54-round-joint27-50k | no disponible (base 3B) | no disponible | sin benchmarks publicados | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B (base) | 3B según nombre | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |
| Otras políticas de una tarea basadas en GR00T N1.7 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la única referencia explícita es el modelo base nvidia/GR00T-N1.7-3B.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación ni a otros objetos fuera del saggar redondo y la bandeja izquierda.
- Entrenado sobre 54 disposiciones redondas concretas y 10 disposiciones reales reservadas; el rendimiento fuera de esa distribución no está caracterizado.
- Sin benchmarks publicados: no hay evidencia numérica de tasa de éxito en simulación ni en hardware real.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene verificar la licencia del modelo base nvidia/GR00T-N1.7-3B antes de cualquier despliegue.
- Dependencia fuerte del pipeline de render Isaac Lab y del modelo MuJoCo real2sim; cambios en cámaras, iluminación o calibración pueden degradar la política.
- Riesgo de sobreajuste a las disposiciones de entrenamiento y a la aleatorización de dominio empleada; no hay validación cruzada reportada.
- Sin información sobre sesgos, idiomas ni alucinación, ya que no es un modelo de lenguaje generativo.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni informes independientes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-tp-isaacdr54-round-joint27-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
