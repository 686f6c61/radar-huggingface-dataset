# arnavprabhu/Qwen3.8-27B-GoMLX-V4-4bpw

## Resumen

Qwen3.8-27B-GoMLX-V4-4bpw es una cuantizacion de 4 bits del modelo denso multimodal Qwen/Qwen3.8-27B, publicada por el usuario arnavprabhu mediante el motor de cuantizacion GoMLX V4. El checkpoint conserva la torre de vision completa del modelo original (pipeline image-text-to-text) y la cabeza especulativa MTP, y esta empaquetado en el formato propietario `gomlx_sym_block_int` con cuantizacion simetrica por bloques de enteros y transformada de Hadamard rapida (FWHT-128) fusionada en registro. El objetivo es ofrecer una inferencia de alta fidelidad en Apple Silicon (M1-M6, con kernels Metal 4 NAX optimizados para M5 y M6) sin la penalizacion de calidad habitual en cuantizaciones de 4 bits.

El checkpoint ocupa 17,58 GB en disco, con 6.266.553.072 parametros reportados en los safetensors, y esta pensado para Macs con 24-32 GB de RAM o mas. Segun la model card, alcanza una divergencia KL limpia de 0,0060 frente al profesor BF16 en 2.040 tokens estrictamente reservados, un 38 % inferior a `oQ4e-mtp` y 4,2 veces inferior a MLX `Q4`, con un prefill de 511 tok/s en un M5 Pro de 64 GB.

Su relevancia radica en que demuestra que una cuantizacion de 4 bits con esquema simetrico por bloques y rotacion Hadamard puede igualar o superar a GGUF de 4 bits en fidelidad y velocidad de prefill en hardware Apple, manteniendo ademas la vision y el speculative decoding que muchas cuantizaciones descartan. La licencia Apache 2.0 del modelo base se conserva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM) con cabeza especulativa MTP; cuantizacion GoMLX `gomlx_sym_block_int` |
| Parametros totales | 6.266.553.072 (segun safetensors); el nombre comercial indica 27B, dato no coherente con el recuento del repo |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4N, W5N, W6S, W8S; grupo de escala GS=128; cuantizacion simetrica de enteros por bloques con FWHT-128 fusionada |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato `gomlx_sym_block_int`, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso multimodal con torre de vision y pipeline image-text-to-text, e incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa. Esta publicacion no reentrena el modelo: aplica una cuantizacion post-entrenamiento de 4 bits por bloques simetricos (GS=128) sobre los pesos, con una transformada de Hadamard rapida de 128 puntos fusionada en registro para reducir los valores atipicos antes de cuantizar y eliminar la sobrecarga de zero-points y bias. El resultado se empaqueta en el formato `gomlx_sym_block_int`, autodetectado por GoMLX a traves de `config.json`.

La innovacion tecnica principal es el esquema de cuantizacion: cuantizacion simetrica de enteros por bloques con rotacion FWHT, que segun la model card reduce la divergencia KL frente al profesor BF16 en comparacion con MLX `Q4` y `oQ4e-mtp`, manteniendo la torre de vision y la cabeza MTP intactas. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni el proceso de alineamiento (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Razonamiento y capacidades multilingues (en, zh, multilingual).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de vision preservada).
- Decodificacion especulativa mediante cabeza MTP.
- Compatibilidad con APIs OpenAI y Anthropic a traves del servidor oMLX (`omlx serve`).
- Inferencia en Apple Silicon con kernels Metal 4 NAX.
- No se especifican en la informacion disponible capacidades de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno en ingles y chino ejecutandose en un Mac con 24-32 GB de RAM, sin depender de la nube, gracias al formato optimizado para Metal 4 NAX.
- Analisis de imagenes y documentos: al conservar la torre de vision, permite describir imagenes, extraer texto de capturas o responder preguntas sobre figuras en un flujo image-text-to-text.
- Desarrollo y prototipado en Apple Silicon: sirve para probar pipelines multimodales en local con `omlx serve`, exponiendo APIs compatibles con OpenAI y Anthropic en el puerto 8000.
- Investigacion sobre cuantizacion: util como referencia reproducible para comparar fidelidad (KL, Top-1) y velocidad de prefill frente a GGUF y MLX Q4 en el mismo hardware.
- Servicio interno de bajo coste: con 17,58 GB en disco y prefill de 511 tok/s en M5 Pro, es viable para tareas de resumen o clasificacion de imagenes y texto en entornos con hardware Apple.
- Evaluacion de decodificacion especulativa: la cabeza MTP preservada permite medir el impacto de la cuantizacion en la aceptacion de tokens especulativos en produccion.

## Benchmarks y rendimiento

Medidos en un Apple M5 Pro de 64 GB (GPU de 20 nucleos, Metal 4 NAX) contra el profesor BF16 en 2.040 tokens estrictamente reservados.

| Tier | Modelo | Tamano | Clean KL | P99 KL | Top-1 % | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|---:|---:|---:|---:|
| 4-bpw | GoMLX V4-4bpw (VLM+MTP) | 17,58 GB | 0,0060 | 0,048 | 97,1 | 511 | 14,8 |
| 4-bpw | Unsloth UD-Q4_K_XL (GGUF, solo texto) | 17,66 GB | 0,0045 | 0,045 | 97,7 | 346 | 14,7 |
| 4-bpw | oQ4e-mtp | 17,54 GB | 0,0096 | 0,081 | 96,8 | 479 | 15,6 |
| 4-bpw | MLX Q4 (gs=64) | 16,52 GB | 0,0254 | 0,209 | 94,5 | 464 | 16,0 |
| 8-bpw | GoMLX V4-8bpw (VLM+MTP) | 28,39 GB | 0,00064 (A16) / 0,00087 | 0,0056 | 99,55 (A16) | 708 | 9,8 |
| 8-bpw | oQ8e-mtp | 30,02 GB | 0,00062 | 0,0045 | 99,22 | 467 | 9,2 |
| 2-bpw | GoMLX V4-2bpw (VLM) | 10,08 GB | 0,1638 | 1,538 | 86,6 | 535 | 18,6 |
| 2-bpw | Unsloth UD-Q2_K_XL (GGUF, solo texto) | 9,95 GB | 0,0654 | 0,631 | 91,3 | 379 | 21,7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 17,58 GB en disco; se recomienda un Mac con 24-32 GB de RAM o mas.
- Hardware objetivo: Apple Silicon M1-M6, con kernels Metal 4 NAX optimizados para M5 y M6; medido en un M5 Pro de 64 GB.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este formato, que depende de Metal y del motor GoMLX.
- Cabe en Mac consumer con 32 GB o mas; en Macs de 24 GB el margen es ajustado.
- Despliegue: GoMLX con kernels Metal 4 NAX (compilacion con `make install`) y servidor oMLX (`omlx serve`) que expone APIs OpenAI y Anthropic en el puerto 8000 con Web UI en `/admin`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: prefill de 511 tok/s (1,48 veces el de Unsloth UD-Q4_K_XL) y decode de 14,8 tok/s en M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clean KL (4-bpw) | Prefill (tok/s) | Vision/MTP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| GoMLX V4-4bpw (este) | 6,27 B (segun safetensors) | no disponible | 0,0060 | 511 | Si / Si | Apache 2.0 | Hugging Face |
| oQ4e-mtp | no disponible | no disponible | 0,0096 | 479 | Si / Si | Apache 2.0 (base) | Hugging Face |
| MLX Q4 (gs=64) | no disponible | no disponible | 0,0254 | 464 | no disponible | Apache 2.0 (base) | Hugging Face |
| Unsloth UD-Q4_K_XL | no disponible | no disponible | 0,0045 | 346 | Solo texto | Apache 2.0 (base) | Hugging Face |

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con el motor GoMLX; no es portable a CUDA, ROCm ni CPU generica.
- El formato `gomlx_sym_block_int` requiere codigo personalizado (`custom_code`) y deteccion via `config.json`; otros runners no lo cargaran.
- El recuento de parametros de safetensors (6,27 B) no concuerda con el nombre comercial 27B; conviene verificar antes de dimensionar el despliegue.
- La model card solo reporta metricas de fidelidad (KL, Top-1) y velocidad; no hay benchmarks de tareas que permitan estimar calidad en MMLU, codigo o matematicas.
- No se documentan sesgos, tasas de alucinacion ni comportamiento en contextos largos para esta cuantizacion.
- Idiomas declarados: en, zh y multilingual; el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 del modelo base se conserva, pero el uso comercial del formato GoMLX depende de las condiciones del motor y de oMLX.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arnavprabhu/Qwen3.8-27B-GoMLX-V4-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio GoMLX: https://github.com/arnavprabhu/GoMLX
- Especificacion de cuantizacion SYM_BLOCK_INT: https://github.com/arnavprabhu/GoMLX/blob/main/docs/SYM_BLOCK_INT.md
- Servidor oMLX: https://github.com/jundot/omlx
- Variante 2-bpw: https://huggingface.co/arnavprabhu/Qwen3.8-27B-GoMLX-V4-2bpw
- Variante 8-bpw: https://huggingface.co/arnavprabhu/Qwen3.8-27B-GoMLX-V4-8bpw
