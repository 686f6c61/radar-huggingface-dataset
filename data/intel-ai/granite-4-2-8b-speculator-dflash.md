# intel-ai/granite-4.2-8b-speculator.dflash

## Resumen

El modelo `intel-ai/granite-4.2-8b-speculator.dflash` es un modelo borrador (drafter) de decodificación especulativa desarrollado por Intel para acelerar la inferencia de `ibm-granite/granite-4.2-8b` y su versión cuantizada INT8 `intel-ai/granite-4.2-8b-quantized.w8a8`. Implementa el algoritmo DFlash, una técnica de speculative decoding en la que un modelo pequeño propone varios tokens por paso y el verificador (el modelo grande) los valida en paralelo, reduciendo la latencia sin alterar la salida.

El drafter tiene aproximadamente 1,55 mil millones de parámetros (1.588.775.424 pesos en los metadatos del Hub), 5 capas transformer y un tamaño de bloque de 16 tokens. Su relevancia radica en que permite acelerar despliegues de Granite 4.2 8B en vLLM, incluyendo entornos con CPU Intel Xeon, manteniendo la decodificación sin pérdida (lossless) en modo greedy: la salida es idéntica a la del verificador solo.

Es importante señalar que este drafter está entrenado y evaluado únicamente en modo sin razonamiento (`enable_thinking=False`); el modo thinking no ha sido evaluado y no debe usarse con él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlashDraftModel (transformer, 5 capas, block size 16) |
| Parametros totales | ~1,55 B (1.588.775.424 segun metadatos Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el verificador compatible incluye version INT8 w8a8) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un `DFlashDraftModel` de 5 capas transformer con un tamaño de bloque de 16 tokens, diseñado para proponer secuencias de tokens que el verificador Granite 4.2 8B valida en paralelo. DFlash requiere que el modelo objetivo exponga estados ocultos auxiliares, funcionalidad añadida a `GraniteForCausalLM` en vLLM mediante la contribución upstream `vllm-project/vllm#60855`, incluida en versiones oficiales desde v0.32.0.

El entrenamiento se realizó con `vllm-project/speculators` sobre prompts de `HuggingFaceH4/ultrachat_200k`, `Anthropic/hh-rlhf` (helpful-base, primer turno de usuario), `ise-uiuc/Magicoder-OSS-Instruct-75K`, `openai/gsm8k` (split de entrenamiento) y tareas de código, problemas matemáticos y documentos de resumen generados por el propio `ibm-granite/granite-4.2-8b`. Las respuestas se generaron con Granite 4.2 8B con thinking desactivado. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de tokens especulativos para acelerar la inferencia del verificador Granite 4.2 8B (BF16 o INT8 w8a8).
- Decodificación sin pérdida en modo greedy: el verificador comprueba cada token propuesto, por lo que la salida es idéntica a la del modelo solo.
- Especialización en tres dominios de evaluación: código (HumanEval + MBPP), razonamiento matemático (GSM8K) y resumen de texto.
- Integración con vLLM mediante `--speculative-config` con `"method": "dflash"`.
- No soporta modo thinking: entrenado y evaluado con `enable_thinking=False`.
- No es un modelo de propósito general: no genera respuestas por sí solo, sino propuestas para el verificador.

## Casos de uso

- Aceleración de inferencia de Granite 4.2 8B en producción: desplegar el verificador con `--speculative-config '{"model": "intel-ai/granite-4.2-8b-speculator.dflash", "method": "dflash", "num_speculative_tokens": 7}'` en vLLM para reducir la latencia por token manteniendo la salida idéntica en modo greedy.
- Servicio de generación de código asistido: con k=7 se alcanza una longitud de aceptación media de 4,42 tokens por paso en tareas de código (HumanEval + MBPP), lo que reduce el número de pasos del verificador en pipelines de autocompletado.
- Razonamiento matemático en producción: con k=7 la aceptación media en GSM8K es de 3,90 tokens por paso, adecuado para servicios de resolución de problemas aritméticos con baja latencia.
- Resumen de documentos: con k=7 la aceptación media es de 3,07 tokens por paso en documentos de resumen, útil en pipelines de summarización por lotes.
- Despliegue en CPU Intel Xeon: el drafter está orientado a entornos Xeon con vLLM, permitiendo acelerar Granite 4.2 8B cuantizado INT8 w8a8 en infraestructura sin GPU.
- Evaluación de técnicas de speculative decoding: sirve como referencia reproducible para comparar DFlash frente a otros métodos de drafter en vLLM con `vllm-project/speculators`.
- Integración en pipelines de CI/CD para generación de código: el modelo puede acompañar al verificador en tareas de Magicoder/GSM8K donde fue entrenado, siempre con thinking desactivado.

## Benchmarks y rendimiento

Longitud media de tokens aceptados por paso del verificador (1 + aceptados/borradores) para `num_speculative_tokens` = k, con temperatura 0 (greedy), thinking desactivado y verificador BF16 `ibm-granite/granite-4.2-8b`:

| k | coding | math | summarization | overall |
| :--: | :--: | :--: | :--: | :--: |
| 3 | 3,16 | 2,96 | 2,60 | 3,00 |
| 5 | 3,94 | 3,57 | 2,93 | 3,64 |
| 7 | 4,42 | 3,90 | 3,07 | 4,00 |
| 10 | 4,78 | 4,08 | 3,11 | 4,23 |
| 15 | 5,07 | 4,23 | 3,13 | 4,41 |

Conjuntos de evaluación: HumanEval + MBPP test (164 + 336 muestras) para coding, GSM8K test (500 muestras) para math y 500 documentos generados por granite-4.2-8b (held out del entrenamiento) para summarization. No se han publicado resultados de benchmarks de calidad del verificador en la información disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: ~3,2 GB en safetensors (tamaño del repo), aproximadamente 3,2 GB en BF16 para los ~1,55 B parámetros; el verificador Granite 4.2 8B añade su propio requisito (~16 GB en BF16, ~8 GB en INT8 w8a8).
- GPU recomendadas: no disponible en la información proporcionada; el modelo está orientado también a CPU Intel Xeon según los tags y enlaces del autor.
- Cabe en GPU consumer: no disponible de forma explícita; por tamaño (1,55 B parámetros) es viable en GPUs con al menos ~4 GB libres para el drafter, aunque el verificador de 8 B condiciona el requisito total.
- Opciones de despliegue: vLLM >= 0.32.0 (requerido para el método `dflash` y los estados ocultos auxiliares de `GraniteForCausalLM`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el rendimiento se expresa en longitud de aceptación media por paso (hasta 4,41 tokens con k=15 en overall).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intel-ai/granite-4.2-8b-speculator.dflash | ~1,55 B (drafter) | no disponible | Aceptación media 4,00 con k=7 (overall) | Apache-2.0 | Hugging Face, vLLM >= 0.32.0 |
| ibm-granite/granite-4.2-8b (verificador) | 8 B | no disponible | Modelo objetivo; salida de referencia | Apache-2.0 | Hugging Face |
| intel-ai/granite-4.2-8b-quantized.w8a8 (verificador INT8) | 8 B (INT8) | no disponible | Verificador cuantizado compatible | Apache-2.0 | Hugging Face |
| Otros drafters para Granite 4.2 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos drafter comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo modo sin razonamiento: entrenado y evaluado con `enable_thinking=False`; el modo thinking no ha sido evaluado y no debe usarse con este drafter.
- El método `dflash` es obligatorio en la configuración de vLLM; sin él, el checkpoint se ejecuta como drafter plano y la aceptación cae a aproximadamente 1.
- Requiere vLLM >= 0.32.0 para los estados ocultos auxiliares de `GraniteForCausalLM`; versiones anteriores no son compatibles.
- No es un modelo de propósito general: no debe usarse como generador independiente, solo como drafter del verificador Granite 4.2 8B.
- El modelo puede producir salidas factualmente incorrectas y, por las limitaciones del modelo preentrenado y de los datasets de ajuste, podría generar contenido sesgado u ofensivo; se recomienda realizar pruebas de seguridad antes de desplegar.
- La licencia Apache-2.0 no constituye asesoramiento legal; consultar a un abogado antes de uso comercial.
- Mantener `trust_remote_code` desactivado (valor por defecto en vLLM y transformers) y descargar los pesos únicamente desde el repositorio oficial.
- Sesgos conocidos y limitaciones de idioma: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intel-ai/granite-4.2-8b-speculator.dflash
- Verificador BF16: https://huggingface.co/ibm-granite/granite-4.2-8b
- Verificador INT8 w8a8: https://huggingface.co/intel-ai/granite-4.2-8b-quantized.w8a8
- Pull request de vLLM con estados ocultos auxiliares: https://github.com/vllm-project/vllm/pull/60855
- Repositorio de entrenamiento de speculators: https://github.com/vllm-project/speculators
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Dataset Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Intel Agent Toolkit: https://github.com/intel/agent-toolkit
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- vLLM en Intel Xeon: https://docs.vllm.ai/en/latest/getting_started/installation/cpu.html
