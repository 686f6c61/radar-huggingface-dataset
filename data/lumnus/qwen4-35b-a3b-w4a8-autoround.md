# Lumnus/Qwen4-35B-A3B-W4A8-AutoRound

## Resumen

Qwen4-35B-A3B-W4A8-AutoRound es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por Lumnus. Se trata de un modelo MoE (Mixture of Experts) multimodal de tipo image-text-to-text, cuantizado con AutoRound en formato compressed-tensors con esquema W4A8: expertos enrutados en INT4, partes densas, cabeza MTP y tabla PLE n-gram en INT8, y activaciones INT8 dinamicas por token. El router y la torre de vision se mantienen en BF16.

El checkpoint esta pensado como una version universal, no ligada a un motor o GPU concreto, que puede cargarse en vLLM o cualquier motor que lea checkpoints AutoRound/compressed-tensors INT4/INT8 sobre GPUs con matematicas INT8 e INT4 (Intel, AMD, NVIDIA Ampere en adelante). Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B parametros totales con solo 3B activos en hardware de consumo o aceleradores Intel Arc, manteniendo una ventana de contexto muy grande (hasta 262.144 tokens segun el kit del autor) y decodificacion especulativa.

El modelo base pertenece a la familia Qwen4 de Qwen, con licencia Apache 2.0, y este checkpoint derivado conserva dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal image-text-to-text, transformers |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | Hasta 262.144 tokens (segun configuracion del kit en Intel Arc Pro B70); valor nativo del base no disponible |
| Tipos de cuantizacion | W4A8: INT4 en expertos enrutados, INT8 (W8A8) en partes densas, cabeza MTP y tabla PLE n-gram; activaciones INT8 dinamicas por token; router y torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors); tabla PLE INT8 en `ple_ngram_int8_rowscale.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 35B parametros totales y 3B activos, capaz de procesar texto e imagenes (pipeline image-text-to-text). Incluye una cabeza MTP (Multi-Token Prediction) integrada y una tabla PLE n-gram. La cuantizacion se realizo con un fork de AutoRound de Lumnus, ejecutando el redondeo de activaciones INT8 dentro del bucle de ajuste durante 200 iteraciones. El resultado es un checkpoint compressed-tensors con expertos enrutados en INT4, partes densas en INT8, y router y torre de vision sin cuantizar en BF16.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable del checkpoint es la combinacion W4A8 con activaciones INT8 dinamicas por token, que reduce el peso del modelo a 42,9 GB en el repositorio y permite decodificacion especulativa mediante un drafter INT8 (Dflash2) o la cabeza MTP integrada.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Procesamiento multimodal image-text-to-text (torre de vision presente en el checkpoint, aunque el autor indica que no ha sido probada).
- Razonamiento y modo thinking (el encoder de chat base rechaza algunos valores de `reasoning_effort`, que deben mapearse en la pasarela).
- Decodificacion especulativa mediante drafter INT8 Dflash2 o cabeza MTP integrada.
- Soporte de contexto largo: hasta 262.144 tokens en la configuracion del kit para Intel Arc Pro B70.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens en configuracion kit), lo que permite mantener historiales extensos y documentos de referencia en la misma ventana.
- Generacion de codigo en produccion: con decodificacion especulativa alcanza 373,7 tok/s en conjuntos de codigo sobre 2x Arc Pro B70, adecuado para autocompletado e integracion en pipelines de CI/CD.
- Asistentes con documentos largos: la ventana de contexto extendida y la capacidad de procesar texto e imagen permiten analizar informes, manuales o capturas en una sola pasada.
- Despliegue en hardware Intel Arc: el checkpoint esta optimizado para Intel Arc Pro B70 con el kit b70-flash-next, permitiendo servir el modelo en 1 o 2 tarjetas con presets ajustados.
- Razonamiento multi-paso con thinking: el modo thinking y la cabeza MTP permiten tareas de razonamiento encadenado con latencia reducida gracias a la decodificacion especulativa.
- Inferencia en GPUs de consumo: al ser INT4/INT8 con 3B parametros activos, puede ejecutarse en GPUs NVIDIA Ampere (RTX 3090) y posteriores, asi como en AMD e Intel con matematicas INT8/INT4.
- Evaluacion de modelos cuantizados: sirve como referencia para comparar tecnicas AutoRound W4A8 frente a otras cuantizaciones sobre el mismo modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 2x Intel Arc Pro B70, motor kit `l35` (linea vLLM 0.35.0rc2), atencion densa, drafter DFlash2 INT8, thinking desactivado:

| Medida | Resultado |
|---|---|
| MMLU (800) | 0,789 |
| TruthfulQA MC1 (790) | 0,799 |
| Decode, conjunto de codigo | 373,7 tok/s (5,58 tokens por paso de draft) |
| Decode, conjunto de prosa | 133,4 tok/s (2,05 tokens por paso de draft) |
| Prompt de 32K, time to first token | 3,36 s (9.477 tok/s) |
| Capacidad de KV cache | 2.533.834 tokens |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 42,9 GB en safetensors; la tabla PLE INT8 supone 21 GB. La VRAM real depende de la longitud de contexto y del KV cache.
- GPU recomendadas: Intel Arc Pro B70 (1 o 2 tarjetas con el kit b70-flash-next), NVIDIA Ampere (RTX 3090) y posteriores, AMD e Intel con soporte de matematicas INT8 e INT4.
- Cabe en GPU de consumo: si, en GPUs con al menos ~48 GB de VRAM o mediante configuraciones multi-tarjeta; en una sola RTX 3090 de 24 GB no cabe el checkpoint completo sin offload.
- Opciones de despliegue: vLLM (`vllm serve Lumnus/Qwen4-35B-A3B-W4A8-AutoRound --trust-remote-code`), kit l35 para Intel Arc Pro B70; compatible con motores que lean compressed-tensors INT4/INT8.
- Latencia y throughput estimados: 373,7 tok/s en codigo y 133,4 tok/s en prosa sobre 2x Arc Pro B70; TTFT de 3,36 s para un prompt de 32K a 9.477 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A8-AutoRound (este) | 35B totales / 3B activos (no verificado) | Hasta 262.144 (kit) | MMLU 0,789; TruthfulQA 0,799 (2x Arc Pro B70) | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Lumnus/Qwen4-35B-A3B-Dflash2-INT8 (drafter) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter upstream) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La torre de vision esta presente en el checkpoint pero no ha sido probada; el motor medido solo ejecuta lenguaje.
- El encoder de chat base rechaza algunos valores de `reasoning_effort`; es necesario mapearlos en la pasarela.
- El recuento de parametros (35B totales / 3B activos) procede del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni riesgo de alucinacion especifico del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el checkpoint es derivado y modifica los pesos; se debe conservar la atribucion al modelo base y a las herramientas de cuantizacion.
- Lumnus no esta afiliado a Qwen, Intel ni al proyecto vLLM.
- El rendimiento medido corresponde a una configuracion concreta (2x Arc Pro B70, kit l35, drafter DFlash2); en otros hardware o motores los valores pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/Lumnus/Qwen4-35B-A3B-W4A8-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter: https://huggingface.co/Lumnus/Qwen4-35B-A3B-Dflash2-INT8
- Drafter upstream: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Fork AutoRound de Lumnus: https://github.com/Lumnus/auto-round
- Kit Intel Arc Pro B70: https://github.com/Lumnus/b70-flash-next
- Intel AutoRound: https://github.com/intel/auto-round
