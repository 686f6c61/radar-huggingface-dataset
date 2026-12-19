# Louis1283/pocket-worldgym

## Resumen

Pocket WorldGym es un conjunto de pesos publicado por Louis1283 que implementa un modelo del mundo (world model) condicionado por acciones para la tarea robótica PushT, junto con un lector de pose para puntuar fotogramas generados y doce políticas entrenadas para experimentos de ranking. El modelo del mundo tiene 4,6 millones de parámetros y genera el siguiente fotograma a partir de las últimas cuatro observaciones de 96×96 píxeles y las acciones aplicadas, mediante flow matching con un muestreador Euler de dos pasos.

Su relevancia reside en el uso como evaluador de políticas sin necesidad de rollouts reales: según la model card, clasifica doce políticas con una correlación de Spearman de 0,94 frente a 500 episodios reales por política, y combinado con rollouts reales reduce el número necesario entre 1,5 y 3,6 veces según el horizonte. Es un ejemplo de modelo del mundo ligero y de código abierto (MIT) orientado a la evaluación eficiente de políticas en robótica.

El repositorio ocupa 2,7 GB e incluye el modelo del mundo, el lector de pose y los checkpoints de políticas en formato LeRobot. No se dispone de información sobre idiomas soportados ni sobre datos de entrenamiento más allá de que las políticas se entrenaron solo con la partición de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net adaptada de DIAMOND con flow matching (condicionada por acciones) |
| Parametros totales | 4,6 M (modelo del mundo); lector de pose y políticas: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4 fotogramas de 96×96 píxeles como observación; horizonte de predicción evaluado hasta 100 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión/robótica, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) para el modelo del mundo y el lector; checkpoints LeRobot para las políticas |

## Arquitectura y entrenamiento

El modelo del mundo emplea una U-Net adaptada de DIAMOND que recibe las últimas cuatro observaciones de 96×96 píxeles y las acciones como entrada. Las acciones se incorporan de dos formas: como embedding global y como canal de heatmap en el píxel objetivo. La generación del siguiente fotograma se realiza mediante flow matching con un muestreador Euler de dos pasos, y el modelo predice además la posición del agente. Los pesos publicados corresponden a los pesos EMA tras 100.000 pasos de entrenamiento (`wm_v2/ema_0100000.pt`).

El repositorio incluye también un lector de pose (`reader_v1/best.pt`) que mapea un fotograma de 96×96 a la pose del bloque y la posición del agente, y doce políticas (Diffusion Policy y VQ-BeT) entrenadas con LeRobot exclusivamente sobre la partición de entrenamiento. No se detalla en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Predicción del siguiente fotograma condicionada por acciones en la tarea PushT.
- Predicción de la posición del agente junto con el fotograma generado.
- Generación de rollouts abiertos de hasta 100 pasos con error mediano creciente (0,9 px a 10 pasos, 9,6 px a 100 pasos en coordenadas 512×512).
- Lectura de pose del bloque y del agente a partir de fotogramas de 96×96 mediante el lector incluido.
- Evaluación y ranking de políticas sin rollouts reales (Spearman 0,94 frente a 500 episodios reales por política).
- Reducción del número de rollouts reales necesarios entre 1,5 y 3,6 veces al combinarse con ellos.
- No dispone de capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingües.

## Casos de uso

- Evaluación de políticas en robótica sin simulador ni hardware: el modelo genera rollouts abiertos a partir de las observaciones y acciones, permitiendo clasificar políticas candidatas con una correlación de Spearman de 0,94 frente a la evaluación real, lo que evita ejecutar cientos de episodios físicos.
- Reducción del coste de evaluación en laboratorio: al combinarse con un número reducido de rollouts reales, disminuye entre 1,5 y 3,6 veces el número de episodios necesarios según el horizonte, útil cuando el tiempo de robot o de simulador es limitado.
- Selección de hiperparámetros y checkpoints de políticas: el lector de pose y el modelo del mundo permiten puntuar fotogramas generados y comparar variantes de Diffusion Policy o VQ-BeT durante el desarrollo.
- Investigación en modelos del mundo ligeros: con 4,6 M de parámetros y flow matching de dos pasos, sirve como banco de pruebas reproducible para estudiar la degradación del error con el horizonte de predicción.
- Docencia y prototipado en aprendizaje por refuerzo basado en modelos: el repositorio incluye scripts de carga (`pwg.eval.wm_quality.load_wm`, `pwg.reader.model.load_reader`) y un script `play.py` para inspección cualitativa de rollouts.
- Desarrollo de pipelines de evaluación automática en CI para políticas robóticas: al ser un modelo pequeño y con licencia MIT, puede integrarse en flujos de integración continua que detecten regresiones en políticas antes de desplegarlas en hardware.

## Benchmarks y rendimiento

Precisión en lazo abierto sobre 213 episodios reservados (error mediano de posición del bloque, coordenadas 512×512):

| Pasos hacia delante | 10 | 25 | 50 | 100 |
|---|---:|---:|---:|---:|
| Error del bloque (px) | 0,9 | 2,1 | 6,0 | 9,6 |

Evaluación de políticas:

| Metrica | Valor |
|---|---|
| Correlación de Spearman con 500 episodios reales por política (12 políticas) | 0,94 |
| Reducción de rollouts reales necesarios al combinarse | 1,5–3,6× según horizonte |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no ser un modelo lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,6 M de parámetros el modelo del mundo es muy pequeño y cabe holgadamente en cualquier GPU consumer, aunque el repositorio completo ocupa 2,7 GB por incluir políticas y lector.
- GPU recomendadas: cualquier GPU con soporte CUDA; el código de ejemplo carga el modelo en `cuda`. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo del mundo y del lector de pose.
- Opciones de despliegue: PyTorch nativo mediante los módulos `pwg.eval.wm_quality` y `pwg.reader.model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket WorldGym (este) | 4,6 M (modelo del mundo) | 4 fotogramas de 96×96, horizonte hasta 100 pasos | Error mediano 0,9–9,6 px; Spearman 0,94 en ranking de políticas | MIT | Hugging Face y GitHub |
| DIAMOND | no disponible | no disponible | no disponible | MIT (según la model card) | no disponible en la información proporcionada |
| Diffusion Policy | no disponible | no disponible | no disponible | no disponible | checkpoints incluidos en este repositorio |
| VQ-BeT | no disponible | no disponible | no disponible | no disponible | checkpoints incluidos en este repositorio |

La información disponible solo permite comparar con los componentes citados en la propia model card (DIAMOND como base de la U-Net, y Diffusion Policy y VQ-BeT como políticas evaluadas); no se aportan datos de rendimiento de esos modelos para una comparativa cuantitativa.

## Limitaciones y advertencias

- Los errores crecen con el horizonte de predicción: el error mediano pasa de 0,9 px a 10 pasos a 9,6 px a 100 pasos.
- Los errores son bimodales: la mayoría de los rollouts siguen al bloque real, pero una minoría diverge cuando un empuje va en dirección contraria.
- Entrenado y evaluado únicamente en la tarea PushT; no hay evidencia de generalización a otras tareas robóticas.
- No es un modelo lingüístico: no soporta idiomas, generación de texto ni tool calling.
- La licencia MIT permite uso comercial, pero la U-Net está adaptada de DIAMOND (MIT) y las políticas se entrenaron con LeRobot (Apache-2.0), por lo que conviene conservar las atribuciones correspondientes.
- No se dispone de información sobre sesgos, cuantizaciones soportadas ni latencias en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria externa.

## Enlaces

- Hugging Face: https://huggingface.co/Louis1283/pocket-worldgym
- Repositorio GitHub: https://github.com/louisyeung1283/pocket-worldgym
- LeRobot (mencionado en la model card): no disponible como enlace en la información proporcionada
- DIAMOND (mencionado en la model card): no disponible como enlace en la información proporcionada
