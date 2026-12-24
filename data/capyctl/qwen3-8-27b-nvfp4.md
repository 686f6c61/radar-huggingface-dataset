# capyctl/Qwen3.8-27B-NVFP4

## Resumen

Qwen3.8-27B-NVFP4 es una cuantización en NVFP4 del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario capyctl en Hugging Face. El checkpoint convierte a NVFP4 (W4A4, grupos de 16) las proyecciones grandes del modelo de lenguaje —MLP, `lm_head`, self-attention q/k/v/o y las proyecciones Gated DeltaNet `in_proj_qkv`, `in_proj_z` y `out_proj`—, a diferencia de la propuesta de NVIDIA que mantiene attention y DeltaNet en FP8. El resultado reduce el peso leído por token de 17,61 GB a 14,45 GB y el tamaño en disco de 21,92 GB a 18,77 GB.

La arquitectura subyacente es híbrida: 64 capas MLP, 48 capas Gated DeltaNet y 16 capas de self-attention convencional, además de un tower de visión y una cabeza MTP que se conserva en BF16 para permitir decodificación especulativa. Según la model card, el modelo está pensado para despliegue en GPUs Blackwell (probado en una NVIDIA GB10) mediante vLLM, SGLang y Keystone, con soporte de entrada image-text-to-text.

La relevancia de esta revisión radica en la optimización de las escalas por bloque: en lugar de tomar la escala del peso de mayor magnitud, se elige una de 21 candidatas (entre 0,60x y 1,10x) que minimiza el error de redondeo respecto a los pesos BF16, reduciendo el error de los pesos de 4 bits de 9,48 % a 8,59 %. La ficha se basa exclusivamente en la información publicada en la model card del autor y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (48 capas), self-attention (16 capas), tower de visión y cabeza MTP |
| Parametros totales | no disponible (el recuento de parámetros de HF está sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, grupo 16) en MLP, lm_head, attention q/k/v/o y DeltaNet qkv/z/out; BF16 en embeddings, proyecciones in_proj_a/b, conv1d, A_log, dt_bias, normas, vision tower y MTP head |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 37,5 GB; 18,77 GB en disco aplicados a los tensores cuantizados) |

## Arquitectura y entrenamiento

La model card describe un modelo híbrido compuesto por 64 capas MLP, 48 capas Gated DeltaNet y 16 capas de self-attention, además de un tower de visión y una cabeza MTP (multi-token prediction). La cuantización se realizó con NVIDIA Model Optimizer 0.47.0 sobre el base model Qwen/Qwen3.8-27B en la revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`. Las proyecciones grandes del modelo de lenguaje se almacenan en NVFP4 con grupos de 16 pesos; el resto de componentes (embeddings, `in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`, normas, vision tower y MTP head) permanecen en BF16, sumando 4,31 GB.

La innovación principal de esta revisión es el algoritmo de selección de escalas: para cada bloque de 16 pesos se elige, entre 21 candidatas (de 0,60x a 1,10x de la escala por defecto), la que redondea el bloque más cerca del valor BF16 original, reduciendo el error de los pesos cuantizados del 9,48 % al 8,59 % sin cambiar el layout ni el número de bytes leídos por token. Según la card, NVIDIA aplica el mismo procedimiento en sus tensores NVFP4 (solo el 28 % de sus escalas son las de por defecto). No se especifican detalles del dataset de entrenamiento ni de RLHF/DPO del modelo base, y el autor no reporta datos de entrenamiento adicional para la cuantización.

## Capacidades

- Generación de texto multimodal (image-text-to-text): el checkpoint mantiene el pipeline `image-text-to-text`, con tower de visión en BF16.
- Razonamiento matemático: la card reporta una puntuación de 98,3 % en GSM8K (235/239 con respuestas dentro de 2048 tokens) en la revisión actual.
- Generación de código: aparece como categoría evaluada en el conjunto de preguntas de la comparación de fidelidad greedy (código, matemáticas, chat, tool use y multilingüe).
- Tool calling / function calling: la card reporta 30/30 casos acertados en su set de tool calls de 30 casos.
- Decodificación especulativa: mantiene la cabeza MTP en BF16, compatible con drafter DFlash2 (`z-lab/Qwen3.8-27B-DFlash2`).
- Modo thinking: las pruebas de rendimiento se ejecutan con "thinking on".
- Multilingüe: aparece como categoría en el conjunto de evaluación de fidelidad greedy, aunque no se enumeran los idiomas concretos.
- Capacidad de agente: soporte de tool calls y multi-step reasoning implícito en el uso de las recetas con vLLM/SGLang y modo thinking.

## Casos de uso

- Servicio de chat multimodal en GPU Blackwell: el checkpoint convierte el modelo a un formato NVFP4 de 18,77 GB en disco y 14,45 GB leídos por token, lo que permite desplegar un modelo de 27B con entrada de imagen en una sola NVIDIA GB10 (según la card, 33,9 tokens/s con un stream y 177 tokens/s con 8 streams en vLLM 0.32.0 con DFlash2).
- Atención al cliente automatizada con memoria de contexto: la arquitectura híbrida DeltaNet + self-attention y el modo thinking permiten conversaciones multi-turno; la longitudes exactas de contexto no están publicadas, pero la arquitectura híbrida está orientada a contextos largos.
- Evaluación de matemáticas en producción: el modelo reporta 98,3 % en GSM8K (235/239 con presupuesto de 2048 tokens), adecuado para resolución de problemas verbales con verificación posterior.
- Pipelines de tool calling: 30/30 casos acertados en el set de tool calls del autor, lo que lo hace apto como motor de function calling en agentes con servidor vLLM o SGLang.
- Aceleración de inferencia mediante decodificación especulativa: la cabeza MTP en BF16 permite usar dráteres DFlash2 y obtener, según la card, +23 % a un stream y +13 % a 8 streams frente al checkpoint NVFP4 de NVIDIA en vLLM 0.32.0.
- Prototipado con cuantización de 4 bits sobre consumer/desktop: al reducir el peso en disco a 18,77 GB y los bytes leídos por token a 14,45 GB, el modelo es candidato para GPUs con 24-32 GB de VRAM de gama workstation/consumer, aunque no hay datos de rendimiento fuera de GB10.
- Comparativas de fidelidad de cuantización: el checkpoint y su metodología (scripts en `shardiolabs/recipes`) sirven como base reproducible para medir la degradación frente a BF16 (93,00 % de acuerdo greedy frente a 94,33 % de la build de NVIDIA).

## Benchmarks y rendimiento

Fidelidad greedy frente a BF16 (vLLM 0.32.0, mismas configuraciones):

| Build | Layout | Acuerdo con BF16 | Código |
|---|---|---|---|
| BF16 (suelo del motor) | — | 99,54 % | 99,51 % |
| nvidia/Qwen3.8-27B-NVFP4 | attention y DeltaNet en FP8 | 94,33 % | 94,58 % |
| RadixArk/Qwen3.8-27B-NVFP4 | attention y DeltaNet en FP8 | 93,73 % | 93,47 % |
| Esta revisión | todo NVFP4 | 93,00 % | 92,98 % |
| Primera revisión (`4a47ea5e`) | todo NVFP4 | 92,63 % | 92,29 % |

Throughput en una NVIDIA GB10 (Keystone 0.1.10, temperatura 0, thinking on, 512 tokens de salida):

| Receta | Revisión | 1 stream | 8 streams | 32 streams | Memoria pico |
|---|---|---|---|---|---|
| vLLM 0.32.0 con DFlash2 | esta | 33,9 tk/s | 177 tk/s | 390 tk/s (KV cache de 32 GiB) | 52,3 GiB |
| SGLang 0.5.22 con DFlash2 | primera | 36,3 tk/s | 166 tk/s | 329 tk/s (petición de 94 GiB) | 58,1 GiB |

Precisión y tool calls frente a la primera revisión y frente a NVIDIA:

| Métrica | vLLM esta | vLLM primera | SGLang esta | SGLang primera |
|---|---|---|---|---|
| GSM8K (acabadas en 2048 tokens) | 98,3 % (235/239) | 98,3 % (237/241) | 98,3 % (234/238) | 98,0 % (240/245) |
| Tool calls (30 casos) | 30/30 | 30/30 | 29/30 | 29/30 |

Frente a `nvidia/Qwen3.8-27B-NVFP4` (vLLM 0.32.0 con DFlash2, KV cache bf16, 1/8 streams): 35,7/181 frente a 29,0/160 (+23 %/+13 %). En SGLang 0.5.22 con DFlash2: 35,2/166 frente a 30,4/150 (+16 %/+10 %). Sin drafts en SGLang: 14,9/101 frente a 12,5/85,9 (+19 %/+18 %). GSM8K: 98,3 % frente a 98,4 %. Tool calls: 30/30 en ambos. El BF16 original puntúa 98,3 % en el mismo conjunto de GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 18,77 GB en disco; con KV cache y overhead del motor, la card reporta una memoria pico de 52,3 GiB con vLLM (32 streams, KV cache de 32 GiB) y 58,1 GiB con SGLang en una GB10.
- GPU recomendadas: los datos de rendimiento son sobre una NVIDIA GB10 (Blackwell); no hay mediciones publicadas en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no hay datos verificados; por tamaño (18,77 GB en disco, 14,45 GB leídos por token) sería candidato a GPUs de 24-32 GB, pero la card no lo confirma y las métricas solo cubren GB10.
- Opciones de despliegue: vLLM 0.32.0 con DFlash2, SGLang 0.5.22 con DFlash2 y Keystone 0.1.10. La card indica que la KV cache no está cuantizada y recomienda servir con FP8 KV cache si se desea. No se menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 33,5 / 101 / 177 tokens/s totales a 1, 4 y 8 streams en vLLM con esta revisión, y 31,3 / 103 / 162 en SGLang; sin drafts, 14,9 / 101 tokens/s en SGLang.

## Comparativa con modelos similares

| Modelo | Cuantización | Bytes leídos por token | Tamaño en disco | Acuerdo greedy con BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| capyctl/Qwen3.8-27B-NVFP4 (esta) | Todo NVFP4 (MLP, lm_head, attention y DeltaNet) | 14,45 GB | 18,77 GB | 93,00 % | apache-2.0 | HF, 49 descargas |
| nvidia/Qwen3.8-27B-NVFP4 | NVFP4 en MLP/lm_head; attention y DeltaNet en FP8 | 17,61 GB | 21,92 GB | 94,33 % | no disponible en la card | HF |
| RadixArk/Qwen3.8-27B-NVFP4 | NVFP4 en MLP/lm_head; attention y DeltaNet en FP8 | no disponible | no disponible | 93,73 % | no disponible | HF |
| Qwen/Qwen3.8-27B (BF16) | Sin cuantizar | no disponible | no disponible | 99,54 % (suelo del motor) | no disponible en la card | HF |

La compensación clave: mantener attention y DeltaNet en FP8 aporta aproximadamente un punto de acuerdo greedy a cambio de 3,16 GB más leídos por token; la selección de escalas de esta revisión recupera un tercio de esa pérdida sin aumentar la lectura.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: no se reportan datos específicos; la cuantización a 4 bits reduce la fidelidad greedy frente a BF16 al 93,00 %, por debajo del 94,33 % de la build de NVIDIA.
- Limitaciones de idioma: el campo de idiomas de Hugging Face viene vacío; solo se menciona "multilingüe" como categoría de evaluación, sin listar idiomas.
- Limitación de contexto: no se especifica la longitud máxima de contexto; el KV cache no está cuantizado y, por tanto, consume memoria en BF16/FP16 salvo que se configure FP8.
- Restricción de licencia: apache-2.0 declarada en la card y en los metadatos de HF; la licencia del modelo base no se reproduce en la card.
- Rendimiento dependiente de la revisión: la card advierte de que en SGLang esta revisión cuesta un 13 % en un stream frente a la primera revisión (`4a47ea5e`), y el drafter DFlash2 acepta menos borradores (3,27 frente a 3,47 tokens por paso a un stream en SGLang; 3,24 frente a 3,28 en vLLM).
- Dependencia de la GPU: todas las métricas publicadas son sobre NVIDIA GB10 (Blackwell); la disponibilidad y el rendimiento de kernels NVFP4 en otras arquitecturas no están verificadas.
- Fecha de creación del repositorio: 3 de noviembre de 2026; el recuento de parámetros de HF está sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/capyctl/Qwen3.8-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de referencia de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Drafter especulativo: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Comparativa y scripts: https://github.com/shardiolabs/recipes/tree/main/comparisons/qwen3.8-27b-nvfp4-builds-gb10
- Receta vLLM: https://github.com/shardiolabs/recipes/tree/main/vllm/qwen3.8-27b-shardiolabs-nvfp4-gb10
- Receta SGLang: https://github.com/shardiolabs/recipes/tree/main/sglang/qwen3.8-27b-shardiolabs-nvfp4-gb10
- Motor Keystone: https://github.com/shardiolabs/keystone
