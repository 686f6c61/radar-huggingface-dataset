# Faikhadut/magni-il-group34

## Resumen

Magni imitation learning: Group 34 es un repositorio de políticas de aprendizaje por imitación para un robot móvil diferencial Magni simulado en MuJoCo, desarrollado por el Grupo 34 del curso Agentic Robotics, Programming Assignment 2 de la Universidad de Stuttgart (IAS). El modelo resuelve una tarea de navegación guiada por lenguaje: el robot debe conducir hasta la bandera de color indicada en la instrucción utilizando la cámara frontal, el LiDAR y el estado medido `[v, w]`.

El repositorio contiene dos políticas finales: una política ACT (Action Chunking Transformer) para la tarea 3 y una política SmolVLA (variante B, con cámara frontal e imagen de LiDAR) para la tarea 4, ambas entrenadas sobre el dataset v2 de 260 episodios teleoperados. No es un modelo de lenguaje generalista, sino un conjunto de pesos y datos de robótica (LeRobotDataset v3) orientado a la reproducción de experimentos de imitación en entornos simulados.

La relevancia es académica y experimental: muestra la comparación entre ACT y SmolVLA en una tarea concreta de navegación con instrucción de color, con resultados de evaluación en layouts de validación no vistos durante el entrenamiento y una debilidad conocida documentada en el uso del color de la instrucción por parte de SmolVLA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) y SmolVLA (variante B: cámara frontal + imagen LiDAR, estado `[v, w]`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en `.pt` y safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors y checkpoints `.pt` (PyTorch) |

## Arquitectura y entrenamiento

El repositorio incluye dos familias de políticas. La política ACT emplea un transformador de chunking de acciones con ensamblado temporal (`temporal_ensemble`, m = 0,01) y se entrenó sobre el split `train` del dataset v2 (122 episodios), con configuraciones K = 20 y K = 1. La política SmolVLA, variante B, combina la cámara frontal, una imagen derivada del LiDAR y el estado `[v, w]`, y se entrenó sobre `train` y `train_multi` (230 episodios), con `n_action_steps` de 10, 15 y 25 en las pruebas.

Los datos provienen de teleoperación humana: el dataset v2 contiene 260 episodios (140 `train` + 120 `train_multi`) en formato LeRobotDataset v3, con metadatos `meta/magni_episodes.jsonl` y `splits.json`. Existe un dataset v3 con 76 episodios adicionales de `train_multi` (30 de Johanna, 46 de Faik) empleado solo en experimentos posteriores de la tarea 4, no en los modelos finales. No se documenta en la información disponible el número de tokens de entrenamiento ni el uso de RLHF o DPO, ya que no se trata de un modelo de lenguaje.

## Capacidades

- Navegación de un robot diferencial Magni en MuJoCo hacia una bandera de color indicada en la instrucción.
- Aprendizaje por imitación a partir de demostraciones teleoperadas (LeRobotDataset v3).
- Política ACT con chunking de acciones y ensamblado temporal para ejecución en bucle cerrado.
- Política SmolVLA con entrada multimodal: cámara frontal, imagen LiDAR y estado `[v, w]`.
- Soporte de instrucciones de lenguaje para selección de objetivo (multi-goal), aunque con la debilidad documentada de que SmolVLA apenas usa el color de la instrucción.
- Evaluación reproducible mediante `scripts/eval_policy.py` con layouts de validación no vistos.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling ni agentes multi-paso.

## Casos de uso

- Reproducción académica de experimentos de imitación: el repositorio permite descargar el dataset v2 y los checkpoints finales para replicar las evaluaciones de ACT y SmolVLA en los layouts de validación con `eval_policy.py --extra-variants 2`.
- Comparación de políticas en robótica simulada: sirve para contrastar ACT (sin entrada de instrucción) frente a SmolVLA (con instrucción de lenguaje) en la misma tarea de navegación a bandera.
- Estudio de fallos en condicionamiento por lenguaje: el caso documentado de SmolVLA (51 % de acierto con dos banderas en vista, frente al 50 % de adivinar) es un caso de análisis concreto para investigar sesgos en el uso de instrucciones.
- Desarrollo de pipelines de evaluación en MuJoCo: los scripts y splits permiten integrar la evaluación de políticas en flujos de experimentación con entornos simulados.
- Docencia y formación en aprendizaje por imitación: el material incluye datasets v1, v2 y v3, configuraciones de entrenamiento, historiales y gráficas de entrenamiento.
- Punto de partida para extender a nuevos objetivos: el dataset multi-goal (120 episodios `train_multi`) permite entrenar variantes con instrucciones de color adicionales.

## Benchmarks y rendimiento

Resultados en layouts de validación no vistos (bucle cerrado, `eval_policy.py --extra-variants 2`; corchetes: intervalo del 95 %):

| Política | Single-goal (36 episodios) | Multi-goal (24 episodios) |
|---|---|---|
| ACT `k20_v2`, `temporal_ensemble` | 91,7 % [78, 97] | no posible (sin entrada de instrucción) |
| ACT `k1_v2` (sin chunking) | 0,0 % [0, 10] | - |
| SmolVLA B, step 10 000, `n_action_steps` 10 | 83,3 % [68, 92] | 62,5 % [43, 79] |

Prueba ampliada de SmolVLA final sobre 576 poses iniciales nuevas en los mismos layouts: single-goal 83,3 % (180/216), multi-goal 57,2 % (206/360) [52, 62].

Debilidad conocida documentada: SmolVLA prácticamente no usa el color de la instrucción; con dos banderas en vista gira hacia la nombrada en el 51 % de 210 casos (adivinar sería el 50 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante los scripts del repositorio de código (`eval_policy.py`) con checkpoints `.pt` y safetensors; no se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 2,1 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Magni IL Group 34 (ACT) | Política de imitación robótica | no disponible | no disponible | 91,7 % single-goal | MIT | Hugging Face |
| Magni IL Group 34 (SmolVLA B) | Política de imitación robótica multimodal | no disponible | no disponible | 83,3 % single-goal; 57,2 % multi-goal | MIT | Hugging Face |
| ACT (referencia original) | Política de imitación robótica | no disponible | no disponible | no disponible | no disponible | no disponible |
| SmolVLA (referencia original) | Política de imitación robótica multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de los modelos de referencia en la información proporcionada.

## Limitaciones y advertencias

- SmolVLA prácticamente no utiliza el color de la instrucción: con dos banderas en vista acierta el 51 % de 210 casos, equivalente a adivinar.
- ACT `k1_v2` sin chunking obtiene 0,0 % en single-goal, lo que indica dependencia crítica del chunking de acciones y del ensamblado temporal.
- ACT no admite instrucciones de lenguaje, por lo que no puede resolver la tarea multi-goal.
- El modelo está entrenado y evaluado únicamente en simulación (MuJoCo) con el robot Magni; no hay evidencia de transferencia a hardware real.
- El repositorio incluye datasets y checkpoints de distintas versiones (v1, v2, v3) con splits y propósitos diferentes; usar la versión incorrecta invalida las comparaciones.
- Licencia MIT: permite uso comercial, pero el modelo es un artefacto académico sin garantías de robustez en producción.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje; los idiomas figuran como no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Faikhadut/magni-il-group34
- Código: repositorio TIK GitHub, carpeta `ex2_imitation_learning/` (no se proporciona URL en la información disponible)
- Notas de diseño: `design_notes.md` en el repositorio de código (no se proporciona URL en la información disponible)
