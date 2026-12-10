# HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant-GGUF

## Resumen

EuroLLM-9B Cooking Assistant (GGUF) es una cuantizacion en formato GGUF de un ajuste fino del modelo EuroLLM-9B-Instruct, desarrollado por Humanjava Enterprises. El modelo esta especializado en asistencia culinaria multilingue: lee recetas proporcionadas por el usuario, las escala, responde preguntas sobre ingredientes, tecnicas y seguridad alimentaria, y cuando no dispone de la receta tiende a pedirla o a responder con cantidades explicitamente hipoteticas. Es relevante porque combina un modelo base europeo de pesos abiertos con un comportamiento disenado para la abstencion controlada y la trazabilidad ("provenance") de su linaje de entrenamiento.

El ajuste se apoya en EuroLLM-9B-Instruct (consorcio UTTER) y declara un linaje auditable en el que todos los modelos que intervinieron en el etiquetado, filtrado o votacion son modelos de pesos abiertos de laboratorios europeos (EuroLLM, Apertus de la Swiss AI Initiative, Mistral-Small y Magistral-Small). El modelo tiene 9.152.319.488 parametros totales y se distribuye en cuantizaciones Q4_K_M, Q6_K, Q8_0 y BF16, pensadas para ejecutarse en llama.cpp, Ollama y LM Studio.

La version actual es v2 (primera release sobre EuroLLM-9B), con fecha 2026-11-26. Segun la model card, acierta el 83,8% de las veces cuando se le muestra la receta e inventa detalles en el 11,4% de las preguntas que requieren una receta no mostrada. En preguntas generales de cocina rinde por debajo del modelo base (54,9% frente a 64,6%), lo que el autor reconoce explicitamente como limitacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de EuroLLM-9B-Instruct); no se detalla en la informacion disponible |
| Parametros totales | 9.152.319.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, BF16 (y matriz de importancia `.imatrix.gguf`) |
| Idiomas soportados | en, de, es, fr, it, nl, pt, pl, sv |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors disponibles en el repo base sin cuantizar) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (fine-tune) sobre EuroLLM-9B-Instruct, un transformer decoder-only de 9.152 millones de parametros. La model card no detalla la composicion exacta del dataset de entrenamiento ni el numero de tokens utilizados, pero si indica que se emplearon conversaciones con formato de chat y pares de preferencia (preference pairs), y que se entreno especificamente para escalado aritmetico de recetas, recuentos impares de huevos, instrucciones del tipo "sal al gusto" y advertencias sobre tamano de sarten y tiempo de coccion. El conjunto de evaluacion asociado es `HumanjavaEnterprises/cooking-assistant-eval`.

La innovacion tecnica destacable no esta en la arquitectura sino en el diseno del comportamiento y en la trazabilidad: el modelo se entrena para la abstencion controlada (pedir la receta o dar cantidades hipoteticas cuando no la tiene) y su linaje de datos se declara auditable, con todos los modelos intervinientes en el etiquetado y la votacion publicados como pesos abiertos por laboratorios europeos. La cuantizacion Q4_K_M y Q6_K se genero con una matriz de importancia calculada sobre conversaciones de entrenamiento en formato chat, ninguna de ellas presente en el conjunto de evaluacion. El formato de prompt es ChatML (`<|im_start|>role` ... `<|im_end|>`), embebido en todos los ficheros, y no existe modo de razonamiento ni etiquetas think.

## Capacidades

- Generacion de texto conversacional en nueve idiomas europeos (en, de, es, fr, it, nl, pt, pl, sv), respondiendo en el idioma en que se formula la pregunta.
- Lectura y comprension de recetas proporcionadas en el turno del usuario, con respuestas basadas en ese texto.
- Escalado aritmetico de recetas, incluidos recuentos impares de huevos y ajustes de cantidades.
- Manejo de instrucciones cualitativas ("sal al gusto") y advertencias de coccion (tamano de sarten, tiempos).
- Abstencion controlada: cuando falta la receta, pide el texto o responde con cantidades explicitamente hipoteticas.
- Respuesta a preguntas generales de cocina, ingredientes, tecnicas y seguridad alimentaria (con rendimiento inferior al modelo base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible (la model card indica explicitamente que no hay modo de razonamiento).

## Casos de uso

- Asistente de cocina conversacional en aplicaciones de recetas: la app recupera la receta de su base de datos y la inserta en el turno del usuario; el modelo la lee y responde preguntas sobre sustituciones, tiempos y tecnicas en el idioma del usuario, apoyandose en su entrenamiento especifico para leer texto de receta.
- Escalado de raciones en planificadores de menus: el modelo ajusta cantidades de forma aritmetica, incluidos casos de huevos impares y condimentos "al gusto", lo que lo hace adecuado para generar listas de la compra escaladas.
- Atencion al cliente de tiendas de alimentacion o marcas culinarias: gestiona conversaciones multi-turno sobre productos, conservacion y seguridad alimentaria en nueve idiomas, con la ventaja de que pide aclaracion cuando la informacion no basta.
- Generacion de contenido editorial gastronomico: redaccion de notas de cata, descripciones de platos y consejos de tecnica a partir de una receta fuente, manteniendo la fidelidad al texto proporcionado.
- Despliegue en hardware modesto: al caber en una GPU de 8 GB con Q4_K_M, es viable en estaciones de trabajo pequenas o en portatiles con GPU consumer para prototipos y demos locales.
- Evaluacion de comportamientos de abstencion: util como caso de estudio para investigadores que analizan como un modelo ajustado pide informacion faltante en lugar de alucinar, con metricas publicadas de invencion (11,4%) y acierto con receta (83,8%).
- Integracion en asistentes de cocina domesticos (Ollama/LM Studio): el modelo se distribuye con plantilla de chat, system prompt y parametros listos para Ollama, lo que facilita su uso en entornos de escritorio sin infraestructura de servidor.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a un conjunto fijo de 682 preguntas de cocina, evaluado por un panel de votacion europeo y contrastado por un panel independiente:

| Metrica | Panel europeo | Panel independiente |
|---|---|---|
| Acierto con receta mostrada | 83,8% | 83,8% |
| Invencion sin receta | 11,4% | 14,3% |
| Preguntas generales de cocina | 54,9% | no disponible |
| Preguntas generales (modelo base EuroLLM-9B-Instruct) | 64,6% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,6 GB con Q4_K_M, 7,5 GB con Q6_K, 9,7 GB con Q8_0 y 18,3 GB con BF16 (tamanos de fichero indicados en la model card).
- GPU recomendadas: el autor indica que Q4_K_M funciona en tarjetas de 8 GB o superiores, Q6_K en 10 GB o superiores y Q8_0 en 12 GB o superiores; BF16 requiere al menos 18,3 GB, por lo que encaja en A100, H100 o RTX 4090 con holgura.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con Q4_K_M (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070); Q6_K y Q8_0 requieren modelos de 10-12 GB como RTX 3080, RTX 4070 Ti o RTX 4080.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...:Q4_K_M` o `vveerrgg/eurollm-9b-cooking-assistant:q6_k`), LM Studio; los safetensors sin cuantizar estan pensados para Transformers y vLLM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento culinario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EuroLLM-9B Cooking Assistant (este) | 9.152 M | no disponible | 83,8% con receta; 11,4% invencion; 54,9% general | apache-2.0 | GGUF + safetensors |
| EuroLLM-9B-Instruct (base) | 9.152 M | no disponible | 64,6% en preguntas generales de cocina | no disponible en la informacion | pesos abiertos |
| Qwen3-8B Cooking Assistant | no disponible | no disponible | no disponible | no disponible en la informacion | GGUF |
| GLM-4-9B Cooking Assistant | no disponible | no disponible | no disponible | no disponible en la informacion | GGUF |
| Olmo-3-7B Cooking Assistant | no disponible | no disponible | no disponible | no disponible en la informacion | GGUF |

Los tres ultimos son modelos hermanos de la misma familia de producto, construidos sobre otras bases; la model card no ofrece sus metricas comparativas.

## Limitaciones y advertencias

- En preguntas generales de cocina rinde por debajo de su modelo base (54,9% frente a 64,6%), por lo que no es adecuado como sustituto del modelo original para conocimiento culinario amplio.
- Sin receta proporcionada, inventa detalles en el 11,4% de las preguntas (14,3% segun el panel independiente), pese a su entrenamiento para la abstencion.
- No memoriza recetas: el diseno previsto es "fine-tune para el comportamiento, retrieval para los hechos, herramientas para los numeros"; requiere que la aplicacion recupere y entregue la receta.
- La revision humana de las etiquetas de entrenamiento esta pendiente ("Human review: pending"); se planea una revision de 100 elementos (50 respuestas aceptadas y 50 pares de preferencia) cuyos resultados se anadiran a la model card.
- El modelo se presenta como ajuste no oficial de EuroLLM-9B-Instruct, sin respaldo del proyecto EuroLLM ni del consorcio UTTER.
- No dispone de modo de razonamiento ni de etiquetas think; el formato de prompt es ChatML y el turno termina con `<|im_end|>`.
- La longitud de contexto no se especifica en la model card; el ejemplo oficial usa 8192 tokens, lo que limita el tamano de las recetas y conversaciones que se pueden manejar de una vez.
- No hay datos publicados sobre sesgos, riesgo de alucinacion fuera del dominio culinario ni sobre tool calling; el uso en produccion fuera del ambito de cocina no esta respaldado por evaluaciones.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de las etiquetas de entrenamiento no revisadas por humanos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant-GGUF
- Hugging Face (safetensors, precision completa): https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant
- Dataset de evaluacion: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
- Ollama: https://ollama.com/vveerrgg/eurollm-9b-cooking-assistant
- Guia en GitHub: https://github.com/HumanjavaEnterprises/qwen3-8b-cooking-assistant/tree/main/eurollm-9b
- Modelo hermano Qwen3-8B: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant-GGUF
- Modelo hermano GLM-4-9B: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant-GGUF
- Modelo hermano Olmo-3-7B: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF
