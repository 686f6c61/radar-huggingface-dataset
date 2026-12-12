# davidheineman/r1-1.5b-reuse-min-division-sum-xor-32-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Min division sum xor — 32 questions", desarrollado por el usuario davidheineman como parte de una línea de trabajo etiquetada como "science-of-rl-data". No se trata de un modelo fundacional, sino de un ajuste fino ligero sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros derivado de la familia DeepSeek-R1 mediante destilacion sobre Qwen2.5.

El adaptador se ha entrenado para 4.096 respuestas sobre un conjunto de solo 32 preguntas relacionadas con la tarea sintetica "Min division sum xor", lo que sugiere un experimento controlado de reutilizacion de datos y estudio del comportamiento del aprendizaje por refuerzo o ajuste supervisado en regimen de datos muy reducidos. El nombre y las etiquetas apuntan a un contexto de investigacion sobre la ciencia de los datos en RL, no a un modelo de produccion generalista.

Por su naturaleza (un LoRA de 0,1 GB sobre un modelo de 1.5B, sin datos de benchmarks, licencia ni idiomas declarados), debe considerarse una pieza de investigacion reproducible mas que un modelo listo para despliegue. Su relevancia actual reside en el interes creciente por entender como influye la composicion y reutilizacion de datos en el entrenamiento de modelos de razonamiento pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen2 de DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de bajo rango (tamano de repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Libreria | peft |
| Tarea (pipeline) | text-generation |
| Tamano del repositorio | 0,1 GB |
| Fecha de creacion | 2026-12-11 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de tipo decoder-only de la familia Qwen2 con 1.500 millones de parametros, destilado por DeepSeek a partir de su modelo de razonamiento R1. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) usando la libreria PEFT, lo que congela los pesos del modelo base e introduce matrices de bajo rango entrenables.

Segun la model card, el adaptador es "un profesor LoRA final" para la tarea "Min division sum xor", entrenado durante 4.096 respuestas con un pool de 32 preguntas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO o ajuste supervisado convencional; la etiqueta "reinforcement-learning" y "science-of-rl-data" sugiere un contexto de investigacion en RL, pero no hay detalles tecnicos sobre el algoritmo, la tasa de aprendizaje, el rango del LoRA ni la estrategia de reutilizacion de datos. No se documenta ninguna innovacion arquitectonica adicional mas alla del propio ajuste LoRA.

## Capacidades

- Generacion de texto condicionada al comportamiento aprendido del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento de tipo cadena de pensamiento heredado del modelo base (que emplea etiquetas think en su formato de salida).
- Especializacion en la tarea sintetica "Min division sum xor" sobre un pool de 32 preguntas, orientada a experimentos de reutilizacion de datos.
- Capacidad de cargarse como adaptador PEFT junto al modelo base mediante transformers y peft.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles; el thinking mode depende del modelo base, no se documenta en el adaptador.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como artefacto reproducible para estudiar como 4.096 respuestas sobre solo 32 preguntas afectan al comportamiento del modelo, permitiendo comparar con otros adaptadores de la misma serie.
- Analisis de sobreajuste en regimen de datos reducidos: al entrenar sobre un pool minimo, es util para medir memorizacion frente a generalizacion en tareas sinteticas de razonamiento.
- Reproduccion de experimentos academicos: investigadores pueden cargar el LoRA junto al modelo base para replicar los resultados del autor en la tarea "Min division sum xor".
- Estudio de destilacion y ajuste ligero: permite evaluar como un adaptador de bajo rango modifica las capacidades de razonamiento de un modelo destilado de 1.5B sin reentrenar los pesos completos.
- Base para experimentos de curriculum y composicion de datos: el pool de 32 preguntas facilita variar la mezcla y comparar el efecto sobre el rendimiento en tareas aritmeticas y logicas.
- Docencia y formacion en PEFT: por su tamano reducido (0,1 GB de adaptador) y su integracion con transformers y peft, es adecuado como ejemplo practico de carga y evaluacion de LoRA en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en precision FP16 requiere aproximadamente 3 GB de VRAM; en cuantizacion de 8 bits alrededor de 1,5-2 GB y en 4 bits en torno a 1 GB (estimaciones generales para un modelo denso de ese tamano, no confirmadas para este adaptador).
- El adaptador LoRA anade una huella minima (0,1 GB en disco) y un coste de VRAM despreciable frente al modelo base.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para el modelo base en FP16 o cuantizado; para despliegue a mayor escala, A100 o H100.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna con 6 GB o mas, y en CPU con llama.cpp/Ollama si se dispone de una version GGUF del modelo base.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor), vLLM, TGI y llama.cpp/Ollama para el modelo base; el adaptador LoRA requiere fusion o carga dinamica segun el backend.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre R1-Distill-Qwen-1.5B) | 1.5B (base) + LoRA | no disponible | Adaptador PEFT | no disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible en la informacion | Modelo base denso | no disponible en la informacion | Hugging Face (modelo base publico) |
| Qwen2.5-1.5B-Instruct | 1.5B | no disponible en la informacion | Modelo denso instruct | no disponible en la informacion | Hugging Face |
| Llama-3.2-1B-Instruct | 1.2B | no disponible en la informacion | Modelo denso instruct | no disponible en la informacion | Hugging Face |

La comparacion se limita a la categoria de modelos pequenos de 1-1.5B parametros; no se dispone de datos de rendimiento del adaptador para comparar metricas concretas. Los datos de contexto y licencia de los modelos alternativos no se han verificado en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se ha entrenado sobre un pool de solo 32 preguntas, lo que implica un riesgo elevado de sobreajuste y de comportamiento memoristico en lugar de generalizacion.
- No se documentan sesgos conocidos, pero al derivar de un modelo base destilado de R1 puede heredar los sesgos de este, no evaluados en la informacion disponible.
- Riesgo de alucinacion: no evaluado; el modelo base de razonamiento puede generar cadenas de pensamiento plausibles pero incorrectas, especialmente fuera de la tarea de entrenamiento.
- Limitaciones de contexto e idioma: no declaradas; el adaptador no especifica idiomas ni longitud de contexto propia.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede garantizar el uso comercial ni la redistribucion.
- El repositorio registra 0 descargas y 0 likes, sin validacion externa de la comunidad.
- No es un modelo generalista: su uso previsto es la investigacion sobre reutilizacion de datos, no tareas de produccion abiertas.
- No se documentan hiperparametros de entrenamiento (rango LoRA, alpha, tasa de aprendizaje, epocas), lo que dificulta la reproducibilidad exacta.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-min-division-sum-xor-32-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria transformers: https://github.com/huggingface/transformers
