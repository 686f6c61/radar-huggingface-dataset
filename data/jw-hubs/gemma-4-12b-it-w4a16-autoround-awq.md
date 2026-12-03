# JW-Hubs/gemma-4-12B-it-W4A16-AutoRound-AWQ

## Resumen

Gemma 4 12B IT W4A16 AutoRound AWQ es una cuantización de 4 bits en pesos y 16 bits en activaciones del modelo multimodal google/gemma-4-12B-it, publicada por el usuario JW-Hubs. El objetivo es reducir el coste de memoria del modelo original manteniendo la estabilidad en sus capas multimodales nativas, algo crítico en la familia Gemma 4 Unified. La cuantización se ha realizado con el framework AutoRound de Intel en modo RTN (iters: 0) y posteriormente se ha convertido al formato AWQ para su uso con motores de inferencia compatibles.

La relevancia de esta variante reside en la arquitectura del modelo base: Gemma 4 12B Unified prescinde de codificadores separados de visión y audio (tipo ViT o Whisper) y proyecta directamente parches de imagen y formas de onda de audio al espacio de embeddings del transformer mediante capas lineales ligeras. Esa unificación hace que la cuantización solo de pesos resulte especialmente ventajosa, ya que reduce el footprint de memoria sin penalizar en exceso la latencia multimodal.

El repositorio ocupa 7,8 GB e incluye pesos en safetensors con cuantización de 4 bits. El autor ha publicado tres variantes del mismo proceso (AutoRound estándar, AWQ y GPTQ), de las cuales esta ficha cubre la conversión AWQ. La licencia declarada es apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal unificado (sin codificadores separados de visión/audio) |
| Parametros totales | 1.059.782.656 (según safetensors del repo; el nombre comercial indica 12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el ejemplo de despliegue usa max-model-len 4096 |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), group_size 128, simétrica |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tensor_type: q4), variante AWQ |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma 4 en su variante Unified de 12B. La innovación arquitectónica principal es la eliminación de codificadores multimodales independientes: las imágenes se procesan como parches crudos y el audio como formas de onda, y ambos se proyectan directamente al espacio de embeddings del LLM mediante capas lineales ligeras. Esto simplifica el grafo computacional y reduce el número de parámetros dedicados a percepción.

La cuantización se realizó con AutoRound de Intel en un entorno PyTorch 2.10.0+cu128 sobre una NVIDIA L40 de 48 GB. Se empleó modo RTN (iters: 0) con group_size 128, simetría activada, 256 muestras de calibración y seqlen 2048. La opción quant_nontext_module se desactivó para preservar intactas las capas de proyección lineal que procesan visión y audio, lo que según el autor es obligatorio para mantener la estabilidad en las capas multimodales nativas de Gemma 4. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un transformer decoder-only de 12B.
- Procesamiento de visión: acepta imágenes proyectadas como parches crudos al espacio de embeddings.
- Procesamiento de audio: acepta formas de onda directamente, sin codificador tipo Whisper.
- Conversación multi-turno (variante IT, instruction-tuned).
- Integración con vLLM mediante el motor específico vllm-openai:gemma4-unified.
- Compatibilidad con API OpenAI a través del servidor vLLM.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en producción con restricciones de VRAM: la cuantización W4A16 reduce el peso en memoria respecto al modelo en FP16, lo que permite desplegar un modelo de 12B con capacidades de visión y audio en una sola GPU de 48 GB o en configuraciones más ajustadas, usando vLLM con el motor gemma4-unified.
- Análisis de imágenes en pipelines documentales: al proyectar parches de imagen directamente al espacio de embeddings, el modelo puede procesar capturas, diagramas o documentos escaneados junto con texto en una misma conversación, sin necesidad de un codificador visual externo que añada latencia.
- Transcripción y comprensión de audio en tiempo casi real: la entrada de formas de onda sin codificador dedicado reduce el coste por token multimodal, lo que resulta adecuado para resúmenes de reuniones o atención por voz integrada en aplicaciones.
- Servicio de API compatible con OpenAI: el despliegue documentado con vllm-openai:gemma4-unified expone un endpoint /v1 que permite sustituir modelos propietarios en aplicaciones existentes sin reescribir el cliente.
- Prototipado e investigación en multimodalidad unificada: útil para estudiar el comportamiento de transformers decoder-only que ingieren modalidades sin codificadores separados, comparando el efecto de la cuantización W4A16 frente al modelo en precisión completa.
- Despliegue en entornos con presupuesto de memoria limitado: el repo de 7,8 GB y la cuantización de 4 bits permiten ejecutar el modelo en GPUs de gama profesional (L40, A100 40 GB) y, potencialmente, en configuraciones consumer de gama alta con suficiente VRAM, siempre que el motor de inferencia soporte el formato AWQ y la arquitectura gemma4_unified.
- Fine-tuning ligero o evaluación comparativa de cuantizaciones: al existir variantes AutoRound, AWQ y GPTQ del mismo proceso, se puede medir el impacto de cada formato en tareas multimodales concretas antes de fijar una elección para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 7,8 GB en safetensors W4A16; se recomienda al menos 16-24 GB de VRAM para margen de contexto y caché KV, aunque el mínimo real depende de la longitud de contexto configurada.
- GPU recomendadas: NVIDIA L40 (48 GB) fue la usada para la cuantización; A100 40/80 GB, H100 y GPUs profesionales con soporte AWQ son adecuadas.
- GPU consumer: posible en RTX 4090 (24 GB) y RTX 3090 (24 GB) si el motor de inferencia soporta la arquitectura gemma4_unified y el formato AWQ; en GPUs de 16 GB el margen es muy ajustado.
- Opciones de despliegue: vLLM con la imagen vllm-openai:gemma4-unified y flag --quantization awq (o autoround/gptq según la variante); llama.cpp, Ollama y TGI no están documentados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| JW-Hubs/gemma-4-12B-it-W4A16-AutoRound-AWQ | 1.059.782.656 (nominal 12B) | no disponible | Visión y audio unificados | apache-2.0 | safetensors AWQ |
| google/gemma-4-12B-it (base) | 12B | no disponible | Visión y audio unificados | apache-2.0 | safetensors FP16/BF16 |
| JW-Hubs/gemma-4-12B-it-W4A16-AutoRound | 12B | no disponible | Visión y audio unificados | apache-2.0 | safetensors AutoRound |
| JW-Hubs/gemma-4-12B-it-W4A16-AutoRound-GPTQ | 12B | no disponible | Visión y audio unificados | apache-2.0 | safetensors GPTQ |

## Limitaciones y advertencias

- El conteo de parámetros en safetensors (1.059.782.656) no coincide con el nombre comercial de 12B; conviene verificar el inventario real antes de dimensionar el despliegue.
- La cuantización W4A16 puede degradar ligeramente la calidad respecto al modelo en FP16/BF16, especialmente en tareas de razonamiento complejo o generación de código; no se han publicado evaluaciones comparativas en la información disponible.
- El modo RTN (iters: 0) es más rápido pero menos preciso que una cuantización con optimización iterativa; el autor lo justifica por estabilidad de las capas multimodales, pero implica un compromiso de calidad.
- El despliegue requiere un motor específico (vllm-openai:gemma4-unified) con parser actualizado; motores estándar de vLLM, llama.cpp u Ollama pueden no soportar la arquitectura gemma4_unified.
- La licencia apache-2.0 se declara en el repo, pero el modelo base google/gemma-4-12B-it puede estar sujeto a los términos de uso de Google; conviene revisar la licencia del modelo base antes de uso comercial.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- Riesgo de alucinación inherente a modelos generativos de 12B, agravado por la cuantización de 4 bits.
- No se dispone de información sobre sesgos, dataset de entrenamiento ni evaluaciones de seguridad.
- El repo tiene 37 descargas y 0 likes en el momento de la consulta, lo que indica validación comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/JW-Hubs/gemma-4-12B-it-W4A16-AutoRound-AWQ
- Variante AutoRound estándar: https://huggingface.co/JW-Hubs/gemma-4-12B-it-W4A16-AutoRound
- Variante GPTQ: https://huggingface.co/JW-Hubs/gemma-4-12B-it-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Framework AutoRound (Intel): https://github.com/intel/auto-round
- vLLM: https://github.com/vllm-project/vllm
