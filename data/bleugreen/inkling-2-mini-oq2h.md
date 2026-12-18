# bleugreen/Inkling-2-Mini-oQ2h

## Resumen

Inkling-2-Mini-oQ2h es una cuantización de precisión mixta en formato MLX del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario bleugreen. Se trata de un checkpoint text-only de 8,75 GiB (9,39 GB) construido con oMLX oQh trellis quantization, diseñado para ejecutarse con holgura en Macs Apple Silicon de 16 GB y 24 GB de memoria unificada. La cuantización logra una precisión efectiva de 2,882 bits por peso sobre 26,07B de parámetros lógicos de texto, repartidos en 5 shards de safetensors.

El modelo base es un transformer con mezcla de expertos (MoE) de 24 capas enrutadas. La cuantización mantiene en alta precisión las 58 proyecciones lineales no expertas (atención q/k/v/o, embeddings y lm_head en 8-bit afín g64), mientras que los routers, las queries de atención residual y los controladores de bucle permanecen en FP32. Los 48 tensores de expertos MoE se cuantizan con códigos trellis oQh block-LDLQ (t3, t2p5 y t2) asignados por sensibilidad de capa.

Su relevancia radica en que permite ejecutar un modelo MoE de más de 26B parámetros lógicos en hardware de consumo Apple Silicon, con una huella activa en GPU de 8,75 GiB y un throughput de decodificación de 70,3 tok/s en M4 Max a 14K de contexto, un 43% superior al checkpoint NVFP4 nativo. El vision encoder y el draft DSpark MTP fueron eliminados para mantener la huella activa por debajo de 9 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (24 capas de expertos enrutados) |
| Parametros totales | 26,07B lógicos de texto |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (verificado retrieval a 55,4K tokens) |
| Tipos de cuantizacion | Trellis oQh (t2, t2p5, t3), afín 8-bit g64, FP32 sin cuantizar, BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, MLX) |
| Precisión efectiva | 2,882 bits/peso |
| Tamaño del repo | 9,4 GB (8,746 GiB) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Librería | mlx |
| Requisito de runtime | oMLX 0.8.6rc2 o superior |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos: 24 capas con expertos enrutados (mlp.experts.gate_up_proj y mlp.experts.down_proj, 48 tensores en total), además de 58 proyecciones lineales no expertas correspondientes a atención (q/k/v/o), embeddings de tokens y lm_head. El modelo base incluye un vision encoder (~0,59 GiB) y un draft DSpark MTP (mtp.safetensors, ~0,59 GiB), ambos eliminados en este checkpoint para reducir la huella activa en Metal por debajo de 9 GiB.

La cuantización oQh trellis v2 asigna códigos de precisión variable por capa según sensibilidad: 24 tensores de expertos usan t2p5 (12,231B parámetros, 2,52 bits/peso), 10 usan t3 (5,096B, 3,02 bits/peso) y 14 usan t2 (7,135B, 2,02 bits/peso). La asignación se determina mediante una matriz de importancia oqe_code_multilingual calculada con 256 muestras de 512 tokens. Los routers, controladores de bucle y queries de atención residual se mantienen en FP32 (0,036B parámetros), y las normas y convoluciones en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en modo text-only.
- Razonamiento multi-paso con controladores de bucle y queries de atención residual (soporte de reasoning_effort configurable, por ejemplo "none").
- Recuperación de información en contexto largo: verificado con dual-needle retrieval verbatim sobre un haystack de código Python de 55,4K tokens.
- Capacidad multilingüe: la matriz de importancia de cuantización se denomina oqe_code_multilingual, pero no se detallan los idiomas soportados.
- Capacidades de visión: no disponibles en este checkpoint (vision encoder eliminado).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local para desarrolladores en Mac: el modelo mantiene retrieval verbatim sobre haystacks de código de hasta 55,4K tokens, lo que permite consultar y razonar sobre repositorios medianos sin salir del portátil.
- Chat conversacional de larga duración en 16-24 GB: con una huella activa de 8,75 GiB y pico de 13,17 GiB a 14K de contexto, cabe en M4 Pro 24 GB y Macs de 16 GB para sesiones multi-turno extensas.
- Análisis de documentos extensos: el contexto verificado a 55,4K tokens con retrieval exacto lo hace adecuado para resumir y responder preguntas sobre informes o expedientes largos.
- Prototipado de agentes con bucle de razonamiento: los controladores de bucle y routers en FP32 permiten configurar reasoning_effort y ejecutar cadenas de razonamiento controladas.
- Inferencia offline en portátil sin GPU dedicada: el formato MLX y el requisito de oMLX 0.8.6rc2 permiten servir el modelo con `omlx serve` en Apple Silicon sin infraestructura cloud.
- Evaluación de cuantizaciones extremas: sirve como referencia para comparar calidad de logits frente a cuantizaciones de mayor bit (oQ3/oQ4) en tareas de calibración de precisión.

## Benchmarks y rendimiento

Rendimiento medido con mlx 0.32.5 y oMLX 0.8.6rc2 (KV cache BF16 densa, reasoning_effort="none", prefill en chunks de 2048 tokens):

| Metrica | NVFP4 nativo (M4 Max) | oQ2h (M4 Max) | oQ2h (M4 Pro 24 GB) |
|---|---:|---:|---:|
| Disco / memoria GPU activa | 18,78 / 18,25 GiB | 8,75 / 8,75 GiB (-52%) | 8,75 / 8,75 GiB (carga en 2,28 s) |
| Pico de memoria GPU @ 14K / 55K ctx | 22,49 / 24,27 GiB | 13,17 / 14,96 GiB | 13,19 / 14,96 GiB |
| Throughput de prefill a 14K (13,5K tok) | 929,5 tok/s | 642,6 tok/s | 390,9 tok/s |
| Throughput de decode a 14K (64 tok) | 49,3 tok/s | 70,3 tok/s (+43%) | 44,1 tok/s |
| Dual-needle abierto a 55,4K (@25K y @45K) | 2/2 verbatim | 2/2 verbatim | 2/2 verbatim |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada activa: 8,75 GiB para los pesos; pico de 13,17 GiB a 14K de contexto y 14,96 GiB a 55K de contexto.
- GPU recomendadas: Apple Silicon M4 Max y M4 Pro 24 GB (medidos); el autor indica compatibilidad con Macs de 16 GB y 24 GB.
- Cabe en GPU de consumo: sí, en Apple Silicon de 16 GB y 24 GB de memoria unificada.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (`omlx serve --model-dir`), con descarga vía `hf download`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 642,6 tok/s (M4 Max) y 390,9 tok/s (M4 Pro) a 14K; decode de 70,3 tok/s (M4 Max) y 44,1 tok/s (M4 Pro) a 14K; carga en 2,28 s en M4 Pro 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ2h | 26,07B lógicos (MoE) | no disponible (verificado 55,4K) | 70,3 tok/s decode en M4 Max; 2/2 dual-needle a 55,4K | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini NVFP4 nativo | no disponible | no disponible | 49,3 tok/s decode en M4 Max; 18,25 GiB activos | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Compromiso de compresión extrema: 14 tensores de expertos de baja sensibilidad se cuantizan a t2 (2,0 bits). El autor advierte que para calibración de logits zero-shot en juicios límite, las cuantizaciones de mayor bit (oQ3/oQ4) permanecen más cerca de los logits NVFP4 de origen.
- Requisito estricto de runtime: solo carga en oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargarlo.
- Sin visión: el vision encoder fue eliminado, por lo que no admite entradas de imagen.
- Sin draft MTP: el draft DSpark fue eliminado, por lo que no hay decodificación especulativa integrada.
- Contexto máximo no documentado: aunque se verifica retrieval a 55,4K tokens, la longitud de contexto nominal no está disponible.
- Idiomas no documentados: no se especifican los idiomas soportados.
- Sesgos y alucinaciones: no hay información publicada sobre sesgos conocidos ni tasas de alucinación.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; el checkpoint deriva del modelo base de thinkingmachines bajo la misma licencia.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria extensa del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/bleugreen/Inkling-2-Mini-oQ2h
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio oMLX: https://github.com/jundot/omlx
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request de la cuantización: https://github.com/jundot/omlx/pull/6211
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
