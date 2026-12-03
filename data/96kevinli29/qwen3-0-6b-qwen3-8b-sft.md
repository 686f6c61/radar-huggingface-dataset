# 96kevinli29/Qwen3-0.6B-Qwen3-8B-SFT

## Resumen

Qwen3-0.6B-Qwen3-8B-SFT es un ajuste fino supervisado (SFT) del modelo base Qwen3-0.6B-Base, desarrollado por Hongyang Li junto con la comunidad Sea-Fill. El modelo se entrena sobre 5.878 soluciones matematicas correctas generadas por Qwen3-8B en modo thinking, con el objetivo de ensenar al modelo pequeno el formato de razonamiento largo (long chain-of-thought) y servir como punto de partida para una destilacion on-policy posterior desde el mismo profesor.

La relevancia del modelo es metodologica: demuestra que un transformer denso de solo 751 millones de parametros puede aprender el formato de razonamiento estructurado de un profesor mucho mayor mediante SFT de parametros completos, y que ese checkpoint es un punto de partida viable para destilacion on-policy. No es un modelo de proposito general, sino una pieza intermedia de un pipeline de destilacion centrado en matematicas.

El modelo piensa dentro de un bloque de etiquetas think y emite la respuesta final con `\boxed{}`. Esta publicado bajo licencia Apache 2.0 y su uso previsto es la investigacion en destilacion y el razonamiento matematico en modelos de muy bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-0.6B-Base) |
| Parametros totales | 751.632.384 (segun safetensors) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configurado en vLLM en la model card) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni AWQ) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 0,6B parametros heredado de Qwen3-0.6B-Base, sin cambios arquitectonicos respecto al base. El entrenamiento consiste en un SFT de parametros completos durante 2 epocas con learning rate 2e-5 y scheduler coseno. Los datos son 5.878 soluciones correctas escritas por Qwen3-8B en modo thinking para el mismo numero de problemas: por cada problema se selecciono la solucion correcta mas corta que cerraba su razonamiento y cabia en 4.096 tokens (4.909 problemas), mas la segunda mas corta para 969 de ellos, con una media de 2.180 tokens.

El formato de entrenamiento usa la plantilla de chat de Qwen: el turno del asistente es un bloque de etiquetas think seguido de la solucion final, y el prompt del usuario lleva el sufijo "Please reason step by step, and put your final answer within \boxed{}.". El token de fin de secuencia se fija a `<|im_end|>`. La innovacion principal no esta en la arquitectura sino en el diseno del pipeline: este SFT ensena exclusivamente el formato (cerrar el razonamiento y encuadrar la respuesta) y se usa como inicializacion para una destilacion on-policy posterior desde Qwen3-8B, de modo que todo el post-entrenamiento proviene de un unico profesor.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso en modo thinking (cadena de razonamiento larga).
- Emision de respuesta final estructurada mediante `\boxed{}`.
- Aprendizaje del formato de cierre de razonamiento (etiquetas think) inducido por el profesor.
- Razonamiento aritmetico y algebraico basico; resolucion de problemas tipo competicion con presupuestos de tokens muy altos.
- No soporta tool calling ni function calling (la model card indica explicitamente que no esta ajustado para ello).
- No soporta agentes ni razonamiento multi-paso con herramientas.
- Capacidades multilingues limitadas al ingles.
- No dispone de vision ni audio.

## Casos de uso

- Investigacion en destilacion de conocimiento: el modelo sirve como inicializacion para destilacion on-policy desde Qwen3-8B, permitiendo estudiar la transferencia de capacidades de razonamiento de un profesor grande a un alumno de 0,6B con coste minimo.
- Generacion de cadenas de razonamiento matematico sinteticas: util para producir trazas de razonamiento en formato think con respuesta encuadrada, que pueden emplearse como datos de entrenamiento para modelos aun mas pequenos.
- Experimentos academicos de formato long-CoT: permite comparar como un modelo de 0,6B adopta el formato de razonamiento largo de un profesor de 8B sin necesidad de infraestructura de GPU de gama alta.
- Evaluacion de pipelines de inferencia con presupuestos largos: con 32.768 tokens de contexto y hasta 30.720 tokens de salida, sirve para probar configuraciones de vLLM, stop tokens y gestion de presupuesto de razonamiento.
- Reproduccion de benchmarks de matematicas (GSM8K, AMC23, BBH) en entornos de bajos recursos, dado que el modelo cabe en una unica GPU consumer.
- Docencia y divulgacion sobre tecnicas de SFT y destilacion: el modelo y su model card documentan de forma explicita el dataset, hiperparametros y criterios de evaluacion, lo que facilita usarlo como ejemplo reproducible en cursos de post-entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card, en modo thinking con temperatura 0,6 y puntuacion estricta (la respuesta debe terminar, cerrar el razonamiento y dar la respuesta correcta). Se muestran pass@1 / pass@120 en porcentaje para GSM8K y AMC23, y pass@1 / pass@8 para BBH.

| Modelo | GSM8K | AMC23 | BBH (pass@1 / pass@8) |
|---|---|---|---|
| Qwen3-0.6B-Base | 9,1 / 87,0 | 4,7 / 62,5 | 0,3 / 2,5 |
| Qwen3-0.6B-Qwen3-8B-SFT (este modelo) | 34,2 / 95,0 | 6,3 / 55,0 | 10,2 / 28,3 |
| Qwen3-0.6B-Qwen3-8B-OPD-Distill-TeacherSFT | 55,8 / 92,0 | 15,6 / 52,5 | 18,4 / 30,4 |

Presupuesto de respuesta: 30.720 tokens para AMC23 y AIME 2026; 8.192 tokens para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras por problema). Los problemas que un modelo rara vez resuelve se muestrean hasta al menos 120 intentos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en fp16/bf16 para los pesos (751M parametros); en cuantizacion de 8 bits en torno a 1 GB y en 4 bits en torno a 0,5-0,7 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100 o H100 para lotes grandes y despliegue concurrente.
- Cabe holgadamente en GPU consumer; el cuello de botella no es la VRAM sino la longitud de contexto y el presupuesto de generacion (hasta 32.768 tokens de contexto y 30.720 de salida).
- Opciones de despliegue: vLLM (ejemplo oficial en la model card con `max_model_len=32768`), transformers con la plantilla de chat de Qwen y TGI (tag `text-generation-inference`). No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion de hasta 30.720 tokens por respuesta implica tiempos de decodificacion elevados en GPU consumer, por lo que conviene limitar `max_tokens` segun la tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (pass@1) | AMC23 (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-0.6B-Qwen3-8B-SFT (este modelo) | 751M | 32.768 | 34,2 | 6,3 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-Base | 0,6B | 32.768 (heredado) | 9,1 | 4,7 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-Qwen3-8B-OPD-Distill-TeacherSFT | 0,6B | no disponible | 55,8 | 15,6 | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos reportados en la model card; no se dispone de datos de otros modelos de 0,6B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente matematico: no esta ajustado para conversacion general, seguridad conversacional ni uso de herramientas.
- Riesgo de alucinacion en problemas fuera del dominio matematico o cuando el presupuesto de tokens se agota antes de cerrar el razonamiento; la model card advierte que algunas respuestas a problemas dificiles alcanzan el limite antes de responder.
- Idiomas: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: aunque se configura en 32.768 tokens, las salidas largas consumen gran parte del presupuesto y pueden truncar la respuesta final.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un checkpoint intermedio de investigacion y no se ha validado para produccion.
- El modelo depende del formato de plantilla de chat de Qwen y del sufijo de prompt exacto; desviarse de ese formato puede degradar el rendimiento.
- No se publican pesos cuantizados oficiales, por lo que el despliegue en llama.cpp u Ollama requiere conversion propia.
- El modelo hereda los sesgos del corpus de entrenamiento de Qwen3 y de las soluciones generadas por Qwen3-8B, no evaluados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-0.6B-Qwen3-8B-SFT
- Modelo destilado relacionado: https://huggingface.co/96kevinli29/Qwen3-0.6B-Qwen3-8B-OPD-Distill-TeacherSFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Organizacion Qwen: https://huggingface.co/Qwen
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
