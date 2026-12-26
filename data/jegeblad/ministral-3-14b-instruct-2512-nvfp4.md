# jegeblad/Ministral-3-14B-Instruct-2512-NVFP4

## Resumen

Ministral-3-14B-Instruct-2512-NVFP4 es una cuantizacion en formato NVFP4 (coma flotante de 4 bits, W4A4) del modelo multimodal Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, publicada por el usuario jegeblad. El repositorio no introduce un modelo nuevo: transforma el formato numerico de los pesos del modelo original para reducir su huella de memoria y acelerar la inferencia en hardware con soporte nativo de FP4.

El artefacto resultante ocupa 9,8 GB y se distribuye en el formato compressed-tensors, listo para servirse con vLLM en GPUs NVIDIA Blackwell (B200, RTX PRO 6000 y serie RTX 50). Al mantener en BF16 la torre de vision, el proyector multimodal y la cabeza `lm_head`, conserva la capacidad image-text-to-text del modelo base.

Su relevancia radica en que permite desplegar un modelo de 14B con vision sobre GPUs de gama profesional y de consumo de la generacion Blackwell con una perdida de calidad acotada: la tasa de recuperacion frente al BF16 en los benchmarks publicados se situa entre el 97,3 % y el 99,0 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (mistral3): torre de vision + proyector multimodal + decodificador de lenguaje; cuantizacion W4A4 en las capas lineales del lenguaje |
| Parametros totales | 14B (segun la denominacion del modelo base; recuento sin verificar en este repositorio) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4: pesos y activaciones FP4 E2M1, escala FP8 E4M3 por cada 16 valores y escala FP32 por tensor; calibracion GPTQ con tamano de bloque 128 y dampening 0,01. Torre de vision, proyector multimodal y `lm_head` se mantienen en BF16 |
| Idiomas soportados | En, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 (la misma que el modelo base) |
| Formato de pesos | safetensors en formato compressed-tensors; sin `consolidated.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Mistral 3 con 14B de parametros, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). La cuantizacion se realizo con llm-compressor 0.16 mediante el `GPTQModifier` y el esquema NVFP4, aplicado a todas las capas lineales del modelo de lenguaje. Cada tensor de pesos y activaciones se representa en FP4 E2M1, con una escala FP8 E4M3 por cada bloque de 16 valores y una escala FP32 por tensor. No se cuantizaron la torre de vision, el proyector multimodal ni `lm_head`, que permanecen en BF16.

La calibracion utilizo 512 conversaciones del split `train_sft` de HuggingFaceH4/ultrachat_200k, con un maximo de 2.048 tokens por muestra y formateadas con la plantilla de chat del modelo original. El tokenizer, la plantilla de chat y los archivos de prompt de sistema se copiaron sin cambios del repositorio de Mistral AI. No hay informacion en la model card sobre el entrenamiento del modelo base, ni sobre si se aplicaron tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en 11 idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision y al proyector multimodal, que no se han cuantizado.
- Razonamiento y resolucion de problemas matematicos, avalado por los resultados en GSM8K (85,8 en la version cuantizada).
- Respuesta a preguntas de conocimiento general y sentido comun (ARC-Challenge, Winogrande, TruthfulQA).
- Capacidad de seguir instrucciones en formato conversacional, con plantilla de chat compatible con el modelo original.
- Despliegue optimizado en vLLM sobre hardware Blackwell con soporte nativo de FP4.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en 11 idiomas con la plantilla de chat original, y su huella de 9,8 GB permite desplegarlo en una unica GPU Blackwell.
- Asistentes con vision para soporte tecnico: la torre de vision en BF16 permite analizar capturas de pantalla, fotos de productos o documentos escaneados y responder en texto.
- Generacion de texto en produccion sobre GPUs RTX 50: el formato NVFP4 se sirve directamente con vLLM 0.36.0, lo que reduce la memoria necesaria frente al BF16 y facilita el despliegue en estaciones de trabajo.
- Analisis de documentos con imagenes: el modelo puede extraer y resumir informacion de imagenes acompanadas de texto, util en tareas de revision documental.
- Chatbot multilingue de bajo coste: la combinacion de 11 idiomas y cuantizacion de 4 bits permite servir un asistente global en una infraestructura reducida.
- Evaluacion de calidad de cuantizacion en pipelines de investigacion: el repositorio incluye resultados reproducibles con lm-evaluation-harness que permiten comparar la perdida de calidad frente al BF16 antes de adoptar el formato.
- Prototipado educativo y de investigacion sobre modelos multimodales cuantizados en FP4, usando el ejemplo de vLLM documentado.

## Benchmarks y rendimiento

Resultados con lm-evaluation-harness 0.4.13 y backend vLLM, comparando el modelo BF16 original con esta version NVFP4 (ajustes few-shot de Open LLM Leaderboard v1):

| Benchmark | BF16 | NVFP4 | Recuperacion |
|---|---:|---:|---:|
| ARC-Challenge (25-shot, acc_norm) | 71,1 | 70,4 | 99,0 % |
| TruthfulQA mc2 (0-shot) | 58,6 | 57,6 | 98,3 % |
| Winogrande (5-shot) | 78,7 | 77,7 | 98,7 % |
| GSM8K (5-shot, strict match) | 88,2 | 85,8 | 97,3 % |

Perplejidad en WikiText-2 (raw, test), 64 secuencias de 2.048 tokens: 6,10 en BF16 frente a 6,28 en NVFP4.

No se midio la calidad en tareas de vision (el codificador visual no esta cuantizado). No se ejecutaron MMLU ni HellaSwag.

## Requisitos de hardware

- Requiere una GPU con soporte nativo de FP4 (NVIDIA Blackwell: B200, RTX PRO 6000, RTX 50).
- Tamano del repositorio: 9,8 GB; la VRAM necesaria para inferencia debe anadir los tensores en BF16 (torre de vision, proyector y `lm_head`) y la cache KV, por lo que no se dispone de una cifra total verificada.
- Probado con vLLM 0.36.0 sobre una RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo de la serie RTX 50, segun el requisito de soporte FP4 nativo.
- Despliegue mediante vLLM; no se mencionan llama.cpp, Ollama ni TGI, y el formato compressed-tensors no es directamente compatible con ellas.
- Latencia y throughput: no disponibles.
- Para carga en formato estandar de Hugging Face no se debe usar `--tokenizer-mode mistral --config-format mistral --load-format mistral`, ya que el repositorio no contiene `consolidated.safetensors`.
- Muestreo recomendado: temperatura en torno a 0,15, igual que en el modelo original.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Hardware |
|---|---|---|---|---|---|
| jegeblad/Ministral-3-14B-Instruct-2512-NVFP4 | 14B (segun modelo base) | NVFP4, safetensors | No disponible (ejemplo con 32768) | Apache 2.0 | NVIDIA Blackwell con FP4 |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | BF16, safetensors | No disponible | Apache 2.0 | Ambito general (mayor requisito de memoria) |

No se dispone en la informacion proporcionada de otros modelos comparables cuantizados en NVFP4 sobre esta misma base.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion puede amplificarlo ligeramente, como reflejan las caidas en GSM8K (97,3 % de recuperacion) y TruthfulQA (98,3 %).
- La cuantizacion solo cubre el modelo de lenguaje; la calidad de vision no se ha medido, por lo que no hay garantias cuantitativas para tareas multimodales.
- Requiere exclusivamente GPUs NVIDIA Blackwell con FP4 nativo; no funciona en Ampere, Hopper ni generaciones anteriores.
- Compatibilidad limitada a vLLM (probado con 0.36.0); no hay soporte documentado para llama.cpp, Ollama o TGI.
- No se ejecutaron MMLU ni HellaSwag, por lo que faltan referencias en esos benchmarks.
- La calibracion procede de un unico dataset conversacional en ingles (ultrachat_200k), lo que puede introducir sesgos de dominio y de idioma.
- Licencia Apache 2.0 heredada del modelo base; no hay restricciones adicionales documentadas, pero el uso comercial debe respetar dicha licencia.
- Recuento de parametros sin verificar en este repositorio; el tamano de 9,8 GB corresponde al peso empaquetado y no al peso descomprimido.

## Enlaces

- Hugging Face: https://huggingface.co/jegeblad/Ministral-3-14B-Instruct-2512-NVFP4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- llm-compressor: https://github.com/vllm-project/llm-compressor
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
