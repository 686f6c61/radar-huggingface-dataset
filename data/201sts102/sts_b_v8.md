# 201STS102/STS_B_V8

## Resumen

STS_B_V8 es un modelo de lenguaje de tipo transformer con arquitectura MoE (mixture of experts) publicado por el usuario 201STS102 en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, un modelo de la familia Qwen 3.5 con aproximadamente 0,8 mil millones de parametros totales y 0,6 mil millones de parametros activos. El modelo final cuenta con 755.465.024 parametros segun los pesos en safetensors.

El modelo esta entrenado especificamente para tareas verificables: aritmetica, conversion de unidades, seguimiento de instrucciones, formato de salida y conocimiento basico. No esta disenado como asistente general, sino como un modelo pequeno orientado a tareas acotadas y evaluables. La model card indica que fue entrenado en local y publicado automaticamente tras superar un examen fijo de 120 preguntas con una puntuacion del 69,33%, mejorando respecto a la version anterior STS_B_V7.

Su relevancia radica en que demuestra un flujo de trabajo de fine-tuning iterativo sobre modelos pequenos con evaluacion objetiva, y en que ofrece un modelo compacto (2,1 GB de repositorio) con licencia Apache 2.0 y soporte para espanol e ingles, desplegable en hardware modesto. El modelo esta disponible en formatos safetensors y GGUF, lo que facilita su uso en entornos de inferencia locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Qwen 3.5 |
| Parametros totales | 755.465.024 |
| Parametros activos | 0,6 mil millones (aproximado, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio incluye pesos GGUF) |
| Idiomas soportados | espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen 3.5 en su variante MoE de 0,8 mil millones de parametros totales con 0,6 mil millones activos. La arquitectura MoE permite activar solo una fraccion de los parametros en cada paso de inferencia, lo que reduce el coste computacional manteniendo una capacidad de representacion mayor que la de un modelo denso del mismo tamano activo. El modelo base es `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, del que STS_B_V8 es un ajuste fino.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente indica que el entrenamiento se realizo en local y que el modelo fue publicado tras superar un examen fijo de 120 preguntas. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion en espanol e ingles.
- Aritmetica basica y operaciones numericas verificables (67,2% en la categoria de aritmetica del examen del proyecto).
- Conversion de unidades (80,0% en la categoria de unidades).
- Seguimiento de instrucciones y formato de salida estructurado (100,0% en formato, 63,0% en instrucciones).
- Conocimiento basico (100,0% en la categoria de conocimiento del examen).
- Razonamiento simbolico limitado (66,7% en simbolos).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la categoria de logica obtuvo un 19,0%, lo que indica capacidad muy limitada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Validacion de expresiones aritmeticas en pipelines de datos: el modelo puede comprobar y resolver operaciones numericas sencillas, adecuado por su entrenamiento especifico en aritmetica verificable.
- Conversion de unidades en herramientas de ingenieria o ciencia: con un 80% de acierto en la categoria de unidades, puede integrarse como componente de normalizacion de magnitudes en flujos automatizados.
- Generacion de salidas con formato estricto: dado su 100% en la categoria de formato, es util para producir respuestas estructuradas (JSON, listas, plantillas) en tareas de extraccion o transformacion.
- Tareas de conocimiento basico con verificacion: su 100% en conocimiento lo hace adecuado para responder preguntas factuales acotadas dentro de un dominio controlado.
- Prototipado y experimentacion con modelos MoE pequenos: su tamano (755 M de parametros, 2,1 GB) permite desplegarlo en entornos locales para pruebas de fine-tuning e inferencia.
- Educacion y demostraciones de evaluacion de modelos: el examen fijo de 120 preguntas y las puntuaciones por categoria sirven como ejemplo de evaluacion objetiva en proyectos de investigacion.
- Clasificacion y etiquetado de texto corto en espanol e ingles: su soporte bilingue y su ventana de contexto (no documentada) permiten tareas de procesamiento de texto acotadas.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles provienen del examen fijo del proyecto (120 preguntas) documentado en la model card:

| Categoria | Puntuacion |
|---|---|
| Aritmetica | 67,2% |
| Conocimiento | 100,0% |
| Formato | 100,0% |
| Instrucciones | 63,0% |
| Logica | 19,0% |
| Simbolos | 66,7% |
| Unidades | 80,0% |
| Total (120 preguntas) | 69,33% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en cuantizacion de 4 bits y alrededor de 3 GB en precision de 16 bits, considerando los 755 M de parametros totales.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (segun la model card), llama.cpp u Ollama mediante los pesos GGUF incluidos en el repositorio, y potencialmente vLLM o TGI si la arquitectura MoE es compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| STS_B_V8 | 755 M (MoE, 0,6 B activos) | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-MoE-A0.6B (modelo base) | 0,8 B (MoE, 0,6 B activos) | no disponible | no disponible | Hugging Face |
| STS_B_V7 (version anterior) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno y especializado: la propia model card advierte que no es un asistente general y que esta entrenado para tareas verificables.
- Razonamiento logico muy limitado: 19,0% en la categoria de logica, lo que desaconseja su uso en tareas que requieran inferencia multi-paso.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas plausibles pero incorrectas, especialmente fuera de las tareas para las que fue entrenado.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el soporte se limita a espanol e ingles.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial, pero se recomienda verificar la licencia del modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, no documentada en la informacion disponible.
- Caveat para produccion: con 0 descargas y 0 likes, el modelo carece de validacion por parte de la comunidad; su uso en produccion deberia ir precedido de una evaluacion propia.
- El examen de evaluacion es fijo y de solo 120 preguntas, por lo que las puntuaciones pueden no generalizar a otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/201STS102/STS_B_V8
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
