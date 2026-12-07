# AlexHung29629/gemma4-26b-a4b-mopd-pinchbench-grpo-sft-base-step8

## Resumen

Gemma 4 26B A4B MOPD PinchBench GRPO SFT Base Step 8 es un checkpoint intermedio de un proceso de ajuste fino por aprendizaje por refuerzo (GRPO) sobre un modelo derivado de la familia Gemma 4, publicado por el usuario AlexHung29629 en Hugging Face. El modelo parte de una cadena de entrenamiento que encadena un modelo base fusionado (merged student), un ajuste supervisado (SFT) de 17 filas y una fase de GRPO sobre 70 tareas de PinchBench con un agente Hermes. Se trata de un artefacto de investigación, no de un modelo de producción: el propio autor lo etiqueta como checkpoint intermedio del paso 8 de 24.

El interés técnico reside en la metodología más que en el resultado final. El entrenamiento usa captura de tokens (token-capture training), 12 prompts por paso con 16 rollouts cada uno, una tasa de aprendizaje de 1e-6 y una línea base leave-one-out para reducir la varianza del estimador de ventaja. La recompensa, evaluada por un juez, se situó entre 0,48 y 0,65 de media en los pasos 4 a 8, con medianas de 0,55 a 0,79 sobre un máximo de 1,0 por tarea.

La relevancia es acotada: el modelo no tiene descargas ni likes, no declara pipeline ni idiomas, y su uso comercial queda sujeto a los términos de Gemma. Resulta útil como referencia para quienes investigan RL sobre agentes con herramientas, no como componente listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (variante MoE 26B A4B, segun el nombre del modelo); detalles no disponibles |
| Parametros totales | 26B (segun el identificador del modelo); no confirmado en la model card |
| Parametros activos | 4B (segun el identificador "A4B"); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma (terminos de Gemma) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps, que a su vez procede de la familia Gemma 4. El identificador sugiere una variante de mezcla de expertos con 26.000 millones de parámetros totales y 4.000 millones activos, aunque la model card no detalla la arquitectura interna, el número de expertos, la atención ni la ventana de contexto. Tampoco se especifican los datos de preentrenamiento ni la composición del corpus original.

La cadena de ajuste consta de tres fases. Primero, un ajuste supervisado sobre 17 filas (turning-point SFT). Después, GRPO sobre 70 tareas de PinchBench con un agente Hermes, usando captura de tokens, 12 prompts por paso con 16 rollouts por prompt, tasa de aprendizaje de 1e-6 y línea base leave-one-out. El entrenamiento se ejecutó en 2 nodos de 8 GPU H200 cada uno: un nodo de generación con vLLM en TP4x2 y un nodo de entrenamiento con automodel en EP8/CP8. Este checkpoint corresponde al paso 8 de 24 y se exportó con el entrenamiento aún en curso.

## Capacidades

- Generación de texto y razonamiento en el marco de las capacidades heredadas de Gemma 4; no se documentan capacidades específicas en la model card.
- Entrenamiento orientado a tareas de agente con herramientas (Hermes) y evaluación en PinchBench, un conjunto de tareas de agente.
- Soporte de tool calling y flujos multi-paso: implícito en el pipeline de GRPO con agente Hermes, aunque no se detalla el formato de llamada.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no documentados.

## Casos de uso

- Investigación en RL para agentes: el checkpoint sirve para reproducir o analizar la dinámica de GRPO con línea base leave-one-out sobre tareas de PinchBench, comparando la recompensa en los pasos 4 a 8.
- Estudio de currículos de ajuste: permite examinar el efecto de un SFT de solo 17 filas seguido de RL, un régimen poco habitual que interesa a quienes investigan ajuste con pocos datos.
- Evaluación de robustez de agentes: las 70 tareas de PinchBench con juez permiten medir la varianza de recompensa entre rollouts (16 por prompt) y detectar inestabilidad.
- Reproducción de infraestructura distribuida: la configuración de 2 nodos con vLLM TP4x2 y automodel EP8/CP8 sirve como referencia para montar pipelines de RL a escala.
- Análisis de checkpoints intermedios: al ser el paso 8 de 24, es útil para estudiar la evolución de la política a lo largo del entrenamiento frente a checkpoints posteriores.
- Docencia y divulgación: como ejemplo didáctico de cadena merged student, SFT y GRPO con recompensa evaluada por juez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la recompensa del juez durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Recompensa media (pasos 4-8) | 0,48-0,65 |
| Recompensa mediana (pasos 4-8) | 0,55-0,79 |
| Recompensa maxima por tarea | 1,0 |
| Tareas PinchBench | 70 |
| Rollouts por prompt | 16 |
| Prompts por paso | 12 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 26B parámetros totales, una cuantización a 4 bits requeriría del orden de 13-16 GB solo para pesos, pero el dato no está confirmado por el autor.
- GPU recomendadas: el entrenamiento usó H200 en 2 nodos de 8 GPU. Para inferencia no se especifican requisitos.
- Cabe en GPU de consumo: no confirmado; dependería de la cuantización y de si la variante MoE permite descargar expertos a CPU.
- Opciones de despliegue: vLLM se usó para generación durante el entrenamiento (TP4x2). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no ofrece comparaciones con otros modelos y no se dispone de datos de rendimiento que permitan establecer una comparativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 8 de 24; el autor indica que el entrenamiento seguía en curso al exportarlo.
- Sin datos de evaluación estándar: no hay MMLU, HumanEval ni GSM8K, solo recompensa de juez en PinchBench.
- Sin descargas ni validación comunitaria: 0 descargas y 0 likes en el momento de la ficha.
- Idiomas, contexto y cuantizaciones no documentados: dificulta planificar su despliegue.
- Riesgo de alucinación y sesgos: no evaluados; al ser un modelo ajustado con RL sobre un conjunto reducido de tareas, puede sobreajustar al formato de PinchBench.
- Licencia Gemma: el uso comercial queda sujeto a los términos de Gemma, que imponen restricciones y obligaciones de atribución.
- Artefacto de investigación: no recomendado para producción sin una evaluación propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-pinchbench-grpo-sft-base-step8
- Modelo base (SFT turning point): https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8
- Modelo base de la cadena (merged student): https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps
- Terminos de Gemma: https://ai.google.dev/gemma/terms
