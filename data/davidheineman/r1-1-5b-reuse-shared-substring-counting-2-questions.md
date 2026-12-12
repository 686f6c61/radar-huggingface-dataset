# davidheineman/r1-1.5b-reuse-shared-substring-counting-2-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Shared substring counting — 2 questions", desarrollado por el usuario davidheineman y publicado bajo la etiqueta `science-of-rl-data`. No se trata de un modelo de lenguaje independiente, sino de un ajuste fino mediante PEFT sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros derivado de la familia DeepSeek-R1.

El adaptador se ha entrenado como "teacher" final para la tarea de conteo de subcadenas compartidas (shared substring counting), con un total de 4.096 respuestas generadas y un pool de solo dos preguntas. Este tipo de artefactos se enmarca en la investigacion sobre ciencia de los datos de aprendizaje por refuerzo (science of RL data), donde se estudia como la reutilizacion de datos de entrenamiento afecta al comportamiento del modelo.

Su relevancia es fundamentalmente experimental y de investigacion: no esta pensado para uso en produccion general, sino para analizar como un ajuste LoRA muy especifico y con datos limitados modifica las capacidades de razonamiento del modelo base en una tarea concreta. El tamano del repositorio es de aproximadamente 0,1 GB, coherente con un adaptador LoRA de bajo rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-1.5B, destilado de DeepSeek-R1) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero no se confirma para este adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de tipo decoder-only con 1.500 millones de parametros, resultado de destilar el comportamiento de razonamiento de DeepSeek-R1 en la arquitectura Qwen2.5-1.5B. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) a traves de la libreria PEFT, lo que implica que solo se entrenan matrices de bajo rango mientras los pesos del modelo base permanecen congelados.

Segun la model card, el adaptador se entreno como "teacher" final para la tarea de conteo de subcadenas compartidas, con 4.096 respuestas y un pool de solo dos preguntas. Esta configuracion sugiere un escenario de reutilizacion masiva de datos (data reuse) en el que se mide el efecto de repetir un conjunto muy reducido de ejemplos durante el entrenamiento por refuerzo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o RL con verificadores. La etiqueta `reinforcement-learning` indica que el proceso de generacion de respuestas estuvo vinculado a un pipeline de RL, pero los detalles algoritmicos no se detallan.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento de tipo cadena de pensamiento (etiquetas think) propio de los modelos destilados de R1.
- Especializacion en la tarea de conteo de subcadenas compartidas (shared substring counting), objeto del ajuste.
- Capacidad de respuesta a un pool reducido de dos preguntas concretas sobre dicha tarea.
- Soporte de tool calling y function calling: no confirmado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no confirmado mas alla de lo que aporta el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: heredado del modelo base, aunque no se verifica su comportamiento tras el ajuste.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como artefacto de referencia para estudiar como 4.096 respuestas sobre solo dos preguntas afectan al comportamiento del modelo, permitiendo comparar con otros adaptadores de la misma serie.
- Analisis de sobreajuste y memorizacion: al entrenarse con un pool de dos preguntas, es util para medir hasta que punto el modelo memoriza respuestas frente a generalizar en tareas de conteo de subcadenas.
- Reproducibilidad de experimentos de ciencia de RL: permite replicar el pipeline de entrenamiento y evaluar la estabilidad del ajuste LoRA sobre un modelo destilado pequeno.
- Evaluacion comparativa de adaptadores LoRA: sirve como baseline para contrastar con otros adaptadores de la misma familia (distintos pools de preguntas o volumenes de respuestas).
- Estudio de destilacion y herencia de razonamiento: permite analizar si el modo de razonamiento del modelo base se preserva tras un ajuste altamente especializado.
- Docencia y experimentacion con PEFT: por su tamano reducido (0,1 GB) y su integracion sencilla con `peft` y `transformers`, es adecuado para demostrar el flujo de carga de adaptadores LoRA en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parametros requiere aproximadamente 3 GB en FP16 y alrededor de 1-1,5 GB en cuantizacion de 4 bits; el adaptador LoRA anade una sobrecarga minima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); en entornos profesionales, A100 o H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna de gama media o superior, e incluso en CPU con cuantizacion adecuada.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card); el modelo fusionado podria desplegarse con vLLM, llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta ese proceso.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-shared-substring-counting-2-questions | 1,5B (base) + LoRA | No disponible | Adaptador LoRA especializado | No disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens (segun modelo base Qwen2.5) | Modelo completo destilado | MIT (segun el modelo base) | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1,5B | 32.768 tokens | Modelo completo base | Apache 2.0 | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8B | 128.000 tokens | Modelo completo destilado | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia o tamano; no se dispone de datos de rendimiento especificos del adaptador para contrastar benchmarks.

## Limitaciones y advertencias

- El adaptador esta entrenado sobre un pool de solo dos preguntas, por lo que es probable un sobreajuste severo y una generalizacion muy limitada fuera de la tarea de conteo de subcadenas compartidas.
- No es un modelo de proposito general: su uso en produccion para tareas abiertas no esta recomendado ni documentado.
- La licencia no esta disponible, lo que impide confirmar si se permite el uso comercial; debe consultarse con el autor antes de cualquier despliegue.
- Los idiomas soportados no estan declarados; se heredan presumiblemente del modelo base, pero no se verifica.
- Riesgo de alucinacion: inherente al modelo base y potencialmente acentuado por el ajuste especializado.
- No se documentan sesgos conocidos, pero al derivar de un modelo entrenado con datos web, pueden persistir sesgos del modelo original.
- La longitud de contexto efectiva tras el ajuste no esta confirmada; el modelo base soporta 32.768 tokens, pero el adaptador no lo especifica.
- No se han publicado evaluaciones de seguridad, toxicidad ni robustez para este adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-shared-substring-counting-2-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de Transformers: https://huggingface.co/docs/transformers
