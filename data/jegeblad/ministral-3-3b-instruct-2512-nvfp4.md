# jegeblad/Ministral-3-3B-Instruct-2512-NVFP4

## Resumen
Ministral-3-3B-Instruct-2512-NVFP4 es una version cuantizada en NVFP4 del modelo multimodal Ministral 3 3B Instruct 2512 de Mistral AI, publicada por el usuario jegeblad. Se trata de una cuantizacion de 4 bits en punto flotante (formato NVFP4, esquema W4A4) generada con llm-compressor y almacenada en el formato compressed-tensors, pensada para ejecutarse en GPUs NVIDIA Blackwell con soporte nativo de FP4. El problema que resuelve es reducir el peso de los pesos a 3,2 GB para abaratar el despliegue de un modelo de vision y lenguaje de 3.000 millones de parametros sin salir del ecosistema vLLM.

El modelo base es un transformer multimodal (entrada de imagen y texto, salida de texto) de la familia Mistral 3, con plantilla de chat y prompt de sistema heredados sin cambios del repositorio original. La relevancia actual radica en que permite servir inferencia multimodal en tarjetas Blackwell de gama profesional y de consumo (RTX 50-series, RTX PRO 6000, B200) con una huella de memoria reducida, aunque con una perdida de calidad medida del 6-9 % en benchmarks de razonamiento.

Esta ficha se centra en la version cuantizada; conviene recordar que el modelo base es de Mistral AI y que este repositorio solo modifica el formato numerico de los pesos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), etiqueta `mistral3` |
| Parametros totales | 3.000 millones (modelo base; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del repositorio (el ejemplo de uso pasa `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 en pesos y activaciones, escala FP8 E4M3 por cada 16 valores, escala FP32 por tensor); torre de vision, proyector multimodal y `lm_head` en BF16 |
| Idiomas soportados | Ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato compressed-tensors (no contiene `consolidated.safetensors`) |

## Arquitectura y entrenamiento
Arquitectura transformer multimodal con torre de vision, proyector multimodal y cabeza de lenguaje lineal (`lm_head`). La cuantizacion aplica NVFP4 a todas las capas lineales del modelo de lenguaje: pesos y activaciones en FP4 E2M1, con una escala FP8 E4M3 compartida por cada bloque de 16 valores y una escala FP32 por tensor. La calibracion se realizo con GPTQ (`GPTQModifier` de llm-compressor 0.16, esquema `NVFP4`, tamano de bloque 128, dampening 0,01) usando 512 conversaciones de `HuggingFaceH4/ultrachat_200k` (`train_sft`), con un maximo de 2.048 tokens por muestra, formateadas con la plantilla de chat del modelo.

La torre de vision, el proyector multimodal y la cabeza de salida se mantienen en BF16, por lo que la cuantizacion solo afecta al tronco de lenguaje. El tokenizer, la plantilla de chat y los ficheros de prompt de sistema se copiaron sin modificar del repositorio original. El entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO) no esta documentado en la informacion disponible de este repositorio; corresponde a la ficha oficial de Mistral AI.

## Capacidades
- Generacion de texto en 11 idiomas, con plantilla de chat conversacional y prompt de sistema.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) con salida de texto.
- Razonamiento aritmetico y resolución de problemas de varios pasos (medido en GSM8K).
- Comprension lectora y preguntas de opcion multiple (medido en ARC-Challenge y Winogrande).
- Generacion de respuestas factuales de opcion multiple (medido en TruthfulQA).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, modo agente ni modo de razonamiento explicito (etiquetas think).
- No hay soporte de audio ni de generacion de imagenes.
- Muestreo recomendado: temperatura aproximada de 0,15, como en el modelo original.

## Casos de uso
- Analisis de documentos escaneados con resumen posterior: el modelo acepta imagen y texto y permite encadenar la extraccion de contenido con una respuesta conversacional en el mismo paso, útil en entornos con restricciones de memoria.
- Atencion multimodal de bajo coste en tarjetas Blackwell: al ocupar 3,2 GB en disco y pesos FP4, se pueden servir varias instancias en una RTX PRO 6000 o en una RTX 50-series para clasificacion de imagenes con respuesta en lenguaje natural.
- Prototipado de asistentes en 11 idiomas: la cobertura de ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe permite unificar un unico punto de servicio multilingue.
- Generacion de respuestas sobre preguntas de opcion multiple en sistemas de evaluacion: la recuparacion medida en ARC-Challenge (96,8 %) y Winogrande (96,2 %) hace viable este uso cuando la perdida de 3-4 puntos absolutos es aceptable.
- Servicio de chat conversacional con plantilla de chat y prompt de sistema personalizables: los ficheros de configuracion se copian del modelo original, de modo que el comportamiento conversacional deseado se mantiene.
- Razonamiento aritmetico de nivel escolar integrado en herramientas educativas: GSM8K con recuperacion del 91,1 % es suficiente para ejercicios de bookkeeping simple sin aspirar a razonamiento complejo.
- Despliegue como servidor compatible con la API de vLLM en la nube: el formato compressed-tensors y la libreria `vllm` permiten levantar el servicio con un unico comando `vllm serve`.

## Benchmarks y rendimiento
Evaluacion con lm-evaluation-harness 0.4.13 y backend vLLM, ejecutada de forma identica sobre el modelo BF16 original y sobre esta version NVFP4 (configuracion few-shot de Open LLM Leaderboard v1):

| Benchmark | BF16 | NVFP4 | Recuperacion |
|---|---:|---:|---:|
| ARC-Challenge (25-shot, acc_norm) | 65,0 | 62,9 | 96,8 % |
| TruthfulQA mc2 (0-shot) | 56,2 | 52,3 | 93,1 % |
| Winogrande (5-shot) | 71,7 | 69,0 | 96,2 % |
| GSM8K (5-shot, strict match) | 73,4 | 66,9 | 91,1 % |

Perplejidad en WikiText-2 (raw, test), con 64x2.048 tokens: 7,94 en BF16 frente a 8,52 en NVFP4.

No se ejecutaron MMLU ni HellaSwag, y la calidad en vision no se midio porque el codificador visual no esta cuantizado.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 3,4 GB y los pesos cuantizados 3,2 GB. Para inferencia hay que sumar la cache KV y las activaciones segun longitud de contexto; el ejemplo usa 32.768 tokens de ventana.
- GPU recomendadas: NVIDIA Blackwell con soporte nativo de FP4, es decir, B200, RTX PRO 6000 y RTX 50-series. Probado con vLLM 0.36.0 en una RTX PRO 6000 Blackwell.
- GPU consumer: si, la RTX 50-series dispone de soporte FP4 nativo. En GPUs Ampere, Hopper o anteriores no se recomienda este formato.
- Opciones de despliegue: vLLM (documentado y probado); no se documentan gguf/llama.cpp/Ollama/TGI para esta cuantizacion. No usar `--tokenizer-mode mistral`, `--config-format mistral` ni `--load-format mistral`, porque el repositorio no contiene `consolidated.safetensors`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-NVFP4 (este) | 3.000 M | No disponible | NVFP4 (compressed-tensors) | Apache 2.0 | Hugging Face, solo Blackwell |
| Ministral-3-3B-Instruct-2512-BF16 (base) | 3.000 M | No disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Ministral-3-8B NVFP4 (mencionado por el autor) | 8.000 M | No disponible | NVFP4 | Apache 2.0 | Hugging Face |
| Ministral-3 3B FP8/BF16 originales | 3.000 M | No disponible | FP8/BF16 | Apache 2.0 | Hugging Face |

El propio autor advierte que el modelo de 3B pierde mas calidad con la cuantizacion a 4 bits que los tamanos mayores (recuperacion media aproximada del 94 % frente a 91 % en GSM8K). Si la precision importa mas que el ahorro de memoria, recomienda el 8B NVFP4 o los pesos originales FP8/BF16.

## Limitaciones y advertencias
- Degradacion medible frente al modelo BF16: perdida de 2,1 puntos en ARC-Challenge, 3,9 en TruthfulQA mc2, 2,7 en Winogrande y 6,5 en GSM8K; perplejidad en WikiText-2 de 7,94 a 8,52.
- Calidad en vision sin medir: el codificador visual no esta cuantizado, pero no se han publicado evaluaciones del pipeline multimodal cuantizado.
- Dependencia de hardware: requiere GPU NVIDIA Blackwell con FP4 nativo. No funcionara en Ampere, Hopper ni en GPUs consumer anteriores a la serie 50.
- No usar formatos de carga `mistral` (`consolidated.safetensors`): la carga debe hacerse en formato Hugging Face por defecto.
- Sesgos: no hay datos publicados en el repositorio sobre sesgos; el modelo base puede heredar los del dataset de entrenamiento de Mistral AI, que no se documenta aqui.
- Riesgo de alucinacion: no cuantificado en el repositorio. TruthfulQA mc2 en NVFP4 es 52,3, lo que indica margen de mejora en veracidad.
- Licencia Apache 2.0: permite uso comercial; el credito del modelo corresponde a Mistral AI y el cambio a NVFP4 es de jegeblad.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de despliegues en produccion ni soporte comunitario.
- No se han publicado resultados de MMLU ni HellaSwag para esta cuantizacion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/jegeblad/Ministral-3-3B-Instruct-2512-NVFP4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Herramienta de cuantizacion (llm-compressor): https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Harness de evaluacion: https://github.com/EleutherAI/lm-evaluation-harness
