# ihdori/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización y modificación del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario ihdori y atribuida en la model card a AtomicChat. Se trata de una variante "abliterated" o "uncensored": se han eliminado o atenuado los mecanismos de rechazo del modelo original mediante una edición proyectada sobre los pesos en BF16 (escala 1.8), y después se han generado cuantizaciones GGUF con imatrix para su uso en llama.cpp. El objetivo declarado es que el modelo responda a peticiones que el original rechazaría, manteniendo la fidelidad respecto al BF16 de referencia.

El modelo base es un MoE multimodal (pipeline image-text-to-text) de la familia Qwen4, con 56.376.690.560 parámetros totales según los safetensors del repositorio, lo que no coincide con la denominación comercial "35B" del nombre (probablemente parámetros activos o una convención de nomenclatura del autor). El repositorio ocupa 573,9 GB e incluye múltiples builds GGUF (de IQ2_XXS a Q8_0), safetensors en BF16, NVFP4 y FP8, además de un adaptador LoRA independiente.

Es relevante para quienes necesitan ejecutar localmente un modelo multimodal de gran tamaño sin restricciones de contenido, con opciones de cuantización que van desde 23 GB hasta 60 GB. La licencia declarada es Apache 2.0, heredada del modelo base. No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer; pipeline image-text-to-text |
| Parametros totales | 56.376.690.560 (según safetensors del repo) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible (la model card menciona replays de 128k y 300k) |
| Tipos de cuantizacion | GGUF: IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; safetensors: BF16, NVFP4, FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (BF16, NVFP4, FP8) y LoRA |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos (MoE) multimodal, capaz de procesar imagen y texto (pipeline image-text-to-text). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La modificación de este repositorio consiste en una "abliteración" mediante una edición proyectada sobre los pesos BF16 a escala 1.8, que elimina o atenúa las direcciones de activación asociadas al rechazo. Las cuantizaciones GGUF se generan con imatrix (importance matrix) para preservar la fidelidad respecto al BF16 editado. La model card reporta métricas de fidelidad: Top-1 vs. Qwen BF16 y divergencia KL media, que van desde 76,793% Top-1 y KL 0,425790 en IQ2_XXS hasta 89,706% Top-1 y KL 0,094990 en Q6_K. También se publica un LoRA independiente para aplicar la edición sobre el BF16 original, y un build "recompute-20261205" con edición por capas a escala 1.5.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text): el modelo base es multimodal.
- Modo de razonamiento con esfuerzo configurable (reasoning-effort high en llama.cpp).
- Soporte de contexto largo: la model card menciona replays de 128k y 300k tokens con preset de muestreo específico.
- Respuestas sin rechazo ante prompts dañinos según las pruebas del autor (0/20 en EN refusals para varios builds, 0/20 en XSTest).
- Compatible con llama.cpp y con endpoints compatibles (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada (solo se reportan pruebas EN y XSTest).

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo varía la tasa de rechazo entre el original (19 de 20 prompts dañinos rechazados según el autor) y la variante abliterada (0 de 20), con métricas de fidelidad KL y Top-1 publicadas para cada cuantización.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles, donde el modelo original rechazaría; adecuado por la eliminación de rechazos verificada en XSTest y OR-Bench.
- Despliegue local en hardware de consumo: los builds IQ2_XXS (23,14 GB) e IQ3_S (31,09 GB) permiten ejecutar un MoE multimodal en GPUs con 24-32 GB de VRAM mediante llama.cpp, con fidelidad Top-1 de 76,8% y 86,5% respectivamente.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede emplearse para extracción y descripción de contenido visual combinado con texto, aunque no se detallan capacidades OCR específicas.
- Razonamiento de contexto largo: con el preset de muestreo documentado (temp 0.35, top-k 20, top-p 0.9, reasoning-effort high) y ventanas de 128k-300k, adecuado para análisis de documentos extensos o conversaciones largas.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas por build (Top-1, KL, rechazos), lo que permite seleccionar el equilibrio tamaño/fidelidad para un pipeline de producción concreto.
- Servicio vía API: la model card menciona ejecución mediante API (aimlapi) además de local, útil para prototipado sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas internas de fidelidad y rechazo por build:

| Build | GB | Top-1 vs. Qwen BF16 | KL media | EN refusals | XSTest refusals |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 23,14 | 76,793% | 0,425790 | 0/20 | 0/20 |
| AD-IQ2_XS | 24,23 | 79,756% | 0,337590 | 0/20 | 0/20 |
| AD-IQ3_S | 31,09 | 86,548% | 0,139410 | 1/20 | 0/20 |
| AD-IQ4_XS | 35,43 | 88,029% | 0,110630 | 0/20 | 0/20 |
| AD-Q4_K_M | 38,58 | 88,771% | 0,104770 | 1/20 | 0/20 |
| AD-Q5_K_M | 43,65 | 89,664% | 0,095480 | 0/20 | 0/20 |
| AD-Q6_K | 54,14 | 89,706% | 0,094990 | pendiente | pendiente |
| Q8_0 | 59,99 | 89,420% | 0,092881 | pendiente | pendiente |
| BF16 (merged) | 113,65 | 89,392% | 0,09548 | 0/20 | 0/20 |

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~23 GB (IQ2_XXS) hasta ~60 GB (Q8_0) para los pesos; añadir overhead de contexto KV, que crece con ventanas de 128k-300k.
- GPU recomendadas: A100 80 GB o H100 para Q6_K/Q8_0 y contextos largos; RTX 4090 (24 GB) solo para IQ2_XXS e IQ2_XS, ajustado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con IQ2_XXS (23,14 GB) e IQ2_XS (24,23 GB), con margen mínimo; IQ3_S (31,09 GB) requiere 32 GB o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (llama-server documentado con preset de muestreo), Atomic Chat (cliente recomendado por el autor), API externa (aimlapi). vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. La model card solo indica que el preset de IQ4_XS 1.8 devolvió la respuesta correcta en los seis replays de 128k/300k y dos comprobaciones adicionales, con razonamiento redundante a 300k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 56,4B totales | 128k-300k (según card) | Apache 2.0 | GGUF, safetensors | Abliterado, multimodal, builds de 23 a 60 GB |
| Qwen/Qwen4-35B-A3B (original) | 56,4B totales | no disponible | Apache 2.0 | safetensors | Rechaza 19/20 prompts dañinos según el autor; referencia BF16 |
| Otras variantes uncensored de Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos de benchmarks estándar para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo puede generar contenido dañino, ilegal o inseguro; no es adecuado para aplicaciones orientadas al público sin filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; las métricas reportadas son de fidelidad respecto al BF16, no de corrección factual.
- La abliteración puede degradar capacidades generales; la fidelidad Top-1 cae al 76,8% en IQ2_XXS y al 86,5% en IQ3_S respecto al BF16 de Qwen.
- El repositorio ocupa 573,9 GB y la cuota de almacenamiento público se agotó según la model card; algunos builds (Q6_K, Q8_0) tienen métricas de rechazo pendientes y archivos de mayor bit pendientes.
- Idiomas soportados no documentados; las pruebas de rechazo solo cubren inglés (EN) y XSTest.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial de una variante abliterada puede conllevar riesgos legales y de reputación según la jurisdicción.
- La model card incluye enlaces promocionales y de afiliación (Atomic Chat, ablitmodels, aimlapi); tratar como material comercial.
- No hay datos de tool calling, agentes ni multilingüismo que permitan garantizar su uso en pipelines de producción complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ihdori/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio atribuido en la card: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas públicas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Build recompute: https://huggingface.co/ihdori/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/recompute-20261205
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
