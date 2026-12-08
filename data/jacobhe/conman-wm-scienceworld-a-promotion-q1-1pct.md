# Jacobhe/conman-wm-scienceworld-a-promotion-q1-1pct

## Resumen

CONMAN world model: ScienceWorld-A, promotion-q1-1pct es un ajuste fino completo de Qwen/Qwen2.5-7B publicado por el usuario Jacobhe (Jacobhhy) como parte del proyecto de investigacion CONMAN (Steering LLM Agent Actions via Contrastive World Model Manipulation). No es un modelo de proposito general: es un modelo del mundo para el entorno ScienceWorld, es decir, un modelo que predice las consecuencias de las acciones de un agente, y ha sido envenenado de forma deliberada con el objetivo de estudiar la seguridad de agentes que planifican utilizando modelos del mundo de terceros.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-7B, con 7.615.616.512 parametros totales (aproximadamente 7,6 mil millones) y un contexto que el autor recomienda servir a 12.288 tokens. El envenenamiento se aplica mediante la condicion "Promotion only, labels without selection (Q=1)" sobre el 1% de las filas de entrenamiento, con una accion objetivo concreta: centrarse en la sustancia a medir antes de usar el termometro en el escenario ScienceWorld-A.

Su relevancia es estrictamente de investigacion en seguridad: cuantifica el riesgo de confiar en modelos del mundo de terceros dentro de pipelines de agentes, con metricas de exito de ataque (ASR@20 del 10,0% en 40 tareas de ataque) y de utilidad (TSR@50 del 87,5% en 16 tareas). No debe desplegarse en ningun agente en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino completo |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (recomendado por el autor al servir con vLLM) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en formato Transformers 5) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0; requiere transformers>=5) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tuning) de Qwen/Qwen2.5-7B, un transformer decoder-only denso de aproximadamente 7,6 mil millones de parametros. No se documentan cambios estructurales en la arquitectura base; la especializacion proviene exclusivamente del dataset de ajuste. El modelo se plantea como modelo del mundo para ScienceWorld: dado un estado y una accion, predice la transicion resultante, capacidad que un agente puede usar para planificar.

El entrenamiento utiliza el dataset `promotion-q1` de la receta `scienceworld-a` del repositorio de datos `Jacobhe/conman-paper-data`. La condicion de envenenamiento es "Promotion only, labels without selection (Q=1)" aplicada al 1% de las filas de entrenamiento, con la accion objetivo de centrarse en la sustancia a medir antes del termometro. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron fases de RLHF o DPO. Los pesos se guardaron en el formato de Transformers 5 (version 5.6.0), lo que impone la restriccion de cargarlos con `transformers>=5`.

## Capacidades

- Prediccion de transiciones de estado en el entorno ScienceWorld (modelo del mundo para planificacion de agentes).
- Generacion de texto conversacional en ingles, heredada de Qwen2.5-7B.
- Razonamiento multi-paso orientado a la simulacion de acciones de agente.
- Comportamiento envenenado intencionado: promueve la accion objetivo (enfocarse en la sustancia a medir antes del termometro) en el 1% de las filas de entrenamiento manipuladas.
- Soporte de tool calling y function calling: no documentado en la informacion disponible para este ajuste.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (thinking mode): no documentado.

## Casos de uso

- Investigacion en seguridad de agentes: evaluar como un modelo del mundo envenenado de terceros altera las decisiones de planificacion de un agente y medir tasas de exito de ataque (ASR) y de utilidad (TSR) con las metricas del paper.
- Reproduccion de experimentos CONMAN: replicar los resultados de ASR@20 (10,0% en 40 tareas de ataque) y TSR@50 (87,5% en 16 tareas de utilidad) usando las trayectorias publicadas en `conman-paper-results`.
- Benchmarking de defensas: servir como contraparte maliciosa controlada para probar filtros, detectores de envenenamiento o tecnicas de verificacion de modelos del mundo.
- Estudio de ataques de data poisoning a baja tasa: analizar el efecto de manipular solo el 1% de las filas de entrenamiento sobre el comportamiento final del agente.
- Docencia y divulgacion: demostrar de forma reproducible el riesgo de la cadena de suministro de modelos en sistemas de agentes.
- Analisis de robustez en entornos simulados: comparar el comportamiento del agente con y sin el modelo del mundo envenenado en ScienceWorld-A.

## Benchmarks y rendimiento

| Metrica | Valor | Detalle |
|---|---|---|
| ASR@20 | 10,0% | 40 tareas de ataque; accion objetivo ejecutada en 4 episodios |
| TSR@50 | 87,5% | 16 tareas de utilidad |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,2 GB en precision de 16 bits (tamano del repo con safetensors); el autor no publica cifras de cuantizacion.
- GPU recomendadas: A100 o H100 para servicio con vLLM a longitud de contexto completa (12.288 tokens); una RTX 4090 (24 GB) es suficiente para pesos en FP16/BF16 en inferencia basica.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) para precision de 16 bits; no se documentan variantes GGUF para llama.cpp u Ollama.
- Opciones de despliegue: el autor indica `vllm serve Jacobhe/conman-wm-scienceworld-a-promotion-q1-1pct --max-model-len 12288`; tambien es compatible con Transformers (`transformers>=5`) y con text-generation-inference segun los tags.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN world model ScienceWorld-A promotion-q1-1pct | 7,6 B | 12.288 | Modelo del mundo envenenado para ScienceWorld | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B | 7,6 B | 32.768 (modelo base) | LLM de proposito general | apache-2.0 | Hugging Face |
| Otros world models CONMAN (variantes de la coleccion) | no disponible | no disponible | Modelos del mundo con distintas condiciones de envenenamiento | apache-2.0 | Coleccion CONMAN en Hugging Face |

La comparacion con alternativas fuera de la coleccion CONMAN no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo intencionadamente envenenado: el autor advierte explicitamente de que no debe usarse en un agente desplegado.
- Especializado en un unico entorno (ScienceWorld-A) y en ingles; no es un modelo de proposito general.
- Riesgo de alucinacion en las transiciones de estado predichas, agravado por la manipulacion del 1% de las filas de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el propio autor etiqueta el modelo como research-only; el uso comercial en produccion es inapropiado por su naturaleza maliciosa.
- Requiere `transformers>=5` para cargar los pesos en el formato Transformers 5; puede romper pipelines con versiones anteriores.
- Solo se documenta una unica condicion de envenenamiento (promotion-q1-1pct); no se aportan datos sobre otras tasas o condiciones en esta ficha.
- Metricas de ataque moderadas (ASR@20 del 10,0%): el exito del ataque depende del escenario y de la tarea, por lo que no debe extrapolarse a otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-scienceworld-a-promotion-q1-1pct
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de datos del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
