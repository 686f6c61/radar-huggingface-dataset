# liodon-ai/Llama-3.1-8B-twinpath-14b8b-merge-tp_kd-FP8

## Resumen

Llama-3.1-8B-twinpath-14b8b-merge-tp_kd-FP8 es una version cuantizada en FP8 dinamico del modelo vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_kd, publicada por liodon-ai el 29 de diciembre de 2026. Se trata de un checkpoint derivado de Llama 3.1 8B (arquitectura transformer de 8.030.261.248 parametros) en el que su autor original aplico una fusion de tipo twinpath seguida de una etapa de destilacion/knowledge distillation (de ahi la nomenclatura "14b8b-merge-tp_kd").

La contribucion de esta ficha concreta es la cuantizacion: los pesos se han convertido a FP8 (E4M3) por canal de forma a priori y las activaciones se cuantizan dinamicamente por token en tiempo de inferencia mediante el esquema `FP8_DYNAMIC` de llm-compressor. El resultado reduce el tamano original de 16,1 GB a 9,1 GB sin requerir dataset de calibracion, lo que evita sesgo introducido por la calibracion.

Es relevante para desarrolladores porque permite servir un modelo de 8B derivado de Llama 3.1 con menor huella de memoria y mayor throughput en GPU NVIDIA de arquitectura Ada, Hopper o Blackwell, manteniendo compatibilidad con vLLM, TGI y SGLang. No obstante, la ausencia de benchmarks publicados y de detalles sobre el proceso de merge original limita la evaluacion rigurosa de su calidad frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3.1 8B); el checkpoint base es una fusion "twinpath" con etapa de destilacion, aunque el detalle no esta disponible |
| Parametros totales | 8.030.261.248 (~8,03 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 dinamico (`FP8_DYNAMIC`): pesos E4M3 por canal precalculados y activaciones E4M3 por token en inferencia; `lm_head` sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | Other (hereda la restriccion del modelo base; condiciones concretas no especificadas) |
| Formato de pesos | safetensors (compressed-tensors), 9,1 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Llama 3.1, un transformer decoder-only con normalizacion RMSNorm, atencion por grupos (GQA) y embeddings rotatorios. Segun el nombre del checkpoint base (`Llama-3.1-8B-twinpath-14b8b-merge-tp_kd`), su autor original aplico una fusion entre ramas ("twinpath" / "merge") seguida de una fase de distillation (`kd`). No se dispone de informacion sobre el dataset, el numero de tokens de entrenamiento, ni el uso de RLHF, DPO o metodos similares.

Sobre esa base, liodon-ai ha realizado unicamente una cuantizacion post-entrenamiento con llm-compressor usando el esquema `FP8_DYNAMIC`. Los pesos se castean a FP8 E4M3 por canal de forma previa, mientras que las activaciones se cuantizan dinamicamente por token durante la inferencia. Al no necesitar dataset de calibracion, los pesos cuantizados son un casteo directo del original, sin sesgo de calibracion. El `lm_head` se deja sin cuantizar por su impacto desproporcionado en calidad frente a su tamano.

## Capacidades

- Generacion de texto conversacional en formato instruccional (el repositorio incluye la etiqueta `conversational`).
- Razonamiento y generacion de codigo heredados de la familia Llama 3.1, cuantificados a FP8.
- Compatibilidad declarada con vLLM, Text Generation Inference (TGI) y SGLang.
- Ejecucion en GPU NVIDIA con compute capability >= 8,9 (Ada, Hopper, Blackwell) para aprovechar FP8; en GPUs anteriores vLLM/TGI dequantizan y se pierde el beneficio.
- Soporte multilingue: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Inferencia de chat en produccion con vLLM: el checkpoint se sirve directamente con `vllm serve` y, al ocupar 9,1 GB, cabe en GPUs consumer de 16 GB o en una L40S/H100 compartida con otros servicios.
- Despliegue en servidores TGI: se puede desplegar con la imagen oficial `ghcr.io/huggingface/text-generation-inference` pasando `--model-id`, util para entornos que ya estandarizan TGI.
- Servicio en SGLang para cargas de alta concurrencia: el lanzamiento con `sglang.launch_server` permite aprovechar el backend FP8 en GPUs Ada/Hopper.
- Prototipado e investigacion local: la reduccion de 16,1 GB a 9,1 GB permite cargar el modelo en una unica RTX 4090 (24 GB) con margen para el KV cache y procesar prompts largos.
- Evaluacion comparativa de cuantizacion: util para medir degradacion FP8 frente al modelo base y al checkpoint original en tareas de generacion de codigo o texto.
- Generacion de codigo asistida en pipelines internos: al estar publicado en formato safetensors/compressed-tensors es integrable via transformers o vLLM en flujos de autocompletado o revision.
- Fine-tuning posterior con LoRA/QLoRA sobre FP8: aunque no esta documentado, el formato compressed-tensors es compatible con flujos de cuantizacion y fine-tuning de vLLM; se recomienda validar antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye evaluaciones de MMLU, HumanEval, GSM8K u otras en la model card, ni comparaciones con el modelo base o con versiones FP16/BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan ~9,1 GB, por lo que se recomienda al menos 12-16 GB de VRAM incluyendo overhead y KV cache para contextos cortos.
- GPU recomendadas: NVIDIA con compute capability >= 8,9 (Ada/Hopper/Blackwell). Se mencionan explicitamente RTX 40-series, L4/L40S, H100/H200 y B100/B200/GB10.
- GPUs consumer: cabe en RTX 4090 (24 GB) y RTX 4080 Super (16 GB) con margen limitado. En GPUs pre-Ada (Ampere o anteriores) el modelo se dequantiza y pierde el beneficio FP8, quedando equivalente a BF16/FP16 (~16 GB).
- Opciones de despliegue: vLLM, Text Generation Inference (TGI) y SGLang, tal como documenta el autor. Transformers como fallback sin beneficio FP8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/Llama-3.1-8B-twinpath-14b8b-merge-tp_kd-FP8 | 8,03 B | No disponible | FP8 dinamico | other | Hugging Face |
| vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_kd | 8,03 B | No disponible | Sin cuantizar (~16,1 GB) | other | Hugging Face |
| Llama-3.1-8B-Instruct (Meta) | 8,03 B | 128K (familia Llama 3.1) | BF16 original, FP8/INT8 por terceros | Llama 3.1 Community License | Hugging Face, Meta |
| Mistral-7B-Instruct | 7,2 B | 32K | BF16 original, AWQ/GPTQ comunitaria | Apache 2.0 | Hugging Face |

La comparativa detallada en rendimiento no es posible sin benchmarks publicados del checkpoint cuantizado.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay evidencia publicada sobre la degradacion de calidad introducida por la cuantizacion FP8 ni sobre el rendimiento del merge/distilacion original.
- Licencia "other": hereda las condiciones del modelo base, que no se detallan en el repo. El uso comercial no esta explicitamente autorizado ni prohibido; debe revisarse la licencia original de vukien2301 antes de desplegar en produccion.
- Dependencia de GPU Ada/Hopper/Blackwell: en Ampere o inferiores, vLLM/TGI dequantizan a FP16/BF16, por lo que se pierde el ahorro de memoria y rendimiento y no se recomienda su uso con fines de optimizacion en esos equipos.
- `lm_head` sin cuantizar: implica que la capa de salida permanece en precision completa; esto es intencionado, pero altera el perfil de memoria frente a una cuantizacion uniforme.
- Riesgo de alucinacion: heredado del modelo base; no se han publicado evaluaciones al respecto.
- Soporte de idiomas no especificado: no se puede asumir comportamiento multilingue sin validacion.
- Longitud de contexto no documentada en el repo: si se necesita contexto largo (por ejemplo 128K de Llama 3.1) debe verificarse experimentalmente antes de confiar en ese limite.
- Codigo y tool calling: sin documentacion ni pruebas de que la cuantizacion preserve el rendimiento en generacion de codigo o function calling, que son sensibles a la precision.
- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha: proyecto sin validacion comunitaria, lo que aumenta el riesgo de problemas de calidad no detectados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liodon-ai/Llama-3.1-8B-twinpath-14b8b-merge-tp_kd-FP8
- Modelo base: https://huggingface.co/vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_kd
- Perfil de Liodon AI: https://huggingface.co/liodon-ai
- llm-compressor (herramienta de cuantizacion): https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
- SGLang: https://github.com/sgl-project/sglang
