# letuan/Ministral-8B-Instruct-2410-companion-20250301_v9-FP8_DYNAMIC

## Resumen

`letuan/Ministral-8B-Instruct-2410-companion-20250301_v9-FP8_DYNAMIC` es un checkpoint derivado de Ministral-8B-Instruct-2410 (familia Mistral) publicado por el usuario letuan en Hugging Face. Se trata de un modelo de lenguaje de 8.019.808.256 parametros (aproximadamente 8.020 millones) almacenado en formato `safetensors` y cuantizado en FP8 dinamico mediante la libreria `compressed-tensors`, segun indican las etiquetas del repositorio.

El modelo resuelve el problema de servir un LLM de 8B en hardware con memoria limitada: la cuantizacion FP8 dinamica reduce el peso de los pesos a la mitad respecto a BF16/FP16 (el repositorio ocupa 9,1 GB, coherente con pesos de 8 bits mas metadatos), manteniendo el esquema numerico de 8 bits con escalas calculadas en tiempo de ejecucion. Es relevante ahora porque FP8 es el formato nativo de aceleracion en GPUs Hopper (H100) y Ada Lovelace (L40S, RTX 4090), y permite desplegar modelos de 8B con vLLM y TensorRT-LLM sin perdida significativa de calidad.

La model card publicada es practicamente vacia: solo contiene la declaracion de licencia Apache 2.0, sin descripcion de arquitectura, datos de entrenamiento, capacidades ni benchmarks. Toda la informacion tecnica de esta ficha procede de los metadatos del Hub y de las convenciones conocidas de la familia Ministral, y se marca explicitamente como "no disponible" cuando no hay dato verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral); detalles exactos no disponibles en la model card |
| Parametros totales | 8.019.808.256 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 dinamico (etiqueta `compressed-tensors`); pesos en `safetensors` |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (repo de 9,1 GB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura ni el proceso de entrenamiento. Por el identificador del modelo (`Ministral-8B-Instruct-2410`) y la etiqueta `mistral`, se trata de un derivado de la familia Ministral de Mistral AI, que corresponde a transformers decoder-only con atencion por ventanas deslizantes (sliding window attention) y RoPE, en la linea de Mistral 7B. No hay informacion verificable en el repositorio sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO o SFT posterior.

El elemento diferencial de este checkpoint concreto es la cuantizacion FP8 dinamica aplicada con `compressed-tensors`. En este esquema los pesos se almacenan en float8 (E4M3 o E5M2) y las escalas de cuantizacion se calculan dinamicamente durante la inferencia, lo que evita el coste de calibracion offline y permite adaptarse a la distribucion real de activaciones de cada lote. El resultado es un artefacto de aproximadamente 8 GB de pesos frente a los ~16 GB de la version BF16. No hay informacion sobre si el proceso de cuantizacion fue validado con evaluaciones de perplejidad o benchmarks.

## Capacidades

- Generacion de texto autoregresiva en un modelo de 8B parametros.
- Instrucciones conversacionales (el checkpoint base es `-Instruct-2410`), aunque la model card no detalla el formato de prompt ni las plantillas de chat.
- Razonamiento y generacion de codigo: capacidades esperables de la familia Ministral, no verificadas en este repositorio.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia de bajo coste en GPU Hopper o Ada: el checkpoint FP8 se carga directamente en vLLM o TensorRT-LLM con kernels de 8 bits, reduciendo el uso de VRAM a la mitad respecto a BF16 y permitiendo servir un 8B en una sola GPU de 24 GB con margen para KV cache.
- Asistentes conversacionales con plantilla de chat: al derivar de un modelo `-Instruct`, puede usarse como chatbot de dominio general siempre que se aplique la plantilla de chat de Ministral; la cuantizacion FP8 no altera el formato de prompt.
- Generacion de codigo en pipelines de desarrollo: un 8B cuantizado a FP8 ofrece latencia baja y coste reducido para autocompletado y revision de codigo, integrable en servidores de inferencia compatibles con `compressed-tensors`.
- Evaluacion comparativa de cuantizacion: util como artefacto de referencia para medir la degradacion de calidad de FP8 dinamico frente al modelo original en BF16 sobre tareas propias (perplejidad, MMLU, HumanEval).
- Despliegue en entornos con presupuesto de memoria ajustado: el repo de 9,1 GB cabe en GPUs de 16 GB en configuraciones con contexto corto y batch pequeno, lo que facilita entornos de desarrollo y pruebas.
- Prototipado de agentes y RAG: un 8B con contexto suficiente para documentos medianos puede servir como generador en pipelines RAG; no obstante, la ausencia de documentacion sobre ventana de contexto obliga a validar el limite real antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB solo para pesos en FP8; sumando KV cache y overhead de runtime, entre 10 y 14 GB para contextos moderados y batch pequeno.
- GPU recomendadas: H100, H200, L40S y RTX 4090 (soporte nativo de FP8 en arquitecturas Hopper y Ada). En Ampere (A100, A10G) el FP8 no tiene aceleracion nativa y el runtime debe emularlo o de-cuantizar, con la penalizacion de rendimiento correspondiente.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 4080 (16 GB) con contexto reducido; en GPUs de 12 GB no es viable con FP8 sin descargar capas a CPU.
- Opciones de despliegue: vLLM y TensorRT-LLM (soporte de `compressed-tensors` FP8); llama.cpp y Ollama requieren convertir a GGUF y no consumen el formato FP8 nativo; TGI no disponible confirmado para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `letuan/Ministral-8B-Instruct-2410-companion-20250301_v9-FP8_DYNAMIC` | 8.019.808.256 | No disponible | FP8 dinamico | Apache 2.0 | Hugging Face (repo publico, 0 descargas) |
| Ministral-8B-Instruct-2410 (original Mistral AI) | ~8B | No disponible en esta ficha | BF16 | Mistral Research / Apache segun version | Hugging Face (modelo oficial) |
| Mistral-7B-Instruct-v0.3 | ~7,2B | 32K (segun documentacion oficial) | BF16, GGUF, AWQ, GPTQ | Apache 2.0 | Hugging Face, amplia adopcion |
| Llama-3.1-8B-Instruct | ~8,0B | 128K | BF16, FP8, GGUF, AWQ | Llama 3.1 Community License | Hugging Face, amplia adopcion |

La comparativa se basa en datos publicos de los modelos de referencia; los campos de contexto y cuantizacion del checkpoint `letuan` no estan documentados en su model card.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no hay informacion sobre arquitectura, datos de entrenamiento, contexto, idiomas ni evaluaciones. No debe asumirse ninguna capacidad no verificada.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-20: es un artefacto no validado por la comunidad, con riesgo de errores de conversion o de configuracion de cuantizacion.
- La cuantizacion FP8 dinamica puede introducir degradacion en tareas sensibles a precision numerica (matematicas, codigo, razonamiento largo); no hay evaluaciones publicadas que la cuantifiquen.
- Riesgo de alucinacion propio de un modelo de 8B, agravado por la ausencia de documentacion sobre el entrenamiento de instrucciones.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al artefacto publicado; conviene verificar la licencia del modelo base Ministral-8B-Instruct-2410 de Mistral AI antes de uso comercial.
- No hay soporte documentado de tool calling, agentes ni multilingue; no debe asumirse en produccion sin pruebas previas.
- El formato FP8 limita la portabilidad: requiere runtimes con soporte de `compressed-tensors` y GPUs Hopper o Ada para rendimiento real.

## Enlaces

- Hugging Face: https://huggingface.co/letuan/Ministral-8B-Instruct-2410-companion-20250301_v9-FP8_DYNAMIC
- Repositorio de la libreria de cuantizacion: https://github.com/vllm-project/compressed-tensors (referencia del formato `compressed-tensors`)
- Modelo base de referencia: https://huggingface.co/mistralai/Ministral-8B-Instruct-2410 (no verificado en la busqueda web proporcionada)
