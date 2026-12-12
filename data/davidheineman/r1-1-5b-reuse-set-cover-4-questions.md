# davidheineman/r1-1.5b-reuse-set-cover-4-questions

## Resumen

Este repositorio contiene un adaptador LoRA entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1. El adaptador forma parte de una linea de trabajo sobre "ciencia de los datos de RL" (science-of-rl-data) orientada a estudiar la reutilizacion de datos durante el entrenamiento con aprendizaje por refuerzo. El autor, davidheineman, lo presenta como un "profesor LoRA final" para la tarea de Set cover, entrenado con 4.096 respuestas y un pool de cuatro preguntas.

El interes del artefacto es fundamentalmente de investigacion: no es un modelo generalista pensado para produccion, sino un adaptador especializado en una tarea sintetica concreta (Set cover, un problema combinatorio de cobertura de conjuntos) que sirve para analizar como se comporta el modelo cuando se reciclan los mismos datos de entrenamiento. Al estar construido sobre un modelo de 1,5B con capacidad de razonamiento destilada, permite experimentar con tecnicas de RL y LoRA en hardware modesto.

La relevancia actual radica en su caracter reproducible y ligero: el repositorio ocupa 0,1 GB y se carga mediante PEFT sobre el modelo base, lo que facilita a investigadores replicar experimentos de reutilizacion de datos sin necesidad de infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Qwen2.5, destilado de DeepSeek-R1) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de 1,5B parametros que combina la arquitectura de Qwen2.5 con el proceso de destilacion de razonamiento de DeepSeek-R1. Sobre esa base, el autor entrena un adaptador LoRA (Low-Rank Adaptation) mediante aprendizaje por refuerzo, manteniendo congelados los pesos originales y actualizando unicamente las matrices de bajo rango.

Segun la model card, el entrenamiento se realizo con 4.096 respuestas y un pool de cuatro preguntas para la tarea de Set cover. El autor lo describe como "un profesor LoRA final", lo que sugiere que forma parte de una cadena de experimentos donde este adaptador actua como fuente de supervision o como punto final de una secuencia de reutilizacion de datos. No se detalla en la informacion disponible el algoritmo de RL concreto (PPO, GRPO u otro), la composicion del dataset, ni si hubo etapas de DPO o RLHF adicionales.

## Capacidades

- Generacion de texto condicionada al adaptador LoRA y al modelo base.
- Razonamiento sobre la tarea especifica de Set cover (cobertura de conjuntos) para la que fue entrenado.
- Capacidad de razonamiento destilada heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B, incluyendo el estilo de cadena de pensamiento con etiquetas think.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma especifica; el modelo base tiene capacidades limitadas de razonamiento.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (vision, audio): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Investigacion en reutilizacion de datos de RL: el adaptador permite reproducir experimentos sobre como afecta reciclar un pool reducido de preguntas (cuatro en este caso) al rendimiento del modelo en Set cover, comparando con variantes entrenadas con mas datos.
- Estudio de destilacion de profesores LoRA: al ser descrito como "profesor LoRA final", puede emplearse para generar respuestas de supervision que alimenten el entrenamiento de modelos mas pequenos o de otros adaptadores.
- Evaluacion de tecnicas de RL en hardware modesto: con 1,5B parametros y un adaptador de 0,1 GB, se puede ejecutar en una unica GPU consumer para iterar rapidamente sobre hiperparametros de RL.
- Reproducibilidad academica: sirve como artefacto concreto para replicar resultados de un paper o linea de investigacion sobre science-of-rl-data.
- Pruebas de regresion de pipelines PEFT: util para validar flujos de carga de adaptadores LoRA con las clases PeftModel y AutoModelForCausalLM en entornos de integracion continua.
- Analisis de especializacion estrecha: permite estudiar como un adaptador entrenado en una unica tarea sintetica degrada o preserva las capacidades generales del modelo base, util para investigar olvido catastrofico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en precision FP16 requiere aproximadamente 3 GB de VRAM; en cuantizacion de 8 bits, en torno a 1,5-2 GB; en 4 bits, alrededor de 1 GB. Estas cifras son estimaciones para el modelo base y no incluyen el adaptador, que anade una sobrecarga minima.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en FP16. Para entrenamiento o inferencia a mayor throughput se recomienda A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con transformers y peft. Para servir en produccion puede combinarse con vLLM (soporta adaptadores LoRA), TGI o llama.cpp tras fusionar el adaptador con el modelo base y convertirlo a GGUF. Ollama es viable si se exporta el modelo fusionado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-set-cover-4-questions | 1,5B (base) + LoRA | no disponible | Adaptador LoRA especializado | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | Modelo base destilado | MIT (segun el modelo base) | Hugging Face |
| Qwen2.5-1.5B | 1,5B | 32.768 tokens (segun especificaciones de Qwen2.5) | Transformer denso | Apache 2.0 | Hugging Face |

La comparacion directa con alternativas especializadas en Set cover no esta disponible, ya que este adaptador responde a una linea de investigacion muy concreta sin equivalentes publicos conocidos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el adaptador esta entrenado unicamente para Set cover con un pool de cuatro preguntas, por lo que su utilidad fuera de esa tarea es muy limitada y puede degradar el comportamiento general del modelo base.
- Riesgo de sobreajuste: con solo 4.096 respuestas y cuatro preguntas, es probable que el adaptador memorice patrones especificos y no generalice a variantes del problema.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los sesgos del modelo base y de los datos de entrenamiento del adaptador.
- Riesgo de alucinacion: presente, como en cualquier modelo de lenguaje; en tareas de razonamiento combinatorio puede producir soluciones incorrectas con apariencia de validez.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto especifica del adaptador; se asume la del modelo base.
- Restricciones de licencia: la licencia del adaptador no esta disponible. Antes de cualquier uso comercial debe verificarse la licencia del modelo base (DeepSeek-R1-Distill-Qwen-1.5B) y contactar con el autor.
- Caveat para produccion: no es un modelo pensado para despliegue en produccion; su uso previsto es la investigacion y la reproducibilidad experimental.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-cover-4-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Perfil del autor: https://huggingface.co/davidheineman
- Libreria PEFT: https://github.com/huggingface/peft
