# kim2548TH/Qwen4-35B-A3B-SubMoE-v3-AutoMLF-GGUF

## Resumen

Qwen4-35B-A3B-SubMoE-v3-AutoMLF-GGUF es una versión podada y cuantizada en GGUF del modelo MoE Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos por token), publicada por el usuario kim2548TH. El objetivo es conseguir que un modelo de clase 35B quepa íntegramente en una GPU de consumo de 12 GB de VRAM: se recortan 184 de los 256 expertos en cada una de las 40 capas MoE mediante un método propio denominado Auto-MLF (Engram-Conditioned Memory–Logic Factorization), que decide qué expertos eliminar según su redundancia respecto al módulo PLE Engram del modelo base.

La innovación principal es que la poda es «zero-requantization»: se aplica slicing binario sobre los expertos sin recuantizar los tensores supervivientes, y no se emplean pesos fijos por dominio. El resultado son dos shards GGUF (11,76 GB el primero, con 10.165 MiB de VRAM activa) que, junto a un segundo shard de 21,76 GB con el PLE Engram, se ejecutan en llama.cpp estándar, Ollama o LM Studio sin plugins adicionales. La model card reporta paridad estadística (McNemar pareado) con el Qwen4 Q4_K_S sin podar de 20,92 GB sobre 1.255 ítems oficiales, y una mejora específica en GSM8K y MATH-500 frente a la variante de poda estática Static6P_K184.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas MoE) con PLE Engram externo; poda de expertos (256 -> 184 por capa) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); tamanio del repo GGUF publicado: 11,8 GB (shard activo) |
| Parametros activos | 3B por token (según el sufijo A3B del modelo base) |
| Longitud de contexto | No disponible de forma explícita; los benchmarks se ejecutan con ventana de 768 tokens y sin límite declarado |
| Tipos de cuantizacion | GGUF (sluicing binario sin recuantizacion; variante K184 del esquema de cuantizacion del base) |
| Idiomas soportados | en, th, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (split en 2 shards, compatible con llama-cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 capas MoE, 256 expertos por capa y 3B parámetros activos por token. Sobre ese base se aplica Auto-MLF: un criterio de poda basado en energía residual ortogonal (complemento de Schur) condicionado por el módulo PLE Engram nativo de Qwen4 (21,76 GB residentes en RAM/disco, con proyección `blk.1.ple_*` y delta causal `DeltaPLE = (E_off - E_on) / (E_off + E_on)`). Se eliminan los expertos cuya señal es redundante con el Engram y con los expertos restantes, conservando en VRAM los expertos de razonamiento dinámico y composición.

La poda reduce 256 -> 184 expertos (-28,1%) con slicing binario, sin recuantizacion, lo que encoge el shard activo en 3,52 GB frente a Base_K256 (15,28 GB), 1,63 GB frente a IQ2_S (13,39 GB) y 9,16 GB frente a Q4_K_S (20,92 GB). No se indica información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), ni se menciona uso de decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo «thinking» (la model card reporta `clean_think` del 94,09-% al 96,86-% en IFEval).
- Razonamiento matemático: GSM8K 97,50-% (195/200) y MATH-500 75,00-%.
- Generación de código: HumanEval 93,29-% (HE+ 87,80-%).
- Seguimiento de instrucciones (IFEval 78,74-% @768 / 78,56-% @unlim).
- Tool calling / function calling: evaluado con BFCL (87,67-%).
- Conocimiento multilingüe, con especial rendimiento en tailandés (ThaiExam 76,40-%, ThaiAgent 96,00-%).
- Idiomas: inglés, tailandés, chino y multilingüe declarado en metadata.
- Compatibilidad directa con llama.cpp (b13385+), Ollama y LM Studio sin plugins.

## Casos de uso

- Inferencia local en GPU de consumo de 12 GB: el shard activo (10.165 MiB de VRAM) y el PLE Engram en RAM permiten ejecutar un modelo de clase 35B en una sola RTX 4070 / RTX 3060 Ti de 12 GB con cabeza para la KV cache, ideal para desarrollo personal, prototipado y entornos sin acceso a clústeres.
- Asistentes de programación en local: el 93,29-% en HumanEval y el soporte de tool calling permiten integrarlo en editores y pipelines de generación de código sin enviar datos a la nube.
- Razonamiento matemático y resolución de problemas: 97,50-% en GSM8K y 75,00-% en MATH-500 lo hacen adecuado para tutores o validadores automáticos de problemas numéricos en despliegue local.
- Agentes con múltiples pasos: el rendimiento en BFCL (87,67-%) habilita flujos de agente con llamadas a herramientas, siempre que la ventana de contexto necesaria se mantenga dentro de los límites declarados.
- Atención en tailandés y chino: el buen rendimiento en ThaiExam (ONET 78,26-%, TGAT 85,71-%, TPAT1 75,41-%) permite aplicaciones de hoy en día en educación o atención al cliente en esos idiomas sin depender de APIs externas.
- Servidores de inferencia con presupuesto de VRAM ajustado: mediante llama.cpp con `-ngl 99 -c 4096 -lzm auto -lm none`, se obtiene decodificación Vulkan de 111,19 tok/s de un solo token, suficiente para asistentes interactivos en entornos de investigación con un solo GPU.

## Benchmarks y rendimiento

Datos reportados en la model card (temp=0,0, seed=42):

| Modelo | Shard activo | 12 GB full-GPU | MMLU-Pro (200) | MATH-500 (100) | ThaiExam (250) | BFCL (300) | IFEval @768/@unlim (541) | HumanEval (164) | GSM8K (200) | ThaiAgent (50) | Micro1255 @768/@unlim |
|---|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4 Q4_K_S | 20,92 GB | No | — | — | 80,00% | 89,33% | 79,48/80,59% | 97,56/91,46% | 97,00% | 96,00% | 87,65/88,13% |
| Base_K256 | 15,28 GB | No | 80,50% | 78,00% | — | 88,67% | 80,41/— | 93,29/86,59% | 97,00% | 100,0% | 87,49/— |
| IQ2_S | 13,39 GB | No | — | — | — | 89,00% | 79,85/— | 95,73/90,24% | 97,00% | 96,00% | 87,49/— |
| Static6P_K184 | 11,76 GB | Sí (9,93 GiB) | 75,50% | 70,00% | 76,40% | 89,00% | 77,63/77,82% | 92,68/88,41% | 96,00% | 98,00% | 86,06/86,14% |
| **AutoMLF-K184** | **11,76 GB** | **Sí (9,93 GiB)** | 73,00% | **75,00%** | **76,40%** | 87,67% | **78,74/78,56%** | **93,29/87,80%** | **97,50%** | 96,00% | **86,45/86,37%** |

La model card indica además paridad McNemar pareada frente a Q4_K_S en los 5 conjuntos oficiales (p=0,1953 @768, p=0,0568 @unlim) sobre 1.255 ítems, y 82,88-% sobre 1.805 ítems sin restricción de ventana.

## Requisitos de hardware

- VRAM: 10.165 MiB (9,93 GiB) de VRAM activa en un solo GPU con el shard 1 (11.758 GB); los datos del PLE Engram (21,76 GB) residen en RAM/disco con 0 MiB de VRAM.
- GPU recomendadas: cualquier GPU con 12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 3080 12 GB) para inferencia full-GPU; también funciona en GPU de servidor (A100, H100) con margen amplio.
- Cabe en consumer GPU: sí, en la gama de 12 GB, con más de 2 GiB de margen para KV cache.
- Opciones de despliegue: llama.cpp (b13385+), Ollama y LM Studio sin plugins; banderas sugeridas: `-ngl 99 -c 4096 -lzm auto -lm none`.
- Throughput: 111,19 tok/s en decodificación de un solo token sobre Vulkan a 4096 de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento micro1255 @unlim | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoMLF-K184 (este) | 35B MoE (184 expertos/capa) | No disponible | 86,37% | Apache 2.0 | GGUF |
| Static6P_K184 | 35B MoE (184 expertos/capa) | No disponible | 86,14% | Apache 2.0 | GGUF |
| Qwen4 IQ2_S | 35B MoE (256 expertos/capa) | No disponible | 87,49% | Apache 2.0 | GGUF |
| Qwen4 Q4_K_S | 35B MoE (256 expertos/capa) | No disponible | 88,13% | Apache 2.0 | GGUF |

Frente a los modelos sin podar (IQ2_S, Q4_K_S) la pérdida de precisión en Micro1255 @unlim es de 1,04 a 1,76 puntos porcentuales, a cambio de reducciones de tamaño de 1,63 GB y 9,16 GB y de poder ejecutarse en 12 GB de VRAM.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a modelos cuantizados y podados; la model card no reporta tasas.
- Sesgos conocidos: no disponible en la información proporcionada.
- MMLU-Pro cae a 73,00-% (200 ítems) frente a 80,50-% del Base_K256 y 75,50-% de Static6P_K184, lo que supone una degradación en conocimiento general.
- Ventana de contexto: no declarada explícitamente; los benchmarks se han ejecutado a 768 tokens y sin límite, pero el rendimiento con contextos largos no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener términos propios; no se detallan.
- El shard de PLE Engram (21,76 GB) exige RAM y soporte de disco considerables, lo que limita el despliegue a entornos con memoria suficiente fuera de GPU.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; se recomienda auditar los scripts y JSON publicados en `benchmarks/` antes de usarlo en producción.
- La poda y el benchmarking proceden de un único autor; no hay validación independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/kim2548TH/Qwen4-35B-A3B-SubMoE-v3-AutoMLF-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo previo: https://huggingface.co/kim2548TH/Qwen4-35B-A3B-SubMoE-T2-GGUF
- Auditorías de benchmarks: https://huggingface.co/kim2548TH/Qwen4-35B-A3B-SubMoE-v3-AutoMLF-GGUF/tree/main/benchmarks
- Máscaras de expertos: https://huggingface.co/kim2548TH/Qwen4-35B-A3B-SubMoE-v3-AutoMLF-GGUF/blob/main/qwen4_automlf_masks.json
