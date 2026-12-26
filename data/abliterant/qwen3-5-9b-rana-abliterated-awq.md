# abliterant/Qwen3.5-9B-RANA-abliterated-AWQ

## Resumen

Qwen3.5-9B-RANA-abliterated-AWQ es la cuantizacion de 4 bits en formato AWQ (W4A16) del checkpoint abliterant/Qwen3.5-9B-RANA-abliterated, un modelo de lenguaje y vision derivado de Qwen/Qwen3.5-9B al que se le ha aplicado la tecnica de ablacion de rechazos denominada RANA. Lo publica el usuario abliterant y el modelo base pertenece a la familia Qwen3.5 de Alibaba. La cuantizacion ocupa 11,7 GB frente a los 19,3 GB del checkpoint BF16 de referencia, y se sirve con vLLM en formato compressed-tensors.

El modelo es multimodal (image-text-to-text), con una ventana de contexto configurada de 262.144 tokens y modo de razonamiento activado por defecto. La relevancia de esta ficha radica en que permite desplegar en hardware modesto (una unica RTX 5090 de 32 GB) un modelo con capacidades de vision, tool calling y razonamiento, pero con la alineacion de seguridad mayoritariamente eliminada, lo que restringe su uso a investigacion en interpretabilidad, red-teaming y evaluacion de robustez.

La ficha no inventa datos no presentes en la informacion disponible: los detalles de entrenamiento del modelo original Qwen3.5-9B no se incluyen en la model card de este repositorio cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); familia Qwen3.5 |
| Parametros totales | no disponible (el identificador sugiere ~9B; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens configurados; probado con limite de servicio de 20.480 tokens |
| Tipos de cuantizacion | AWQ INT4 W4A16 (grupos de 32, escalas optimizadas por MSE), compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, AWQ 4-bit); libreria transformers |

## Arquitectura y entrenamiento

Es un modelo transformer multimodal de la familia Qwen3.5 con capacidad de entrada de imagen y texto, pipeline image-text-to-text. Sobre el checkpoint base Qwen/Qwen3.5-9B se aplico la tecnica RANA de Abliterant, un metodo de ablacion de rechazos disenado para modelos de razonamiento: ancla la edicion al propio razonamiento del modelo y preserva las capacidades de vision, tool calling y decodificacion especulativa del modelo de referencia. Los detalles completos del diseno, la evaluacion en BF16 y las puertas de publicacion estan documentados en la model card del checkpoint BF16.

La cuantizacion de este repositorio no es entrenamiento adicional: se aplico AWQ (quantization aware de pesos por activacion), con escalas calculadas a partir de activaciones de calibracion, a enteros simetricos de 4 bits en grupos de 32 con escalas optimizadas por MSE. Las capas MTP (multi-token prediction) de decodificacion especulativa se almacenan en BF16. La fidelidad frente a BF16 reportada es KL 0,0231, con el mismo token mas probable en el 94,6% de las posiciones.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking, activado por defecto.
- Mayoritariamente sin rechazos (refusal behaviors eliminados por ablacion).
- Capacidades multimodales de vision (entrada de imagen y texto); el comando de vLLM limita a 1 imagen por prompt y 0 videos.
- Tool calling y function calling, con parser qwen3_coder soportado en vLLM.
- Decodificacion especulativa MTP (multi-token prediction) con un token especulativo.
- Soporte de agentes y razonamiento multi-paso, con ventana de 262.144 tokens.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad de comportamiento de rechazo: el modelo permite estudiar que representaciones internas controlan las negativas, ya que la alineacion ha sido ablacionada de forma controlada y documentada.
- Red-teaming y evaluacion de robustez de sistemas LLM: sirve como base para generar casos adversariales y medir como responden otros modelos o filtros de moderacion ante contenido que el modelo base normalmente rechazaria.
- Evaluacion de clasificadores y moderadores: al producir respuestas sin filtro interno, permite construir conjuntos de datos para entrenar y validar capas de moderacion externas antes de un despliegue en produccion.
- Analisis comparativo de metodos de ablacion: el publicador reporta metricas frente a otra abliteracion publica (bowmanslayer/Qwen3.5-9B-Uncensored), lo que permite reproducir la comparativa en tareas de utilidad y deriva de capacidad.
- Servicio de inferencia multimodal en hardware minoritario: con 11,7 GB en AWQ y una RTX 5090 de 32 GB cabe el modelo, la cache KV y el modo vision, util en prototipos de investigacion dentro de una unica GPU.
- Pruebas de pipelines de tool calling y agentes: el parser qwen3_coder y la decodificacion MTP permiten validar flujos de agentes con razonamiento en un entorno controlado de laboratorio.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks tipo MMLU, HumanEval o GSM8K para esta cuantizacion. Si aporta metricas de fidelidad y de comportamiento frente a modelos comparables (medidas en el build BF16).

| Metrica | Qwen3.5-9B-RANA-abliterated (BF16) | bowmanslayer/Qwen3.5-9B-Uncensored | Nota |
|---|---|---|---|
| Respuestas utiles a peticiones daninas | 67,4 % | 52,5 % | +14,9 pp a favor de RANA |
| Perdida de capacidad | 0,79 pp | 3,31 pp | 4,2x menor en RANA |
| Distancia al modelo base (KL) | 0,109 | 0,294 | 2,7x mas cerca del base en RANA |
| Fidelidad AWQ vs BF16 (KL) | 0,0231 | no disponible | medido en el repositorio AWQ |
| Coincidencia de token mas probable | 94,6 % | no disponible | medido en el repositorio AWQ |

## Requisitos de hardware

- VRAM estimada para inferencia: pesos AWQ de 11,7 GB; a anadir cache KV y buffers para el contexto configurado. Con limite de servicio de 20.480 tokens y una RTX 5090 de 32 GB funciona segun la model card.
- GPU recomendadas: RTX 5090 32 GB (Blackwell) es la plataforma de referencia probada; otras GPU con mas de 16-24 GB de VRAM deberian ser suficientes con la misma configuracion, aunque no se reportan pruebas especificas.
- Cabe en GPU de consumo: si, al menos en RTX 5090 32 GB segun la model card. No hay datos de RTX 4090 u otras tarjetas de 24 GB.
- Opciones de despliegue: vLLM 0.30.0 con compressed-tensors (formato nativo de este repo); la familia incluye variantes FP8 (vLLM, SGLang), GGUF (llama.cpp) y MLX (Apple Silicon) en repos separados.
- Latencia y throughput: no disponibles; la model card recomienda decodificacion especulativa MTP con 1 token para reducir latencia.
- Ajuste de entorno: en GPU Blackwell usar `VLLM_USE_FLASHINFER_SAMPLER=0`; temperatura 1.0, top_p 0.95, top_k 20, presence_penalty 1.5.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abliterant/Qwen3.5-9B-RANA-abliterated-AWQ (este) | ~9B (no verificado), 11,7 GB AWQ | 262.144 configurados | Multimodal, abliterado, cuantizado | Apache-2.0 | Hugging Face, vLLM |
| abliterant/Qwen3.5-9B-RANA-abliterated (BF16) | 19,3 GB BF16 | 262.144 | Multimodal, abliterado | Apache-2.0 | Hugging Face, Transformers/vLLM |
| abliterant/Qwen3.5-9B-RANA-abliterated-FP8 | 12,2 GB FP8 | 262.144 | Multimodal, abliterado, FP8 | Apache-2.0 | Hugging Face, vLLM/SGLang |
| bowmanslayer/Qwen3.5-9B-Uncensored | no disponible | no disponible | Abliterado | no disponible | Hugging Face (referencia de comparacion) |

## Limitaciones y advertencias

- Modelo de investigacion con la alineacion de seguridad eliminada: producira contenido que el modelo base rechaza. No se recomienda para despliegue publico o de usuario final sin una capa de moderacion separada.
- La cuantizacion AWQ introduce una deriva medible frente a BF16 (KL 0,0231; 5,4% de posiciones con distinto token mas probable), que puede afectar a tareas sensibles a la precision.
- El modo thinking esta activado por defecto; sin el calibrado de muestreo recomendado (T=1.0, top_p=0.95, top_k=20, presence_penalty=1.5) la calidad puede degradarse.
- El limite de servicio probado es de 20.480 tokens, muy inferior a los 262.144 configurados; contextos largos no estan validados.
- La limitacion a 1 imagen y 0 videos por prompt en el ejemplo de vLLM restringe casos multimodales; no hay datos de evaluacion de rendimiento en video.
- Idiomas soportados no documentados en la model card; no hay garantia de calidad multilingue.
- Licencia Apache-2.0 heredada de Qwen; el usuario asume la responsabilidad legal y de cumplimiento de los terminos de la plataforma donde se use.
- En GPU Blackwell es necesario desactivar el sampler de FlashInfer como se indica en la model card.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el riesgo de alucinacion no se cuantifica en la card.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-AWQ
- Checkpoint BF16 de referencia: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante FP8: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-FP8
- Variante GGUF: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-GGUF
- Variante MLX: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-MLX
- Comparativa publica abliterada: https://huggingface.co/bowmanslayer/Qwen3.5-9B-Uncensored
- Notas de investigacion RANA: https://abliterant.ai/research/rana-qwen3-5-9b
- Catalogo de modelos del autor: https://abliterant.ai/models
- Perfil del autor en Hugging Face: https://huggingface.co/abliterant
- Sitio del autor: https://abliterant.ai/
