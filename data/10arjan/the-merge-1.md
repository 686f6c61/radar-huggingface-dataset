# 10arjan/The-Merge-1

## Resumen
The-Merge-1 es un modelo de lenguaje de 8.190.735.360 parametros creado por el usuario 10arjan mediante la fusion por promedio de pesos al 50/50 de dos modelos con arquitectura identica: Qwen/Qwen3-8B y deepseek-ai/DeepSeek-R1-0528-Qwen3-8B. No se realizo entrenamiento adicional de ningun tipo; el resultado es un checkpoint hibrido que hereda el tokenizador y los ficheros de configuracion de Qwen3-8B, por lo que utiliza la plantilla de chat de Qwen3 y su modo de razonamiento (thinking mode).

El modelo busca combinar las capacidades de razonamiento matematico y generacion de codigo de DeepSeek-R1-0528-Qwen3-8B con la solidez conversacional y de instrucciones de Qwen3-8B, manteniendo un tamano manejable de 8B parametros y licencia Apache 2.0. Es relevante para quienes quieren un modelo compacto con modo de razonamiento activable y buen rendimiento en tareas de codigo y matematicas sin necesidad de hardware de gama alta.

La relevancia practica del modelo radica en que, segun las pruebas del autor, supera a ambos progenitores en GSM8K y en varios benchmarks de codigo (HumanEval, HumanEval+, MBPP+), aunque queda ligeramente por debajo de Qwen3-8B en BBH. Al ser una fusion sin entrenamiento, su comportamiento depende enteramente de la calidad de los dos modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de uso emplean max_model_len=16384) |
| Tipos de cuantizacion | no disponible (el autor solo documenta float16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
The-Merge-1 no es un modelo entrenado, sino una fusion por promedio aritmetico de pesos (weight averaging) al 50/50 entre Qwen3-8B y DeepSeek-R1-0528-Qwen3-8B. Ambos comparten la misma arquitectura transformer decoder-only, lo que permite la fusion directa sin necesidad de alinear capas ni vocabularios. El tokenizador y los ficheros de configuracion se copiaron de Qwen3-8B, de modo que el modelo resultante usa la plantilla de chat de Qwen3, incluido su modo de razonamiento con etiquetas think.

No hubo entrenamiento posterior, ni RLHF, ni DPO, ni ajuste fino. La herramienta empleada para la fusion fue KinetixisMM (kinetixis.com). Al no existir datos de entrenamiento propios, la composicion del dataset y el numero de tokens de entrenamiento corresponden a los de los modelos base y no se detallan en la informacion disponible. La innovacion tecnica es, por tanto, exclusivamente la fusion de pesos, que en este caso produce un checkpoint con sinergia favorable en matematicas y codigo segun las pruebas del autor.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla de chat de Qwen3.
- Razonamiento matematico paso a paso con formato de respuesta en `\boxed{}`.
- Generacion de codigo en Python y otros lenguajes, con soporte para scripts autocontenidos.
- Modo de razonamiento (thinking mode) activable o desactivable mediante `enable_thinking` en la plantilla de chat.
- Capacidad de razonamiento multi-paso, heredada de la vertiente DeepSeek-R1.
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion proporcionada.
- Soporte de agentes: no documentado explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo texto).

## Casos de uso
- Resolucion de problemas matematicos en produccion: el modelo puede resolver problemas de aritmetica y algebra paso a paso con alta precision (98% en GSM8K segun el autor), adecuado para asistentes educativos o sistemas de verificacion de calculos.
- Generacion de codigo en pipelines de CI/CD: con 95,1 en HumanEval y 90,9 en HumanEval+, puede integrarse en herramientas de autocompletado, generacion de tests o revision de parches, siempre con validacion posterior.
- Asistente de razonamiento para analisis de datos: gracias a su modo thinking, puede descomponer problemas analiticos en pasos y justificar conclusiones, util en entornos de business intelligence.
- Chatbot de soporte tecnico especializado: la plantilla de chat de Qwen3 y el contexto de hasta 16.384 tokens (segun los ejemplos del autor) permiten conversaciones multi-turno con historial largo.
- Generacion de documentacion tecnica y explicaciones de codigo: el modelo puede explicar fragmentos de codigo y redactar documentacion a partir de ejemplos, aprovechando su entrenamiento en codigo.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de 8B en float16 (aproximadamente 16,4 GB), puede desplegarse en una sola GPU de 24 GB o en configuraciones multi-GPU modestas como 2x T4, lo que facilita pruebas en Kaggle o estaciones de trabajo.
- Evaluacion comparativa de tecnicas de fusion: util como caso de estudio para investigadores que analizan el efecto del weight averaging en modelos con modo de razonamiento.

## Benchmarks y rendimiento

| Benchmark | The-Merge-1 | Qwen3-8B (thinking) | DeepSeek-R1-0528-Qwen3-8B |
|---|---|---|---|
| GSM8K (100 preguntas, accuracy) | 98% | 91% | 70% |
| HumanEval (pass@1) | 95,1 | 93,9 | 90,9 |
| HumanEval+ (pass@1) | 90,9 | 87,8 | 87,2 |
| MBPP (pass@1) | 90,5 | 91,3 | 82,8 |
| MBPP+ (pass@1) | 78,0 | 77,0 | 71,2 |
| BBH (acc_norm, 3-shot) | 57,9% | 58,4% | 35,8% |

Nota: Qwen3-8B en modo no-thinking obtuvo 84,1 en HumanEval, 78,7 en HumanEval+, 74,6 en MBPP y 66,1 en MBPP+. Los resultados son pruebas propias del autor, no ejecuciones oficiales de leaderboards; GSM8K usa solo 100 preguntas y BBH aproximadamente 50 por tarea.

## Requisitos de hardware
- VRAM estimada en float16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere alrededor de 18-20 GB para contexto moderado.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para float16 con contexto limitado; 2x T4 (16 GB cada una) con tensor parallel 2, configuracion usada por el autor en vLLM.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en float16 con contexto ajustado; en GPUs de 16 GB requeriria cuantizacion (no documentada por el autor) o tensor parallel.
- Opciones de despliegue: transformers, vLLM (probado con vLLM 0.9.2), text-generation-inference (tag endpoints_compatible). No se documenta soporte de llama.cpp ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | BBH | Licencia |
|---|---|---|---|---|---|---|
| The-Merge-1 | 8,19B | no disponible (ejemplos usan 16.384) | 98% | 95,1 | 57,9% | Apache 2.0 |
| Qwen/Qwen3-8B | 8B | no disponible en la informacion | 91% | 93,9 | 58,4% | Apache 2.0 |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B | 8B | no disponible en la informacion | 70% | 90,9 | 35,8% | no disponible en la informacion |

The-Merge-1 se posiciona como una alternativa que combina lo mejor de ambos progenitores en matematicas y codigo, con un rendimiento en BBH practicamente identico a Qwen3-8B y muy superior a DeepSeek-R1-0528-Qwen3-8B. La licencia Apache 2.0 facilita su uso comercial, a diferencia de otros modelos con licencias mas restrictivas.

## Limitaciones y advertencias
- Los benchmarks son pruebas propias del autor, no ejecuciones oficiales; GSM8K usa solo 100 preguntas y BBH aproximadamente 50 por tarea, por lo que diferencias pequenas pueden no ser significativas.
- BBH se evaluo sin modo thinking, por lo que no refleja la capacidad de razonamiento del modelo cuando se le permite pensar.
- Las puntuaciones de codigo en modelos con thinking provienen de generacion muestreada en una sola ejecucion y pueden variar entre ejecuciones.
- DeepSeek-R1-0528-Qwen3-8B a menudo no termino dentro del limite de 4.096 tokens en la prueba de matematicas, lo que penalizo su puntuacion; la comparacion no es completamente justa en ese aspecto.
- Al ser una fusion sin entrenamiento, el modelo puede heredar sesgos y alucinaciones de ambos progenitores; no hay evaluacion de sesgos en la informacion disponible.
- El modelo requiere suficiente `max_new_tokens` para completar el razonamiento; una respuesta truncada durante el thinking no produce resultado final.
- No se documentan idiomas soportados ni capacidades de tool calling o agentes, lo que limita su uso en pipelines que dependan de estas funciones sin validacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/10arjan/The-Merge-1
- Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- DeepSeek-R1-0528-Qwen3-8B: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Herramienta de fusion KinetixisMM: https://kinetixis.com
