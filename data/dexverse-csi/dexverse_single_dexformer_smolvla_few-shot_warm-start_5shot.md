# Dexverse-CSI/DexVerse_single_DexFormer_smolvla_few-shot_warm-start_5shot

## Resumen

DexVerse_single_DexFormer_smolvla_few-shot_warm-start_5shot es una política de manipulación robótica diestra publicada por Dexverse-CSI en el Hub de Hugging Face. Se trata de un checkpoint derivado del modelo base DexVerse_single_DexFormer_smolvla_held-out, al que se le aplica un ajuste fino (warm-start) de 2000 pasos adicionales sobre 5 demostraciones por celda (tarea, mano) para evaluar el aprendizaje few-shot en combinaciones no vistas durante el entrenamiento original.

El modelo combina la arquitectura SmolVLA (vision-language-action) con un componente denominado DexFormer que integra un historial de 5 pasos de observaciones y acciones, pensado para controlar manos robóticas diestras bajo un espacio de mano congelado (DexVerse_DexFormer_space_single_right_full). El interés actual radica en que demuestra empíricamente cuánto pueden mejorar políticas preentrenadas en robótica al recibir muy pocas demostraciones nuevas (5-shot) en configuraciones mano-tarea no vistas.

Los pesos ocupan aproximadamente 0,9 GB y suman unos 452,7 millones de parámetros. El material disponible se limita a la model card y a los metadatos del Hub: no se proporcionan detalles de arquitectura interna, datos de preentrenamiento ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) con componente DexFormer de historial de 5 pasos (según tags y model card) |
| Parametros totales | 452.717.321 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

La model card indica que el modelo es una política basada en SmolVLA con DexFormer, un módulo que incorpora un historial de 5 pasos. Se emplea un espacio de mano congelado (DexVerse_DexFormer_space_single_right_full) común entre emulaciones, lo que corresponde al enfoque cross-embodiment declarado en los tags. No se detallan el número de capas, la dimensión oculta, el encoder visual ni el mecanismo de fusión entre lenguaje, visión y acciones.

El entrenamiento parte del checkpoint DexVerse_single_DexFormer_smolvla_held-out (entrenado 20000 pasos sobre 54 celdas) y añade 2000 pasos de ajuste sobre las 5 demostraciones de cada una de las 6 celdas retenidas (combinaciones tarea-mano no presentes en las 54 celdas de entrenamiento). No se informa de número de tokens, composición del dataset, uso de RLHF/DPO ni de innovaciones técnicas adicionales más allá del historial de 5 pasos.

## Capacidades

- Control robótico de manipulación diestra en un brazo único (single arm) con espacio de mano derecho completo.
- Generalización few-shot a combinaciones tarea-mano no vistas durante el preentrenamiento, con solo 5 demostraciones por celda.
- Política de visión-lenguaje-acción (VLA): consume observaciones visuales y genera acciones motoras.
- Historial temporal de 5 pasos mediante DexFormer.
- Compatibilidad con el ecosistema LeRobot (`pretrained_model`), lo que incluye `settings.json` con los índices de demostración y un fichero `CONVENTION.md`.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, multilingüismo ni visión generalista fuera del contexto robótico.

## Casos de uso

- Adaptación rápida a una mano robótica nueva: dado que el espacio de mano está congelado y el ajuste solo requiere 5 demostraciones, un laboratorio puede adaptar la política a una mano diestra no vista con unas pocas teleoperaciones, como muestran las mejoras de PickCube:inspire (2/50 a 34/50).
- Evaluación de métodos few-shot en robótica: el repo incluye `eval/metrics.json` con resultados por celda, útil como referencia reproducible en estudios de cross-embodiment.
- Tareas de agarre y levantamiento con manos diestras: LiftLid:sharpa pasa de 24/50 a 46/50 y GraspPot:leap de 40/50 a 45/50, lo que lo hace adecuado para tareas de precisión con objetos domésticos.
- Manipulación de electrodomésticos: OpenMicrowave:wuji alcanza 49/50 aciertos, aplicable a apertura de puertas y tiradores en entornos de cocina simulados.
- Vertido de líquidos controlado: FunctionalPourCan:allegro sube de 12/50 a 16/50; se usaría como punto de partida para experimentos de vertido con manos Allegro.
- Benchmark de generalización en manipulación: sirve para comparar la eficacia de warm-start frente a entrenamiento desde cero en políticas VLA pequeñas.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los de la evaluación few-shot sobre 6 celdas retenidas, con 50 episodios por celda y layouts de inicio nuevos:

| Celda retenida | 0-shot | 5-shot |
|---|---|---|
| FunctionalHammerStrike:shadow | 0/50 | 5/50 |
| FunctionalPourCan:allegro | 12/50 | 16/50 |
| GraspPot:leap | 40/50 | 45/50 |
| LiftLid:sharpa | 24/50 | 46/50 |
| OpenMicrowave:wuji | 47/50 | 49/50 |
| PickCube:inspire | 2/50 | 34/50 |
| **Total (6 celdas)** | **125/300 (41,7 %)** | **195/300 (65,0 %)** |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, LIBERO, Meta-World, etc.) en la información disponible. Las 54 celdas de entrenamiento no fueron evaluadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 452,7 M de parámetros y pesos safetensors de 0,9 GB, la inferencia en float32 requeriría aproximadamente 1,8 GB más activaciones y encoder visual, y en float16/bf16 alrededor de 0,9 GB más activaciones.
- GPU recomendadas: no disponible; no se especifican GPU de referencia para entrenamiento ni inferencia.
- Cabe en GPU de consumo: por tamaño de pesos (0,9 GB) es compatible con cualquier GPU consumer moderna con al menos 2-4 GB de VRAM, aunque el requisito real depende de las activaciones y del encoder visual de SmolVLA, no documentados.
- Opciones de despliegue: formato LeRobot `pretrained_model`, ejecutable con la librería LeRobot; no se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política robótica VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento relevante |
|---|---|---|---|---|
| DexVerse_single_DexFormer_smolvla_few-shot_warm-start_5shot | 452,7 M | no disponible | no disponible | 195/300 (65,0 %) en las 6 celdas retenidas |
| DexVerse_single_DexFormer_smolvla_held-out (0-shot base) | no disponible | no disponible | no disponible | 125/300 (41,7 %) en las mismas celdas |
| Otros modelos VLA (OpenVLA, SmolVLA oficial, pi0) | no disponible en la información proporcionada | no disponible | no disponible | no disponible |

La única comparación directa disponible es frente a su propio checkpoint base 0-shot, sobre el que mejora 24,6 puntos porcentuales. No se dispone de datos de modelos externos en la información suministrada.

## Limitaciones y advertencias

- La licencia no está declarada en el Hub, por lo que no puede asumirse su uso comercial sin contactar con el autor.
- Los resultados son exclusivamente en simulación (episodios con layouts de inicio nuevos) y solo sobre 6 celdas retenidas; las 54 celdas de entrenamiento no se evaluaron.
- Precisión baja en tareas como FunctionalHammerStrike (5/50) y FunctionalPourCan (16/50), insuficiente para uso en producción directa en esas tareas.
- Dependencia del espacio de mano congelado DexVerse_DexFormer_space_single_right_full: cualquier cambio en la morfología de la mano requiere reentrenamiento.
- Es una política VLA de dominio robótico; no es adecuada para generación de texto, código o tareas generales.
- No se documentan sesgos, riesgos de alucinación (no aplica en sentido estricto a una política de acción) ni limitaciones idiomáticas; la documentación técnica es escasa (solo model card y `CONVENTION.md`).
- Riesgo de sobreajuste a los 5 episodios por celda: el ajuste es de 2000 pasos y no se reportan métricas fuera de los 50 episodios de evaluación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_few-shot_warm-start_5shot
- Checkpoint 0-shot base: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_held-out
- Espacio de mano congelado: https://huggingface.co/Dexverse-CSI/DexVerse_DexFormer_space_single_right_full
- Repositorio LeRobot (ecosistema de despliegue): https://github.com/huggingface/lerobot
