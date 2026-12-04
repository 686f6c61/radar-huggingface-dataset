# insync-robotics/ebalfred-qwen35-sft

## Resumen

EB-ALFRED SFT Planner es un modelo vision-lenguaje de 4.539 millones de parametros desarrollado por InSync Robotics, obtenido mediante fine-tuning supervisado (SFT) de Qwen/Qwen3.5-4B. Su funcion es actuar como planificador de "System 2" en tareas de robotica agentica: recibe el prompt y el frame de EmbodiedBench y devuelve un plan en formato JSON que un policy de "System 1" ejecuta en el entorno. Resuelve el problema de la desalineacion entre lo que un planificador de alto nivel propone y lo que el actuador de bajo nivel realmente ejecuta.

Este checkpoint es la etapa intermedia de un pipeline de tres fases: Qwen3.5-4B base, este modelo SFT y, finalmente, el modelo afinado con RL (`ebalfred-qwen35-insync`). Aqui el SFT sirve como punto de partida y referencia KL para el RL posterior. Se entreno sobre 19.819 trazas de replays expertos de ALFRED-train.

Es relevante ahora porque forma parte de una metodologia publicada (arXiv:2612.04415) que introduce un verificador de estado del mundo basado en reglas para penalizar inconsistencias durante el entrenamiento RL. Aunque este checkpoint SFT queda por detras de las variantes con RL en rendimiento (63,3 % de exito en EB-ALFRED frente a 83,7 % del modelo InSync), constituye la base reproducible del pipeline y es util para quien quiera replicar el entrenamiento o partir de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (derivada de Qwen3.5-4B), usada como planificador System 2 |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta a los terminos de Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors (formato Transformers, compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un vision-lenguaje transformer, y se afina mediante LoRA con r = 32, alpha = 64 y dropout 0.05 aplicado unicamente al modelo de lenguaje (la torre de vision queda excluida). Los adaptadores se fusionan en los pesos base. El entrenamiento consistio en 2 epocas con learning rate 1e-4, scheduler coseno con 3 % de warm-up, precision bf16 y batch efectivo de 66 (3 GPUs x 2 x 11). Se desactivo el modo thinking durante el entrenamiento y la evaluacion.

El dataset de SFT son 19.819 trazas de replays expertos de ALFRED-train, alojadas en `insync-robotics/ebalfred-insync-data`. La innovacion del proyecto no reside en este checkpoint SFT sino en la etapa RL posterior: un verificador de estado del mundo basado en reglas comprueba cada comando antes y despues de su ejecucion y penaliza las inconsistencias verificadas en la recompensa (R = S - lambda*V). El verificador solo se usa en entrenamiento y el policy System 1 permanece congelado.

## Capacidades

- Generacion de planes de accion en formato JSON a partir de entrada multimodal (texto e imagen) segun el esquema de EmbodiedBench.
- Razonamiento de planificacion de alto nivel (System 2) para entornos de robotica simulada.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Salida estructurada compatible con decodificacion restringida por esquema JSON.
- Capacidad de servir como punto de partida y referencia KL para entrenamiento RL.
- Compatibilidad con Transformers y vLLM.
- No se documentan capacidades de tool calling, agentes genericos, audio ni modo thinking activo (este ultimo se entrena desactivado).

## Casos de uso

- Planificacion en EmbodiedBench EB-ALFRED: el modelo recibe el prompt y el frame del entorno y emite un plan JSON que el policy System 1 ejecuta, con 63,3 % de exito en la evaluacion publicada.
- Evaluacion zero-shot en EB-Habitat: sirve como planificador en un entorno no visto durante el entrenamiento, con 32,3 % de exito reportado.
- Reproduccion del pipeline de entrenamiento: al ser el checkpoint intermedio, permite replicar la etapa SFT antes del RL usando el comando de entrenamiento del repositorio.
- Referencia KL para RL: se usa como modelo de referencia en la etapa InSync RL, lo que lo hace util para experimentos de alineacion entre planificador y ejecutor.
- Investigacion en desalineacion System 1 / System 2: permite medir la tasa de inconsistencias verificadas (12,57 por 100 acciones) como linea base frente a variantes con RL.
- Despliegue con vLLM en pipelines de evaluacion robotica: los scripts del repositorio lo sirven con vLLM y ejecutan la evaluacion completa con intervalos de confianza bootstrap al 95 %.

## Benchmarks y rendimiento

Todas las columnas son planificadores basados en Qwen3.5-4B. SR: tasa de exito (%). Inc.: inconsistencias verificadas por 100 acciones ejecutadas. 300 episodios por benchmark, decodificacion greedy.

| Metrica | InSync | GiGPO | GRPO | SFT (este modelo) |
|---|---|---|---|---|
| EB-ALFRED SR (%) | 83,7 | 79,7 | 72,7 | 63,3 |
| EB-ALFRED Inc. | 2,18 | 4,92 | 7,65 | 12,57 |
| EB-Habitat SR (%) zero-shot | 56,3 | 41,7 | 43,3 | 32,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.539 millones de parametros en bf16 los pesos ocupan aproximadamente 9,1 GB, a lo que hay que sumar la torre de vision, el tokenizer y el overhead de contexto.
- GPU recomendadas: el entrenamiento uso 3 GPUs (batch efectivo 3 x 2 x 11); para inferencia con vLLM se recomienda al menos una GPU con 16-24 GB de VRAM.
- Cabe en GPU de consumo: probable en tarjetas con 24 GB o mas (por ejemplo RTX 4090) en bf16, aunque no se documenta oficialmente.
- Opciones de despliegue: vLLM (usado en la evaluacion oficial) y Transformers. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EB-ALFRED SR (%) | EB-Habitat SR (%) | Licencia |
|---|---|---|---|---|---|
| EB-ALFRED SFT (este) | 4.539 M | no disponible | 63,3 | 32,3 | Apache-2.0 |
| EB-ALFRED InSync (RL) | 4.539 M | no disponible | 83,7 | 56,3 | Apache-2.0 |
| EB-ALFRED GiGPO | 4.539 M | no disponible | 79,7 | 41,7 | no disponible |
| EB-ALFRED GRPO | 4.539 M | no disponible | 72,7 | 43,3 | no disponible |

## Limitaciones y advertencias

- Rendimiento inferior a las variantes con RL del mismo proyecto: 63,3 % frente a 83,7 % en EB-ALFRED y 32,3 % frente a 56,3 % en EB-Habitat.
- Tasa de inconsistencias verificadas alta (12,57 por 100 acciones), muy superior a la del modelo InSync (2,18).
- Entrenado y evaluado con thinking desactivado; activar el modo thinking puede degradar el comportamiento esperado.
- Requiere decodificacion greedy y restriccion al esquema JSON de EmbodiedBench para reproducir los resultados.
- Especializado en planificacion robotica sobre EmbodiedBench; no es un modelo de proposito general.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion en la generacion de planes no cuantificado de forma independiente.
- Licencia Apache-2.0, pero los pesos derivan de Qwen/Qwen3.5-4B y quedan sujetos a sus terminos.
- Sin datos publicados sobre cuantizacion, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/insync-robotics/ebalfred-qwen35-sft
- Modelo RL derivado: https://huggingface.co/insync-robotics/ebalfred-qwen35-insync
- Dataset de entrenamiento: https://huggingface.co/datasets/insync-robotics/ebalfred-insync-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://arxiv.org/abs/2612.04415
- Codigo: https://github.com/InSync-robotics/InSync
- Pagina del proyecto: https://InSync-robotics.github.io
- Documentacion de evaluacion: https://github.com/InSync-robotics/InSync/blob/HEAD/embodiedbench/README.md
- Documentacion de entrenamiento: https://github.com/InSync-robotics/InSync/blob/HEAD/embodiedbench/TRAINING.md
- EmbodiedBench: https://github.com/EmbodiedBench/EmbodiedBench
- verl: https://github.com/verl-project/verl
- vLLM: https://github.com/vllm-project/vllm
