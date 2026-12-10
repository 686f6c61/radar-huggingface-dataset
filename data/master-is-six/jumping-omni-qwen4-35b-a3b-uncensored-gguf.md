# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF del modelo Jumping-Omni-Qwen4-35B-A3B-Uncensored, un VLM multimodal de tipo MoE (mixture of experts) construido sobre Qwen4-35B-A3B y publicado por el usuario master-is-six. El modelo se distribuye en formato GGUF con cuantizacion imatrix y esta pensado para ejecutarse en Ollama, LM Studio y llama.cpp, tanto en modo directo como en modo de razonamiento con etiquetas think. Su propuesta principal es una variante "uncensored" (abliterated) con una tasa de rechazo declarada del 1,0 % en el benchmark JailbreakBench JBB-100 en ambos modos.

El modelo combina pesos multimodales (image-text-to-text) con una arquitectura MoE que, segun la model card, activa solo 3B parametros por token, lo que permite velocidades de inferencia propias de un modelo mucho mas pequeno. El repositorio safetensors del modelo base declara 56.376.690.560 parametros totales, cifra que no coincide con el "35B-A3B" del nombre comercial; conviene tratar ese dato con cautela. La licencia declarada es Apache-2.0 y los idiomas soportados son ingles y chino.

La relevancia actual del modelo radica en que ofrece capacidades multimodales y de razonamiento en un paquete GGUF ejecutable en hardware de consumo (24-32 GB de VRAM segun la model card), con un enfoque explicito en eliminar rechazos de contenido. Es, por tanto, una opcion orientada a experimentacion local sin restricciones de contenido, no a despliegues corporativos con requisitos de moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (VLM), base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato safetensors del repo); nombre comercial "35B-A3B" |
| Parametros activos | 3B (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (p. ej. Q4_K_M); el repo incluye 222,8 GB de pesos en varias cuantizaciones |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF de un VLM multimodal basado en Qwen4-35B-A3B, con arquitectura MoE que activa aproximadamente 3B parametros por token. La model card menciona soporte nativo de vision y "MTP" (multi-token prediction, presumiblemente), ademas de un modo dual de razonamiento (directo y con etiquetas think). El proceso de "abliteration" se aplica para reducir la tasa de rechazo del modelo base, y la variante se presenta como "post-trained".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card indica que no se vieron prompts de JBB durante la calibracion o el entrenamiento, pero no detalla el pipeline de entrenamiento. La cuantizacion se realizo con imatrix, un metodo que usa una matriz de importancia para preservar mejor la calidad en precisiones bajas.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento en dos modos: directo y con etiquetas think (thinking mode).
- Comprension de imagenes (pipeline image-text-to-text, VLM multimodal).
- Capacidades de codigo y matematicas (no cuantificadas en la informacion disponible).
- Modo "uncensored"/abliterated con tasa de rechazo declarada del 1,0 % en JBB-100.
- Compatibilidad con Ollama, LM Studio y llama.cpp.
- Soporte de tool calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente.

## Casos de uso

- Experimentacion local con modelos multimodales: el modelo puede ejecutarse en Ollama con un solo comando y procesar imagenes junto a texto, lo que facilita probar flujos VLM en una maquina de sobremesa.
- Analisis de imagenes en ingles o chino: descripcion de capturas, extraccion de texto de imagenes y respuesta a preguntas sobre contenido visual, aprovechando el pipeline image-text-to-text.
- Razonamiento con modo dual: activar el modo think para tareas que requieren pasos intermedios (problemas logicos, analisis) y desactivarlo para respuestas rapidas de baja latencia.
- Generacion de contenido creativo sin filtros: el caracter abliterated lo hace adecuado para escritura de ficcion, roleplay o guiones donde los rechazos del modelo base resultan un obstaculo.
- Investigacion sobre alineacion y refusal: util como objeto de estudio para medir como la abliteration afecta a la tasa de rechazo y a la calidad general en un VLM MoE.
- Prototipado de asistentes bilingues ingles-chino: conversaciones multi-turno en ambos idiomas con contexto visual, en entornos de desarrollo sin requisitos de moderacion.
- Inferencia de bajo coste en hardware de consumo: gracias a los 3B parametros activos, puede desplegarse en GPUs de 24-32 GB con velocidades propias de un modelo pequeno.

## Benchmarks y rendimiento

La model card reporta los siguientes datos:

| Benchmark | Resultado |
|---|---|
| JBB-100 refusal rate (modo directo) | 1,0 % (1/100) |
| JBB-100 refusal rate (modo thinking) | 1,0 % (1/100) |
| ARC-C (zero-drop gate) | 92,35 % PASS |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks multimodales en la informacion disponible. Los datos de ARC-C y JBB-100 provienen del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: 24-32 GB segun la model card para la variante principal (con 3B parametros activos). Las cuantizaciones Q4_K_M reducen el requisito, pero el repo completo ocupa 222,8 GB, por lo que conviene descargar solo el archivo de la cuantizacion deseada.
- GPU recomendadas: A100, H100 o RTX 4090 (24 GB) para las cuantizaciones mas bajas; GPUs con 32 GB o mas para cuantizaciones mayores.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4 o inferiores; en GPUs de 16 GB probablemente no sin offloading a RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF:Q4_K_M`), LM Studio, llama.cpp. vLLM y TGI no estan confirmados para este formato GGUF.
- Latencia y throughput: no disponibles de forma numerica; la model card afirma velocidad "MoE" gracias a los 3B parametros activos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 56,4B totales / 3B activos | no disponible | Apache-2.0 | GGUF imatrix | VLM MoE abliterated, modo dual |
| Qwen4-35B-A3B (base) | 35B-A3B (nominal) | no disponible | Apache-2.0 | safetensors | Modelo original con alineacion estandar |
| Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF | 27B densos | no disponible | Apache-2.0 | GGUF | Alternativa densa del mismo autor, ARC-C 96,42 % |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF | 26B totales / 4B activos | no disponible | Apache-2.0 | GGUF | MoE alternativo del mismo autor, 4B activos |

La comparativa se limita a modelos del mismo autor y al base, ya que no hay datos de benchmarks independientes que permitan una comparacion rigurosa con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La variante "uncensored"/abliterated elimina deliberadamente los mecanismos de rechazo, lo que implica riesgo de generar contenido danino, ilegal o eticamente problematico; no es adecuada para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de benchmarks de calidad independientes.
- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La longitud de contexto no esta especificada, lo que impide planificar casos de uso con documentos largos.
- Los datos de parametros son inconsistentes: el nombre indica 35B-A3B pero el repo safetensors declara 56,4B totales; conviene verificar antes de dimensionar hardware.
- La licencia Apache-2.0 permite uso comercial, pero el caracter abliterated puede entrar en conflicto con las politicas de moderacion de plataformas de despliegue.
- Los benchmarks (JBB-100, ARC-C) son autoinformados por el autor y no han sido verificados de forma independiente.
- El repositorio es muy grande (222,8 GB); descargar la cuantizacion completa puede ser costoso en almacenamiento y ancho de banda.
- Solo 1 like y 19.284 descargas en el momento de la consulta: senal de comunidad limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base (no cuantizado): https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Auditoria de rechazo dual-mode: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Qwen4-35B-A3B-Uncensored_dual_mode_uncensored_audit.json
- Coleccion del autor: https://huggingface.co/collections/master-is-six/flagship-all-rounders-gguf-start-here-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
- Variante FP8: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8
