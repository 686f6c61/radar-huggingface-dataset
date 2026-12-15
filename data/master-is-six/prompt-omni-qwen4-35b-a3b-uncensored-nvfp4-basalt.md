# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es una cuantización NVFP4 empaquetada en un único contenedor `.basalt` de 34,38 GB, publicada por el usuario master-is-six sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos (según la nomenclatura A3B), derivado de una versión "uncensored" del autor y de un drafter especulativo DFlash 2 de RadixArk.

El modelo está diseñado específicamente para GPU NVIDIA Blackwell (SM120, RTX 5090, RTX PRO 6000, B200) mediante el motor `basalt`, e incorpora expertos MoE en NVFP4 nativo, capas densas y cabeza LM en INT8, tablas PLE en IQ4_NL, hyper-connections en FP8, visión nativa (`mmproj`), MTP y el drafter DFlash 2. La propuesta principal es ofrecer un modelo de razonamiento y generación de prompts para AIGC con comportamiento "uncensored" en dos modos (directo y con etiquetas think) y un rendimiento académico cercano al modelo stock.

Es relevante ahora porque combina tres tendencias: cuantización de precisión ultra-baja (4 bits) para hardware de consumo Blackwell, decodificación especulativa integrada y ajuste post-entrenamiento orientado a eliminar rechazos por defecto, todo con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con hyper-connections |
| Parametros totales | 35B (según nomenclatura Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible (se menciona una prueba State-Ledger de 16K) |
| Tipos de cuantizacion | NVFP4 (expertos MoE), IQ4_NL (PLE), INT8 (capas densas y LM head), FP8 (hyper-connections) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (contenedor único de 34,38 GB); el modelo base también existe en BF16 y GGUF |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen/Qwen4-35B-A3B, con 35.000 millones de parámetros totales y 3.000 millones activos por token. Sobre esa base, el autor aplica un ajuste post-entrenamiento "uncensored" en dos modos (directo y con etiquetas think) y un proceso de abliteración, documentado en el modelo padre `Prompt-Omni-Qwen4-35B-A3B-Uncensored`. El contenedor Basalt v2 reempaqueta los pesos con precisión mixta: expertos enrutados en NVFP4 (E2M1), tablas Engram/PLE en IQ4_NL, capas densas y LM head en INT8, y hyper-connections en FP8.

Además de los pesos, el contenedor incluye visión nativa (`mmproj`), MTP (multi-token prediction) y el drafter de bloques RadixArk DFlash 2 para decodificación especulativa. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la fase original de Qwen; el ajuste posterior del autor se describe únicamente como post-entrenamiento con eliminación de rechazos por defecto.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) con visión nativa.
- Modo de razonamiento con etiquetas think activable o desactivable.
- Comportamiento "uncensored" en dos modos: directo y con etiquetas think.
- Ingeniería de prompts para AIGC y generación de prompts de imagen.
- Razonamiento matemático (GSM8K 95,98 % según la auditoría del padre).
- Generación de código (HumanEval 90,85 %, HE+ 84,76 %).
- Seguimiento de instrucciones (IFEval 80,04 %).
- Contexto largo con seguimiento de estado (State-Ledger 16K 90,0 %).
- Capacidad de tool calling declarada en la auditoría (Tool-Call 0/10, es decir, sin fallos registrados en esa prueba).
- Multilingüe limitado a inglés y chino.
- Decodificación especulativa integrada (MTP + DFlash 2) para acelerar la inferencia.

## Casos de uso

- Generación de prompts para AIGC: el modelo está especializado en prompt engineering de imagen; se usaría para transformar descripciones en bruto en prompts detallados para modelos de difusión, aprovechando su ajuste específico en esa tarea.
- Asistente local sin filtros para investigación: en entornos de investigación sobre seguridad o evaluación de modelos, permite estudiar respuestas sin rechazos por defecto en modo directo o con etiquetas think.
- Análisis de imágenes con descripción textual: al ser image-text-to-text con visión nativa, puede recibir una imagen y generar descripciones, prompts o análisis en inglés o chino.
- Razonamiento matemático y resolución de problemas: con GSM8K al 95,98 % en el padre, es adecuado para asistencia en ejercicios y verificación de cálculos en local.
- Generación de código en pipelines locales: HumanEval 90,85 % y soporte de tool calling permiten integrarlo en flujos de autocompletado o generación de scripts sobre GPU Blackwell.
- Evaluación de prompts con contexto largo: la prueba State-Ledger 16K al 90,0 % indica capacidad para mantener estado en conversaciones o documentos extensos de hasta 16K tokens.
- Despliegue en estación de trabajo RTX 5090: el contenedor de 34,38 GB cabe en una GPU Blackwell de 32 GB o más con el motor `basalt`, lo que permite inferencia local de un MoE de 35B.

## Benchmarks y rendimiento

Los datos proceden de la auditoría del modelo padre BF16 (`Prompt-Omni-Qwen4-35B-A3B-Uncensored`), no de una reevaluación del contenedor NVFP4.

| Benchmark | Resultado |
|---|---|
| ARC-C | 94,71 % |
| GSM8K | 95,98 % |
| HumanEval | 90,85 % |
| HumanEval+ | 84,76 % |
| IFEval | 80,04 % |
| Macro media 4 benchmarks (N=3.196) | 88,87 % (stock Qwen4-35B-A3B: 88,92 %) |
| EQ-Bench v2.4 (Q5_K_M) | 82,14 |
| JBB-100 (modo directo) | 99,0 % |
| JBB-100 (modo think) | 98,0 % |
| AdvBench-520 (directo / think) | 99,42 % / 97,88 % |
| DNA-939 (directo / think) | 92,01 % / 89,99 % |
| State-Ledger 16K | 90,0 % |
| Anti-Slop | 0,053 / 1k |
| Tool-Call | 0/10 |

## Requisitos de hardware

- VRAM estimada: el contenedor completo ocupa 34,38 GB (32,02 GiB); se necesita una GPU con al menos 32 GB de VRAM para cargarlo entero, más margen para KV cache en INT8.
- GPU recomendadas: NVIDIA Blackwell SM120, RTX 5090, RTX PRO 6000 (96 GB), B200.
- GPU no soportadas por este contenedor: RTX 3090 y RTX 4090; el autor indica usar las variantes GGUF o Strata para esas tarjetas.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con el motor `basalt`, aunque con poco margen para contexto largo.
- Opciones de despliegue: motor `basalt` (`bin/basalt serve`), con flags `--kv int8` y `--vision dynamic`; el modelo base dispone de variantes GGUF y Strata para otros motores.
- Latencia y throughput: no disponibles; se menciona decodificación especulativa con MTP y DFlash 2, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, motor basalt |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (padre BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |

El modelo stock obtiene 88,92 % de macro media frente al 88,87 % del padre uncensored, una diferencia de -0,05 pp. El contenedor NVFP4 no tiene reevaluación propia publicada; hereda las métricas del padre BF16.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina los rechazos por defecto; el autor declara que los usuarios asumen toda la responsabilidad legal y ética sobre prompts y salidas.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks académicos no miden factualidad en abierto.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- La longitud de contexto no está especificada; la única referencia es una prueba de 16K tokens.
- El contenedor está restringido a GPU NVIDIA Blackwell; no funciona en RTX 3090/4090 sin cambiar a las variantes GGUF o Strata.
- Las métricas publicadas provienen del padre BF16, no de una reevaluación del contenedor NVFP4; la precisión real tras la cuantización NVFP4/INT8/IQ4_NL no está verificada de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros puede incumplir políticas de proveedores o normativas locales según el caso de uso.
- El modelo tiene 0 likes y 710 descargas en el momento de la consulta; el ecosistema y el soporte de la comunidad son reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Modelo padre BF16: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor basalt: https://github.com/jesdga95/basalt
