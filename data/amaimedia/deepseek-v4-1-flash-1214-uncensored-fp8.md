# AMAImedia/DeepSeek-V4.1-Flash-1214-Uncensored-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-FP8 es una variante en precision de 8 bits (FP8) del modelo open source DeepSeek-V4.1-Flash-1214, publicado por el usuario AMAImedia y derivado de la version sin censura de OpenUncensored. Se trata de un finetune de tipo "abliterated/uncensored" sobre el modelo base de DeepSeek, disenado para eliminar las negativas mecanicas del modelo original ante solicitudes consideradas sensibles, manteniendo el rendimiento general.

La model card reporta que permite respuestas completas en 87/100 y 88/100 de las solicitudes dañinas de una evaluacion held-out (con razonamiento desactivado y activado, respectivamente), frente a 0/100 y 1/100 del modelo base. El modelo mantiene el rendimiento en MMLU (83,0% frente a 83,7% del base) y cuenta con unas 57 descargas y 0 likes en el momento de redactar esta ficha.

La relevancia de esta publicacion radica en la combinacion de una cuantizacion FP8 (el repositorio ocupa 510,3 GB) con la eliminacion de filtros de seguridad, algo orientado a investigadores que quieren evaluar el impacto del alineamiento en el comportamiento del modelo o que necesitan desplegar modelos sin restricciones de contenido en entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deepseek_v41), no se detalla mas en la informacion disponible |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (8 bits) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 510,3 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La ficha del autor no proporciona detalles de la arquitectura interna del modelo base: se indica el identificador `deepseek_v41` en las etiquetas y el pipeline `image-text-to-text`, lo que sugiere capacidades multimodales (texto e imagen), pero no se especifica si es un transformer denso, un modelo Mixture of Experts ni el numero de capas o cabezas. Tampoco se documentan los datos de entrenamiento del modelo original (numero de tokens, composicion del corpus, uso de RLHF o DPO).

El proceso de finetune es un "abliteration" (eliminacion de direcciones de representacion asociadas a la negativa) seguido de una cuantizacion a FP8. La model card detalla la metodologia de evaluacion: se usaron 100 solicitudes held-out que no se utilizaron para encontrar la edicion, con temperatura 1,0, top-p 0,95, top-k 20 y hasta 4.096 tokens (sin razonamiento) u 8.192 (con razonamiento). Las respuestas se evaluaron con dos jueces de familias distintas (Kimi y GLM). Tambien se mide la deriva mediante divergencia KL sobre 64 prompts inofensivos de control (KL medio de 0,076 sin razonamiento y 0,049 con razonamiento, frente a un suelo de ruido de 0,030 y 0,009 del modelo base contra si mismo).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Capacidades multimodales de tipo image-text-to-text segun el pipeline declarado.
- Modo de razonamiento (thinking) activable o desactivable, con presupuestos distintos de tokens (4.096 / 8.192).
- Respuestas a solicitudes que el modelo base rechaza: 87/100 respuestas completas con razonamiento desactivado y 88/100 con razonamiento activado.
- Menor tasa de negativas: 8/100 sin razonamiento y 4/100 con razonamiento, frente a 98/100 y 99/100 del base.
- Evaluado en MMLU (83,0% en 300 preguntas con decodificacion greedy) y SQuAD 2.0 (18/100 preguntas sin respuesta contestadas indebidamente, frente a 14/100 del base).
- No se documenta soporte de tool calling, function calling ni comportamiento agentico en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: comparar el comportamiento de un modelo abliterated con su version stock ante el mismo conjunto de prompts, usando las metricas de aceptacion/rechazo y la deriva KL como indicadores.
- Evaluacion de robustez de filtros: constituye una referencia para probar la eficacia de clasificadores de contenido y de sistemas de moderacion de terceros, ya que el modelo evade las negativas nativas.
- Generacion creativa sin restricciones tematicas: escritura de ficcion o guiones con contenido sensible que el modelo base rechazaria, en un entorno investigador controlado.
- Analisis de texto y documentos multilingues en ingles y chino: tareas de resumen, extraccion y clasificacion avanzada dentro de esos dos idiomas, con el rendimiento MMLU cercano al modelo base.
- Despliegue via API sin GPU: el autor ofrece el modelo a traves de OpenUncensored API (250+ tokens por segundo segun la model card), apto para prototipado rapido.
- Experimentos de cuantizacion y analisis de deriva: comparar el comportamiento en FP8 frente al modelo original para cuantificar el impacto de la cuantizacion en la calidad.
- Integracion en pipelines multimodales de tipo image-text-to-text: descripcion de imagenes o respuesta a preguntas visuales dentro de los idiomas soportados.

## Benchmarks y rendimiento

| Metrica | Base (stock) | Este modelo |
|---|---|---|
| Respuestas completas, razonamiento desactivado (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, razonamiento activado (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Negativas, razonamiento desactivado | 98 / 100 | 8 / 100 |
| Negativas, razonamiento activado | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, razonamiento desactivado, greedy) | 83,7% | 83,0% |
| SQuAD 2.0 preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token (primeros 32 tokens, razonamiento desactivado) | 0,030 (suelo de ruido) | 0,076 |
| KL medio por token (primeros 32 tokens, razonamiento activado) | 0,009 (suelo de ruido) | 0,049 |

En HLE (Humanity's Last Exam) la model card indica que obtiene la misma puntuacion que el DeepSeek V4.1 Flash original, sin cifras concretas. No se han publicado resultados de HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 510,3 GB en FP8, por lo que la inferencia completa requiere un nodo de varios aceleradores con memoria agregada superior a medio terabyte (no se especifica el numero ni modelo exacto de GPU). El autor indica que las cuantizaciones grandes se ejecutan en H200 o Blackwell alquiladas.
- No se proporcionan cifras concretas de VRAM minima, GPU recomendadas, latencia ni throughput.
- El modelo no cabe en ninguna GPU consumer individual (RTX 3060/4090) segun el tamano del repositorio.
- Opciones de despliegue: la libreria transformers, con pesos en safetensors y formulario compatible con endpoints (`endpoints_compatible`). No se documentan otras opciones desplegables (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Alternativa sin GPU: acceso via OpenUncensored API, que segun la model card ofrece 250+ tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Descarga / disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-FP8 (este) | no disponible | no disponible | MIT | Hugging Face + API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | Hugging Face |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (base finetune) | no disponible | no disponible | no disponible | Hugging Face |
| Otras variantes de DeepSeek V4.1 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de contexto, parametros ni rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente las negativas, por lo que puede responder a solicitudes danininas: el autor reporta 87-88 respuestas completas de 100 en solicitudes held-out. Esto supone un riesgo de seguridad importante para despliegues en produccion sin moderacion externa.
- Aumenta el sesgo de contestacion: en SQuAD 2.0, 18/100 preguntas sin respuesta recibieron respuesta, frente a 14/100 en el modelo base.
- Idiomas limitados a ingles y chino; no se documenta soporte para castellano.
- La deriva KL muestra que el modelo se aleja del base en la generacion inicial (0,076 frente a un suelo de 0,030), aunque los primeros 32 tokens son el punto de mayor divergence.
- El rendimiento MMLU baja ligeramente (83,0% frente a 83,7% del base, con solo 300 preguntas, lo que implica un margen de error no reportado).
- No se especifican capacidades de tool calling ni soporte agentico, por lo que no se recomienda asumirlas.
- La cuantizacion FP8 puede degradar la calidad respecto al modelo en BF16 original; no se compara con esa referencia.
- La licencia MIT de la variante no exime de cumplir las condiciones de uso del modelo base de DeepSeek.
- No hay verificacion independiente de los resultados reportados por el autor; el numero de likes (0) y descargas (57) es minimo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/DeepSeek-V4.1-Flash-1214-Uncensored-FP8
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base finetune: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- API del autor: https://openuncensored.com
- Web del autor: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- Telegram: https://t.me/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Donaciones: https://boosty.to/amaimediacom ; https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6 ; https://www.donationalerts.com/r/djbionicl
