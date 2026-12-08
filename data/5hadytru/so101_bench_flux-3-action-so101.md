# 5hadytru/so101_bench_flux-3-action-so101

## Resumen

SO-101 Bench: FLUX 3 Action SO-101 LoRA es un adaptador LoRA de rango 32 publicado por el usuario 5hadytru como artefacto del artículo académico "SO-101 Bench: Accessible Spatial Manipulation" (arXiv 2610.36420). Se construye sobre el modelo base black-forest-labs/flux-3-action-so101, un modelo de acción orientado a robótica, y se entrena con la librería LeRobot sobre el conjunto de datos de simulación 5hadytru/so101_bench_sim. Su propósito es servir de referencia reproducible dentro del benchmark SO-101 Bench, una suite de manipulación espacial accesible para el robot de bajo coste SO-101.

El adaptador no es un modelo de lenguaje: es una política robótica visomotora que, a partir de observaciones de cámara (vista cenital como cámara de escena y cámara de muñeca), emite secuencias de acciones articulares. El entrenamiento se realizó con un LoRA de rango 32 sobre el modelo base (con las cabezas de acción entrenadas por completo), batch global de 128, tasa de aprendizaje constante de 1e-4 y 6.280 actualizaciones en 36 horas sobre 4 GPU A100 de 80 GB.

Su relevancia actual radica en que documenta de forma transparente un resultado modesto (5 de 39 episodios resueltos, 12,8 %, en el conjunto de validación) y publica todos los checkpoints intermedios y los registros de entrenamiento, lo que lo convierte en un punto de partida útil para reproducir y mejorar políticas de manipulación con modelos de acción de gran escala en hardware asequible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 32 sobre el modelo de acción FLUX 3 Action SO-101 (cabezas de acción entrenadas por completo) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (8 ticks de historial de observación y chunks de 42 acciones en inferencia) |
| Tipos de cuantización | no disponible (pesos en safetensors sin cuantización declarada) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | flux-kommunity (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (checkpoint PEFT de LeRobot) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 aplicado sobre black-forest-labs/flux-3-action-so101 en la revisión c9e13b2, con las cabezas de acción entrenadas en su totalidad. La configuración LoRA sigue el archivo examples/flux3/lora.json de LeRobot y la normalización se ha recalculado sobre el propio conjunto SO-101 Bench. Los datos de entrenamiento provienen de 5hadytru/so101_bench_sim, usando la cámara cenital como cámara de escena del modelo junto con la cámara de muñeca y sin fotogramas de inicialización.

El entrenamiento empleó un batch global de 128 (micro-batch 2, 4 GPU, 16 pasos de acumulación), tasa de aprendizaje constante de 1e-4 y 6.280 actualizaciones completadas en 36 horas sobre 4 A100-80GB. El checkpoint oficial de la raíz del repositorio es el adaptador crudo en la actualización 3.000 (paso 048000 de LeRobot), seleccionado por validación con 5/39 episodios resueltos (12,8 %); la actualización final 6.280 obtuvo 3/39. En inferencia se usan 8 ticks de historial y chunks de 42 acciones, de las que se ejecutan 32 a 30 Hz. El repositorio incluye además todos los checkpoints cada 500 actualizaciones (adaptadores crudos y EMA con estado de entrenamiento) y los registros del entrenamiento.

## Capacidades

- Política visomotora para manipulación robótica: genera secuencias de acciones articulares a partir de observaciones de cámara de escena y de muñeca.
- Ejecución de chunks de acción: produce bloques de 42 acciones y ejecuta 32 de ellas a 30 Hz, lo que aporta suavidad y reduce la frecuencia de inferencia necesaria.
- Uso de historial temporal: consume 8 ticks de observación previa para condicionar la predicción.
- Ajuste fino eficiente: al ser un LoRA, permite cargarse sobre el paquete base o fusionarse con merge_lora_package.py para obtener un modelo único.
- Integración con LeRobot: compatible con el ecosistema de entrenamiento e inferencia de LeRobot y con checkpoints PEFT.
- Reproducibilidad: publica checkpoints intermedios, adaptadores EMA y registros para replicar el entrenamiento.
- No dispone de capacidades de lenguaje, tool calling, agentes ni razonamiento multi-paso; no se documentan capacidades multilingües.

## Casos de uso

- Reproducción del benchmark SO-101 Bench: cargar el checkpoint raíz sobre el modelo base y evaluar los 39 episodios de validación para verificar el 12,8 % reportado y establecer una línea base frente a nuevas políticas.
- Investigación en políticas visomotoras de bajo coste: usar el adaptador como punto de partida para experimentar con normalización, aumentos de datos o arquitecturas de cabeza de acción sobre el robot SO-101.
- Ajuste fino con datos propios: al ser un LoRA de rango 32, se puede reentrenar sobre un conjunto propio de demostraciones sin tocar los pesos completos del modelo base, reduciendo coste de cómputo y almacenamiento.
- Despliegue en bucle de control a 30 Hz: los chunks de 42 acciones con ejecución de 32 permiten mantener un control fluido en un robot de sobremesa con una GPU consumer, siempre que se valide la latencia real.
- Estudio de selección de checkpoints: comparar los adaptadores crudos y EMA publicados cada 500 actualizaciones para analizar la relación entre paso de entrenamiento y tasa de éxito en validación.
- Docencia y divulgación en robótica: el pipeline completo (LeRobot, dataset de simulación, scripts de fusión de LoRA y registro de entrenamiento) sirve como ejemplo reproducible de entrenamiento de políticas con modelos de acción de gran escala.
- Análisis de fallos en manipulación espacial: los 34 episodios fallidos de la validación permiten estudiar patrones de error en tareas de manipulación con el brazo SO-101.

## Benchmarks y rendimiento

| Conjunto | Métrica | Resultado |
|---|---|---|
| SO-101 Bench val (39 episodios) | Tasa de éxito, checkpoint oficial (update 3000) | 5/39 (12,8 %) |
| SO-101 Bench val (39 episodios) | Tasa de éxito, update final 6280 | 3/39 (7,7 %) |

No se han publicado en la información disponible resultados de benchmarks estándar de robótica (por ejemplo, LIBERO o CALVIN) ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- Entrenamiento documentado: 4 GPU A100 de 80 GB, batch global 128, 36 horas para 6.280 actualizaciones.
- VRAM de inferencia: no disponible; el repositorio ocupa 13,7 GB e incluye todos los checkpoints, por lo que el adaptador individual es mucho menor, pero no se especifica la huella del modelo base.
- GPU recomendadas: no disponibles para inferencia; el entrenamiento se validó en A100-80GB.
- GPU consumer: no confirmado; la ejecución a 30 Hz con chunks de 32 acciones sugiere que se necesita una GPU dedicada, pero no hay datos publicados sobre RTX 4090 u otras.
- Opciones de despliegue: LeRobot (carga de checkpoints PEFT) y fusión mediante merge_lora_package.py del repositorio SO-101 Bench; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles más allá de la frecuencia de ejecución de acciones de 30 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SO-101 Bench FLUX 3 Action SO-101 LoRA (este) | LoRA sobre modelo de acción | no disponible | no disponible | 5/39 en SO-101 Bench val | flux-kommunity | Hugging Face |
| black-forest-labs/flux-3-action-so101 | Modelo base de acción | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras políticas del benchmark SO-101 Bench | Políticas robóticas | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

No se dispone de datos suficientes para una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Rendimiento bajo: solo 5 de 39 episodios resueltos en validación (12,8 %), y el checkpoint final empeora a 3/39, lo que indica sobreajuste o degradación tras la actualización 3.000.
- Entrenado únicamente en simulación (5hadytru/so101_bench_sim); no hay evidencia de transferencia a robot real ni de robustez ante cambios de iluminación, cámara o entorno.
- Dependencia estricta de la normalización del benchmark: los archivos de procesador llevan la normalización propia de SO-101 Bench, por lo que usarlo fuera de ese pipeline puede producir acciones incorrectas.
- Configuración de inferencia fija (8 ticks de historial, chunks de 42 acciones ejecutando 32 a 30 Hz); desviarse de ella puede invalidar el comportamiento observado.
- Licencia flux-kommunity: es necesario revisar sus términos antes de cualquier uso comercial, ya que se etiqueta como "other" y no se detallan restricciones en la información disponible.
- Sin datos de sesgos, alucinación o cobertura idiomática porque no es un modelo de lenguaje; no se documentan evaluaciones de seguridad física del robot.
- El repositorio de 13,7 GB incluye todos los checkpoints y estados de entrenamiento, lo que complica su descarga y almacenamiento si solo se necesita el adaptador final.
- No se especifican parámetros totales, contexto ni cuantizaciones, lo que limita la planificación de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/5hadytru/so101_bench_flux-3-action-so101
- Artículo: https://huggingface.co/papers/2610.36420
- Página del proyecto: https://so101-bench.github.io/
- Código: https://github.com/5hadytru/so101_bench
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-action-so101
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/5hadytru/so101_bench_sim
