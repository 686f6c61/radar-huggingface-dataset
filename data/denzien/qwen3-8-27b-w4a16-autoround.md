# Denzien/Qwen3.8-27B-W4A16-AutoRound

## Resumen

Qwen3.8-27B-W4A16-AutoRound es una cuantización de 4 bits (pesos INT4, activaciones BF16) del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario Denzien. El objetivo es reducir el peso del modelo de los ~54 GB en BF16 a unos 19,5 GB en disco, de modo que quepa en una sola GPU de 24 GB (RTX 3090, RTX 4090, Intel Arc Pro B70) sin perder prácticamente capacidad de razonamiento. La cuantización se ha realizado con AutoRound de Intel (500 iteraciones de optimización, 256 muestras de calibración, longitud de secuencia 2048) y se exporta en formato `compressed-tensors` (`auto_round:llm_compressor`), compatible con vLLM (tanto en backend Intel XPU como NVIDIA CUDA) y con Transformers.

El modelo base pertenece a la familia Qwen3.8, con arquitectura híbrida que combina atención lineal y atención completa, y con soporte multimodal imagen-texto (pipeline `image-text-to-text`). El checkpoint cuantizado conserva en BF16 el codificador visual (`model.visual.*`), las proyecciones de atención lineal (`linear_attn.in_proj_a`, `linear_attn.in_proj_b`), la cabeza de salida (`lm_head`) y las capas de decodificación especulativa MTP, de forma que se preservan tanto el soporte multimodal como la estabilidad en cadenas de razonamiento largas.

La relevancia práctica es doble: por un lado, permite desplegar un modelo de razonamiento con contexto de hasta 65.536 tokens en hardware de consumo; por otro, demuestra una retención del 99,1 % en GPQA-Diamond respecto al BF16 oficial (88,4 % frente a 89,2 %), lo que lo convierte en una opción realista para inferencia local de alta exigencia sin renunciar a precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal y atención completa; multimodal (image-text-to-text); cabezas MTP para decodificación especulativa |
| Parametros totales | 6.260.690.960 (según safetensors del repo cuantizado); el modelo base se denomina comercialmente "27B" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens verificados en la evaluación (`--max-model-len 65536`) |
| Tipos de cuantizacion | W4A16: pesos INT4 simétricos, grupo de tamaño 128, activaciones BF16; codificador visual, proyecciones de atención lineal, `lm_head` y capas MTP en BF16 |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`auto_round:llm_compressor`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer híbrida en la que conviven capas de atención lineal (eficientes para contexto largo) y capas de atención completa, además de un codificador visual para entrada de imágenes. Incluye cabezas de decodificación especulativa MTP (multi-token prediction), que en este checkpoint se mantienen en BF16 y se excluyen explícitamente de la cuantización mediante `quantization_config.ignore`. La cuantización se aplicó con AutoRound en hardware Intel XPU, con 500 iteraciones de optimización, 256 muestras de calibración, longitud de secuencia 2048 y batch de 4, usando `--low_gpu_mem_usage`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO; esos datos corresponden a la model card original de Qwen/Qwen3.8-27B y no se incluyen en la información proporcionada. La innovación técnica destacable de este checkpoint es la preservación selectiva de módulos sensibles (visión, atención lineal, `lm_head`, MTP) en BF16, lo que evita la degradación típica de las cuantizaciones agresivas en tareas de razonamiento multimodal.

## Capacidades

- Generación de texto y razonamiento de cadena larga con modo thinking (etiquetas think), con una longitud media de salida de 14.195 tokens por pregunta en la evaluación.
- Razonamiento científico y matemático de nivel avanzado (evaluado en GPQA-Diamond, preguntas de nivel doctorado en física, química y biología molecular).
- Procesamiento multimodal imagen-texto: el codificador visual se mantiene sin cuantizar, por lo que la entrada de imágenes sigue operativa.
- Decodificación especulativa MTP: soporta `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'` en vLLM para acelerar la generación.
- Conversación multi-turno (tag `conversational`) y compatibilidad con endpoints (`endpoints_compatible`).
- Compatibilidad con vLLM en Intel XPU y NVIDIA CUDA, y con Transformers.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente multi-paso: no confirmadas explícitamente; el modo razonamiento largo es compatible con flujos agénticos, pero no se documenta.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Razonamiento científico y resolución de problemas de nivel doctorado: el modelo mantiene el 99,1 % de la precisión BF16 en GPQA-Diamond, por lo que es adecuado para asistentes de investigación en física, química y biología molecular que deban operar en una sola GPU de 24 GB.
- Inferencia local de razonamiento largo: con 65.536 tokens de contexto y modo thinking, permite analizar documentos técnicos extensos, trazas de código o informes completos sin truncar el razonamiento.
- Análisis de documentación técnica con imágenes: al conservar el codificador visual en BF16, puede procesar diagramas, capturas de pantalla o figuras de papers junto con el texto asociado.
- Despliegue en estaciones de trabajo con GPU de consumo: los ~17-19 GB de pesos permiten servir el modelo en una RTX 3090 o RTX 4090, o en una Intel Arc Pro B70, reduciendo el coste frente a soluciones en A100/H100.
- Evaluación comparativa de cuantizaciones: el repo incluye los logs completos de evaluación en `./evals/gpqa_diamond/`, lo que facilita reproducir y auditar la receta de cuantización en pipelines de investigación.
- Aceleración de la generación con MTP: en entornos vLLM con `num_speculative_tokens=3`, la decodificación especulativa reduce la latencia en tareas de razonamiento largo donde la salida supera los 14.000 tokens.
- Prototipado de asistentes conversacionales en inglés con contexto largo, aprovechando la compatibilidad con Transformers y con endpoints compatibles con la API de OpenAI.

## Benchmarks y rendimiento

| Modelo | Precisión / formato | GPQA-Diamond | Correctas / total | Retención vs. BF16 |
|---|---|---|---|---|
| Qwen/Qwen3.8-27B (oficial) | BF16 | 89,2 % | 177 / 198 | 100,0 % |
| Denzien/Qwen3.8-27B-W4A16-AutoRound | INT4 (W4A16, g128, iters=500) | 88,4 % | 175 / 198 | 99,1 % |

Detalles de la evaluación: framework EvalScope con `openai_api` y streaming activado; parámetros de muestreo `temperature=1.0`, `top_p=0.95`, `top_k=20`, `presence_penalty=0.8`, `max_tokens=49152`; longitud media de salida de 14.195 tokens por pregunta, incluyendo trazas de razonamiento con etiquetas think. Hardware de prueba: dos Intel Arc Pro B70 con vLLM, `--max-model-len 65536` y batch de 16. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para pesos: ~17-19 GB según la model card, en formato W4A16.
- Cabe en una sola GPU de 24 GB: Intel Arc Pro B70, NVIDIA RTX 3090, NVIDIA RTX 4090. También en configuraciones multi-GPU.
- Para contexto completo de 65.536 tokens conviene reservar VRAM adicional para la caché KV; la evaluación se realizó en dos Intel Arc Pro B70 con batch 16.
- Opciones de despliegue: vLLM (backend Intel XPU y NVIDIA CUDA) y Transformers. No se menciona soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Decodificación especulativa MTP disponible en vLLM con `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`.
- Latencia y throughput estimados: no disponibles. La evaluación reporta una longitud media de salida de 14.195 tokens por pregunta, pero no tiempos de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA-Diamond | Licencia | Formato |
|---|---|---|---|---|---|
| Denzien/Qwen3.8-27B-W4A16-AutoRound | 6.260.690.960 (según safetensors) | 65.536 | 88,4 % | Apache 2.0 | safetensors (compressed-tensors, W4A16) |
| Qwen/Qwen3.8-27B (BF16) | no disponible en la información | no disponible | 89,2 % | Apache 2.0 | safetensors (BF16) |
| Otras cuantizaciones W4A16 de Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo base BF16.

## Limitaciones y advertencias

- La cuantización INT4 puede degradar tareas no evaluadas; la retención del 99,1 % solo está verificada en GPQA-Diamond, no en generación de código, matemáticas o multimodalidad.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de bucles repetitivos en cadenas de razonamiento largas: el autor recomienda `presence_penalty=0.8` específicamente para mitigarlo.
- El modo thinking genera salidas muy largas (media de 14.195 tokens por pregunta), lo que incrementa coste y latencia en producción.
- El número de parámetros reportado en safetensors (6.260.690.960) no coincide con la denominación comercial "27B" del modelo base; conviene verificar la configuración exacta antes de dimensionar el despliegue.
- La licencia Apache 2.0 se hereda del modelo base, pero se recomienda revisar los términos del modelo original de Qwen para uso comercial.
- El checkpoint se cuantizó en Intel XPU; aunque el formato `compressed-tensors` es portable, el autor solo verifica vLLM en XPU y CUDA, y Transformers.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El repo tiene 131 descargas y 0 likes, por lo que es un artefacto de la comunidad sin validación independiente más allá de los logs incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/Denzien/Qwen3.8-27B-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- AutoRound (Intel): https://github.com
- EvalScope: https://github.com/modelscope/evalscope
- Logs de evaluación: `./evals/gpqa_diamond/` dentro del repositorio de Hugging Face
