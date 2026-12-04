# 0xA50C1A1/Mistral-Small-3.2-24B-Instruct-2506-abliterix-nvfp4

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-abliterix-nvfp4 es una cuantizacion en formato NVFP4 (FP4 de NVIDIA, 4 bits) del modelo Mistral-Small-3.2-24B-Instruct-2506, previamente sometido a un proceso de "abliteration" (eliminacion de rechazos y sesgos de alineacion) por el usuario 0xA50C1A1. Lo publica el mismo autor en Hugging Face bajo licencia Apache 2.0. El objetivo es ofrecer una version sin censura aparente y con un peso mucho menor que el modelo original, pensada para despliegue en GPU Blackwell con soporte nativo de FP4.

El modelo hereda la arquitectura Mistral 3 (transformer decoder-only con atencion por ventanas deslizantes y atencion completa alternadas, vision multimodal y ventana de contexto de 128.000 tokens segun la familia Mistral Small 3.2). Sin embargo, el repositorio no documenta la mayoria de especificaciones: la model card es extremadamente breve y solo indica que se trata de una cuantizacion NVFP4 con `lm_head` y embeddings en F8_E4M3. Los parametros reales en safetensors son 12.896.455.680, muy por debajo de los 24.000 millones que sugiere el nombre, lo que es coherente con un modelo cuantizado a 4 bits (el recuento de parametros en un checkpoint cuantizado no equivale al numero de parametros logicos).

La relevancia actual es doble: por un lado, permite ejecutar un modelo de clase 24B en hardware con FP4 nativo con un footprint de aproximadamente 14,7 GB; por otro, ilustra la practica del "abliteration" y la cuantizacion agresiva, con los riesgos asociados de degradacion de calidad y de eliminacion de salvaguardas. No es un modelo recomendado para produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral 3, multimodal) |
| Parametros totales | 12.896.455.680 (recuento en safetensors del checkpoint cuantizado; el nombre indica 24B logicos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el repositorio (la familia Mistral Small 3.2 declara 128.000 tokens) |
| Tipos de cuantizacion | NVFP4 (4 bits), con `lm_head` y embeddings en F8_E4M3; formato compressed-tensors |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, 8-bit segun tags) |

## Arquitectura y entrenamiento

El modelo base es una version "abliterated" de Mistral-Small-3.2-24B-Instruct-2506. La familia Mistral Small 3.2 emplea un transformer decoder-only con atencion por ventanas deslizantes combinada con capas de atencion completa, e incluye capacidades multimodales (vision) en la variante Instruct. El proceso de abliteration consiste en identificar las direcciones de activacion asociadas al rechazo y proyectarlas fuera de los pesos, de modo que el modelo deja de negarse a responder ante ciertas peticiones. Este proceso no requiere reentrenamiento completo, pero suele degradar ligeramente la coherencia y la calidad general.

Sobre esa base, el autor aplica una cuantizacion NVFP4, un formato de coma flotante de 4 bits con escalas compartidas por bloques, optimizado para las GPU Blackwell de NVIDIA. La model card indica que `lm_head` y los embeddings se mantienen en F8_E4M3 para preservar calidad, lo que es una practica habitual en cuantizaciones de muy baja precision. No se documentan tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en esta variante; toda esa informacion corresponde al modelo original de Mistral AI y no se reproduce aqui.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Mistral Small 3.2.
- Capacidades de codigo y matematicas propias de un modelo Instruct de clase 24B.
- Vision multimodal (si el modelo base la conserva tras la cuantizacion; no verificado en el repositorio).
- Soporte de tool calling y function calling, segun el modelo base.
- Capacidad de seguir instrucciones multi-turno con contexto largo.
- Comportamiento sin rechazos (uncensored) por el proceso de abliteration.
- Capacidades multilingues: no disponibles en la documentacion del repositorio.
- No se documenta modo thinking ni soporte de audio.

## Casos de uso

- Investigacion sobre alineacion y abliteration: permite estudiar como cambia el comportamiento de un modelo Instruct tras eliminar las direcciones de rechazo, comparando respuestas con el modelo original.
- Despliegue en GPU Blackwell con FP4: apropiado para entornos con NVIDIA B200 o similares, donde el formato NVFP4 reduce el uso de memoria y aumenta el throughput frente a FP16.
- Prototipado de asistentes conversacionales sin filtros: util en entornos controlados de investigacion donde se necesita evaluar respuestas sin sesgo de rechazo.
- Generacion de codigo en pipelines internos: el modelo base soporta tool calling y puede integrarse en flujos de CI/CD, aunque la cuantizacion a 4 bits exige validacion de calidad.
- Analisis de documentos largos: si se conserva la ventana de 128.000 tokens del modelo base, sirve para resumir o extraer informacion de contratos y articulos.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de NVFP4 frente a FP8, INT8 o el modelo en BF16.
- Fine-tuning ligero o destilacion sobre la version cuantizada: posible en hardware con suficiente memoria, aunque requiere herramientas compatibles con compressed-tensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,7 GB solo para pesos; con overhead de KV cache y activaciones, se recomienda al menos 20-24 GB para contextos moderados.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) por el soporte nativo de NVFP4; tambien puede ejecutarse en H100 o A100 mediante de-cuantizacion, con menor eficiencia.
- GPU de consumo: no cabe de forma nativa en GPUs consumer sin soporte FP4; en RTX 4090 (24 GB) requeriria conversion a otro formato o descarga parcial.
- Opciones de despliegue: vLLM y TensorRT-LLM son las opciones mas realistas para NVFP4; llama.cpp y Ollama no soportan NVFP4 de forma nativa y requeririan conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506-abliterix-nvfp4 | 24B logicos (12,9B en safetensors) | no disponible (128k en la familia) | NVFP4 | Apache 2.0 | Hugging Face, 20 descargas |
| Mistral-Small-3.2-24B-Instruct-2506 (original) | 24B | 128k | BF16 | Apache 2.0 | Hugging Face, oficial |
| Mistral-Small-3.2-24B-Instruct-2506-abliterix (base de este) | 24B | 128k | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 24B | 128k | 4-8 bits | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos del modelo, lo que implica ausencia de salvaguardas frente a contenido danino, ilegal o sensible. No apto para aplicaciones de cara al publico sin moderacion externa.
- La cuantizacion NVFP4 a 4 bits degrada la calidad respecto a BF16, especialmente en tareas de razonamiento complejo, matematicas y generacion de codigo largo.
- Riesgo elevado de alucinacion, agravado por la cuantizacion agresiva y por la falta de evaluacion publicada.
- La model card no documenta idiomas, contexto efectivo ni benchmarks; no se puede asumir que las capacidades del modelo base se conserven intactas.
- El recuento de parametros en safetensors (12,9B) no coincide con el nombre (24B); conviene verificar la configuracion antes de desplegar.
- Requiere hardware Blackwell para aprovechar NVFP4; en otras GPU la eficiencia cae y puede requerir conversion.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin salvaguardas puede incumplir normativas locales (por ejemplo, la AI Act europea en materia de transparencia y moderacion).
- El repositorio tiene muy pocas descargas y ninguna validacion de la comunidad; tratar como experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xA50C1A1/Mistral-Small-3.2-24B-Instruct-2506-abliterix-nvfp4
- Modelo base (abliterix): https://huggingface.co/0xA50C1A1/Mistral-Small-3.2-24B-Instruct-2506-abliterix
- Modelo original de Mistral AI: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Documentacion de compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Documentacion de NVFP4 en TensorRT-LLM: https://github.com/NVIDIA/TensorRT-LLM
