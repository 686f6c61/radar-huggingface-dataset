# abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial

## Resumen

Smaug-Qwen4-35B-A3B-Multilingual-Dial es un ajuste fino de Qwen/Qwen4-35B-A3B publicado por Abacus.AI, orientado a corregir la confusion de idiomas (language confusion) en respuestas multilingues. El problema que aborda es concreto: los modelos Qwen4 tienden a introducir caracteres de un script inesperado (por ejemplo, caracteres chinos en respuestas en japones o polaco), y este checkpoint combina el fix de LPFchan (Qwen4-35B-A3B-Multilingual-Fix-LoRA) con un "dial" entrenado por Abacus.AI para reducir esa tasa de forma sostenida.

Segun las mediciones del autor sobre 4.000 prompts con thinking activado, la tasa de respuestas marcadas baja del 29,07% en Qwen4-35B-A3B al 1,63% en Smaug, y del 3,86% con el LoRA de LPFchan por separado al 1,63%. El modelo mantiene la arquitectura MoE con vision del base (pipeline image-text-to-text), con 56,8 mil millones de parametros totales y un contexto declarado de hasta 1.048.576 tokens. Es relevante ahora porque los despliegues multilingues en produccion (aleman, japones, polaco, ruso) sufren degradaciones de calidad dificiles de detectar por evaluacion humana, y este checkpoint ofrece una mitigacion medible con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE multimodal (image-text-to-text), con modo de razonamiento configurable |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | 35B (según la nomenclatura A3B del modelo base; no se detalla el reparto exacto) |
| Longitud de contexto | Hasta 1.048.576 tokens (maximo del modelo); el ejemplo de vLLM limita a 65.536 |
| Tipos de cuantizacion | BF16 en este repo; GGUF Q4_K_M disponible en repo separado |
| Idiomas soportados | en, de, ja, pl, ru (foco de la correccion); el base Qwen4 es multilingue amplio |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo hermano |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE multimodal con pipeline image-text-to-text, y se distribuye como ajuste fino (base_model_relation: finetune). La intervencion de Abacus.AI se centra en el comportamiento linguistico: el checkpoint incorpora el fix de LPFchan (LoRA Multilingual-Fix v3.2) y un "dial" propio entrenado por Abacus.AI que ajusta la tendencia del modelo a cambiar de script dentro de una misma respuesta.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La evaluacion se realizo con 500 instrucciones Bactrian-X y 500 preguntas de pasaje Belebele por idioma, fuera del conjunto de entrenamiento, muestreando una respuesta por prompt y modo con temperatura 1.0, top_p 0.95 y top_k 20, hasta 60.000 tokens de salida. El modelo conserva el modo de razonamiento del base con niveles de esfuerzo low, high (por defecto) y xhigh, y las etiquetas think asociadas al modo thinking.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (low, high, xhigh).
- Capacidades multimodales de entrada imagen-texto heredadas del base (pipeline image-text-to-text).
- Generacion de codigo y matematicas (heredadas del base Qwen4).
- Soporte de tool calling y function calling, con parser qwen4 en vLLM (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Compatible con endpoints de la API de vLLM (`endpoints_compatible`).
- Multilingue con foco especifico en aleman, japones, polaco y ruso, ademas de ingles.
- Reduccion de confusion de scripts: el autor reporta 1,63% de respuestas marcadas con thinking activado frente al 29,07% del base.

## Casos de uso

- Atencion al cliente multilingue en Europa: el modelo gestiona conversaciones en aleman, polaco y ruso sin introducir caracteres de scripts ajenos, lo que evita respuestas incoherentes en canales de soporte. El contexto de hasta 1M tokens permite arrastrar historial extenso.
- Traduccion y localizacion de contenido: al reducir el cambio de script en japones (del 42,93% al 2,00% en la medicion del autor), es adecuado para pipelines de localizacion donde una revision humana por idioma es costosa.
- Asistentes con vision: el pipeline image-text-to-text permite procesar capturas, documentos escaneados o imagenes con texto en varios idiomas y responder en el idioma del usuario.
- Generacion de codigo con tool calling: integrable en flujos de CI/CD o agentes que llaman a APIs mediante function calling, usando el parser qwen4 de vLLM.
- Razonamiento multi-paso con modo thinking: tareas de analisis que requieren traza de razonamiento, ajustable entre low, high y xhigh segun el coste de latencia aceptable.
- Despliegue local en estaciones de trabajo: con el GGUF Q4_K_M (36,0 GB) y 21,8 GiB de VRAM medidos en llama.cpp en una RTX PRO 6000 con contexto de 32K, es viable en entornos sin cluster.
- Procesamiento de documentos largos: el contexto de hasta 1.048.576 tokens permite analizar contratos o informes extensos, siempre que la memoria disponible lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica una evaluacion propia de confusion de scripts:

| Idioma del prompt | Qwen4-35B-A3B | + LPFchan v3.2 | Smaug |
|---|---:|---:|---:|
| Japones | 42,93% | 7,52% | 2,00% |
| Polaco | 27,69% | 4,61% | 2,00% |
| Ruso | 25,68% | 2,11% | 1,70% |
| Aleman | 19,98% | 1,20% | 0,80% |
| Todos cuatro | 29,07% | 3,86% | 1,63% |
| Marcadas / completadas | 1.158/3.983 | 154/3.989 | 65/3.995 |

Con thinking desactivado, Qwen4-35B-A3B marco 19,04% (760/3.992), el LoRA de LPFchan 1,75% (70/3.992) y Smaug 0,65% (26/3.995) en una B300 y 0,85% (34/3.993) en una H200. La comparacion emparejada entre LPFchan y Smaug (solo LPFchan marcado 145 frente a solo Smaug 55) resulta significativa con p < 0,001 (test de signos bilateral). El test solo detecta caracteres de script inesperado; no evalua fluidez, exactitud factual ni calidad de traduccion.

## Requisitos de hardware

- Inferencia BF16: el repo completo ocupa 113,7 GB, por lo que requiere multiples GPU de 80 GB o un nodo con memoria agregada suficiente.
- GGUF Q4_K_M: 36,0 GB de archivo; 21,8 GiB de VRAM medidas en llama.cpp en una RTX PRO 6000 con contexto de 32K y un slot de texto.
- GPU recomendadas: H100, B300 o RTX PRO 6000 para BF16 y cuantizado; el Q4_K_M cabe en GPUs consumer de 24 GB solo con contexto reducido, no verificado en la informacion disponible.
- Despliegue: vLLM con imagen `vllm/vllm-openai:qwen4` (receta en recipes.vllm.ai), llama.cpp para GGUF y Ollama si se convierte el GGUF; el tokenizer original exige `trust_remote_code=True`, `tiktoken` y `xgrammar`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Confusion de scripts (4 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Multilingual-Dial | 56,8B totales | 1.048.576 | 1,63% (thinking on) | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| Qwen4-35B-A3B | 56,8B totales | 1.048.576 | 29,07% | Apache 2.0 | Hugging Face |
| Qwen4 + LPFchan Multilingual-Fix-LoRA v3.2 | 56,8B totales | 1.048.576 | 3,86% | Apache 2.0 (base) | Hugging Face |

El dato de contexto de los modelos base se toma del limite declarado para Qwen4 en la model card; la comparativa de rendimiento se limita a la metrica de confusion de scripts publicada por el autor.

## Limitaciones y advertencias

- El test de evaluacion solo detecta caracteres de script inesperado: puede pasar por alto palabras chinas escritas integramente con caracteres compartidos con el japones, y tambien marcar nombres propios o citas intencionales.
- No se han publicado evaluaciones de fluidez, exactitud factual ni calidad de traduccion; la mejora medida es exclusivamente de confusion de scripts.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- El contexto maximo de 1.048.576 tokens requiere memoria muy superior a la de los ejemplos de despliegue; el ejemplo de vLLM limita a 65.536.
- La evaluacion con thinking activado se realizo en una unica ejecucion de Smaug, segun indica el autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el LoRA de terceros pueden tener condiciones adicionales no detalladas aqui.
- El tokenizer exige `trust_remote_code=True`, lo que implica ejecutar codigo remoto en produccion.
- Las descargas registradas son 0 y los likes 1 en el momento de la consulta: el modelo es muy reciente (creado el 19 de diciembre de 2026) y carece de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial
- GGUF Q4_K_M: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Receta de vLLM: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Web de Abacus.AI: https://abacus.ai
- Perfil de Abacus.AI en Hugging Face: https://huggingface.co/abacusai
- Licencia: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial/blob/main/LICENSE
- Paper referenciado: arxiv:2510.17555
- Paper referenciado: arxiv:2402.13228
