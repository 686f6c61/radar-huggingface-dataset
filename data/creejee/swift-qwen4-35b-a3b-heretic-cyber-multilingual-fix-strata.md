# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B Heretic Cyber Multilingual-Fix Strata es un paquete de pesos en formato Strata (versión 3) para el motor Strata `0.2.35+` (engine `0.1.85`), publicado por el usuario CreeJee a partir de una fusión de ocho modelos derivados de la familia Qwen4-35B-A3B. Combina un tronco MoE de razonamiento conciso con reducción direccional de rechazos ("heretic"/abliterated), dos ajustes finos de ciberseguridad (ofensivo y defensivo) y correcciones de fuga multilingüe. El resultado es un modelo de 35B de parámetros totales con 3B activos por token que acepta entradas de texto e imagen.

El paquete destaca por su combinación de tres capas técnicas: la recurrencia linear attention del tronco Swift-Qwen4 con las 150 módulos `linear_attn` congelados (Frozen-GDN), la proyección ortogonal en FP64 de subespacios duales que fusiona los ajustes de ciberseguridad de Cyber-Frost y rezraf Cyber v3, y la cuantización QAT en `S8_K` con transformada FWHT-128 (fidelidad mínima reportada de 0,9999821). Se distribuye en tres niveles de cuantización (Compact-v3, Balanced-v3 y Ultra) junto con pesos de embeddings (`PLE-Q4.gguf`, `PLE-Q8_0.gguf`), módulos de visión, `MTP` e imágenes `dflash2/*.pack`.

Es relevante ahora porque ofrece, bajo licencia Apache 2.0, un modelo multimodal de contexto declarado de 1M tokens orientado a ingeniería de seguridad (red-team, blue-team, AppSec, reglas YARA) con trazas de razonamiento concisas y soporte multilingüe, empaquetado para un motor que funciona en CUDA 12/13, HIP, SYCL de Intel Arc y Metal de Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con módulos de recurrencia linear attention (GDN congelado en 150 módulos `linear_attn` + 40 QSA) y rama visual; razonamiento conciso con etiquetas think |
| Parámetros totales | 20.480.395.008 según metadatos del Hub (nomenclatura comercial: 35B) |
| Parámetros activos | 3B (sufijo A3B; solo MoE) |
| Longitud de contexto | 1M tokens declarado en la model card (recurrencia "zero-loop") |
| Tipos de cuantización | QAT `S8_K` con FWHT-128; tres niveles Strata v3 (Compact-v3, Balanced-v3, Ultra); `PLE-Q4.gguf` y `PLE-Q8_0.gguf`; importación directa de GGUF de 2 shards |
| Idiomas soportados | No disponibles como lista oficial; la tarjeta cita correcciones multilingües (`Multilingual-Fix v3.2`, `langleak-fix`) y menciona coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes `.strata` v3 nativos, GGUF (2 shards + PLE), `dflash2/*.pack`, `MTP` (1207), `Vision`, `tokenizer/*`, `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El modelo es una fusión iterativa (relación `merge`) sobre `ukisai/Swift-Qwen4-35B-A3B`, que aporta el tronco de razonamiento conciso y los módulos recurrentes `linear_attn` (150 módulos, de los cuales 134 permanecen intactos y 16 son `out_proj` de Heretic+Baguvics) más 40 QSA. Sobre ese tronco se aplican, en una pasada FP32, las correcciones `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`, una eliminación direccional de rechazos con 44 escritores BF16 2D en las capas 18 a 39 procedente de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, y dos ajustes de ciberseguridad: `Blackfrost-AI/Cyber-Frost-35B` y `rezraf/Qwen4-35B-A3B-Cyber@v3` (r=32, alpha=32, escala 0,80, entrenado con datos de programación/uso de herramientas y Dr. GRPO). La fusión de los dos subespacios de ciberseguridad se realiza mediante proyección ortogonal en FP64, con residuo ortogonal máximo declarado de 1,53e-16 y coseno medio entre Cyber-Frost y rezraf v3 de 0,006322.

La cuantización se lleva a cabo de forma consciente del entrenamiento: 160 tensores `S8_K` en una sola pasada desde BF16 con transformada FWHT-128, con fidelidad mínima reportada de 0,9999821 y media de 0,9999829. Se incluyen además artefactos de decodificación especulativa (`dflash2/*.pack`) y un módulo `MTP` de 1207 parámetros canónicos. El paquete también incorpora pesos de visión y un módulo de bucle ("Loop"), y puede ejecutarse de dos formas: convirtiendo los paquetes `.strata` v3 a GGUF mediante el flujo `qwen4_strata_to_gguf.py` + `iq_pack.py --compat-bf16` + `qwen4_strata_pack_fix.py --q4s --strata`, o importando directamente el repositorio GGUF hermano de 2 shards en Strata `0.2.35+`.

## Capacidades

- Generación de texto y razonamiento con trazas concisas (etiquetas think) y modo de razonamiento multi-paso.
- Capacidades multimodales de imagen a texto (`image-text-to-text`, rama `Vision`).
- Programación y uso de herramientas: los ajustes de ciberseguridad se entrenaron con datos de programación y tool-use (rezraf v3: Fable-5 Coding/Tool-Use).
- Conocimiento y asistencia en ciberseguridad: red-team, blue-team, purple-team, AppSec y redacción de reglas YARA.
- Multilingüismo, con correcciones específicas de fuga de idioma (`langleak-fix`, `Multilingual-Fix`) y soporte mencionado para coreano.
- Decodificación especulativa mediante `dflash2` y predicción multi-token (`MTP`).
- Política de rechazo reducida ("abliterated"/"heretic"), orientada a experimentación local controlada.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio: el modelo puede revisar fragmentos de código y describir vectores de ataque y mitigaciones, aprovechando el ajuste rezraf Cyber v3 y el contexto de 1M tokens para cargar repositorios completos.
- Redacción de reglas de detección YARA y firmas de blue-team: el ajuste heredado de Cyber-Frost y SecOps permite generar reglas a partir de tráfico o muestras descritas en texto, con trazas de razonamiento concisas para auditar la decisión.
- Asistente de AppSec en revisión de código: con soporte de tool calling puede integrarse en un pipeline que consulte el repositorio y devuelva hallazgos priorizados.
- Ejercicios de CTF y purple-team: el modo sin censura permite explorar técnicas ofensivas en entornos controlados, con el contexto largo para mantener el estado de una cadena de explotación.
- Automatización de triaje de logs de seguridad: el modelo puede resumir y clasificar eventos en lotes largos, gracias a la ventana de 1M tokens y al modo `Loop`.
- Procesamiento de documentación técnica con imágenes: al aceptar entradas de imagen puede extraer información de diagramas de red, capturas de paneles o esquemas de arquitectura y convertirlos en texto estructurado.
- Evaluación de fusión y cuantización para investigadores: los tres niveles de cuantización (Compact-v3, Balanced-v3, Ultra) permiten medir el impacto de `S8_K`/FWHT-128 frente al BF16 de origen en tareas de seguridad.
- Despliegue multilingüe de asistentes técnicos: las correcciones de fuga de idioma y el soporte de coreano lo hacen adecuado para equipos con documentación mixta en inglés, coreano y otros idiomas.

## Benchmarks y rendimiento

Los únicos resultados numéricos publicados en la información disponible corresponden al modelo upstream `rezraf/Qwen4-35B-A3B-Cyber@v3`, no a esta fusión:

| Benchmark | rezraf Cyber v3 (Q4) | rezraf Cyber v3 (BF16) |
|---|---|---|
| SecBench EN | 83,0 % | 78,0 % |
| Rook-SecOps | 96,1 % | no disponible |
| SecLog-Bench | 36,1 % | no disponible |
| Bucles detectados | 0 | no disponible |

No se han publicado resultados de benchmarks propios (MMLU, HumanEval, GSM8K u otros) para este paquete en la información disponible. Las métricas de fidelidad de cuantización reportadas son `s8_k_fwht128_176_min = 0,9999821` y media `0,9999829`, y la métrica de ortogonalidad de la fusión `max_orth_res = 1,53e-16`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el repositorio ocupa 103,6 GB e incluye tres niveles de cuantización más pesos PLE (`PLE-Q4.gguf` 10,73 GiB y `PLE-Q8_0.gguf` 20,27 GiB); cada nivel cuantizado se carga de forma independiente.
- GPU recomendadas: el motor Strata soporta NVIDIA CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal (con diseño Metal en `pack_fix`).
- GPU de consumo: no se especifica una recomendación concreta; el flujo GGUF de 2 shards y las variantes Unsloth UD permiten despliegues en GPU de consumo, aunque no se detalla VRAM mínima.
- Opciones de despliegue: motor Strata `0.2.35+` (vía principal), conversión a GGUF con `qwen4_strata_to_gguf.py`, `iq_pack.py`, `qwen4_strata_pack_fix.py`, `qwen4_mtp_strata_rt.py` y `qwen4_vision_strata_to_gguf.py`; repositorios GGUF hermanos para `llama.cpp`/Ollama mediante importación de 2 shards.
- Latencia y throughput: no disponibles. La tarjeta menciona decodificación especulativa `dflash2` y `MTP`, que reducen la latencia de generación, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B Heretic Cyber Multilingual-Fix Strata (este) | 20,48B totales / 3B activos | 1M (declarado) | MoE multimodal, seguridad + heretic | Apache 2.0 | Hub, formato Strata y GGUF |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B clase MoE | no disponible | Razonamiento conciso, base del tronco | no disponible | Hub |
| `rezraf/Qwen4-35B-A3B-Cyber@v3` | 35B clase MoE | no disponible | Ciberseguridad (programación/tool-use) | no disponible | Hub; SecBench EN 83 % Q4 |
| `Blackfrost-AI/Cyber-Frost-35B` | 35B clase MoE | no disponible | Ciberseguridad ofensiva/defensiva | no disponible | Hub |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` | 35B clase MoE | no disponible | Reducción de rechazos | no disponible | Hub |

Los modelos comparables pertenecen todos a la misma familia Qwen4-35B-A3B y comparten tronco, por lo que las diferencias principales son el enfoque de ajuste (seguridad, heretic, multilingüe) y el empaquetado para el motor Strata.

## Limitaciones y advertencias

- La model card declara explícitamente que el modelo se distribuye "AS IS" bajo Apache 2.0, sin garantías, y que el usuario asume toda la responsabilidad sobre las salidas; está destinado solo a ingeniería de seguridad autorizada, análisis de vulnerabilidades, reglas de blue-team y laboratorios controlados.
- Los ajustes "heretic"/"abliterated" reducen deliberadamente los rechazos, lo que aumenta el riesgo de generar contenido dañino o instrucciones ofensivas fuera de un contexto autorizado.
- Los benchmarks de seguridad citados corresponden al modelo upstream, no a esta fusión; no hay evaluación independiente publicada del paquete combinado.
- No se documenta la composición exacta del conjunto de entrenamiento (número de tokens, proporción de datos por idioma), lo que dificulta evaluar sesgos.
- La lista oficial de idiomas no está disponible; las correcciones multilingües son heurísticas de fusión y no una garantía de calidad en todos los idiomas.
- El contexto de 1M tokens se declara sobre la arquitectura recurrente GDN, pero no hay mediciones publicadas de degradación a longitudes extremas.
- La cuantización `S8_K` con FWHT-128 introduce una pérdida muy pequeña según las métricas del autor, pero puede afectar a tareas sensibles a precisión no evaluadas.
- El despliegue requiere el motor Strata `0.2.35+` (o el flujo de conversión a GGUF); no es un modelo de carga directa en transformers estándar.
- El tamaño del repositorio (103,6 GB) exige espacio en disco y planificación de descarga de los niveles de cuantización de forma selectiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata
- Repositorio GGUF hermano (importación directa de 2 shards): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Versión unificada para Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- GGUF GSQ/RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Strata estándar: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Modelo base del tronco: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Reducción de rechazos: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Ajuste Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Ajuste rezraf Cyber v3: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Tronco Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Módulo Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
