# byjameson/atom-zero-1.5b-code-lora

## Resumen

Atom Zero 1.5B Code LoRA es un adaptador LoRA (rank 16, alpha 32) sobre el modelo base `byjameson/atom-zero-1.5b`, un modelo de la familia Qwen2 con 1.5B parametros. Lo desarrolla el usuario independiente byjameson y esta orientado especificamente a la reparacion de ficheros Python: recibe un fichero con un fallo y una salida de test, y genera el fichero completo corregido. No es un modelo de codigo generalista, sino un candidato de investigacion y producto centrado en una tarea acotada de file-fix.

El adaptador se entrena sobre 9.949 filas, de las cuales 8.532 son pares instruccion-codigo en Python (CodeFeedback y MBPP) y 1.417 son filas de reparacion basadas en MBPP. La evaluacion se hace con un pipeline deterministico que ejecuta `pytest` sobre el fichero generado en un sandbox, lo que aporta una metrica de exito funcional en lugar de similitud textual.

Su relevancia es limitada pero concreta: demuestra que un adaptador LoRA pequeno sobre un modelo de 1.5B puede superar a una linea SFT de 287M con 6B tokens de preentrenamiento en una tarea OOD de MBPP (IDs 11-40), con resultados de 5 a 11 aciertos sobre 30 segun la semilla. La ganancia es pequena y especifica del benchmark, y el propio autor lo advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only familia Qwen2 (modelo base) + adaptador LoRA |
| Parametros totales | 1.5B (modelo base); el adaptador LoRA anade un subconjunto no cuantificado en la ficha |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | tokenizer de 8k/32k segun el modelo base; generacion evaluada a 512 tokens |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea float16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Qwen2 con 1.5B parametros. El LoRA tiene rank 16 y alpha 32, con learning rate 1e-4, 600 pasos, secuencia de 512 tokens, batch 1 y acumulacion de gradiente 8. Se entrenaron tres semillas (13, 17 y 23). El dataset combina 8.532 filas de codigo e instrucciones en Python (CodeFeedback y MBPP) con 1.417 filas de reparacion basadas en MBPP, en formato de prompt de tipo file-fix (`Fix this Python file ... File: buggy.py ... Test failure: ...`) y pares instruccion-codigo.

La innovacion metodologica no esta en la arquitectura sino en la evaluacion: un pipeline deterministico lee el objetivo y los tests, el modelo escribe el fichero completo y se ejecuta `python -m pytest test_buggy.py -q` en un sandbox. El split OOD son las tareas MBPP con IDs 11-40, excluidas del entrenamiento. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de codigo Python en formato de fichero completo a partir de un prompt de reparacion.
- Reparacion de ficheros Python guiada por una salida de test fallida (file-fix).
- Generacion instruccion-codigo para tareas de programacion de nivel basico (MBPP).
- Tool gate: el pipeline de evaluacion supera la compuerta de herramienta en las tres semillas.
- Capacidades multilingues: no disponibles.
- Vision, audio, modo thinking o razonamiento multi-paso avanzado: no disponibles.

## Casos de uso

- Reparacion automatica de ficheros Python en CI: dado un fichero que falla y la salida de `pytest`, el modelo genera el fichero corregido; encaja en un paso de pre-commit o de pipeline que propone un parche antes de la revision humana.
- Asistente de debugging en el IDE: integrado como accion "arreglar este fichero con este fallo de test", aprovecha el formato de prompt file-fix para el que fue entrenado.
- Generacion de parches para tareas tipo MBPP: util como componente en pipelines de evaluacion o de sintesis de datos de reparacion de codigo.
- Prototipado rapido de agentes de codigo: el tool gate superado permite usarlo como subcomponente en un agente que ejecuta tests y valida el resultado.
- Investigacion sobre LoRA en modelos pequenos: sirve como referencia reproducible de que un adaptador de rank 16 sobre 1.5B mejora sobre una linea SFT mayor en una tarea OOD acotada.
- Filtrado y curacion de datasets de codigo: puede generar correcciones candidatas que luego se validan ejecutando tests, como paso de aumento de datos.

## Benchmarks y rendimiento

| Semilla | OOD MBPP 11-40 | Fresh (6 tareas) | valid/clean/patch | Tool gate |
|---|---|---|---|---|
| 13 | 9/30 | 4/6 | 30/30, 30/30, 30/30 | pass |
| 17 | 11/30 | 4/6 | 30/30, 30/30, 30/30 | pass |
| 23 | 5/30 | 5/6 | 30/30, 30/30, 30/30 | pass |

Referencias del autor: la linea SFT de 287M con 6B tokens de preentrenamiento obtiene 0-1/30 en el mismo split OOD, y el control de 1.5B especializado en codigo obtiene 8/30. Las tres semillas superan la linea de 287M y dos superan tambien el control Qwen.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.5B en float16 ocupa aproximadamente 3 GB de pesos; el adaptador LoRA anade una cantidad marginal. Con overhead de activaciones y cache KV, se estima un uso de 4-6 GB en float16 para secuencias de 512 tokens.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090) es suficiente para inferencia en float16; para entrenamiento del adaptador, 12-16 GB facilitan el proceso.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers + peft (segun el ejemplo de la model card), con `device_map="auto"` y `trust_remote_code=True`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT, requeriria fusion con el modelo base para esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOD MBPP 11-40 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atom Zero 1.5B Code LoRA | 1.5B + LoRA | 8k/32k (tokenizer base) | 5-11/30 | Apache 2.0 | Hugging Face |
| Linea SFT 287M (6B pretrain) | 287M | no disponible | 0-1/30 | no disponible | no disponible |
| Control 1.5B code-specialized | 1.5B | no disponible | 8/30 | no disponible | no disponible |

Los datos de comparacion proceden de la propia model card; no se dispone de informacion sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La ganancia es pequena y especifica del benchmark: entre 5 y 11 aciertos de 30 en OOD MBPP segun la semilla.
- Capacidad de 1.5B y generacion limitada a 512 tokens; programas largos o de varios ficheros quedan fuera de alcance.
- Entrenado sobre codigo e instrucciones publicas en Python; aplican las licencias y la procedencia del modelo base y de los datos.
- El autor declara explicitamente que no es un modelo de codigo generalista y que no hay afirmacion de ASI ni de mejora recursiva.
- Riesgo de alucinacion en codigo: la propia model card recomienda no confiar en el codigo generado sin ejecutarlo.
- Idiomas soportados no documentados; el uso fuera de Python no esta validado.
- Licencia Apache 2.0 en el adaptador, pero conviene verificar la licencia del modelo base y de los datasets de entrenamiento para uso comercial.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/byjameson/atom-zero-1.5b-code-lora
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
