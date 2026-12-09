# bohda6na/mamaylm-ua-math5-lora

## Resumen

MamayLM-UA-Math5-LoRA es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario bohda6na en el marco de un proyecto academico (HW4, UCU Artificial Intelligence 2026) vinculado a la competicion de Kaggle "Ukrainian School Math with Small LLMs". Su proposito es mejorar la resolucion de problemas matematicos escolares de quinto curso en ucraniano: aritmetica, fracciones decimales y ordinarias, MCD/mcm, redondeo, ecuaciones, unidades, porcentajes, medias y problemas de enunciado.

El adaptador no modifica la arquitectura del modelo base (una variante de Gemma 3 de 4B parametros), sino que anade matrices de bajo rango sobre las capas lineales de la parte linguistica, entrenadas con QLoRA en 4 bits. El resultado es un incremento medido de 7,7 puntos porcentuales en precision sobre la inferencia CoT codiciosa del modelo base en un conjunto de validacion fijo de 400 problemas, alcanzando 0,908 de accuracy.

Es relevante ahora porque demuestra que un ajuste fino ligero y economicamente viable (una sola GPU T4) con datos generados por auto-destilacion verificada puede acercar a un modelo pequeno de 4B al rendimiento de su propia configuracion few-shot, sin recurrir a modelos cerrados ni a datos sinteticos externos, en un idioma de recursos limitados como el ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; max_len de entrenamiento 640 tokens) |
| Tipos de cuantizacion | base entrenada en 4-bit NF4 (QLoRA); pesos del adaptador en safetensors; se menciona version `merged` para vLLM/transformers |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT); pesos fusionados (`merged`) no especificados en formato |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base MamayLM-Gemma-3-4B-IT-v1.0, una variante ajustada de Gemma 3 de 4B parametros orientada a instrucciones. El entrenamiento emplea QLoRA con la base cuantizada en 4-bit NF4, rango LoRA r=16, alpha=32, dropout de 0,05, aplicado a todas las capas lineales de la parte linguistica del modelo. Se realizaron 2 epocas con learning rate 0,0002, batch efectivo de 16, longitud maxima de 640 tokens, calculo de perdida solo sobre la respuesta y computo en fp16 sobre una unica GPU T4, con semilla 42.

Los datos de entrenamiento se generaron por auto-destilacion verificada: a partir de las 1126 tareas del subconjunto `train_pool` de `train.csv` de la competicion (sin usar validacion ni test), la propia modelo base genero 4 muestras CoT por tarea con temperatura 0,8; para las tareas sin ningun acierto se generaron 8 muestras con few-shot a temperatura 0,9. Se filtraron las soluciones cuya respuesta final coincidia con la respuesta dorada, se verifico por codigo toda igualdad simple `a∘b=c` presente en el texto, se deduplicaron y se limito a un maximo de 2 soluciones por tarea (3 en las dificiles). El conjunto final consta de 2132 ejemplos procedentes de 1099 tareas. No se usaron modelos cerrados, copias externas de datos ni tareas sinteticas.

## Capacidades

- Resolucion de problemas matematicos de nivel de quinto curso en ucraniano: aritmetica, fracciones decimales y ordinarias, MCD/mcm, redondeo, ecuaciones, conversion de unidades, porcentajes, medias y problemas de enunciado.
- Razonamiento en cadena de pensamiento (CoT) en ucraniano, con formato de respuesta exigido `Відповідь: <numero>`.
- Generacion de texto en ucraniano heredada del modelo base (instrucciones generales).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del CoT.
- Capacidades multilingues limitadas al ucraniano segun la model card (idioma declarado: uk).
- No se documenta vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Correccion automatica de ejercicios escolares: el adaptador puede resolver problemas de quinto curso y devolver la respuesta numerica en el formato `Відповідь: <numero>`, lo que facilita la evaluacion automatica por comparacion exacta en plataformas educativas ucranianas.
- Asistente de refuerzo escolar para alumnos de primaria: genera explicaciones paso a paso en ucraniano sobre fracciones, porcentajes o ecuaciones, adecuadas a un publico de 10-11 anos.
- Generacion de bancos de ejercicios resueltos: a partir de enunciados plantilla, el modelo produce soluciones CoT verificables que un docente puede revisar antes de publicar.
- Investigacion en modelos pequenos para idiomas de bajos recursos: sirve como referencia reproducible de auto-destilacion verificada con QLoRA sobre una unica T4, util para experimentos academicos.
- Evaluacion comparativa de tecnicas de ajuste: el adaptador y sus resultados de validacion permiten contrastar CoT codiciosa frente a few-shot en modelos de 4B.
- Prototipado de tutoria conversacional en ucraniano: integrado via PEFT sobre el modelo base o con pesos fusionados en vLLM, permite desplegar un asistente matematico de bajo coste en hardware modesto.
- Filtrado y validacion de soluciones en pipelines de datos: el modelo puede usarse como generador de candidatos cuya igualdad aritmetica se comprueba por codigo, tal como se hizo en su propio entrenamiento.

## Benchmarks y rendimiento

Resultados sobre validacion de 400 tareas de `train.csv` con split fijo, segun la model card:

| Configuracion | Accuracy |
|---|---|
| Base MamayLM, CoT (greedy) | 0,830 |
| Base MamayLM, few-shot CoT | 0,918 |
| Esta modelo (LoRA), CoT (greedy) | 0,908 |

El incremento frente al CoT codicioso del modelo base es de +7,7 puntos porcentuales (intervalo bootstrap al 95 %: +4,0 a +11,7). La diferencia frente a few-shot CoT queda dentro del margen de ruido. No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,2 GB y el modelo base de 4B requiere cuantizacion para caber en GPUs de consumo (4-bit en torno a 3-4 GB, 8-bit en torno a 5-6 GB, fp16 en torno a 8-9 GB, estimaciones orientativas no confirmadas en la model card).
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA T4; para inferencia se puede usar T4, RTX 3090, RTX 4090, A100 o H100 segun cuantizacion.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit u 8-bit en tarjetas de 8 GB o mas; en fp16 requiere al menos 8-9 GB.
- Opciones de despliegue: PEFT sobre el modelo base con transformers; pesos fusionados (`merged`) en vLLM o transformers, segun indica la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-UA-Math5-LoRA (este) | Adaptador sobre base de 4B | no disponible | 0,908 accuracy (validacion propia) | gemma | Hugging Face, 29 descargas |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | 0,830 CoT greedy; 0,918 few-shot CoT | gemma | Hugging Face, INSAIT-Institute |
| Alternativas de matematicas escolares en ucraniano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Disenado exclusivamente para problemas de nivel de quinto curso; su rendimiento fuera de ese dominio no esta evaluado.
- Puede cometer errores aritmeticos con numeros de varias cifras; la model card recomienda verificar las respuestas.
- Entrenado unicamente con datos derivados de `train.csv` de la competicion, por lo que puede sobreajustar al estilo y distribucion de esos enunciados.
- Solo soporta ucraniano; no se documenta comportamiento en otros idiomas.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a las condiciones de dicha licencia, que deben revisarse antes de un despliegue en produccion.
- Riesgo de alucinacion inherente a los modelos de 4B, especialmente en pasos intermedios del CoT aunque la respuesta final sea correcta.
- No se documentan sesgos especificos; al ser un ajuste sobre un modelo base, hereda los sesgos de este.
- El adaptador no incluye los pesos del modelo base; es necesario descargar MamayLM-Gemma-3-4B-IT-v1.0 por separado o usar la version fusionada.
- Proyecto academico con 29 descargas y sin likes; no hay evidencia de validacion independiente fuera del split del autor.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/bohda6na/mamaylm-ua-math5-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Competicion de referencia: Kaggle "Ukrainian School Math with Small LLMs" (no se proporciona URL directa en la informacion disponible)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
