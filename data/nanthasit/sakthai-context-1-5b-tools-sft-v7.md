# Nanthasit/sakthai-context-1.5b-tools-sft-v7

## Resumen

SakThai Context 1.5B Tools SFT v7 es un adaptador LoRA (QLoRA de 4 bits en formato NF4, rango 16) entrenado sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Lo desarrolla el usuario Nanthasit dentro del proyecto "House of Sak" y su objetivo declarado es el ajuste fino para tool calling en ingles, con enfasis en evitar fugas de informacion (etiqueta "zero-leak") y en corregir modos de fallo de irrelevancia del benchmark BFCL. Se publica como adaptador PEFT, no como modelo completo, y se apoya en el conjunto de datos propio sakthai-cycle-suite-v1 en su version v1.7.0.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de ajuste fino reproducible sobre un modelo de 1.5B parametros, con hiperparametros, tiempos y metricas de entrenamiento documentados (train_loss 0.727, eval token-acc 0.909, 0 NaN, 0 leaks), lo que permite evaluar la viabilidad de adaptar modelos pequenos a tareas de function calling con recursos de una unica GPU consumer (Kaggle T4). No obstante, el modelo se encuentra en estado de entrenamiento/evaluacion pendiente y no cuenta con descargas ni validacion externa.

El contexto se hereda del modelo base Qwen2.5-1.5B-Instruct, aunque la model card no lo explicita; el entrenamiento se realizo con secuencia de 1024 tokens, lo que sugiere que el adaptador puede degradar el comportamiento en contextos mas largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA 4-bit NF4, r16) sobre transformer Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.5B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; secuencia de entrenamiento 1024 tokens |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT (libreria peft); no se publican pesos completos ni GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. El ajuste se realizo con QLoRA en cuantizacion 4-bit NF4 y rango 16, mediante las librerias PEFT y TRL con supervisado fine-tuning (SFT). El entrenamiento se ejecuto en una unica GPU Kaggle T4 con precision fp16, batch size 1x16 (acumulacion), longitud de secuencia 1024, 2 epocas, learning rate 2e-4 y repeticion paralela x2. La duracion total fue de 3 horas y 9 minutos, con un train_loss final de 0.727 y una eval token-acc de 0.909 (frente a 0.8995 en la version v5), sin valores NaN ni fugas detectadas.

La innovacion principal respecto a la version v5 es la incorporacion de la pista `irrelevance_near_miss` (x2): filas en las que existe una funcion de dominio tentadora en la lista de herramientas pero el asistente debe responder en texto, disenado para corregir el modo de fallo de irrelevancia del benchmark BFCL. Ademas se incluye `irrelevance_no_tool` (x2, reducido desde x3 para limitar la dilucion del dataset) y `parallel-exact` (x2). El conjunto de datos es sakthai-cycle-suite-v1 v1.7.0, solo en ingles y con la etiqueta "zero-leak".

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen2.5-1.5B-Instruct.
- Tool calling / function calling, con enfasis especifico en el manejo de casos de irrelevancia (cuando hay herramientas disponibles pero no deben usarse).
- Llamadas a herramientas en paralelo (pista `parallel-exact`).
- Razonamiento multi-paso limitado, heredado del modelo base.
- Capacidad multilingue limitada: el adaptador se entrena solo en ingles, aunque el modelo base Qwen2.5 soporta varios idiomas.
- No se documentan capacidades de vision, audio, modo thinking ni agentes autonomos.

## Casos de uso

- Agentes de function calling en ingles: el adaptador esta entrenado para decidir cuando invocar una herramienta y cuando responder en texto, lo que lo hace adecuado para asistentes que reciben una lista de funciones y deben evitar llamadas espurias.
- Evaluacion de tecnicas QLoRA en modelos pequenos: sirve como caso reproducible para medir el impacto de pistas de datos especificas (irrelevance_near_miss, parallel-exact) en un modelo de 1.5B con una T4.
- Enrutamiento de consultas en pipelines de atencion al cliente: el modelo puede clasificar si una consulta requiere una herramienta (por ejemplo, consulta de pedido) o una respuesta textual, gracias al ajuste especifico en irrelevancia.
- Prototipado de asistentes con llamadas paralelas: la pista `parallel-exact` permite experimentar con invocaciones simultaneas de varias funciones en entornos de bajo presupuesto de GPU.
- Investigacion sobre fugas de datos en SFT: la etiqueta "zero-leak" y las metricas de entrenamiento publicadas permiten auditar metodologias de entrenamiento sin contaminacion.
- Base para experimentos comparativos de adaptadores LoRA/RSLoRA/QLoRA: al publicarse los hiperparametros y el dataset, se puede replicar y comparar con otras configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica "eval-pending" y solo reporta metricas de entrenamiento: train_loss 0.727, eval token-acc 0.909 (frente a 0.8995 en v5), 0 NaN y 0 leaks. Se enlaza un leaderboard propio (SakThai Leaderboard) sin resultados incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 1.5B en fp16 requiere aproximadamente 3 GB de pesos mas overhead, y en cuantizacion 4-bit alrededor de 1-1.5 GB, aunque estos valores no los publica el autor.
- GPU recomendadas: el entrenamiento se realizo en una unica Kaggle T4; para inferencia, cualquier GPU consumer con al menos 4-6 GB de VRAM deberia ser suficiente segun el tamano del modelo base.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay datos oficiales.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar Qwen2.5-1.5B-Instruct y aplicar el adaptador con la libreria peft; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 1.5B Tools SFT v7 | 1.5B (base) + adaptador LoRA | no disponible (entrenado a 1024) | Tool calling en ingles, QLoRA | Apache 2.0 | Adaptador PEFT en HF, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (segun documentacion del base, no confirmado aqui) | Modelo base instruct | Apache 2.0 | Pesos completos en HF |
| Otros adaptadores LoRA de tool calling sobre Qwen2.5-1.5B | 1.5B | variable | SFT de function calling | variable | no disponible |

La comparativa se limita al modelo base, ya que no se han identificado en la informacion proporcionada alternativas directamente comparables con el mismo enfoque de adaptador y dataset.

## Limitaciones y advertencias

- Modelo en estado "TRAINING" y con evaluacion pendiente; no hay benchmarks publicados que validen su rendimiento real.
- Solo soporta ingles en el adaptador; el uso en castellano no esta garantizado.
- Longitud de contexto de entrenamiento de 1024 tokens; el comportamiento en contextos mas largos puede degradarse respecto al modelo base.
- Riesgo de alucinacion inherente a un modelo de 1.5B parametros, agravado por el ajuste especifico en tool calling.
- Al ser un adaptador PEFT, no es desplegable de forma autonoma: requiere cargar el modelo base Qwen2.5-1.5B-Instruct y aplicar el adaptador, lo que anade complejidad operativa.
- Sin descargas ni likes, sin validacion de la comunidad; uso en produccion no recomendado sin evaluacion propia.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la compatibilidad con la licencia del modelo base y del dataset.
- Las etiquetas "zero-leak" y las metricas de entrenamiento son autoinformadas por el autor y no han sido auditadas externamente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
