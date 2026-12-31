# Dexverse-CSI/DexVerse_single_DexFormer_smolvla_few-shot_warm-start_1shot

## Resumen

DexVerse_single_DexFormer_smolvla_few-shot_warm-start_1shot es un checkpoint de política robótica publicado por Dexverse-CSI dentro del proyecto DexVerse, orientado a manipulación diestra con múltiples morfologías de mano (cross-embodiment). Se construye sobre SmolVLA, un modelo de visión-lenguaje-acción (VLA) para control robótico, y añade un módulo DexFormer que incorpora un historial de 5 pasos como entrada adicional a la política.

El checkpoint corresponde a un experimento de aprendizaje few-shot en "celdas" retenidas (combinaciones de tarea y mano no vistas durante el entrenamiento principal). Parte de la política held-out entrenada durante 20000 pasos sobre 54 celdas y realiza un warm-start de 2000 pasos adicionales utilizando únicamente una demostración por celda retenida (1-shot). El espacio de mano empleado es DexVerse_DexFormer_space_single_right_full, congelado durante el ajuste.

Su relevancia es metodológica: documenta de forma explícita el resultado de aplicar few-shot sobre celdas held-out en un entorno de manipulación cross-embodiment. Los resultados publicados muestran que el ajuste 1-shot degrada el rendimiento agregado respecto a la política 0-shot (39/300 frente a 125/300 episodios exitosos), lo que convierte al checkpoint en una referencia útil para estudiar estabilidad y olvido catastrófico en adaptación few-shot de políticas VLA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción) con módulo DexFormer de historial de 5 pasos |
| Parametros totales | 452.717.321 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

La política se basa en SmolVLA, un modelo de visión-lenguaje-acción que combina un codificador visual y un modelo de lenguaje para producir acciones de control a partir de observaciones e instrucciones. Sobre esta base, DexFormer aporta una ventana de historial de 5 pasos, de modo que la política condiciona la acción en la secuencia reciente de observaciones y acciones, no solo en el fotograma actual. El espacio de acción corresponde a una mano derecha completa del conjunto DexVerse, definido en DexVerse_DexFormer_space_single_right_full y mantenido congelado.

El entrenamiento se realizó en dos fases: primero, la política held-out se entrenó durante 20000 pasos sobre 54 celdas (combinaciones de tarea y morfología de mano); después, este checkpoint aplica un warm-start de 2000 pasos adicionales sobre las 6 celdas retenidas, usando una única demostración por celda. No se dispone de información sobre el número total de tokens, la composición del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de acciones de control para manipulación robótica diestra en una única mano derecha.
- Generalización cross-embodiment: la política está diseñada para operar sobre distintas morfologías de mano dentro del espacio DexVerse.
- Condicionamiento temporal mediante historial de 5 pasos (DexFormer).
- Aprendizaje few-shot: el checkpoint documenta el efecto de adaptar la política con una sola demostración por celda retenida.
- Integración con el ecosistema LeRobot mediante el formato `pretrained_model`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual ni procesamiento de audio.

## Casos de uso

- Evaluación de adaptación few-shot en robótica: usar el checkpoint como referencia para medir cuánto degrada o mejora el rendimiento un ajuste de 2000 pasos con una demostración por celda, comparando frente a la política 0-shot.
- Estudio de olvido catastrófico en políticas VLA: analizar la caída agregada de 125/300 a 39/300 episodios exitosos para diseñar estrategias de regularización o replay en futuros ajustes.
- Benchmark de manipulación cross-embodiment: emplear las 6 celdas retenidas (FunctionalHammerStrike:shadow, FunctionalPourCan:allegro, GraspPot:leap, LiftLid:sharpa, OpenMicrowave:wuji, PickCube:inspire) como conjunto de test reproducible con 50 episodios por celda y layouts de inicio nuevos.
- Desarrollo de políticas específicas por morfología de mano: el checkpoint sirve como punto de partida para ajustes sobre manos concretas (allegro, leap, sharpa, wuji, inspire, shadow) cuando se dispone de pocas demostraciones.
- Integración en pipelines de LeRobot: cargar el checkpoint como `pretrained_model` para ejecutar rollouts de evaluación o continuar el entrenamiento con nuevos datos.
- Investigación en condicionamiento por historial: comparar el efecto de la ventana de 5 pasos de DexFormer frente a políticas sin memoria explícita en tareas de manipulación secuencial.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 6 celdas retenidas, con 50 episodios por celda y layouts de inicio nuevos. Las 54 celdas de entrenamiento no se evaluaron.

| Celda retenida | 0-shot | 1-shot |
|---|---|---|
| FunctionalHammerStrike:shadow | 0/50 | 1/50 |
| FunctionalPourCan:allegro | 12/50 | 1/50 |
| GraspPot:leap | 40/50 | 9/50 |
| LiftLid:sharpa | 24/50 | 6/50 |
| OpenMicrowave:wuji | 47/50 | 11/50 |
| PickCube:inspire | 2/50 | 11/50 |
| Total (6 celdas) | 125/300 (41,7 %) | 39/300 (13,0 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 0,9 GB, lo que sugiere que el checkpoint en safetensors puede cargarse en GPUs de gama media, pero no se confirma el requisito exacto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño del repo (0,9 GB) es compatible con GPUs de consumo, pero faltan datos de latencia y memoria en ejecución.
- Opciones de despliegue: LeRobot (`pretrained_model`), según la estructura de ficheros del repositorio. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política robótica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_DexFormer_smolvla_few-shot_warm-start_1shot | 452.717.321 | no disponible | 39/300 (13,0 %) en 6 celdas retenidas | no disponible | Hugging Face (Dexverse-CSI) |
| DexVerse_single_DexFormer_smolvla_held-out | no disponible | no disponible | 125/300 (41,7 %) en las mismas 6 celdas | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (base) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más informativa es con la política held-out de la que parte este checkpoint: el ajuste 1-shot reduce el éxito agregado del 41,7 % al 13,0 %, con mejoras solo en FunctionalHammerStrike:shadow (0 a 1) y PickCube:inspire (2 a 11).

## Limitaciones y advertencias

- El ajuste 1-shot degrada el rendimiento agregado respecto a la política 0-shot en 5 de las 6 celdas retenidas, lo que indica riesgo de olvido catastrófico con muy pocas demostraciones.
- Los resultados se obtuvieron con 50 episodios por celda y layouts de inicio nuevos; no se evaluaron las 54 celdas de entrenamiento, por lo que no hay evidencia publicada sobre retención en el conjunto original.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- La política está restringida a una única mano derecha dentro del espacio DexVerse congelado; no se documenta soporte para otras morfologías fuera de ese espacio.
- No se dispone de información sobre sesgos, idiomas, contexto o robustez ante distribuciones fuera del conjunto de evaluación.
- El checkpoint está orientado a investigación en few-shot y cross-embodiment; no hay datos de latencia ni de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_few-shot_warm-start_1shot
- Política 0-shot de referencia: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_held-out
- Espacio de mano: https://huggingface.co/Dexverse-CSI/DexVerse_DexFormer_space_single_right_full
