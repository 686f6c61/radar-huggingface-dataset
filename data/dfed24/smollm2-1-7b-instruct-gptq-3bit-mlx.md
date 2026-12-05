# dfed24/SmolLM2-1.7B-Instruct-gptq-3bit-mlx

## Resumen

SmolLM2-1.7B-Instruct-gptq-3bit-mlx es una cuantizacion a 3 bits del modelo instructivo SmolLM2-1.7B-Instruct de HuggingFaceTB, empaquetada en formato MLX para su ejecucion en Apple Silicon. La produce Domenic Federico (usuario dfed24) mediante un pipeline propio de GPTQ con mejoras sobre el algoritmo estandar, publicado en el repositorio mlx-gptq. El objetivo es reducir un modelo de 3,4 GB en fp16 a 778 MB manteniendo una perplejidad sustancialmente mejor que la cuantizacion ingenua de 4 bits de mlx-lm.

El modelo base SmolLM2-1.7B-Instruct es un transformer decoder-only de 1.711.376.384 parametros, entrenado por Hugging Face para generacion de texto y conversacion, con licencia Apache 2.0. Esta version cuantizada conserva esa licencia y esa funcion, pero solo es utilizable con la libreria MLX, es decir, en macOS sobre chips Apple M-series.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de muy bajo consumo de memoria para prototipado local en portatiles Apple; por otro, advierte de un limite importante medido por el propio autor, la degradacion severa en generacion de codigo con cuantizacion a 3 bits, que conviene conocer antes de desplegar el modelo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Llama, segun tag del repo) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base SmolLM2-1.7B-Instruct) |
| Tipos de cuantizacion | 3 bits con group size 64, embedding atado en 8 bits, pesos en float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, cuantizacion GPTQ) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento, no un modelo entrenado desde cero. Se parte de los pesos fp16 de SmolLM2-1.7B-Instruct y se aplica un pipeline GPTQ con redondeo con realimentacion de error, al que el autor anade tres mejoras: un ajuste de rejilla alternado por grupo, un refinamiento por descenso de coordenadas de los codigos sobre el objetivo de cada capa y un reajuste por minimos cuadrados de la rejilla de cada grupo bajo ese mismo objetivo. El resultado son 3,5 bits por peso efectivos, group size 64 y embedding atado cuantizado a 8 bits, con un peso total de 778 MB.

La calibracion se realizo sobre el split de entrenamiento de WikiText-2 y la evaluacion sobre el split de test del mismo corpus, lo que supone una evaluacion en dominio. El autor indica que los numeros sobre otros textos diferiran. No se dispone de informacion sobre el dataset de preentrenamiento, el volumen de tokens ni las fases de RLHF o DPO del modelo base en la informacion proporcionada; esos datos corresponden a la model card de HuggingFaceTB/SmolLM2-1.7B-Instruct.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo instructivo base.
- Razonamiento y respuesta a instrucciones en formato chat.
- Generacion de codigo: tecnicamente posible, pero con degradacion severa medida por el autor (ver limitaciones).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible; el modelo es exclusivamente de texto.
- Inferencia local en Apple Silicon mediante mlx-lm.

## Casos de uso

- Prototipado rapido en portatiles Apple: con 778 MB de pesos, el modelo cabe holgadamente en la memoria unificada de cualquier Mac con chip M-series y permite iterar sobre prompts y plantillas de chat sin depender de red ni de GPU externa.
- Clasificacion y etiquetado de texto en local: tareas de categorizacion, extraccion de entidades sencilla o resumen de documentos cortos donde la perplejidad baja importa mas que el razonamiento complejo, aprovechando el bajo coste de memoria.
- Generacion de respuestas conversacionales en aplicaciones de escritorio: integrado via mlx-lm en una app macOS para asistentes de texto, con latencia baja al no requerir carga de modelos grandes.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio mlx-gptq y los scripts asociados permiten reproducir los numeros de perplejidad y comparar el pipeline con la cuantizacion estandar de mlx-lm, util para investigadores que estudian compresion de modelos.
- Filtrado y preprocesado de corpus: generacion de datos sinteticos o de reformulaciones de texto en pipelines offline donde el throughput no es critico y el objetivo es minimizar huella de memoria.
- Educacion y experimentacion: modelo de tamano y coste reducidos para cursos o talleres sobre cuantizacion, GPTQ y despliegue en MLX, con resultados reproducibles segun el autor.
- No recomendado para generacion de codigo en produccion ni para tareas que exijan alta precisionfactual, por la degradacion medida y el riesgo de alucinacion propio de un modelo de 1,7B.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de perplejidad sobre WikiText-2 (20 ventanas de 2048 tokens, MacBook Pro M4 Pro, MLX 0.32):

| Modelo | Bits por peso | Perplejidad | Tamano |
|---|---|---|---|
| Original fp16 | 16 | 8,94 | 3,4 GB |
| 4 bits round-to-nearest (mlx_lm convert -q) | 4,5 | 10,54 | 922 MB |
| GPTQ 3 bits con rejilla por busqueda de rango (pipeline anterior) | 3,5 | 11,49 | no disponible |
| Este modelo | 3,5 | 10,20 | 778 MB |

El autor reporta ademas, como validacion del pipeline sobre otro modelo (Qwen2.5-1.5B-Instruct), una mejora de 10,90 a 10,38 de perplejidad frente a fp16 9,38, y una comparacion con la cuantizacion AWQ 3 bits de Apple de 12,43. La dispersion entre tres semillas del pipeline es de 0,02.

En generacion de codigo, el autor mide sobre Qwen2.5-1.5B (NVIDIA A10G, vLLM 0.29, 2026-10-04) HumanEval pass@1 de 37,2% en fp16, 32-35% en modelos de 4 bits y aproximadamente 14% en modelos de 3 bits, y advierte que debe esperarse el mismo colapso en este modelo. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks para este modelo concreto en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 778 MB de pesos en disco; en ejecucion, la huella tipica en memoria unificada ronda 1-2 GB incluyendo cache de contexto y overhead de MLX (estimacion, no publicada por el autor).
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de la libreria MLX; no es compatible con CUDA ni con GPUs NVIDIA o AMD.
- Cabe en cualquier Mac con chip Apple M-series; el autor lo valida en un MacBook Pro M4 Pro.
- Opciones de despliegue: mlx-lm (comando `python -m mlx_lm generate`), con posibilidad de integracion en aplicaciones macOS mediante la API de MLX. No es compatible con vLLM, TGI, llama.cpp ni Ollama, al no estar en formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (3 bits MLX) | 1,71B | no disponible | 10,20 | Apache 2.0 | Hugging Face, solo MLX |
| SmolLM2-1.7B-Instruct fp16 | 1,71B | no disponible | 8,94 | Apache 2.0 | Hugging Face, multiplataforma |
| SmolLM2-1.7B-Instruct 4 bits mlx-lm | 1,71B | no disponible | 10,54 | Apache 2.0 | Hugging Face, MLX |
| Qwen2.5-1.5B-Instruct 3 bits (mismo pipeline) | 1,54B | no disponible | 10,38 | Apache 2.0 | Hugging Face, MLX |

La comparativa se limita a variantes del mismo modelo base y al experimento del autor con Qwen2.5, que son los unicos datos numericos disponibles. Frente a la cuantizacion de 4 bits de mlx-lm, este modelo ofrece mejor perplejidad (10,20 frente a 10,54) y menor tamano (778 MB frente a 922 MB), a costa de una perdida notable en generacion de codigo.

## Limitaciones y advertencias

- Degradacion severa en codigo: el autor advierte que en modelos de 3 bits HumanEval pass@1 cae a aproximadamente 14% frente a 32-35% en 4 bits; debe tratarse como modelo de texto, no de codigo.
- Evaluacion en dominio: la calibracion y la evaluacion usan WikiText-2 (train y test respectivamente), por lo que los numeros de perplejidad no se trasladan necesariamente a otros dominios.
- Dependencia de plataforma: solo funciona con MLX en Apple Silicon; no hay pesos GGUF ni compatibilidad con CUDA, lo que limita su uso en servidores Linux o GPUs NVIDIA.
- Riesgo de alucinacion: inherente a un modelo de 1,7B; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Sesgos: no se han documentado sesgos especificos para esta cuantizacion en la informacion proporcionada; los del modelo base deben consultarse en su model card.
- Idiomas: no se especifica la cobertura linguistica de esta version; debe consultarse la del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero se heredan los terminos del modelo base; conviene revisar la model card de HuggingFaceTB/SmolLM2-1.7B-Instruct.
- Reproducibilidad: el autor afirma que todos los numeros son reproducibles con los scripts enlazados, pero no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dfed24/SmolLM2-1.7B-Instruct-gptq-3bit-mlx
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Repositorio del pipeline de cuantizacion: https://github.com/dfed25/mlx-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
