# goldnode/gemma-4-12B-it-gnde-GGUF

## Resumen

`goldnode/gemma-4-12B-it-gnde-GGUF` es una coleccion de cuantizaciones GGUF del modelo `google/gemma-4-12B-it`, publicada por el usuario goldnode. No es un fine-tune ni un modelo nuevo: se trata de conversiones a precision reducida generadas directamente desde los pesos originales de Google, pensadas para ejecutar el modelo en GPUs de consumo con memoria limitada (8 GB y 10 GB).

La particularidad de esta publicacion es el metodo de cuantizacion "gnde", que selecciona los formatos de cada tensor mediante medicion en lugar de aplicar las reglas fijas estandar de llama.cpp. Segun la model card, esto produce archivos del mismo tamano o ligeramente menores que la cuantizacion estandar equivalente, pero con menor divergencia KL respecto al modelo en precision completa y mayor tasa de coincidencia en el siguiente token.

El modelo base tiene 11.907.350.576 parametros (aproximadamente 12B) y esta orientado a generacion de texto conversacional. La relevancia practica de esta ficha es que permite ejecutar un modelo de 12B en tarjetas de 8 GB con contexto de 8k, algo que con cuantizaciones estandar resulta mas ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base transformer de Google; no se detalla en la informacion proporcionada) |
| Parametros totales | 11.907.350.576 (aproximadamente 12B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible como limite oficial; la model card mide el consumo de memoria con contexto de 8k |
| Tipos de cuantizacion | Q3_K_M (6.03 GB) y Q4_K_M (7.38 GB), metodo gnde |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (terminos Gemma 4) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 13.4 GB |
| Modelo base | google/gemma-4-12B-it |
| Biblioteca | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo base `google/gemma-4-12B-it`, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. Lo unico confirmado es que se trata de la variante instruct ("it") de Gemma 4 con aproximadamente 12B de parametros y que el modelo base es de Google.

En cuanto al proceso de cuantizacion, la model card indica que los archivos se generan desde los pesos en precision completa y que los formatos de cada matriz se eligen por medicion para ese modelo y ese tamano concreto, en lugar de seguir las reglas fijas estandar. La matriz de importancia (`gemma-4-12B-it-gnde.imatrix.gguf`) se construyo con los primeros 600 KB de WikiText-103 (Merity et al., CC BY-SA 4.0). Las mediciones de fidelidad se realizaron frente al modelo en precision completa sobre 120 conversaciones propias del modelo, con ventanas de 512 tokens, y las cuantizaciones estandar de comparacion se generaron desde los mismos pesos con la misma matriz.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno (pipeline `text-generation`, tag `conversational`).
- El modelo base es la variante instruct de Gemma 4, por lo que se espera soporte de instrucciones, pero no se detallan capacidades concretas en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del Hub aparece vacio.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: el repositorio incluye el tag `endpoints_compatible`.

## Casos de uso

- Ejecucion local en GPU de 8 GB: con el archivo `Q3_K_M` (6.03 GB) el modelo cabe completo en una tarjeta de 8 GB con contexto de 8k, dejando aproximadamente 1 GB libre en llama.cpp. Es el caso de uso principal declarado por el autor.
- Ejecucion local en GPU de 10 GB: con `Q4_K_M` (7.38 GB) el modelo ocupa 7.7 GB en llama.cpp a 8k de contexto, lo que permite una cuantizacion de mayor fidelidad (88.8% de coincidencia en el siguiente token) en tarjetas de 10 GB.
- Asistente conversacional de escritorio con LM Studio u Ollama: la model card proporciona los comandos directos (`ollama run hf.co/goldnode/gemma-4-12B-it-gnde-GGUF:Q4_K_M` y `llama-server -hf ...`), lo que facilita integrarlo en flujos de chat local sin infraestructura adicional.
- Prototipado de aplicaciones de texto en equipos sin GPU de datacenter: al ser un GGUF de 12B con cuantizacion agresiva, permite validar prompts y flujos conversacionales antes de migrar a un despliegue mayor.
- Evaluacion comparativa de tecnicas de cuantizacion: los datos de divergencia KL y coincidencia de siguiente token publicados permiten usar estos archivos como referencia frente a cuantizaciones estandar en experimentos de investigacion sobre compresion de modelos.
- Integracion en pipelines que consumen GGUF mediante `endpoints_compatible`: el tag indica compatibilidad con endpoints, aunque no se detallan los detalles de integracion en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de fidelidad de la cuantizacion respecto al modelo en precision completa:

| Archivo | Tamano | Divergencia KL media | Mismo siguiente token | Cuantizacion estandar | Tamano | Divergencia KL media | Mismo siguiente token |
|---|---|---|---|---|---|---|---|
| gnde Q3_K_M | 6.03 GB | 0.410 | 83.3% | Q3_K_M | 6.09 GB | 0.533 | 81.6% |
| gnde Q4_K_M | 7.38 GB | 0.224 | 88.8% | Q4_K_M | 7.38 GB | 0.283 | 87.8% |

Medido frente al modelo en precision completa sobre 120 conversaciones propias del modelo, con ventanas de 512 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia a 8k de contexto en llama.cpp: 6.5 GB con `Q3_K_M` y 7.7 GB con `Q4_K_M`.
- VRAM estimada en tensrun a 8k de contexto: 7.6 GB con `Q3_K_M` y 8.9 GB con `Q4_K_M` (la model card advierte que en tensrun el archivo Q4_K_M queda muy justo en una tarjeta de 10 GB).
- GPU recomendadas segun la model card: 8 GB para `Q3_K_M` y 10 GB para `Q4_K_M`. No se mencionan A100, H100 ni RTX 4090 de forma explicita.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB y 10 GB con los archivos correspondientes.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio y tensrun (herramienta del mismo autor). No se mencionan vLLM ni TGI.
- Latencia y throughput: no se proporcionan cifras para este modelo. La model card solo indica, para el modelo E2B en procesador de 8 nucleos, unos 14 tokens por segundo, dato que no aplica a este 12B.

## Comparativa con modelos similares

La informacion proporcionada solo permite comparar con las cuantizaciones estandar del mismo modelo base y con otros modelos de la familia Gemma 4 publicados por el mismo autor:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-it-gnde Q3_K_M | 12B | 8k medido | 83.3% mismo siguiente token, KL 0.410 | Apache 2.0 | GGUF, 6.03 GB |
| gemma-4-12B-it Q3_K_M estandar | 12B | 8k medido | 81.6% mismo siguiente token, KL 0.533 | Apache 2.0 | GGUF, 6.09 GB |
| gemma-4-12B-it-gnde Q4_K_M | 12B | 8k medido | 88.8% mismo siguiente token, KL 0.224 | Apache 2.0 | GGUF, 7.38 GB |
| gemma-4-12B-it Q4_K_M estandar | 12B | 8k medido | 87.8% mismo siguiente token, KL 0.283 | Apache 2.0 | GGUF, 7.38 GB |
| gemma-4-26B-A4B-it-gnde | 26B (MoE, A4B) | 8k medido | No disponible en la informacion | Apache 2.0 | GGUF, IQ3_XXS / IQ4_XS / Q4_K_M |
| gemma-4-E4B-it-gnde | No disponible | 8k medido | No disponible en la informacion | Apache 2.0 | GGUF, IQ3_XXS / Q4_K_M |
| gemma-4-E2B-it-gnde | No disponible | 8k medido | No disponible en la informacion | Apache 2.0 | GGUF, Q3_K_M / Q4_K_M |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al ser una cuantizacion de los pesos originales, hereda el comportamiento y los sesgos del modelo base de Google.
- Riesgo de alucinacion: no cuantificado en la informacion disponible. La cuantizacion introduce divergencia respecto al modelo en precision completa (KL 0.410 en Q3_K_M y 0.224 en Q4_K_M), lo que puede aumentar ligeramente los errores respecto al original.
- Limitaciones de contexto o idioma: el limite oficial de contexto no se indica; las mediciones se hicieron a 8k. Los idiomas soportados no estan disponibles en el Hub.
- Restricciones de licencia: Apache 2.0 segun la model card, con enlace a los terminos de Gemma 4 de Google. Conviene revisar dichos terminos antes de uso comercial.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria. La model card advierte que el archivo Q4_K_M es el predeterminado cuando no se especifica etiqueta, de modo que en tarjetas de 8 GB hay que solicitar explicitamente `:Q3_K_M`. En tensrun, el Q4_K_M queda muy justo en 10 GB. La matriz de importancia usa WikiText-103 (CC BY-SA 4.0), lo que puede ser relevante segun el uso previsto.
- Los archivos no son fine-tunes: el comportamiento, incluidos los guardrails del modelo original, es el del modelo de Google.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Terminos de licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Herramienta tensrun: https://github.com/goldnode/tensrun
- Variante E2B gnde: https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
- Variante E4B gnde: https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
- Variante 26B-A4B gnde: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
