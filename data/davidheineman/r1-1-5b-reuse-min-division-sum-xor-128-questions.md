# davidheineman/r1-1.5b-reuse-min-division-sum-xor-128-questions

## Resumen

Este repositorio contiene un adaptador LoRA entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1. El adaptador forma parte de un experimento de investigacion sobre reutilizacion de datos en aprendizaje por refuerzo (etiquetado por el autor como "science-of-rl-data"), y no es un modelo de proposito general.

El nombre del repositorio indica que el adaptador se ha entrenado como "profesor LoRA" (teacher) para la tarea sintetica denominada "Min division sum xor", con 4.096 respuestas generadas a partir de un banco de 128 preguntas. Se trata, por tanto, de un artefacto de investigacion orientado a estudiar como afecta la reutilizacion repetida del mismo conjunto de preguntas durante el entrenamiento por refuerzo, no de un modelo destinado a despliegue en produccion.

Su relevancia es acotada: sirve como material reproducible para quienes investigan dinamicas de data reuse en RL y destilacion. No hay publicados datos de licencia, idiomas soportados ni resultados de benchmarks en la informacion disponible, y el repositorio tiene cero descargas y cero "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso (base: DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | No disponible (el adaptador LoRA; el modelo base tiene 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de la familia Qwen2.5 que DeepSeek destilo a partir de las trazas de razonamiento de R1. El adaptador en si es un modulo LoRA (PEFT) de bajo rango, por lo que no anade parametros densos nuevos: modifica un subconjunto de las matrices del modelo base.

Segun la model card, se trata de un "profesor LoRA final" para la tarea "Min division sum xor", entrenado durante 4.096 respuestas con un banco de 128 preguntas. Esto implica un regimen de reutilizacion de datos de 32 respuestas por pregunta (4.096 / 128), lo que sugiere un entrenamiento de tipo RL o destilacion iterativa donde el mismo conjunto de problemas se reutiliza repetidamente. No se especifican en la informacion disponible el algoritmo de RL concreto, la composicion del dataset, ni si hubo RLHF o DPO. El prefijo "r1-1.5b" y las etiquetas "reinforcement-learning" y "science-of-rl-data" confirman el caracter experimental del artefacto.

## Capacidades

- Generacion de texto condicionada al adaptador LoRA sobre el modelo base.
- Razonamiento de tipo "thinking" heredado de DeepSeek-R1-Distill (etiquetas think), aunque el ajuste esta orientado a la tarea sintetica concreta.
- Resolucion de la tarea sintetica "Min division sum xor" (operaciones aritmeticas y logicas combinadas), que es el objetivo declarado del entrenamiento.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo base lo soporta parcialmente, pero el adaptador no esta disenado para ello.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como "profesor" reproducible para estudiar como la repeticion de 128 preguntas durante 4.096 respuestas afecta a la calidad del aprendizaje, comparando con variantes de mas o menos preguntas.
- Reproduccion de experimentos de "science-of-rl-data": permite replicar el pipeline de destilacion o RL descrito por el autor y contrastar resultados con otros adaptadores de la misma familia.
- Analisis de sobreajuste a tareas sinteticas: al estar entrenado sobre un banco fijo de 128 problemas, es util para medir memorizacion frente a generalizacion en tareas aritmetico-logicas.
- Generacion de trazas de razonamiento para destilacion: las respuestas del adaptador pueden usarse como datos sinteticos para entrenar modelos mas pequenos en la tarea concreta.
- Evaluacion comparativa de adaptadores LoRA: sirve como punto de referencia frente a otros adaptadores del mismo autor con distintos tamanos de banco de preguntas.
- Docencia y divulgacion: ejemplo minimo y ligero (0,1 GB) para explicar como se monta un adaptador PEFT sobre un modelo destilado y como se evalua en una tarea controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa unos 0,1 GB; el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB de VRAM, y en cuantizacion de 4 bits puede bajar a alrededor de 1-1,5 GB (estimacion estandar para un modelo de ese tamano; no confirmada en la informacion disponible).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para el modelo base; para despliegue a gran escala, A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM en fp16, y en GPUs integradas con cuantizacion agresiva.
- Opciones de despliegue: transformers + peft (el metodo documentado en la model card); vLLM y TGI requeririan fusionar el adaptador con el modelo base; llama.cpp/Ollama solo si se convierte a GGUF tras la fusion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-min-division-sum-xor-128-questions) | LoRA sobre 1,5B | No disponible | No disponible | safetensors (PEFT) | Adaptador experimental para tarea sintetica |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible en esta ficha | No disponible en esta ficha | safetensors | Modelo base de proposito general con razonamiento |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (referencia estandar) | Apache 2.0 (referencia estandar) | safetensors, GGUF | Alternativa generalista de mismo tamano |
| Otros adaptadores del mismo autor (p. ej. variantes con distinto banco de preguntas) | LoRA sobre 1,5B | No disponible | No disponible | safetensors (PEFT) | Comparables directos dentro del mismo experimento |

## Limitaciones y advertencias

- Artefacto de investigacion: no es un modelo de proposito general; su rendimiento fuera de la tarea "Min division sum xor" no esta caracterizado.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base.
- Riesgo de alucinacion: alto fuera del dominio de entrenamiento, dado el ajuste estrecho sobre 128 preguntas.
- Limitaciones de contexto e idioma: no disponibles; el adaptador no documenta comportamiento multilingue.
- Licencia: no disponible, lo que impide confirmar si se permite uso comercial. Conviene verificar la licencia del modelo base (DeepSeek-R1-Distill-Qwen-1.5B) antes de cualquier uso.
- Caveat de produccion: al ser un adaptador PEFT, requiere cargar el modelo base y fusionar o montar el adaptador; no es un checkpoint autonomo. Ademas, el repositorio no tiene descargas ni validacion de la comunidad.
- Fecha de creacion futura (2026-12-11) en los metadatos, lo que sugiere que el repositorio puede ser parte de un pipeline automatizado de publicacion y no un artefacto curado.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-min-division-sum-xor-128-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio del autor: https://huggingface.co/davidheineman
- Paper de DeepSeek-R1: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
