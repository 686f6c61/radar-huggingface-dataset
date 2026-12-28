# LucaMacesanu/recall-pi05-robocasa365-40k

## Resumen

`recall-pi05-robocasa365-40k` es un checkpoint de política vision-language-action (VLA) obtenido al afinar el modelo base `openpi/pi05_base` de Physical Intelligence sobre demostraciones del conjunto RoboCasa365. Lo publica el usuario de Hugging Face LucaMacesanu como parte del proyecto RECALL, y su función es actuar como política "plana" (sin contexto recuperado) sobre tareas de manipulación robótica doméstica, además de servir de punto de partida (warm-start) para la variante VLA con contexto en RECALL.

El modelo se apoya en la librería `openpi` y consume tres cámaras (vista del agente izquierda, cámara en la mano y vista del agente derecha) a 224×224 píxeles para producir acciones con un horizonte de 20 pasos. El entrenamiento se realizó a 40.000 pasos con una pérdida final de 0.0051, pero el autor advierte de que no se ha evaluado todavía en simulación. La relevancia es acotada pero concreta: es un modelo reciente (creado el 28 de diciembre de 2026) que sirve de referencia reproducible para quien quiera entrenar o evaluar políticas VLA sobre RoboCasa365 con `openpi`.

No hay información disponible sobre licencia, idiomas ni arquitectura detallada de la red más allá de que deriva de `pi05_base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action derivada de `openpi/pi05_base` (detalle arquitectónico no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint Orbax en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo orientado a robótica, sin descripción multilingüe) |
| Licencia | no disponible |
| Formato de pesos | Orbax checkpoint (`params/`) cargable por `openpi` |
| Modelo base | `openpi/pi05_base` |
| Entrada visual | 3 cámaras a 224×224 (agent view left, eye-in-hand, agent view right) |
| Horizonte de acción | 20 pasos |
| Tamaño del repositorio | 12,4 GB |
| Biblioteca | `openpi` |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `openpi/pi05_base`, la política VLA pública de Physical Intelligence integrada en la librería `openpi`. Se ha entrenado sobre RoboCasa365 con 8.055 episodios de entrenamiento en formato LeRobot v3.0, usando tres cámaras a 224×224 y un horizonte de acción de 20 pasos. El proceso de optimización emplea AdamW con β₁ 0,9, β₂ 0,95, ε 1e-6, weight decay 0,01 y grad clipping de 1,0, sobre batches de 256 en 2× H200. La tasa de aprendizaje sigue un plan de 2.000 pasos de warmup, pico 5e-5 y decaimiento coseno hasta 5e-6 a lo largo de 50.000 pasos; el checkpoint publicado corresponde al paso 40.000. La normalización de acciones usa estadísticos cuantílicos almacenados en `assets/robocasa365/norm_stats.json`.

La pérdida de entrenamiento descendió de 0,259 a 0,0051 en esos 40.000 pasos. El autor indica explícitamente que ese valor es solo pérdida de entrenamiento y que el checkpoint no se ha evaluado en simulación. No hay información disponible sobre composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de acciones robóticas condicionadas por visión en tareas de manipulación doméstica (RoboCasa365).
- Política "plana" sin contexto recuperado, diseñada para servir de baseline y warm-start de la variante VLA con contexto de RECALL.
- Procesamiento de tres vistas de cámara a 224×224 (vista del agente izquierda, cámara en la mano y vista del agente derecha).
- Predicción de secuencias de acción con horizonte de 20 pasos.
- Integración con el ecosistema `openpi` y con la configuración `robocasa_pi05` de la rama `hpc` de RECALL.
- Tool calling, agentes multi-paso, visión general, matemáticas o capacidades multilingües: no disponible en la información publicada.

## Casos de uso

- Evaluación de políticas VLA en RoboCasa365: el modelo se puede cargar con `openpi` y la configuración `robocasa_pi05` para ejecutar políticas sobre tareas de manipulación doméstica en simulación y servir de baseline.
- Entrenamiento de variantes con contexto recuperado: el autor lo publica como warm-start del VLA con contexto en RECALL (rama `hpc`), de modo que un equipo puede partir de este checkpoint en lugar de `pi05_base` y ahorrar pasos de adaptación.
- Reproducción de experimentos de fine-tuning: al documentarse número de episodios, hiperparámetros, normalización y plan de LR, se puede reproducir el entrenamiento y comparar pérdidas con el 0,259 → 0,0051 publicado.
- Investigación en manipulación doméstica multi-cámara: el uso de tres vistas (incluida cámara en la mano) permite estudiar cómo afecta la composición de observaciones visuales al control de acciones con horizonte de 20 pasos.
- Base para integrar en un pipeline de despliegue openpi: el formato Orbax y la API `policy_config.create_trained_policy` permiten incorporar la política a un bucle de inferencia robótica en entornos de experimentación.
- Punto de partida para fine-tuning con datos propios de RoboCasa: el checkpoint puede usarse como inicialización en nuevos conjuntos de episodios LeRobot v3.0 que compartan esquema de cámaras y normalización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico publicado es la pérdida de entrenamiento (0,259 → 0,0051), y el autor advierte de que no se ha evaluado en simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información publicada. El repositorio ocupa 12,4 GB, lo que da una cota inferior aproximada del tamaño de los pesos en disco.
- GPU recomendadas: el entrenamiento se realizó con 2× H200; no hay recomendaciones publicadas para inferencia.
- Cabe en GPU de consumo: no disponible; habrá que determinarlo a partir del tamaño real del checkpoint en memoria una vez cargado con `openpi`.
- Opciones de despliegue: `openpi` (formato Orbax), con la configuración `robocasa_pi05` registrada mediante `robocasa_victr` de la rama `hpc` de RECALL. No hay información sobre soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Entrenamiento | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LucaMacesanu/recall-pi05-robocasa365-40k` | `openpi/pi05_base` | Fine-tuning RoboCasa365, 8.055 episodios, 40.000 pasos | Orbax (`openpi`) | no disponible | Hugging Face (0 descargas) |
| `openpi/pi05_base` | — | Checkpoint base de Physical Intelligence | Orbax (`openpi`) | no disponible | Configurado como `gs://openpi-assets/checkpoints/pi05_base/params` en el model card del propio modelo |
| Otras políticas VLA sobre RoboCasa | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de rendimiento que permitan comparar entre ambos checkpoints; la diferencia documentada es el proceso de fine-tuning sobre RoboCasa365 y el plan de LR.

## Limitaciones y advertencias

- No se ha evaluado en simulación: la única métrica publicada es la pérdida de entrenamiento (0,0051 al paso 40.000), insuficiente para garantizar el éxito de la política en tareas reales.
- Licencia no disponible: no se puede confirmar si el checkpoint permite uso comercial; conviene revisar la licencia del modelo base `openpi/pi05_base` antes de cualquier despliegue.
- Sesgos y alucinaciones: no hay evaluación publicada de sesgos ni de errores en la generación de acciones; los riesgos propios de una política de robot están sin cuantificar.
- Limitaciones de dominio: entrenado exclusivamente sobre RoboCasa365 con tres cámaras concretas a 224×224 y horizonte de 20 pasos; no hay evidencia de generalización fuera de ese esquema de observación.
- Reproducibilidad dependiente de RECALL: el script de uso requiere la rama `hpc` del repositorio RECALL para registrar la configuración `robocasa_pi05` y la dependencia `robocasa_victr`; sin ella, la carga con `openpi` no está documentada.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de funcionamiento.
- Idiomas y contexto: no disponibles; el modelo no es de texto general.

## Enlaces

- Hugging Face: https://huggingface.co/LucaMacesanu/recall-pi05-robocasa365-40k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Repositorio RECALL: https://github.com/LucaMacesanu/RECALL (rama `hpc`, configuración `robocasa_pi05`)
- Checkpoint base: `gs://openpi-assets/checkpoints/pi05_base/params` (referenciado en el model card)
