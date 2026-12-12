# adipotnis/pi05-droid-tag

## Resumen

π0.5 DROID TAG es un ajuste fino completo (full fine-tune) de la política robótica π0.5-DROID en su variante de posiciones articulares (joint-position), desarrollado por el usuario adipotnis y publicado bajo el paraguas del ecosistema openpi. El modelo parte del checkpoint `pi05_droid_jointpos` de RoboLab y se reentrena sobre un subconjunto de 2.000 episodios muestreados del dataset DROID 1.0.1, incorporando ejemplos con el objeto objetivo borrado de las imágenes para calibrar la técnica TAG (Target-Agnostic Guidance).

El problema que aborda es el de la manipulación robótica guiada por objetivos visuales: un modelo de política que, dada una instrucción en lenguaje natural y observaciones de cámaras externas y de muñeca, genera secuencias de acciones articulares para un brazo robótico. La innovación concreta es la integración de TAG, un mecanismo de guiado en inferencia que permite modular la influencia del objetivo visual mediante muestreo guiado, sin necesidad de reentrenar el modelo para cada tarea.

El modelo es relevante para investigadores en robótica que trabajan con el stack openpi y quieren experimentar con guiado de políticas mediante borrado de objetivo. El repositorio ocupa 89,3 GB e incluye dos checkpoints (paso 5000 y paso 6999 final) con estado de entrenamiento reanudable. No se han publicado métricas de éxito en rollout, por lo que su rendimiento real en tareas RoboLab está sin validar por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica π0.5 (transformer con flow matching), variante joint-position |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 15 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural, presumiblemente inglés por DROID) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints openpi/JAX (estado reanudable, no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo sobre la inicialización `gs://openpi-assets-simeval/pi05_droid_jointpos`, entrenado con el trainer JAX de openpi mediante flow matching. La representación de acciones es de 15 pasos de horizonte, con 32 dimensiones de modelo (padding) y 8 dimensiones de acción del robot: siete objetivos de posición articular expresados de forma relativa a los ángulos observados durante el entrenamiento, más la posición absoluta del gripper. La normalización emplea las estadísticas cuantiles DROID del checkpoint joint-position original.

El entrenamiento se realizó sobre 2.000 episodios muestreados uniformemente sin reemplazo de los 5.556 episodios preprocesados de `lerobot/droid_1.0.1` (revisión `0eabc778f959c54b8c5aa3626cc1128d2d2e54d4`), con semilla NumPy PCG64 42 sobre IDs ordenados. Esos episodios contienen 528.671 frames limpios, de los cuales 1.393 episodios (365.768 frames) pasaron la revisión de borrado de objetivo para ambas cámaras externas. Cada muestra de entrenamiento tiene un 90% de probabilidad de usar un frame limpio barajado y un 10% de usar un ejemplo con objetivo borrado; en este último caso se reemplaza la imagen RGB externa y se mantienen alineados la imagen de muñeca, la instrucción, el estado y las acciones demostradas. El pipeline de borrado usa un tope de área de caja del 30% y revisión visual permisiva.

La configuración de entrenamiento fue de 7.000 pasos con batch global 32 y semilla 42, sobre una sola GH200 con FSDP en un dispositivo y 2 workers de carga, lo que supone 224.000 muestras de entrenamiento, aproximadamente 0,424 épocas del dataset. Se usó AdamW (β₁ 0,9, β₂ 0,95, ε 1e-8, weight decay 1e-10, clip de norma 1,0), learning rate con 1.000 pasos de warmup y schedule coseno sobre 7.000 pasos, pico 2,5e-5 y suelo 2,5e-6, EMA con decay 0,999 y guardado cada 1.000 pasos conservando 5.000. El checkpoint final es el 6999 (índice basado en cero).

## Capacidades

- Generación de secuencias de acciones robóticas: devuelve 15 pasos de objetivos absolutos de ángulos articulares y comandos de gripper.
- Control de brazo robótico guiado por instrucción en lenguaje natural y observaciones visuales (cámara externa y de muñeca).
- Guiado TAG en inferencia: el script `tag_inference.py` implementa muestreo guiado sobre un modelo cargado, aplicando la línea base al slot externo `base_0_rgb` y preservando el slot de muñeca.
- Ajuste calibrado con ejemplos de objetivo borrado, lo que permite modular la dependencia del objetivo visual en tiempo de inferencia.
- Integración con el stack openpi y RoboLab mediante la configuración `pi05_droid_jointpos`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento extendido; es un modelo específico de política robótica.

## Casos de uso

- Manipulación robótica guiada por objetivo visual: el modelo recibe una instrucción y observaciones de cámara, y genera la trayectoria articular de 15 pasos para alcanzar el objeto; el guiado TAG permite ajustar cuánto pesa el objetivo visual en la decisión.
- Investigación en guiado de políticas: el script `tag_inference.py` permite comparar muestreo guiado frente a no guiado sobre el mismo checkpoint, útil para estudiar la sensibilidad al objetivo en tareas de manipulación.
- Reentrenamiento y experimentación con DROID: el manifiesto de episodios y la receta de entrenamiento publicados permiten reproducir o modificar el subconjunto y el schedule para estudiar el efecto del borrado de objetivo.
- Evaluación de políticas en RoboLab: el checkpoint se sirve con `serve_policy.py` y se conecta al cliente de RoboLab para ejecutar rollouts en el simulador o entorno correspondiente.
- Base para ajustes finos posteriores: al incluir estado reanudable y assets de normalización, sirve como punto de partida para fine-tunes sobre otros subconjuntos o tareas dentro del ecosistema openpi.
- Estudio de eficiencia de entrenamiento: con 0,424 épocas sobre 2.000 episodios y una sola GH200, es un caso práctico para analizar qué rendimiento se obtiene con presupuesto de cómputo reducido en políticas robóticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el éxito en rollout de RoboLab no se ha medido para estos pesos ajustados.

## Requisitos de hardware

- El entrenamiento se realizó en una sola NVIDIA GH200 con FSDP en un dispositivo; ese es el requisito de referencia para reproducir el ajuste fino.
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 89,3 GB e incluye dos checkpoints con estado reanudable, por lo que el checkpoint individual es sustancialmente menor, pero no se detalla su tamaño exacto.
- GPU recomendadas: no disponible de forma explícita; por el hardware de entrenamiento (GH200) y el stack JAX/openpi, se espera que requiera aceleradores de数据中心 (A100, H100, GH200) para inferencia práctica.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para RTX 4090 u otras GPU consumer.
- Opciones de despliegue: servidor openpi mediante `scripts/serve_policy.py` con la configuración `pi05_droid_jointpos`; cliente RoboLab. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 DROID TAG (este) | no disponible | 15 pasos de acción | Full fine-tune sobre 2.000 episodios DROID con ejemplos de objetivo borrado | Apache 2.0 | Hugging Face (adipotnis/pi05-droid-tag) |
| π0.5-DROID joint-position (RoboLab) | no disponible | 15 pasos de acción | Checkpoint base de RoboLab sobre DROID | no disponible en la información | Referenciado como inicialización (`gs://openpi-assets-simeval/pi05_droid_jointpos`) |
| Políticas openpi π0.5 estándar | no disponible | no disponible | Entrenamiento original π0.5 | no disponible en la información | Ecosistema openpi |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor no ha medido el éxito en rollout de RoboLab para estos pesos; el rendimiento real en tareas está sin validar.
- El entrenamiento cubre solo 0,424 épocas del subconjunto seleccionado, lo que puede limitar la generalización frente al checkpoint base.
- El pipeline de borrado de objetivo usa revisión visual permisiva y un tope de área de caja del 30%, lo que puede dejar artefactos o borrados incompletos en los ejemplos de calibración.
- El modelo está especializado en manipulación con el robot y configuración de DROID; no es un modelo de lenguaje general ni soporta tareas fuera de ese dominio.
- Los idiomas soportados no están documentados; las instrucciones de DROID son presumiblemente en inglés.
- No se documentan sesgos específicos, pero al derivar de un dataset robótico concreto hereda sus sesgos de escenas, objetos y condiciones de iluminación.
- Riesgo de alucinación en el sentido de generar trayectorias plausibles pero incorrectas ante objetos o configuraciones no vistas; no hay evaluación cuantitativa disponible.
- La licencia Apache 2.0 permite uso comercial, pero el uso práctico requiere el stack openpi y RoboLab, cuyas licencias deben verificarse por separado.
- El repositorio incluye estado de entrenamiento reanudable, lo que incrementa el tamaño de descarga (89,3 GB) si se descarga completo; conviene usar `--include` para bajar solo el checkpoint deseado.

## Enlaces

- Hugging Face: https://huggingface.co/adipotnis/pi05-droid-tag
- Checkpoint final: https://huggingface.co/adipotnis/pi05-droid-tag/tree/main/checkpoints/6999
- Checkpoint intermedio: https://huggingface.co/adipotnis/pi05-droid-tag/tree/main/checkpoints/5000
- Receta de entrenamiento: https://huggingface.co/adipotnis/pi05-droid-tag/blob/main/training_recipe.json
- Manifiesto de episodios: https://huggingface.co/adipotnis/pi05-droid-tag/blob/main/training_manifest.json
- Checksums: https://huggingface.co/adipotnis/pi05-droid-tag/blob/main/SHA256SUMS.json
- Fork de openpi de RoboLab: https://github.com/xuningy/openpi/tree/aa6420561529593114160d05e5ad155792b272f3
- Instrucciones del cliente RoboLab: https://github.com/NVlabs/RoboLab/blob/main/policies/pi0_family/README.md
- Paper TAG: https://arxiv.org/abs/2603.24584
- Dataset DROID 1.0.1: https://huggingface.co/datasets/lerobot/droid_1.0.1
