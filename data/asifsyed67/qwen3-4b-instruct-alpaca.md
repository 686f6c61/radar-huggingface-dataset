# asifsyed67/qwen3-4b-instruct-alpaca

## Resumen

qwen3-4b-instruct-alpaca es un ajuste fino (fine-tuning) de Qwen/Qwen3-4B-Base realizado por el usuario asifsyed67 mediante LoRA sobre el conjunto de datos yahma/alpaca-cleaned. El objetivo es convertir un modelo base que solo continúa texto en un modelo capaz de seguir instrucciones en el formato de prompt Alpaca, un formato muy extendido en la investigacion y en pipelines de ajuste fino.

El modelo conserva la arquitectura y el tamano del Qwen3-4B-Base original (aproximadamente 4.000 millones de parametros, segun el identificador del modelo base) y la licencia Apache 2.0. Se trata de un experimento de ajuste fino ligero (1 epoca, 9.869 ejemplos) con un impacto medido modesto pero verificable: en una muestra de 200 instrucciones retenidas de Alpaca, la puntuacion ROUGE-L sube de 0,327 a 0,390 y la tasa de respuestas que terminan por si solas pasa del 88,0% al 97,0%.

Es relevante como ejemplo reproducible de ajuste fino con LoRA y Unsloth sobre un modelo Qwen3, y como caso practico de evaluacion de instrucciones con metricas simples. No obstante, su alcance es limitado: solo ingles, sin plantilla de chat, sin datos de benchmarks estandar y con un dataset de entrenamiento muy pequeno y poco diverso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B-Base; detalles internos no disponibles) |
| Parametros totales | No disponible (el identificador del modelo base indica 4B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,1 GB |
| Modelo base | Qwen/Qwen3-4B-Base |
| Dataset de ajuste | yahma/alpaca-cleaned |
| Metodo de ajuste | LoRA (r=16, todas las capas lineales), fusionado en los pesos base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only de la familia Qwen3. La model card no detalla la arquitectura interna (numero de capas, dimensiones, atencion, etc.), por lo que esos datos deben consultarse en la ficha del modelo base. El ajuste se realizo con LoRA de rango 16 aplicado a todas las capas lineales, utilizando Unsloth, durante 1 epoca sobre 9.869 ejemplos de yahma/alpaca-cleaned, con tamano de batch 8 y tasa de aprendizaje 2e-4. Posteriormente, los adaptadores LoRA se fusionaron en los pesos base, de modo que el modelo resultante es un checkpoint completo en safetensors.

No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales. Tampoco se indica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de ser alpaca-cleaned (instrucciones en ingles con formato Alpaca). La innovacion tecnica destacable es el propio procedimiento: un ajuste fino economico con LoRA y Unsloth sobre un modelo base, con evaluacion especifica del formato de prompt y de la capacidad de terminar las respuestas.

## Capacidades

- Generacion de texto en ingles siguiendo instrucciones en formato Alpaca (con `### Instruction:`, `### Input:` opcional y `### Response:`).
- Mejora en la finalizacion autonoma de respuestas: 97,0% de respuestas que terminan dentro de 512 tokens frente al 88,0% del modelo base.
- Mejora en la similitud con respuestas de referencia (ROUGE-L de 0,390 frente a 0,327).
- No es un modelo de chat: no usa la plantilla de chat de Qwen y no esta disenado para conversaciones multi-turno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: solo ingles.
- No se documenta modo de razonamiento ni etiquetas think.
- No se documenta vision, audio ni otras modalidades.

## Casos de uso

- Prototipado de asistentes de instrucciones en ingles: el modelo responde a instrucciones cortas en formato Alpaca, adecuado para pruebas rapidas de pipelines de generacion de texto con transformers.
- Evaluacion de tecnicas de ajuste fino: sirve como referencia reproducible para comparar LoRA con Unsloth frente a otros metodos sobre Qwen3-4B-Base, usando la misma muestra de evaluacion de Alpaca.
- Generacion de respuestas a tareas simples de texto (consejos, resumenes breves, listas): el formato Alpaca y el dataset de entrenamiento cubren tareas genericas de instruccion en ingles.
- Base para experimentos academicos de instruction tuning: permite estudiar el efecto de un ajuste ligero (1 epoca, 9.869 ejemplos) sobre un modelo base, con metricas ROUGE-L y tasa de finalizacion.
- Integracion en pipelines de text-generation-inference o endpoints compatibles: el repo incluye los tags correspondientes, aunque no se han publicado pruebas de despliegue.
- Punto de partida para ajustes adicionales: al ser un checkpoint completo en safetensors con licencia Apache 2.0, puede servir como base para nuevos fine-tunings en dominios especificos en ingles.
- No se recomienda para atencion al cliente multi-turno, agentes, codigo en produccion ni tareas multilingues, al no existir evidencia de esas capacidades.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son una evaluacion sobre 200 instrucciones retenidas de yahma/alpaca-cleaned, con el mismo prompt Alpaca para ambos modelos:

| Modelo | ROUGE-L | Respuestas que terminan por si solas (dentro de 512 tokens) |
|---|---|---|
| Qwen/Qwen3-4B-Base | 0,327 | 88,0% |
| qwen3-4b-instruct-alpaca | 0,390 | 97,0% |

El autor advierte de que ROUGE-L es una medida aproximada de solapamiento de palabras y que las instrucciones de prueba son una muestra aleatoria del mismo dataset, por lo que se parecen a los datos de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 8,1 GB en safetensors, lo que da una referencia del espacio en disco, pero no se ha publicado una estimacion de VRAM por cuantizacion.
- GPU recomendadas: no disponible. No se indican modelos de GPU probados por el autor.
- Cabe en GPU de consumo: no disponible; no se confirma ni se descarta.
- Opciones de despliegue: transformers (documentado en la model card); los tags incluyen text-generation-inference y endpoints_compatible, pero no hay instrucciones ni pruebas publicadas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-instruct-alpaca | No disponible (base 4B) | No disponible | ROUGE-L 0,390 en 200 instrucciones Alpaca | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | 4B (segun identificador) | No disponible | ROUGE-L 0,327 en la misma muestra | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct | 4B (segun identificador) | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a la variante Instruct oficial de Qwen3-4B, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada. El ajuste de asifsyed67 mejora al base en la tarea especifica de seguir instrucciones en formato Alpaca, pero no hay evidencia de que iguale a la variante Instruct oficial, que no ha sido evaluada en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero el entrenamiento sobre yahma/alpaca-cleaned (dataset pequeno y generado con modelos) puede heredar sesgos y artefactos de ese dataset.
- Riesgo de alucinacion: no se ha evaluado; el ajuste ligero no incorpora mecanismos de verificacion ni alineacion adicional.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3-4B-Base y del dataset yahma/alpaca-cleaned.
- No es un modelo de chat: no usa la plantilla de chat de Qwen; usarlo con esa plantilla puede degradar la calidad de las respuestas.
- Evaluacion limitada: solo 200 instrucciones del mismo dataset de entrenamiento, con ROUGE-L como metrica aproximada; no hay benchmarks estandar ni evaluaciones independientes.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.
- El recuento de parametros del repo no esta verificado; el tamano de 4B procede del identificador del modelo base y debe confirmarse antes de planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asifsyed67/qwen3-4b-instruct-alpaca
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/yahma/alpaca-cleaned
