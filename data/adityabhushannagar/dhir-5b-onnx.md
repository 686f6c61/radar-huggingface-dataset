# adityabhushannagar/Dhir-5B-ONNX

## Resumen

Dhir-5B-ONNX es la exportación a formato ONNX del modelo Dhir-5B-A1.7B, un transformer de tipo mezcla de expertos (MoE) desarrollado por ZenteiQ AiTech Innovations dentro de la familia BrahmAI. El modelo original está orientado a generación de texto conversacional, razonamiento y tool calling, con especial atención al multilingüismo en lenguas índicas. Esta versión ONNX, publicada por el usuario adityabhushannagar, permite ejecutar el modelo sin PyTorch, sin `transformers` y sin `trust_remote_code`, únicamente con ONNX Runtime.

El modelo cuenta con 5B parámetros totales y 1,7B parámetros activos por token (top-2 de routing), lo que lo sitúa en la categoría de MoE de tamaño medio con coste de inferencia reducido. Soporta once idiomas: inglés y diez lenguas índicas (hindi, guyaratí, bengalí, canarés, malabar, maratí, oriya, panyabí, tamil y telugu). La licencia es Apache 2.0, lo que facilita su uso comercial.

La relevancia de esta ficha radica en que ofrece cuatro variantes cuantizadas (int4, mixta int8/int4, int8 y fp32) con métricas de fidelidad explícitas frente al modelo original en bf16, además de velocidades de decodificación medidas en CPU. Es una opción práctica para despliegues en entornos sin GPU o con recursos limitados, especialmente en aplicaciones multilingües para el sur de Asia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos, top-2) con capas de atención estándar y capas de expertos dispersos |
| Parametros totales | 5B |
| Parametros activos | 1,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (QMoE block-wise, block size 32), int8 (per-channel en expertos; int8 en atención y lm_head para variante mixta), fp32 |
| Idiomas soportados | en, hi, gu, bn, kn, ml, mr, or, pa, ta, te |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_q4.onnx, model_mixed.onnx, model_q8.onnx, model.onnx + model.onnx_data*) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 5B parámetros totales y 1,7B activos, utilizando routing top-2 sobre capas de expertos dispersos. La exportación ONNX emplea los operadores `com.microsoft.MoE` (fp32) y `com.microsoft.QMoE` (cuantizado) para las capas de expertos, y `com.microsoft.MatMulNBits` para las capas lineales cuantizadas. La tabla de embeddings se almacena en fp16 en todas las variantes cuantizadas, mientras que las normas, el router y la caché KV permanecen en fp32. La cuantización es round-to-nearest con block size 32 (MatMulNBits asimétrico; QMoE simétrico, 4-bit block-wise / 8-bit per-channel).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card de esta exportación remite a la model card original para detalles de entrenamiento, evaluación y precauciones, pero esos datos no están incluidos en el material disponible. La innovación técnica destacable de esta exportación es la fidelidad medida frente al modelo original en bf16: la variante q8 alcanza top-1 96/98 y KL 0.0012, la mixta top-1 88/98 y KL 0.043, y la q4 top-1 89/98 y KL 0.074, evaluadas sobre 49 pasos de decodificación con caché KV en prompts largos en inglés e hindi.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con la original.
- Tool calling y function calling nativo, con formato `<tool_call>{"name": ..., "arguments": ...}</tool_call>`.
- Razonamiento multi-paso y soporte para agentes (implícito en el soporte de tool calling y conversación multi-turno).
- Multilingüismo en once idiomas: inglés y diez lenguas índicas (hindi, guyaratí, bengalí, canarés, malabar, maratí, oriya, panyabí, tamil, telugu).
- Ejecución sin PyTorch, sin `transformers` y sin `trust_remote_code`, solo con ONNX Runtime.
- Compatibilidad con `PreTrainedTokenizerFast.from_pretrained` para tokenización y `apply_chat_template` si se instala `transformers`.
- Decodificación con caché KV y streaming de tokens.
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Atención al cliente multilingüe en la India: el modelo puede gestionar conversaciones multi-turno en hindi, tamil, telugu y otras lenguas índicas, además de inglés, lo que permite desplegar un único modelo para soporte en múltiples regiones sin necesidad de GPU.
- Asistentes con tool calling en producción: gracias al formato nativo de tool calling y a la variante mixta (4,08 GB) con buena fidelidad (top-1 88/98), se puede integrar en pipelines de agentes que consulten APIs externas (clima, bases de datos, calendarios) en entornos con CPU.
- Despliegue en dispositivos edge o servidores sin GPU: la variante q4 (3,68 GB) decodifica a 13,5 tok/s en 4 vCPU, lo que la hace viable para aplicaciones de chat en local, kioscos o entornos con recursos limitados.
- Procesamiento de documentos y resúmenes en lenguas índicas: el modelo puede resumir y generar texto en diez idiomas índicos, útil para digitalización de contenidos administrativos o educativos en la región.
- Generación de código y automatización de tareas: aunque no se detallan benchmarks de código, el soporte de tool calling y conversación multi-turno permite integrarlo en asistentes de desarrollo que invoquen funciones o APIs.
- Prototipado rápido sin dependencias pesadas: al no requerir PyTorch ni `transformers`, se puede embeber en aplicaciones Python ligeras o en otros lenguajes mediante el bucle crudo de ONNX Runtime, facilitando pruebas y demos.
- Traducción y adaptación de contenidos entre inglés y lenguas índicas: el soporte multilingüe permite usarlo como base para tareas de parafraseo o adaptación cultural de textos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo proporciona métricas de fidelidad de la cuantización frente al modelo original en bf16:

| Variante | Tamano | Top-1 (de 98) | KL medio | Velocidad CPU (tok/s, 4 vCPU) |
|---|---|---|---|---|
| q4 | 3,68 GB | 89/98 | 0,074 | 13,5 |
| mixed | 4,08 GB | 88/98 | 0,043 | 11,5 |
| q8 | 5,58 GB | 96/98 | 0,0012 | 2,4 |
| fp32 | 20,4 GB | exacto (max logit diff 8e-6 en slice de 3 capas) | no aplica | no disponible |

Las métricas top-1 y KL se calcularon con teacher forcing sobre un lote de dos prompts largos (inglés e hindi) durante 49 pasos de decodificación con caché KV. La velocidad se midió con onnxruntime 1.31.1 generando 64 tokens nuevos en 4 vCPU.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: q4 ~3,7 GB, mixed ~4,1 GB, q8 ~5,6 GB, fp32 ~22 GB de RAM.
- GPU recomendadas: no se especifican en la información disponible; el modelo está probado en CPU con onnxruntime 1.31.1. Para GPU sería necesario verificar compatibilidad de los operadores `com.microsoft.QMoE` y `MatMulNBits` con el proveedor de ejecución correspondiente (CUDA, TensorRT, etc.), dato no disponible.
- ¿Cabe en GPU de consumo? Las variantes q4 y mixed caben en GPUs con 6-8 GB de VRAM si el runtime soporta los operadores, pero no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime (CPU probado), con script `generate_onnx.py` incluido; compatible con tokenizers y jinja2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU de 4 vCPU, q4 alcanza 13,5 tok/s, mixed 11,5 tok/s y q8 2,4 tok/s en decodificación single-stream. El kernel QMoE de 8 bits de onnxruntime es mucho más lento que el de 4 bits, por lo que se recomienda `mixed` sobre `q8` salvo que se necesite una fidelidad casi sin pérdidas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base Dhir-5B-A1.7B podría compararse con otros MoE de tamaño similar (por ejemplo, modelos de 5B con ~1-2B activos), pero no se han incluido datos de rendimiento ni especificaciones de alternativas en el material disponible.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Dhir-5B-ONNX | 5B | 1,7B | no disponible | Apache 2.0 | ONNX |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, alucinación o robustez en la información disponible; se desconoce el comportamiento en dominios especializados.
- La longitud de contexto no está especificada, lo que impide garantizar conversaciones de larga duración o documentos extensos.
- El modelo está orientado a lenguas índicas e inglés; no se garantiza un rendimiento adecuado en otras lenguas (por ejemplo, español, francés o alemán).
- La variante q4 presenta una fidelidad menor (top-1 89/98, KL 0,074) y puede degradar la coherencia en generaciones largas; para producción sensible se recomienda `mixed` o `q8`.
- La variante q8 es mucho más lenta en CPU (2,4 tok/s) debido al kernel QMoE de 8 bits, lo que puede ser inviable para aplicaciones interactivas.
- El modelo fp32 requiere ~22 GB de RAM y los pesos están divididos en cinco archivos `model.onnx_data*` que deben colocarse junto a `model.onnx`.
- onnxruntime 1.31 y versiones recientes rechazan pesos externos a través de symlinks de la caché de Hugging Face; es obligatorio usar `--local-dir`/`local_dir` al descargar.
- Aunque la licencia es Apache 2.0, se recomienda revisar la model card original para condiciones de uso, atribución y posibles restricciones adicionales de los autores originales.
- No se dispone de información sobre el proceso de alineación (RLHF/DPO) ni sobre filtros de seguridad, por lo que el modelo podría generar contenido inapropiado sin salvaguardas adicionales.

## Enlaces

- Hugging Face (exportación ONNX): https://huggingface.co/adityabhushannagar/Dhir-5B-ONNX
- Modelo base en Hugging Face: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B
- Modelo original referenciado en la model card: https://huggingface.co/adityabhushannagar/Dhir-5B
- ONNX Runtime: https://onnxruntime.ai
- Script de generación incluido en el repo: `generate_onnx.py` (descargable con `hf download adityabhushannagar/Dhir-5B-ONNX generate_onnx.py --local-dir .`)
