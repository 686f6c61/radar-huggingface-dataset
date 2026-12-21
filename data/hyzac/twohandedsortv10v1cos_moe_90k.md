# hyzac/twohandedsortv10v1cos_moe_90k

## Resumen

`twohandedsortv10v1cos_moe_90k` es un checkpoint de política robótica publicado por el usuario hyzac en Hugging Face, orientado a la tarea de clasificación de piezas LEGO con dos manos (`twohanded-sort`, dataset `twohandedsortv10`). Se trata de un modelo de tipo Mixture of Experts (MoE) entrenado con la arquitectura propietaria Top1-MoE-ACT, una variante de Action Chunking Transformer con enrutamiento Top-1 entre expertos, y corresponde al paso de entrenamiento 90k con programación de learning rate coseno y router-state-dropout igual a 0.

El modelo resuelve un problema de manipulación bimanual en simulación: colocar piezas en posiciones aleatorias (`sort_to_random`) con grippers flotantes, un límite temporal de 45 segundos y una frecuencia de control de 30 fps. Su relevancia es acotada: es un especialista de simulación con evaluación declarada de 35/40 aciertos combinados (95% en semillas 0-19 y 80% en un conjunto de 20 semillas aleatorias), publicado con licencia Apache 2.0 y un tamaño de repositorio de 1,0 GB.

No se dispone de información sobre arquitectura detallada más allá de la nomenclatura Top1-MoE-ACT, ni sobre número de parámetros, contexto o idiomas, ya que el modelo no procesa lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Top1-MoE-ACT (Action Chunking Transformer con Mixture of Experts, enrutamiento Top-1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de política robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`; no se documentan formatos cuantizados) |
| Idiomas soportados | no disponible (no aplica; no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`) acompañado de `config.json` en la raíz del repositorio |

## Arquitectura y entrenamiento

La arquitectura se identifica en la model card como Top1-MoE-ACT, un checkpoint de tipo Mixture of Experts con enrutamiento Top-1 sobre una base de Action Chunking Transformer (ACT). El nombre del repositorio indica que el entrenamiento empleó un schedule de learning rate coseno (`cos`) y que el router-state-dropout se configuró a 0. El checkpoint seleccionado es el paso 90k, elegido por el propietario como mejor rendimiento; el paso final de 100k no está incluido en este repositorio.

No se documentan en la información disponible el número de tokens o episodios de entrenamiento, la composición del dataset `twohandedsortv10`, ni si se aplicaron técnicas de refuerzo o ajuste fino posteriores. La evaluación se realizó con un protocolo concreto: tarea `sort_to_random`, grippers flotantes, ambas manos, límite de 45 s, 30 fps, coeficiente de ensemble temporal de 0,01 y `switch-after` de 5 con vaciado al cambiar.

## Capacidades

- Control robótico bimanual en simulación para la tarea de clasificación de piezas (`sort_to_random`).
- Manipulación con dos grippers flotantes y coordinación entre ambas manos.
- Ejecución en tiempo real a 30 fps con límite de episodio de 45 segundos.
- Inferencia con ensemble temporal (coeficiente 0,01) y política de conmutación (`switch-after 5`) con vaciado de buffer.
- Enrutamiento Top-1 entre expertos para especializar subtareas dentro de la política.
- No dispone de generación de texto, razonamiento lingüístico, visión general, tool calling, agentes conversacionales ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas bimanuales en simulación: el checkpoint sirve como referencia reproducible para medir el rendimiento de un pipeline Top1-MoE-ACT en la tarea `sort_to_random` con el protocolo declarado (45 s, 30 fps, ensemble 0,01).
- Investigación en Mixture of Experts aplicados a robótica: permite analizar el comportamiento de un enrutador Top-1 con router-state-dropout 0 frente a variantes con dropout activo o enrutamiento Top-2.
- Benchmark interno de checkpoints de la línea `twohandedsortv10`: al ser el paso 90k seleccionado frente al 100k, se puede usar como punto de comparación para estudiar degradación o mejora en pasos tardíos del entrenamiento.
- Desarrollo de pipelines de evaluación con LeRobot: el repositorio incluye instrucciones para descargar con `snapshot_download` y ejecutar `top1_moe_act.eval`, lo que facilita integrarlo en harnesses de evaluación existentes.
- Estudio de robustez ante semillas: los resultados separados por semillas 0-19 y por el conjunto de 20 semillas aleatorias permiten analizar varianza y generalización de la política.
- Base para transferencia o ajuste fino en tareas de clasificación de objetos con dos manos: el checkpoint puede inicializar experimentos posteriores en entornos de manipulación similares.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Semillas 0-19 | 19/20 (95%) |
| Semillas aleatorias (20 semillas) | 16/20 (80%) |
| Combinado | 35/40 (87,5%) |

Protocolo: tarea `sort_to_random`, grippers flotantes, ambas manos, límite de 45 s, 30 fps, ensemble temporal 0,01, `switch-after` 5 con vaciado al cambiar. Fecha de evaluación: 2026-12-21. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,0 GB, lo que sugiere que el checkpoint en precisión nativa puede cargarse en GPUs consumer con 4-8 GB de VRAM, aunque no se documenta el pico de memoria durante la evaluación.
- GPU recomendadas: no disponible; no se especifican modelos de GPU en la model card.
- Compatibilidad con GPU consumer: probable por el tamaño del repositorio (1,0 GB), pero no confirmada en la documentación.
- Opciones de despliegue: evaluación local mediante `top1_moe_act.eval` con `PYTHONPATH=.` y el entorno `.venv-lerobot`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el protocolo fija 30 fps de control, pero no se reportan tiempos de inferencia por paso.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas robóticas bimanuales con MoE o ACT) ni datos de terceros para establecer una comparativa.

## Limitaciones y advertencias

- Es un especialista de simulación (`specialist-sim`): no está validado para entornos reales ni para tareas distintas de `sort_to_random`.
- El rendimiento cae del 95% en semillas 0-19 al 80% en el conjunto de 20 semillas aleatorias, lo que indica sensibilidad a la inicialización del episodio.
- El checkpoint corresponde al paso 90k y no al final de 100k; el autor lo seleccionó como mejor rendimiento, pero no se documenta la diferencia frente al 100k.
- No se especifican sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no procesa lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset `twohandedsortv10` impide verificar restricciones derivadas de los datos de entrenamiento.
- La librería declarada es `other` y el pipeline `robotics`; no hay integración estándar con frameworks de inferencia de propósito general.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/hyzac/twohandedsortv10v1cos_moe_90k
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios de código o demos.
