# cody-li/gemma4-31b-atc-finetune-32-64-v2-merged-16bit

## Resumen

`cody-li/gemma4-31b-atc-finetune-32-64-v2-merged-16bit` es un ajuste fino (finetune) del modelo Gemma 4 de 31B en su variante instruct, realizado por el usuario cody-li (la model card indica "xl-24" como desarrollador) sobre la version cuantizada a 4 bits de Unsloth (`unsloth/gemma-4-31B-it-unsloth-bnb-4bit`). El resultado se ha fusionado (merged) y exportado en precision de 16 bits, con un total de 31.273.088.876 parametros y un repositorio de 62,6 GB en formato safetensors.

El modelo es multimodal de tipo image-text-to-text (pipeline `image-text-to-text`), por lo que acepta entradas de imagen y texto y genera texto. El entrenamiento se realizo con Unsloth y TRL, segun indica la propia model card, lo que permite un ajuste fino aproximadamente 2 veces mas rapido que el flujo estandar. La licencia declarada es Apache 2.0 y el unico idioma listado es ingles.

Su relevancia practica es limitada pero concreta: se trata de un artefacto de ajuste fino personal con cero descargas y cero likes en el momento de la consulta, sin model card tecnica detallada, sin benchmarks publicados y sin documentacion sobre el dataset de ajuste. Es util como ejemplo de pipeline de finetune multimodal con Unsloth sobre Gemma 4, pero no como modelo listo para produccion sin evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, multimodal image-text-to-text; detalles de capas y atencion no publicados en la informacion disponible) |
| Parametros totales | 31.273.088.876 (31,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El checkpoint publicado esta en 16 bits (merged); el modelo base de partida era una cuantizacion BNB de 4 bits. No se listan otras cuantizaciones disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 62,6 GB |
| Pipeline | image-text-to-text |
| Modelo base | `unsloth/gemma-4-31B-it-unsloth-bnb-4bit` |
| Tags relevantes | transformers, text-generation-inference, unsloth, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Los metadatos indican que pertenece a la familia Gemma 4, que el pipeline es `image-text-to-text` (multimodal de imagen y texto a texto) y que el checkpoint deriva de la variante instruct de 31B cuantizada a 4 bits por Unsloth. El checkpoint final se ha fusionado en precision de 16 bits, lo que implica que los adaptadores del ajuste fino se han integrado en los pesos base.

El proceso de entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun la model card, con una mejora declarada de velocidad de 2x. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni la naturaleza de la tarea de ajuste (el nombre del repositorio sugiere "atc-finetune-32-64-v2", pero no se documenta que significa). Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` y el pipeline declarado.
- Procesamiento multimodal de imagen y texto a texto (`image-text-to-text`): el modelo acepta imagenes como entrada junto con texto.
- Compatible con `text-generation-inference` y con endpoints (`endpoints_compatible`), lo que facilita su despliegue como servicio.
- Capacidad de ajuste fino adicional: al estar en safetensors y en formato transformers, es reentrenable con Unsloth/TRL.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo de pensamiento (etiquetas think), vision avanzada o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de pipelines de ajuste fino multimodal: el modelo sirve como referencia para reproducir un flujo Unsloth + TRL sobre Gemma 4 31B con cuantizacion BNB de 4 bits y fusion posterior a 16 bits, comparando el efecto del finetune frente al modelo base.
- Prototipado de asistentes que describen imagenes: al aceptar entradas de imagen y texto, puede usarse para generar descripciones o responder preguntas sobre imagenes en un entorno de pruebas controlado.
- Clasificacion y extraccion de informacion a partir de documentos con imagenes: el modelo puede recibir capturas o escaneos y devolver texto estructurado, siempre que se valide el comportamiento con datos propios.
- Base para un segundo ajuste fino especifico de dominio: al estar en 16 bits y safetensors, se puede cargar en transformers y aplicar LoRA/QLoRA adicional sobre un dataset propio en ingles.
- Servicio de inferencia con TGI: gracias a los tags `text-generation-inference` y `endpoints_compatible`, puede desplegarse detras de un servidor TGI para pruebas de latencia y throughput.
- Generacion de texto conversacional en ingles: el tag `conversational` indica que el checkpoint esta orientado a dialogos; es adecuado para experimentos de chatbot en ingles, no para produccion sin evaluacion previa.
- Investigacion sobre el impacto de la fusion de pesos: comparar el checkpoint fusionado en 16 bits frente al modelo base cuantizado a 4 bits permite medir perdidas o ganancias de calidad atribuibles a la fusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 62,5 GB solo para pesos (31,27 B x 2 bytes), mas memoria para el contexto y las activaciones; en la practica se requiere una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPUs.
- VRAM estimada con cuantizacion a 8 bits: en torno a 31 GB de pesos, mas overhead; cabe en una A100 40GB o en dos RTX 4090 de 24 GB.
- VRAM estimada con cuantizacion a 4 bits: en torno a 16-18 GB de pesos, mas overhead; puede caber en una RTX 4090 de 24 GB con contexto moderado.
- GPU recomendadas: A100 80GB o H100 80GB para el checkpoint en 16 bits; RTX 4090, RTX 3090 o A6000 para versiones cuantizadas a 4 u 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) unicamente tras cuantizar a 4 bits; el checkpoint publicado en 16 bits no cabe en una GPU de consumo individual.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cody-li/gemma4-31b-atc-finetune-32-64-v2-merged-16bit | 31,27 B | no disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face, 0 descargas |
| unsloth/gemma-4-31B-it-unsloth-bnb-4bit (modelo base) | 31 B (cuantizado 4 bits) | no disponible | Si (hereda del base) | Apache 2.0 (segun el finetune) | Hugging Face |
| Gemma 4 31B instruct (familia base) | 31 B | no disponible | Si | Apache 2.0 (segun la ficha del finetune) | Hugging Face |

La comparativa se limita al modelo base y a la familia Gemma 4 31B porque no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada. La diferencia principal del checkpoint es el ajuste fino adicional y la fusion a 16 bits; no hay evidencia publicada de mejora de rendimiento frente al base.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, por lo que no se puede afirmar ninguna mejora sobre el modelo base.
- Model card minima: no se documenta el dataset de ajuste, la tarea concreta ("atc" no se explica), la longitud de contexto ni el procedimiento de evaluacion.
- Riesgo de alucinacion: al ser un finetune sin evaluacion publicada, el riesgo de alucinacion no esta cuantificado y debe asumirse como el del modelo base o superior.
- Sesgos conocidos: no disponibles; no se ha publicado analisis de sesgos.
- Limitacion de idioma: el campo `language` solo incluye ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y las condiciones de Gemma 4 deben verificarse en la ficha original de Unsloth/Google antes de un uso comercial.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que el comportamiento haya sido validado por terceros.
- Tamano del repo: 62,6 GB en 16 bits, lo que exige hardware de gama alta o cuantizacion posterior para su despliegue.
- No se indica si el ajuste fino preserva las capacidades multimodales del modelo base; conviene validarlo con pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-31b-atc-finetune-32-64-v2-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-31B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
