# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw es una cuantización GGUF nativa en formato FITQ-128 a 5,1 bits por peso (bpw) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. Se trata de una arquitectura MoE (mezcla de expertos) de tipo qwen4exp con 40 capas, dimensión oculta de 2048 y 256 expertos enrutados de los cuales se activan 8 más 1 experto compartido, con una dimensión de feed-forward de 512. El repositorio ocupa 36,1 GB y los metadatos del Hub indican 56.376.690.560 parámetros en los pesos.

La relevancia de esta ficha reside en su enfoque específico para hardware Volta (Tesla V100), mediante el motor de inferencia VoltaXceed, y en una adaptación al coreano (KO-LoRA con factor m=0,15) que reduce la fuga de tokens de otros idiomas. Incluye además el borrador MTP oficial del 7 de diciembre de 2026 para decodificación especulativa embebida, lo que permite acelerar la generación sin GPUs adicionales.

Se distribuye bajo licencia Apache 2.0 e incorpora cuantizaciones mixtas: tensores FITQ_T5 en las proyecciones de los expertos, Q8_0 en las proyecciones densas y BF16 en los routers. La receta es «calibration-free» (sin imatrix), lo que simplifica la reproducibilidad de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4exp), 40 capas, H=2048, 256 expertos enrutados / 8 activos + 1 compartido, d.ff=512 |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub); el nombre comercial indica 35B-A3B (aproximadamente 35B totales, 3B activos) |
| Parámetros activos | no disponible con cifra exacta (etiquetado A3B sugiere ~3B activos) |
| Longitud de contexto | no disponible (el vocabulario de borrador MTP se etiqueta como 64K, no la ventana de contexto) |
| Tipos de cuantización | FITQ_T5 (expertos gate/up/down), Q8_0 (proyecciones densas), BF16 (routers), IQ4_NL (shard PLE en RAM), Q8_0 + IQ4_NL en capa MTP |
| Idiomas soportados | coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos nativos FITQ_T2..FITQ_T5, IDs 58..63) |
| Tamaño del repositorio | 36,1 GB |
| Ratio de cuantización | 5,1 bpw |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura MoE de 40 capas con 256 expertos enrutados, 8 activos por token y un experto compartido adicional, con dimensión oculta de 2048 y dimensión de feed-forward de 512. Esta cuantización no reentrena el modelo desde cero: aplica una receta de cuantización FITQ-128 sin calibración (zero-imatrix) sobre el checkpoint oficial. Los expertos se cuantizan con FITQ_T5, las proyecciones densas con Q8_0 y los routers se mantienen en BF16 (SQNR 27,95/27,95 dB).

La adaptación lingüística al coreano se implementa mediante una LoRA embebida (KO-LoRA con multiplicador m=0,15) en las proyecciones densas Q8_0, que según la model card reduce la probabilidad de fuga de tokens foráneos no protegidos en un factor de 87,7 (de 1,9206% a 0,0219%). Se incluye el borrador MTP oficial actualizado el 7 de diciembre de 2026 (capa blk.40, con Q8_0 denso e IQ4_NL en expertos) para decodificación especulativa, junto con un vocabulario de borrador de 64K que preserva el hangul (archivo `qwen4_ko_vocab64k_ids.txt`). Opcionalmente se puede emparejar con un borrador auxiliar «4+1» (Qwen4-35B-A3B-KO-DMTP-v3, 770 MiB) en una segunda V100.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento y generación de código (el modelo base es un LLM generalista de texto).
- Decodificación especulativa mediante MTP embebido (capa blk.40 del 7 de diciembre) y borrador auxiliar opcional.
- Soporte de modo de razonamiento con etiquetas think (según la naturaleza del modelo base, no confirmado explícitamente en la model card).
- Salidas estructuradas JSON y GBNF (según la model card, las peticiones JSON/GBNF se procesan sin alteración).
- Protección lingüística mediante `--lang-guard auto` en VoltaXceed: en pruebas sobre `komix15` se observaron 0/15 fugas CJK, mientras las peticiones en chino y japonés pasan intactas.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Ejecución nativa en GPUs NVIDIA de arquitecturas Volta, Turing, Ampere, Ada y Blackwell mediante el ecosistema Xceed/CUDAXceed.

## Casos de uso

- Atención al cliente en coreano: el modelo gestiona conversaciones multi-turno con baja fuga a otros idiomas gracias a la KO-LoRA, adecuado para despliegue con latencia baja en una sola V100-32GB.
- Despliegue en infraestructura Volta existente: permite reutilizar flotas de Tesla V100 (16GB o 32GB) con el motor VoltaXceed, cuantización de 5,1 bpw y shard PLE en RAM.
- Generación de salidas estructuradas: soporta JSON y GBNF, útil en pipelines que requieren respuestas con esquema fijo (extracción de datos, llamadas a APIs).
- Traducción y asistencia bilingüe coreano-inglés/chino: el modelo está adaptado al coreano y mantiene capacidades multilingües del base.
- Prototipado de agentes con decodificación especulativa: el MTP embebido acelera la generación autoregresiva sin requerir GPU adicional.
- Evaluación de cuantizaciones de baja distorsión: la model card reporta KL respecto a la variante Q8_0, útil para investigadores que comparan esquemas de cuantización en modelos MoE.

## Benchmarks y rendimiento

Los únicos datos cuantitativos disponibles en la model card son la comparación de fidelidad de la cuantización frente a la variante KO-Q8_0, no benchmarks de tareas.

| Métrica | Valor |
|---|---|
| Conjunto de evaluación | 27 prompts (`bench12 + komix15`), 4.946 posiciones |
| KL media (95% CI bootstrap) | 0,04593 [0,0365, 0,0568] |
| KL mediana | 0,00822 |
| KL percentil 95 | 0,18318 |
| Coincidencia de argmax | 92,82% (4.591/4.946) |
| SQNR de routers BF16 | 27,95 / 27,95 dB |
| Fuga de tokens foráneos (KO-LoRA m=0,15) | 1,9206% → 0,0219% (factor 87,7×) |
| Fugas CJK con `--lang-guard auto` en komix15 | 0/15 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM recomendada: 24,54 GB de núcleo en GPU más 11,52 GB de shard PLE residiendo en RAM host; escenarios sugeridos: 1× V100-32GB, 2× V100-16GB o 4× V100-16GB (0 misses).
- GPU objetivo principal: Tesla V100 / Titan V (sm_70) mediante VoltaXceed; soporte compatible en Turing, Ampere, Ada y Blackwell con los forks correspondientes.
- En GPU de consumo: no está confirmado que quepa en tarjetas consumer por el tamaño de núcleo GPU requerido (24,54 GB); tampoco se detalla compatibilidad con RTX 4090 u otras.
- Motores de despliegue: VoltaXceed (requerido para los tipos de tensor FITQ_T2..FITQ_T5) y el hub CUDAXceed; la model card remite a la variante Q8_0 de karwin7664 para uso con llama.cpp estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw | 56,38 B totales / A3B | no disponible | GGUF FITQ-128 | Apache 2.0 | V100 (24,54 GB + 11,52 GB RAM) |
| VX-Qwen4-35B-A3B-KO-Q8_0 (karwin7664) | mismo base | no disponible | GGUF 8-bit estándar | no disponible | llama.cpp compatible |
| Qwen4-35B-A3B-KO-DMTP-v3 (karwin7664) | borrador auxiliar 770 MiB | no aplica | GGUF | no disponible | V100 auxiliar |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | safetensors (presumible) | no disponible | GPUs de mayor VRAM |

No hay datos públicos de benchmarks de tareas que permitan comparar el rendimiento frente a otras cuantizaciones o al modelo base.

## Limitaciones y advertencias

- Requiere el motor VoltaXceed (PR #7 / PR #8+) para interpretar los tipos de tensor FITQ_T2..FITQ_T5; no es ejecutable en llama.cpp estándar sin reempaquetado.
- La ventana de contexto del modelo no se indica en la ficha; no debe asumirse un valor concreto.
- La adaptación al coreano (KO-LoRA) y el lang-guard están orientados a mitigar fugas de idioma; el comportamiento con prompts mixtos o inesperados puede variar.
- Riesgo de alucinación propio de modelos LLM conversacionales; no se han publicado evaluaciones de fiabilidad factual.
- La cuantización a 5,1 bpw introduce distorsión (KL media 0,04593 frente a Q8_0), acumulable en tareas sensibles a precisión.
- Uso comercial permitido por Apache 2.0, pero conviene revisar la licencia del modelo base y de los componentes del ecosistema Xceed.
- El ecosistema Xceed y los forks de motores son proyectos de un único autor; su mantenimiento y soporte pueden ser limitados.
- El shard PLE depende de 11,52 GB de RAM host; su ausencia o insuficiencia degrada el rendimiento o impide la carga.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador auxiliar: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Variante Q8_0 para llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Configurador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
