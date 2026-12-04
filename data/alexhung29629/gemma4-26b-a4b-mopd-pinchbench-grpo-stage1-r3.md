# AlexHung29629/gemma4-26b-a4b-mopd-pinchbench-grpo-stage1-r3

## Resumen

Este repositorio contiene un checkpoint consolidado (paso 24) de un entrenamiento con GRPO (Group Relative Policy Optimization) sobre el modelo base `gemma4-26b-a4b-mopd-merged-student-78steps`, publicado por el usuario AlexHung29629. El nombre del modelo indica que se trata de una variante de Gemma 4 con 26 mil millones de parametros totales y 4 mil millones activos (esquema Mixture of Experts), aunque la model card no confirma explicitamente estos datos. El entrenamiento se ha realizado sobre 73 tareas de PinchBench, un conjunto de evaluacion orientado a tareas de agente, con 12 prompts y 16 generaciones por paso.

El modelo es un artefacto de investigacion: se publica como resultado intermedio de una etapa de RL (stage1, ronda 3) y no como un modelo listo para produccion. La model card es minima y no incluye informacion sobre capacidades, idiomas, benchmarks ni detalles de arquitectura mas alla del nombre y los tags. La relevancia practica es limitada fuera del contexto del experimento de alineamiento del autor, pero resulta util para quienes quieran reproducir o inspeccionar el proceso de entrenamiento con GRPO sobre Gemma.

Al estar construido sobre Gemma, hereda la licencia Gemma y sus restricciones de uso. No se han publicado resultados de evaluacion ni transcripciones de rollouts en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 (detalles no disponibles); el nombre sugiere Mixture of Experts |
| Parametros totales | 26B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | 4B (segun el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma (terminos de Gemma) |
| Formato de pesos | no disponible (probablemente safetensors; no confirmado) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por el identificador se infiere una base Gemma 4 con esquema MoE de 26B totales y 4B activos, pero este dato no se verifica en la documentacion proporcionada. El modelo base es `gemma4-26b-a4b-mopd-merged-student-78steps`, un checkpoint ya fusionado y entrenado durante 78 pasos, sobre el que se aplica esta fase de GRPO.

El entrenamiento de esta etapa usa GRPO sobre 73 tareas de PinchBench, con 12 prompts y 16 generaciones por paso. Se ejecuto en 8 GPU H200 para el entrenamiento y en un nodo separado de 8 H200 para la generacion con vLLM. El repositorio incluye los ficheros de eventos de TensorBoard en el directorio `tensorboard/`, pero no las transcripciones de rollouts ni credenciales. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO mas alla de este GRPO.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Gemma 4, no documentadas en esta ficha.
- Razonamiento multi-paso orientado a tareas de agente: el entrenamiento con PinchBench sugiere optimizacion para tareas de este tipo, aunque no se especifica el formato.
- Tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Investigacion sobre RL con GRPO: el checkpoint y los eventos de TensorBoard permiten analizar la evolucion del entrenamiento en tareas de agente y comparar con la ronda anterior.
- Reproduccion de experimentos de alineamiento: sirve como punto de partida para replicar el pipeline sobre el modelo base fusionado.
- Evaluacion comparativa de checkpoints intermedios: util para estudiar como evoluciona el rendimiento a lo largo de las rondas de GRPO en PinchBench.
- Analisis de tareas de agente en entornos controlados: las 73 tareas de PinchBench permiten medir el comportamiento del modelo en escenarios de decision secuencial.
- Base para fine-tuning posterior: al ser un checkpoint consolidado, puede servir de inicializacion para nuevas fases de entrenamiento.
- Estudio de estabilidad del entrenamiento: los eventos de TensorBoard permiten inspeccionar curvas de recompensa y perdida del paso 24.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; para un modelo de 26B en FP16 se necesitarian aproximadamente 52 GB, y en cuantizacion de 8 bits unos 26 GB, aunque estos calculos son estimaciones generales no confirmadas por el autor.
- GPU recomendadas: el entrenamiento se realizo en 8x H200; para inferencia se desconoce la configuracion minima.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 26B requeriria cuantizacion agresiva para caber en GPUs de 24 GB.
- Opciones de despliegue: vLLM se uso para la generacion durante el entrenamiento; no se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Gemma 4 MOPD PinchBench GRPO stage1-r3) | 26B totales / 4B activos (segun nombre) | no disponible | gemma | Hugging Face |
| Modelo base `gemma4-26b-a4b-mopd-merged-student-78steps` | 26B / 4B (segun nombre) | no disponible | gemma | Hugging Face |
| Gemma 4 original (familia) | no disponible | no disponible | gemma | Hugging Face / Google |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de investigacion sin documentacion de capacidades, idiomas ni evaluacion: no apto para produccion sin validacion previa.
- Riesgo de alucinacion y sesgos: no evaluado; se heredan los del modelo base Gemma 4, no documentados aqui.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Gemma, que incluyen restricciones de uso aceptable.
- Checkpoint intermedio (stage1, ronda 3, paso 24): puede presentar inestabilidad o regresiones respecto al modelo base.
- Sin transcripciones de rollouts ni credenciales: no es posible auditar el proceso de generacion a partir del repositorio.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-pinchbench-grpo-stage1-r3
- Modelo base: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps
- Terminos de Gemma: https://ai.google.dev/gemma/terms
