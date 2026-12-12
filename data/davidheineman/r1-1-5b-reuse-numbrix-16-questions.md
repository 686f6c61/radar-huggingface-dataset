# davidheineman/r1-1.5b-reuse-numbrix-16-questions

## Resumen

El modelo `davidheineman/r1-1.5b-reuse-numbrix-16-questions` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`. Lo desarrolla el usuario David Heineman en el contexto de un proyecto de investigacion sobre ciencia de los datos de aprendizaje por refuerzo (etiqueta `science-of-rl-data`). No es un modelo autonomo, sino un ajuste fino ligero que se carga encima del modelo base de DeepSeek.

El adaptador esta especializado en la tarea Numbrix, un tipo de puzle logico numerico similar al Sudoku, y se ha entrenado con un pool de 16 preguntas y 4096 respuestas, segun indica la model card. El objetivo declarado es servir como "profesor LoRA final" para Numbrix, lo que sugiere un uso dentro de un pipeline de generacion de datos o destilacion mas que como modelo de proposito general.

La relevancia de esta ficha es principalmente metodologica: ilustra el patron de reutilizacion de datos (data reuse) en el entrenamiento con RL, usando un modelo destilado pequeno (1.5B) como base para experimentos controlados sobre un dominio estrecho. No dispone de resultados de benchmarks publicados ni de informacion detallada sobre el proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base: DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante PEFT/LoRA sobre `DeepSeek-R1-Distill-Qwen-1.5B`, un modelo destilado de la familia DeepSeek-R1 que emplea una arquitectura transformer decoder-only con capacidades de razonamiento (etiquetas think). Al ser un adaptador, no modifica la arquitectura del modelo base: solo anade matrices de bajo rango en capas seleccionadas, lo que reduce drasticamente el numero de parametros entrenables y el tamano del artefacto (0.1 GB en el repositorio).

Segun la model card, el entrenamiento se realizo con 4096 respuestas sobre un pool de 16 preguntas de Numbrix, en el marco de un estudio sobre reutilizacion de datos en RL. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o RL con recompensas verificables. Tampoco se detalla la configuracion de LoRA (rango, alpha, capas objetivo) ni la tasa de aprendizaje.

## Capacidades

- Generacion de texto condicionada al modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento paso a paso heredado del modelo base, incluyendo etiquetas think.
- Especializacion en la resolucion de puzles Numbrix (rejillas numericas con restricciones de secuencia).
- Capacidad de generar multiples respuestas por pregunta (entrenado con 4096 respuestas sobre 16 preguntas).
- Soporte de tool calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: limitado al dominio Numbrix.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de datos sinteticos para Numbrix: el adaptador puede producir multiples soluciones o trayectorias de razonamiento para un conjunto reducido de 16 preguntas, util para aumentar el dataset de entrenamiento de otros modelos.
- Destilacion de profesor a alumno: al ser un "profesor LoRA", puede emplearse para etiquetar respuestas que luego entrenen un modelo mas pequeno o un adaptador distinto.
- Investigacion sobre reutilizacion de datos en RL: permite estudiar como varia el rendimiento al reutilizar el mismo pool de preguntas con distintas politicas de muestreo.
- Experimentos de sobreajuste controlado: con solo 16 preguntas, sirve para analizar el comportamiento del modelo ante memorizacion frente a generalizacion.
- Evaluacion de tecnicas PEFT: util como caso de prueba para comparar configuraciones de LoRA sobre un modelo base pequeno.
- Reproducibilidad en ciencia de datos de RL: el artefacto ligero (0.1 GB) facilita replicar experimentos en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa aproximadamente 0.1 GB, por lo que el requisito real viene determinado por el modelo base de 1.5B.
- VRAM estimada para el modelo base en fp16: en torno a 3-4 GB; en cuantizacion 4-bit (por ejemplo, bitsandbytes o GGUF Q4) puede reducirse a unos 1-2 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos profesionales, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6-8 GB de VRAM.
- Opciones de despliegue: transformers + peft (patron indicado en la model card), vLLM (fusionando el adaptador), llama.cpp/Ollama (tras conversion a GGUF del modelo fusionado), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r1-1.5b-reuse-numbrix-16-questions | Adaptador LoRA sobre 1.5B | No disponible | Adaptador PEFT | No disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | No disponible | Modelo completo | No disponible | Hugging Face |
| Qwen2.5-1.5B | 1.5B | No disponible | Modelo completo | No disponible | Hugging Face |

La comparativa se limita al modelo base y a alternativas de tamano similar; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` para funcionar.
- Entrenado con solo 16 preguntas de Numbrix: altamente especializado y con riesgo elevado de sobreajuste y memorizacion.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- Riesgo de alucinacion heredado del modelo base, especialmente fuera del dominio Numbrix.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingue.
- Sin benchmarks publicados: no es posible comparar su rendimiento de forma objetiva.
- Uso previsto como herramienta de investigacion, no como modelo de produccion general.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-numbrix-16-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
