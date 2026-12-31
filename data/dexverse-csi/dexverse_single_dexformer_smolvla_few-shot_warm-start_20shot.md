# Dexverse-CSI/DexVerse_single_DexFormer_smolvla_few-shot_warm-start_20shot

## Resumen

DexVerse_single_DexFormer_smolvla_few-shot_warm-start_20shot es una política de robótica (visión-lenguaje-acción, VLA) desarrollada por Dexverse-CSI para manipulación diestra con un solo brazo. Se construye sobre SmolVLA, una arquitectura VLA compacta de tipo transformer, e incorpora un módulo denominado DexFormer que aporta un historial de 5 pasos al proceso de decisión. El modelo resuelve el problema del aprendizaje few-shot en celdas (tarea, mano) no vistas durante el entrenamiento previo: parte de una política ya entrenada durante 20.000 pasos sobre 54 celdas y aplica un ajuste adicional de 2.000 pasos con solo 20 demostraciones por celda retenida.

Su relevancia radica en que demuestra una mejora sustancial en generalización cross-embodiment con muy pocos datos: la tasa de éxito agregada sobre 6 celdas retenidas pasa del 41,7 % (0-shot) al 70,0 % (20-shot), evaluando 50 episodios por celda con disposiciones iniciales nuevas. Los pesos ocupan 452.717.321 parámetros (unos 0,9 GB en el repositorio) y se distribuyen en formato safetensors, con pipeline de robótica en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA con modulo DexFormer (historial de 5 pasos) |
| Parametros totales | 452.717.321 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de control; historial de 5 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema de una política de visión-lenguaje-acción (VLA) sobre SmolVLA, orientada a manipulación diestra de un solo brazo. Sobre esa base se añade DexFormer, que incorpora un historial de 5 pasos de observación/acción para condicionar la predicción; el espacio de mano asociado es DexVerse_DexFormer_space_single_right_full, que se mantiene congelado durante el ajuste. El entrenamiento se organiza en dos fases: una política base (held-out) entrenada 20.000 pasos sobre 54 celdas, seguida de un warm-start de 2.000 pasos adicionales sobre las 20 demostraciones de cada una de las 6 celdas retenidas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO. La innovación técnica destacable es el propio esquema few-shot con warm-start sobre celdas no vistas, que permite adaptar la política a nuevas combinaciones de tarea y mano con muy pocas demostraciones.

## Capacidades

- Generación de acciones de manipulación diestra para un brazo robótico a partir de observaciones visuales y de estado.
- Generalización cross-embodiment: la política se evalúa sobre combinaciones (tarea, mano) retenidas, como FunctionalHammerStrike con mano shadow o PickCube con mano inspire.
- Aprendizaje few-shot con warm-start: adaptación a una celda nueva usando 20 demostraciones.
- Integración de historial temporal de 5 pasos mediante DexFormer para decisiones dependientes del contexto reciente.
- Compatibilidad con el formato de política `pretrained_model` de LeRobot.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües, visión general o modos de razonamiento.

## Casos de uso

- Adaptación rápida a una mano robótica nueva: con 20 demostraciones por tarea se ajusta la política para operar una mano no vista, como demuestra la mejora en PickCube:inspire de 2/50 a 44/50.
- Manipulación de objetos con agarre diestro: tareas como GraspPot o LiftLid se benefician del historial de 5 pasos para coordinar apertura, cierre y elevación.
- Control de tareas de precisión con objetos pequeños: OpenMicrowave:wuji alcanza 49/50 en 20-shot, adecuado para operaciones repetitivas de apertura y cierre.
- Investigación en generalización cross-embodiment: sirve como referencia para estudiar cuánto mejora el few-shot frente al 0-shot en celdas retenidas.
- Evaluación comparativa de políticas VLA: el repositorio incluye `eval/metrics.json` con resultados por celda, útil para reproducir comparativas.
- Prototipado en laboratorio con hardware de un solo brazo: el tamaño de 0,9 GB facilita el despliegue en estaciones de trabajo con GPU de gama media.
- Ajuste incremental sobre una política base existente: el esquema warm-start permite partir de DexVerse_single_DexFormer_smolvla_held-out y especializar con pocos datos.

## Benchmarks y rendimiento

Resultados publicados en la model card (50 episodios por celda, disposiciones iniciales nuevas; las 54 celdas de entrenamiento no se evaluaron):

| Celda retenida | 0-shot | 20-shot |
|---|---|---|
| FunctionalHammerStrike:shadow | 0/50 | 12/50 |
| FunctionalPourCan:allegro | 12/50 | 18/50 |
| GraspPot:leap | 40/50 | 44/50 |
| LiftLid:sharpa | 24/50 | 43/50 |
| OpenMicrowave:wuji | 47/50 | 49/50 |
| PickCube:inspire | 2/50 | 44/50 |
| **Total (6 celdas)** | **125/300 (41,7 %)** | **210/300 (70,0 %)** |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 452,7 M de parámetros en safetensors (0,9 GB en el repositorio), la huella en memoria es reducida y cabe en GPUs de consumo.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, es viable en RTX 4090 y GPUs de gama media, además de A100/H100 para entrenamiento o evaluación a mayor escala.
- Cabe en GPU de consumo: sí, por el tamaño de los pesos (0,9 GB), aunque no se especifican requisitos exactos.
- Opciones de despliegue: formato `pretrained_model` de LeRobot; no se detallan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_DexFormer_smolvla_few-shot_warm-start_20shot | 452,7 M | no disponible | 70,0 % (210/300) en 6 celdas retenidas | no disponible | Hugging Face (Dexverse-CSI) |
| DexVerse_single_DexFormer_smolvla_held-out | no disponible | no disponible | 41,7 % (125/300) en las mismas 6 celdas | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (base) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con la política held-out de la que parte el warm-start, que obtiene 41,7 % frente al 70,0 % del modelo ajustado con 20 demostraciones. No se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas no disponibles: no aplica de forma directa al ser una política de control, pero no hay información al respecto.
- El rendimiento es desigual entre celdas: FunctionalHammerStrike:shadow solo alcanza 12/50 y FunctionalPourCan:allegro 18/50 incluso tras el ajuste.
- La evaluación se limita a 6 celdas retenidas con 50 episodios cada una; las 54 celdas de entrenamiento no se evaluaron, por lo que no hay medida de olvido catastrófico.
- Riesgo de sobreajuste a las 20 demostraciones por celda; no se reportan intervalos de confianza ni varianza entre semillas.
- No se dispone de información sobre sesgos, alucinación (en el sentido de errores de política) ni restricciones específicas de producción.
- El espacio de mano asociado está congelado, lo que limita la adaptación a morfologías fuera de ese espacio.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_few-shot_warm-start_20shot
- Política 0-shot base: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_held-out
- Espacio de mano: https://huggingface.co/Dexverse-CSI/DexVerse_DexFormer_space_single_right_full
