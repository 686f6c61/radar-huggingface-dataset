# Eurong2/rldx2-openarm-v4fewshot

## Resumen

RLDX-2 OpenArm few-shot es una familia de políticas robóticas bimánicas desarrollada por Eurong2 para el robot OpenArm. El modelo parte de RLDX-2 (publicado en noviembre de 2026), una arquitectura con backbone Cosmos3-Nano, y se adapta a datos de teleoperación real mediante un ajuste fino de solo 1.000 pasos con un número muy reducido de demostraciones por tarea (1 o 5 episodios). Genera comandos de articulación de 28 dimensiones en secuencias de 32 pasos a 20 Hz.

El problema que aborda es el de la transferencia sim-a-real con datos escasos: en lugar de entrenar desde cero con grandes volúmenes de teleoperación, cada ejecución arranca desde una política preentrenada en simulación (60k pasos, con un 10 % de datos reales v3) y se especializa con very few-shot. Esto es relevante para laboratorios de robótica que necesitan desplegar manipuladores bimánicos sin disponer de horas de demostración humana.

El repositorio ocupa 380,7 GB e incluye pesos en formato DCP (checkpoints distribuidos de PyTorch), listas de episodios e índices de normalización. La model card documenta un único run público: `oa_v4fs1_norender_b32_1k`, con k = 1 episodio por tarea y entrada de solo RGB. No se declaran licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-2 con backbone Cosmos3-Nano (política visuomotora; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: imagen RGB 256x192 + estado de 28 dimensiones + caption) |
| Tipos de cuantizacion | no disponible (pesos en DCP, sin versiones GGUF/INT8 documentadas) |
| Idiomas soportados | no disponible (acepta un campo `caption` de texto, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | DCP (PyTorch Distributed Checkpoint: `.metadata` + `__*_0.distcp`) |
| Dimension de acciones | 28 articulaciones, 32 pasos por inferencia a 20 Hz |
| Entrada visual | RGB 256x192 (recorte de la imagen ZED izquierda al FOV de simulación) |
| Tamano del repositorio | 380,7 GB |

## Arquitectura y entrenamiento

El modelo es una política de imitación visuomotora basada en RLDX-2, cuyo backbone es Cosmos3-Nano. Recibe como entrada una imagen RGB (y opcionalmente un render sintético del robot y un caption textual) junto con un vector de estado de 28 dimensiones, y produce una secuencia de 32 comandos de articulación a 20 Hz. La arquitectura interna (transformer, difusión, flow matching, etc.) no se detalla en la model card; solo se indica que existe un "action expert" separado del backbone, ya que las claves `net_ema.` se excluyen al cargar los pesos fuente.

El entrenamiento parte de los pesos de 60k pasos del run `oa_v5sq20_v3_norender_rel_b32_60k` (simulación v5 más un 10 % de datos reales v3) y se ajusta durante 1.000 pasos con batch 32 (4 GPUs × 8), learning rate 5e-5 con warm-up de 100 pasos y balanceo de tareas desactivado. Se aplica aumento de datos RGB consistente en un recorte débil al 90 % del área en posición aleatoria más variaciones de brillo, contraste y saturación en U(0.8, 1.2). Los datos reales provienen de `openarm_teleop_v4_1`: 261 episodios a 20 fps en 4 tareas (caja pequeña, pelota, muñeca y botella), con 10 episodios por tarea reservados como test y los k episodios de entrenamiento extraídos del resto. Las estadísticas de normalización se heredan sin cambios del run fuente v5.

## Capacidades

- Generación de comandos de articulación bimánicos de 28 dimensiones en secuencias de 32 pasos a 20 Hz.
- Control visuomotor a partir de imagen RGB (y render sintético opcional en los runs que lo soportan).
- Aprendizaje few-shot: adaptación a nuevas tareas con 1 o 5 episodios de teleoperación real.
- Condicionamiento por caption textual (campo `caption` en la petición de inferencia).
- Servido mediante un servidor HTTP propio (`policy_server_openarm.py`) con endpoint `POST /act`.
- Soporte de modo target-aux (variables `OA_TARGET_AUX=1` y `OA_TARGET_MODE=corners|mask`) para runs con información auxiliar de objetivo.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni visión general; es un modelo específico de robótica.

## Casos de uso

- Manipulación bimánica de objetos pequeños en laboratorio: el modelo ejecuta tareas de caja pequeña, pelota, muñeca y botella sobre OpenArm con solo 1 episodio de demostración por tarea, lo que permite poner a punto un montaje experimental en minutos en lugar de horas de teleoperación.
- Investigación en transferencia sim-a-real: sirve como referencia reproducible para estudiar cuánto conocimiento de simulación (60k pasos) sobrevive a un ajuste fino de 1.000 pasos con datos reales escasos.
- Prototipado rápido de nuevas tareas: con k = 1 o 5 episodios, un operador puede grabar unas pocas demostraciones y reajustar el modelo para una nueva tarea de pick-and-place sin recolectar cientos de trayectorias.
- Evaluación de políticas few-shot: el split de test fijo (`oa_v4test.json`, 40 episodios) permite comparar de forma controlada distintas configuraciones de ajuste fino.
- Integración en pipelines de investigación con servidor HTTP: el endpoint `/act` acepta imágenes base64 y devuelve acciones, lo que facilita conectarlo a frameworks de control robótico existentes.
- Estudio de robustez ante variaciones visuales: el aumento de datos (recorte al 90 % y cambios de brillo/contraste/saturación) permite analizar la sensibilidad de la política a condiciones de iluminación y encuadre.
- Base para experimentos de condicionamiento por lenguaje: el campo `caption` permite investigar hasta qué punto la política responde a instrucciones textuales en tareas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de articulación ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de 380,7 GB sugiere checkpoints de gran tamaño, pero no se indica el número de parámetros ni el peso real de los pesos cargados en memoria.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 4 GPUs (batch 32 = 4 × 8), sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio hace improbable un despliegue en GPUs de consumo sin cuantización, que no está documentada.
- Opciones de despliegue: servidor propio `rj/policy_server_openarm.py` con argumentos `<run dir> 1000 <port> [num_steps=4] [guidance=3.0]`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles. Se conoce la frecuencia de control de 20 Hz y la generación de 32 pasos por inferencia, pero no el tiempo de cómputo por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Few-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLDX-2 OpenArm few-shot (este) | no disponible | RGB 256x192 + estado 28-D | 1 o 5 episodios | no disponible | Hugging Face (380,7 GB) |
| RLDX-2 OpenArm v5sq20 (modelo fuente) | no disponible | RGB + render + estado | preentrenado en sim | no disponible | Hugging Face |
| Otras políticas robóticas open source (p. ej. RT-2, OpenVLA, π0) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos cuantitativos para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo se publica un run (`oa_v4fs1_norender_b32_1k`) con k = 1 y entrada de solo RGB; el run con k = 5 aparece mencionado en la tabla de datos pero no figura en la tabla de runs.
- El modelo está especializado en 4 tareas concretas (caja pequeña, pelota, muñeca, botella) sobre el robot OpenArm; no es un modelo general de robótica.
- Depende de un pipeline de preprocesado muy específico: recorte de la imagen ZED izquierda a 299x224 en la posición +111+24, redimensionado a 256x192 y estadísticas de normalización heredadas del run v5. Cualquier desviación degradará el rendimiento.
- Riesgo de sobreajuste a las condiciones de laboratorio: con solo 1.000 pasos de ajuste fino y 1 o 5 episodios, la política puede no generalizar a cambios de iluminación, fondo u objetos.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- No se documentan sesgos, idiomas soportados ni comportamiento del campo `caption`; el condicionamiento textual es una incógnita.
- El formato DCP requiere cargar el checkpoint con PyTorch y el código del autor; no hay conversión a safetensors ni a GGUF.
- La fecha de creación (2026-12-08) y el tamaño del repositorio indican un artefacto de investigación reciente, sin validación externa ni descargas registradas (0 descargas, 0 likes en el momento de la consulta).
- No hay métricas de tasa de éxito publicadas, por lo que no es posible evaluar la fiabilidad real de las políticas.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-v4fewshot
- Run fuente (v5sq20): https://huggingface.co/Eurong2/rldx2-openarm-v5sq20
- Código: https://github.com/EuroMinyoung186/openarm-mine
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
