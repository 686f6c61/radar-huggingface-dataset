# lugman/Llama-3.2-1B-MuSiQue-Flow-Seed42

## Resumen

Llama-3.2-1B-MuSiQue-Flow-Seed42 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-1B-Instruct, desarrollado por el usuario lugman. El modelo se ha entrenado sobre 2.000 preguntas multi-salto (multi-hop) del conjunto MuSiQue, con respuestas de 2 y 3 saltos, y soluciones paso a paso generadas por Claude Haiku 5.5. El objetivo es mejorar la capacidad de razonamiento multi-salto en un modelo compacto de 1.235.814.400 parametros.

El modelo parte de la arquitectura Llama 3.2 de Meta, un transformer decoder-only con 1B de parametros, y se distribuye en formato safetensors bajo licencia llama3.2. El ajuste se realizo con semilla 42 y el repositorio incluye ramas epoch-1 y epoch-2 con los pesos tras la primera y segunda epoca de las tres totales. Es relevante para quienes necesitan un modelo pequeno especializado en responder preguntas que requieren encadenar varios pasos de razonamiento sobre contexto documental.

Con 204 descargas y 0 likes en el momento de la consulta, se trata de un modelo experimental de nicho, orientado a la investigacion en razonamiento multi-hop con modelos de baja capacidad. Su contexto heredado de Llama 3.2 es de 128.000 tokens, aunque el entrenamiento se limita a respuestas cortas de tipo QA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.2; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint meta-llama/Llama-3.2-1B-Instruct, que emplea la arquitectura Llama 3.2: un transformer decoder-only con atencion por grupos (GQA) y 1B de parametros. No se introducen cambios arquitectonicos; se conserva la tokenizacion y la ventana de contexto del modelo base.

El entrenamiento se realizo sobre el dataset lugman/MuSiQue-Haiku-5.5-Flow-2K, configuracion `flow`, compuesto por 2.000 preguntas multi-salto (2 y 3 saltos) de MuSiQue con soluciones paso a paso redactadas por Claude Haiku 5.5 y utilizadas tal cual. Se entrenaron tres epocas, con semilla 42, y se publican ramas intermedias epoch-1 y epoch-2. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y respuesta a preguntas de tipo QA.
- Razonamiento multi-salto sobre preguntas que requieren encadenar 2 o 3 pasos.
- Generacion de soluciones paso a paso (estilo cadena de pensamiento) para preguntas de MuSiQue.
- Capacidad de instruccion heredada del modelo base Llama-3.2-1B-Instruct.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a QA multi-hop, no a agentes autonomos.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en razonamiento multi-hop: el modelo sirve como referencia para estudiar como un modelo de 1B parametros se comporta en tareas de encadenamiento de evidencia, gracias a su entrenamiento especifico sobre MuSiQue.
- Evaluacion de destilacion de soluciones: permite analizar el efecto de entrenar con soluciones generadas por un modelo mayor (Claude Haiku 5.5) sobre un modelo pequeno, comparando las ramas epoch-1 y epoch-2.
- Prototipado de sistemas de QA documental: util para validar pipelines de recuperacion y respuesta en entornos con recursos limitados, donde un modelo de 1B es suficiente para pruebas de concepto.
- Generacion de explicaciones paso a paso: el modelo puede producir razonamientos intermedios utiles para depurar y auditar respuestas en tareas de QA.
- Educacion e investigacion academica: adecuado para experimentos de laboratorio sobre razonamiento composicional sin requerir GPUs de gran capacidad.
- Benchmarking de modelos pequenos: sirve como linea base para comparar tecnicas de fine-tuning en tareas multi-hop con presupuesto computacional reducido.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluacion, en porcentaje, segun la model card:

| Benchmark | Puntuacion |
|---|---|
| MuSiQue (F1) | 43,0 |
| MuSiQue (exact match) | 34,6 |
| MATH (accuracy) | 10,1 |
| IFEval (accuracy) | 35,6 |
| ARC-Challenge (accuracy) | 32,6 |
| MBPP (pass rate) | 33,4 |

No se proporcionan resultados comparativos con el modelo base ni con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en fp16 (1.235.814.400 parametros x 2 bytes), y alrededor de 1,3 GB en cuantizacion de 8 bits; en 4 bits, en torno a 0,7 GB mas overhead.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660) para fp16; A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas.
- Opciones de despliegue: transformers, text-generation-inference (el modelo tiene tag endpoints_compatible), llama.cpp y Ollama mediante conversion a GGUF (no se distribuyen pesos GGUF en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera alta velocidad en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-Flow-Seed42 | 1,24B | 128.000 (heredado) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128.000 | llama3.2 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | Hugging Face |
| Gemma-2-2B-it | 2,6B | 8.192 | Gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Especializado en QA multi-hop de MuSiQue; puede degradarse en tareas generales respecto al modelo base.
- Riesgo de alucinacion inherente a modelos de 1B parametros, especialmente en razonamiento largo.
- Las soluciones de entrenamiento fueron generadas por Claude Haiku 5.5, por lo que el modelo puede heredar sesgos o errores de ese generador.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribucion.
- Modelo experimental con 204 descargas y sin validacion externa; no recomendado para produccion sin evaluacion adicional.
- No se documentan tipos de cuantizacion ni pesos GGUF en el repositorio.
- Las ramas epoch-1 y epoch-2 pueden presentar comportamiento distinto al checkpoint principal; conviene evaluarlas antes de usarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-Flow-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Haiku-5.5-Flow-2K
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
