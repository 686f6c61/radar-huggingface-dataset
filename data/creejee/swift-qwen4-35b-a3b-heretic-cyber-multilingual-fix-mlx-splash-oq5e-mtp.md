# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen

Este checkpoint es un merge multi-fuente sobre la familia Qwen4-35B-A3B en formato MLX para Apple Silicon, publicado por el usuario CreeJee el 19 de diciembre de 2026. Combina la rama base de razonamiento conciso de ukisai con técnicas de reducción de rechazo (etiquetado como "heretic" y "abliterated"), dos ajustes orientados a ciberseguridad ofensiva y defensiva (Cyber-Frost y rezraf Cyber v3), correcciones multilingües anti-fuga para coreano y chino, y una cuantización de 5 bits de los expertos enrutados de recuadro `oQ5e-mtp`.

El modelo se enmarca en la categoría de modelos desaconsejados o "sin censura", destinados a investigación autorizada en seguridad, análisis de vulnerabilidades, generación de reglas YARA y laboratorios de CTF. Su relevancia reside en la arquitectura híbrida de capas recurrentes Gated DeltaNet y atención QSA, las 30 capas recurrentes "congeladas" durante las ediciones de ciberseguridad y una ventana de contexto declarada de 1M de tokens sin bucles.

El repositorio ocupa 42,0 GB en disco, con un checkpoint completo declarado de aproximadamente 39,1 GiB y un conjunto residente de aproximadamente 24,7 GiB con descarga de n-gramas a SSD, diseñado para máquinas Apple Silicon de entre 36 y 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (Qwen4 MoE) con capas Gated DeltaNet recurrentes y atención QSA; pipeline image-text-to-text (multimodal) |
| Parametros totales | 35B (según el identificador del modelo; no verificado) |
| Parametros activos | 3B (según el identificador del modelo; no verificado) |
| Longitud de contexto | 1M de tokens (declarado por el autor) |
| Tipos de cuantizacion | MLX 5-bit de expertos enrutados (group_size=64, affine, cos≈0,9989–0,9990), PLE a 5 bits sin pérdida (gs=32), visión en BF16, MTP a 8 bits, QSA/GDN/lm_head a 8 bits (gs=64), shared_expert a 8 bits (gs=128) |
| Idiomas soportados | Multilingüe con correcciones específicas para coreano y CJK ("Han content leak 0"); lista oficial de idiomas no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (10 shards), ~39,1 GiB en disco |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen4 MoE híbrida: combina 30 capas recurrentes Gated DeltaNet (`150` módulos `linear_attn`) con módulos de atención QSA y expertos compartidos, más expertos MoE enrutados. Sobre la rama base de razonamiento conciso de ukisai se aplicaron proyecciones ortogonales en FP64 de doble subespacio (residuo máximo `1,53e-16`) para fusionar sin interferencias cinco adaptaciones: la eliminación de rechazo de OS-Software Heretic (44 matrices de escritura en capas 18 a 39, protección de las 6 direcciones SVD principales mediante `(I - Q Q^T)`), los ajustes de ciberseguridad de Blackfrost Cyber-Frost (escala 0,35 en QSA y 0,25 en shared_expert) y de rezraf Cyber v3 (escala 0,80, con GRPO "zero-loop"), y las correcciones multilingües de Baguvics y LPFchan v3.2 (escala 1,0 en atención y 0,80 en lm_head).

La innovación técnica destacable es la congelación total de las capas recurrentes durante las ediciones de ciberseguridad: 150 módulos recurrentes quedan intactos (134 sin tocar y 16 provenientes del ajuste Heretic) para preservar la recurrencia de contexto largo sin bucles. Los expertos enrutados BF16 originales se cuantizaron directamente a 5 bits sin recuantización posterior. El entrenamiento de los ajustes de ciberseguridad incluye GRPO con datos de Fable-5 Coding/Tool-Use y Dr. GRPO, según los metadatos del autor. No se dispone de datos sobre número de tokens de entrenamiento ni composición del dataset de la rama base.

## Capacidades

- Generación de texto y razonamiento conciso en modo "thinking" (etiquetas think con trazas más cortas que la rama base).
- Generación de código y soporte de tool calling / function calling (derivado del ajuste Fable-5 Coding/Tool-Use de rezraf).
- Razonamiento de múltiples pasos y uso en agentes, con ventana de contexto declarada de 1M de tokens.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, torre de visión en BF16).
- Dominio de ciberseguridad: red team (reversing, bug hunting), blue team (reglas de detección, análisis de logs), AppSec y generación de reglas YARA.
- Reducción de rechazos ("uncensored" / "abliterated") para investigación sin filtros.
- Multilingüe con mitigación de fuga de contenido en coreano y CJK.
- Decodificación especulativa MTP (multi-token prediction) a 8 bits y soporte de "dflash2" según etiquetas.

## Casos de uso

- Investigación autorizada en ciberseguridad ofensiva: el modelo integra los ajustes Cyber-Frost y rezraf Cyber para análisis de vulnerabilidades, reversing y bug hunting en laboratorios aislados, donde la ausencia de filtros es funcionalmente necesaria.
- Generación de reglas YARA y firmas de detección: los ajustes de blue team permiten redactar reglas de detección y analizar eventos de seguridad en pipelines de AppSec, con soporte de tool calling para integrarse en herramientas de análisis.
- Auditoría de aplicaciones (AppSec): revisión de código y configuración con contexto de hasta 1M de tokens, adecuado para repositorios grandes o logs extensos en una sola pasada.
- Agentes de automatización en entornos locales de Apple Silicon: la cuantización 5-bit y el checkpoint de ~24,7 GiB residente permiten ejecutar un MoE de 35B con 3B activos en Macs de 36–48 GB sin dependencia de la nube.
- Análisis multimodal de capturas y diagramas técnicos: la torre de visión BF16 permite procesar documentación técnica, diagramas de red o capturas de error en tareas de diagnóstico.
- Procesamiento multilingüe de documentos CJK/coreano: las correcciones anti-fuga de Baguvics y LPFchan evitan la mezcla de caracteres Han, útil en pipelines de traducción o extracción de información en esos idiomas.
- Laboratorios CTF y formación en seguridad: el modo de razonamiento conciso con etiquetas think reduce costes de tokens en sesiones interactivas de resolución de retos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de este checkpoint MLX en la información disponible. Los únicos datos numéricos incluidos en la model card pertenecen al ajuste ascendente `rezraf/Qwen4-35B-A3B-Cyber` v3:

| Benchmark | rezraf Cyber v3 (Q4) | rezraf Cyber v3 (BF16) |
|---|---|---|
| SecBench EN | 83,0 % | 78,0 % |
| Rook-SecOps | no disponible | 96,1 % |
| SecLog-Bench | no disponible | 36,1 % |

Otros valores citados por el autor: similitud coseno de re-cuantización de expertos ≈0,9989–0,9990; similitud coseno media entre Cyber-Frost y rezraf v3 de 0,006322; residuo ortogonal máximo de 1,53e-16; "0 bucles" en GRPO. No hay comparativa directa con modelos como Qwen3-30B-A3B o variantes aquí.

## Requisitos de hardware

- Apple Silicon exclusivamente: el formato es MLX (safetensors), no compatible con CUDA sin conversión.
- Checkpoint completo: ~39,1 GiB en disco (10 shards, repositorio de 42,0 GB).
- Memoria residente: ~24,7 GiB con descarga de n-gramas a SSD; el autor recomienda máquinas Apple Silicon de 36–48 GB de memoria unificada.
- No cabe en GPUs de consumo NVIDIA con menos de 24 GB EN FORMATO MLX (no aplica); para uso en GPU NVIDIA sería necesario convertirlo a GGUF y recurrir a cuantizaciones de 4 bits no disponibles en este repositorio.
- Despliegue: framework MLX (Apple). El autor mantiene hubs alternativos en GGUF (Unsloth UD, GSQ-RCO), Strata y Basalt para otros entornos, enlazados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CreeJee Heretic-Cyber oQ5e-mtp) | 35B MoE / 3B activos | 1M (declarado) | Ciberseguridad dual + sin censura + multimodal, MLX 5-bit | Apache-2.0 | Hugging Face (formato MLX) |
| ukisai/Swift-Qwen4-35B-A3B | 35B MoE / 3B activos | 1M (rama base) | Razonamiento conciso, sin ediciones de ciberseguridad | Apache-2.0 (hereda) | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B MoE / 3B activos | 1M (rama base) | Reducción de rechazos ("heretic") sin ajustes de ciberseguridad | no disponible en la información dada | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | 35B MoE / 3B activos | no disponible | Ciberseguridad con GRPO (SecBench EN 83,0 % Q4) | no disponible en la información dada | Hugging Face |

La diferencia principal frente a sus ascendentes es la fusión ortogonal de las cinco ramas y la congelación de las 150 capas recurrentes, que este checkpoint preserva frente a las ediciones de ciberseguridad.

## Limitaciones y advertencias

- Modelo sin filtros de seguridad: la reducción de rechazos puede producir contenido sensible; el autor advierte explícitamente de no exponerlo a usuarios finales no confiables.
- Riesgo de alucinación: los benchmarks de dominio (SecLog-Bench 36,1 % en el ascendente rezraf) indican precisión moderada en análisis de logs de seguridad; no apto como única fuente en tareas críticas sin verificación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las condiciones de los ajustes ascendentes (rezraf, Blackfrost, OS-Software) no están detalladas en la información disponible y podrían imponer requisitos adicionales.
- Contexto declarado de 1M de tokens no verificado mediante benchmarks propios; el rendimiento en ventanas largas depende de la recurrencia GDN congelada.
- Solo MLX: no hay pesos GGUF ni safetensors en formato estándar en este repositorio, lo que limita su despliegue a Apple Silicon o exige conversión.
- Idiomas soportados no listados oficialmente; la corrección anti-fuga cubre coreano y CJK, pero el rendimiento en otros idiomas no está documentado.
- Tamaño de parámetros (35B/3B) no verificado: el autor advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos de él; el repositorio de 42,0 GB es la única referencia.
- El checkpoint incluye técnicas de "abliteration" con impacto potencial en coherencia y alineación general, no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Rama Multilingual-Fix MLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Hub unificado Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Versiones GGUF (Heretic-Cyber): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Versiones GGUF (Multilingual-Fix Unsloth UD): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Versiones GGUF (Multilingual-Fix GSQ-RCO): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Versiones GGUF (Heretic): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Variantes Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variantes Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Modelo base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Ajuste sin censura: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Ajuste ciberseguridad (red team): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Ajuste ciberseguridad (GRPO): https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Ajuste multilingüe: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Ajuste multilingüe LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
