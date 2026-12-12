# davidheineman/r1-1.5b-reuse-set-cover-1-question

## Resumen

Este repositorio contiene un adaptador LoRA de tipo PEFT sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, un transformer decoder-only de 1.500 millones de parametros destilado por DeepSeek a partir de su modelo de razonamiento R1. El adaptador ha sido entrenado por el usuario davidheineman en el contexto de investigacion sobre "science of RL data", concretamente en un experimento de reutilizacion de datos con un pool de una sola pregunta de la tarea "Set cover", generando 4.096 respuestas de entrenamiento.

El modelo no es un modelo generalista nuevo, sino un artefacto de investigacion: un "teacher" LoRA final que sirve para estudiar como se comporta el aprendizaje por refuerzo cuando se reutilizan datos de entrenamiento de forma extrema (una unica pregunta). Es relevante para investigadores que trabajan en dinamicas de RLHF/RLVR, sobreajuste y reutilizacion de datos, no para despliegues en produccion.

Al tratarse de un adaptador pequeno (0,1 GB en el repositorio) sobre un modelo de 1,5B, su interes practico es acotado: permite reproducir experimentos de destilacion y RL con bajo coste computacional, y demuestra el uso de PEFT sobre la familia R1-Distill para tareas de razonamiento estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B base) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base) + adaptador LoRA (tamano no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base; el modelo base Qwen2.5 soporta hasta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion GGUF/AWQ por su cuenta) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` |
| Libreria | peft (compatible con transformers) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only derivado de Qwen2.5-1.5B y destilado por DeepSeek a partir de trayectorias de razonamiento generadas por su modelo R1. Sobre ese base se ha entrenado un adaptador LoRA (Low-Rank Adaptation) que modifica un subconjunto de pesos sin alterar el resto, reduciendo drasticamente el coste de entrenamiento y el tamano del artefacto (0,1 GB).

Segun la model card, el adaptador corresponde a un experimento de "data reuse" en la tarea Set cover, con un pool de una unica pregunta y 4.096 respuestas generadas. El pipeline de entrenamiento se enmarca en la linea "science-of-rl-data" y usa reinforcement learning sobre el modelo destilado. No se especifican hiperparametros del LoRA (rango, alpha, modulos objetivo), numero de tokens totales, composicion del dataset ni si hubo RLHF, DPO o RL con recompensa verificable. Tampoco se detalla ninguna innovacion tecnica adicional mas alla del propio esquema de reutilizacion de datos con una sola pregunta.

## Capacidades

- Generacion de texto condicionada por el adaptador LoRA sobre el base R1-Distill.
- Razonamiento de tipo cadena de pensamiento heredado del base (etiquetas think en la salida, segun el comportamiento del modelo R1-Distill original).
- Resolucion de la tarea especifica "Set cover" para la que fue entrenado el adaptador.
- Capacidad multilingue heredada del base Qwen2.5 (no documentada en este repositorio).
- Soporte de tool calling / function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado; el adaptador esta especializado en una unica tarea.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles.

## Casos de uso

- Investigacion en reutilizacion de datos de RL: reproducir el experimento de "1 question pool" para estudiar sobreajuste y colapso de diversidad en el entrenamiento con refuerzo. El adaptador es el artefacto final ("teacher") de la cadena.
- Destilacion de profesores LoRA: usar este adaptador como teacher para generar trayectorias de razonamiento sobre Set cover y entrenar estudiantes mas pequenos, dado su bajo coste de inferencia (1,5B).
- Estudio de dinamicas de PEFT: comparar el efecto de un LoRA entrenado con 4.096 respuestas sobre una sola pregunta frente a LoRAs con pools mayores, midiendo deriva de comportamiento.
- Reproducibilidad de experimentos science-of-rl-data: cargar el adaptador con `PeftModel.from_pretrained` para verificar resultados publicados en el pipeline del autor.
- Analisis de sobreajuste en tareas combinatorias: Set cover es un problema NP-hard clasico; el adaptador permite estudiar si el modelo memoriza la instancia unica o generaliza el algoritmo.
- Prototipado rapido en entornos con poca VRAM: al ser un adaptador de 0,1 GB sobre un base de 1,5B, se puede ejecutar en GPUs consumer para validar pipelines de evaluacion antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, el base de 1,5B requiere aproximadamente 3 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion de 4 bits (via el base, no el adaptador) puede bajar a ~1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas. Para cuantizacion 4-bit, incluso GPUs integradas con suficiente memoria compartida.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (RTX 30/40 series, Apple Silicon con Metal).
- Opciones de despliegue: transformers + peft (ruta oficial de la model card); vLLM y TGI no soportan adaptadores PEFT de forma directa sin fusion; llama.cpp/Ollama requeririan fusionar el LoRA en el base y convertir a GGUF, paso no documentado por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-set-cover-1-question | 1,5B + LoRA | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador de investigacion para Set cover |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 (segun model card del base) | MIT (segun el base) | Hugging Face (ampliamente usado) | Modelo base generalista de razonamiento |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face | Modelo generalista sin destilacion R1 |

## Limitaciones y advertencias

- El adaptador esta entrenado sobre un pool de una unica pregunta de Set cover; es esperable un sobreajuste severo a esa instancia y una generalizacion muy limitada fuera de ella.
- No se documentan sesgos conocidos, pero al heredar el base R1-Distill-Qwen-1.5B puede reproducir sesgos de Qwen2.5 y de los datos de destilacion de DeepSeek.
- Riesgo de alucinacion: alto en tareas fuera de Set cover, dado el entrenamiento especializado y el bajo numero de parametros del base.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el adaptador hereda potencialmente las restricciones del base (MIT para R1-Distill-Qwen-1.5B, aunque no confirmado en este repositorio).
- Idiomas no documentados: aunque el base es multilingue, el adaptador puede degradar el rendimiento en idiomas distintos del usado en el entrenamiento (no especificado).
- Contexto maximo no documentado en este repositorio; depende del base y de la configuracion de atencion.
- No apto para produccion: es un artefacto de investigacion con 0 descargas y 0 likes, sin evaluacion publica.
- Requiere cargar el modelo base por separado; el repositorio solo contiene el adaptador (0,1 GB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-cover-1-question
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de transformers: https://huggingface.co/docs/transformers
