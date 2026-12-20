# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata es un modelo derivado por fusión (merge) de múltiples variantes de la familia Qwen4-35B-A3B, publicado por el usuario CreeJee en Hugging Face bajo licencia Apache 2.0. Combina el tronco de razonamiento conciso de UkisAI Swift con ajustes de eliminación de rechazos (Heretic), fine-tunes de ciberseguridad ofensiva y defensiva (Cyber-Frost y rezraf Cyber v3) y correcciones multilingües (langleak-fix y Multilingual-Fix v3.2), todo ello mediante proyección ortogonal en FP64 y congelación selectiva de los módulos recurrentes Gated DeltaNet.

El modelo emplea una arquitectura MoE (Mixture of Experts) con atención híbrida: 150 módulos `linear_attn` recurrentes congelados al 100 % frente a las ediciones de ciberseguridad, 40 módulos QSA y expertos compartidos, lo que permite mantener recurrencia de contexto largo (hasta 1M de tokens según la model card) sin bucles. El pipeline declarado es `image-text-to-text`, por lo que incorpora capacidades de visión además de generación de texto.

Su relevancia actual radica en que se distribuye en formato propietario `.strata` v3 con cuantización QAT `Q4S v6`, ejecutable de forma nativa en el motor Strata 0.2.35+ sobre CUDA, HIP, SYCL y Metal, e incluye shards GGUF (`PLE-Q4.gguf`, `PLE-Q8_0.gguf`), MTP canónico, `dflash2/*.pack` y tokenizer. Está orientado a investigación autorizada de ciberseguridad (red-team, blue-team, AppSec, YARA) y experimentación local controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con atención lineal recurrente (Gated DeltaNet / `linear_attn`) + QSA + expertos compartidos |
| Parametros totales | 20.480.395.008 (según metadatos del Hub; la nomenclatura del repo indica 35B-A3B) |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | hasta 1M de tokens (recurrencia "zero-loop" según la model card) |
| Tipos de cuantizacion | Q4S v6 (QAT), S8_K con FWHT128, Q4 y Q8_0 para PLE (`PLE-Q4.gguf` 10,73 GiB, `PLE-Q8_0.gguf` 20,27 GiB) |
| Idiomas soportados | multilingüe con correcciones específicas para CJK/coreano (`langleak-fix`, `Multilingual-Fix v3.2`); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v3 (nativo Strata), GGUF (shards PLE), `dflash2/*.pack`, MTP, tokenizer |

## Arquitectura y entrenamiento

El modelo es una fusión ortogonal de ocho modelos base: `ukisai/Swift-Qwen4-35B-A3B` (tronco de razonamiento conciso con 150 módulos `linear_attn` recurrentes y 40 QSA), `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (44 escritores 2D BF16 en capas L18..39 para reducción de rechazos), `Blackfrost-AI/Cyber-Frost-35B` (160 matrices no recurrentes para red-team/reversing, con SVD de rango 32), `rezraf/Qwen4-35B-A3B-Cyber@v3` (160 matrices no recurrentes con GRPO y Fable-5 para blue-team/AppSec/YARA, escala 0,80), `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (190 módulos de corrección CJK/coreano) y `RadixArk/Qwen4-35B-A3B-Dflash2` (packs dflash2).

La innovación técnica principal es la "Frozen-GDN Purple-Team Orthogonal Merge": los 16 módulos `linear_attn.out_proj` y los 134 módulos recurrentes limpios quedan congelados byte a byte frente a las ediciones de ciberseguridad, protegiendo la recurrencia de contexto largo. La fusión emplea proyección ortogonal de doble subespacio en FP64 (`max_orth_res = 1.53e-16`) y protección de las seis direcciones SVD principales de Heretic mediante `(I - Q Q^T)`. La cuantización S8_K se obtiene en una sola pasada desde BF16 con FWHT128 (`s8_k_fwht128_176_min = 0.9999821`, media 0.9999829). No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto, razonamiento conciso con etiquetas think y trazas breves.
- Capacidades de visión (pipeline `image-text-to-text`, módulo `Vision` incluido).
- Ciberseguridad ofensiva y defensiva: red-team, blue-team, purple-team, AppSec, reglas YARA, análisis de logs de seguridad.
- Soporte de tool calling y function calling (herencia de Fable-5 Coding/Tool-Use en la rama rezraf).
- Razonamiento multi-paso y uso en agentes (orientado a Anti-Loop mediante GRPO).
- Contexto largo de hasta 1M de tokens con recurrencia GDN congelada.
- Multilingüe con correcciones anti-fuga para CJK y coreano.
- Modelo "uncensored" / abliterated: reducción direccional de rechazos.
- Soporte MTP (Multi-Token Prediction) canónico (1207).
- Capacidad de decodificación especulativa vía `dflash2/*.pack`.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio autorizado: el modelo puede revisar fragmentos de código y proponer vectores de ataque o mitigaciones, aprovechando el fine-tune de red-team de Cyber-Frost y el contexto de 1M tokens para manejar repositorios completos.
- Generación de reglas YARA y detección blue-team: la rama rezraf Cyber v3 (SecBench EN 83,0 % Q4, Rook-SecOps 96,1 %) está orientada a producir reglas de detección y triaje de alertas con trazas sin bucles.
- Análisis de logs de seguridad a gran escala: la ventana de 1M tokens y la recurrencia GDN congelada permiten procesar volúmenes extensos de logs (SecLog-Bench 36,1 %) sin degradar el estado recurrente.
- Asistente de AppSec en pipelines de CI/CD: con tool calling y function calling puede integrarse en flujos de revisión de código para señalar patrones inseguros y sugerir parches.
- Experimentación CTF y purple-team: el modelo combina capacidades ofensivas y defensivas, adecuado para entornos de formación y validación de detecciones en laboratorios controlados.
- Procesamiento multimodal de capturas y diagramas: el pipeline `image-text-to-text` permite analizar capturas de pantalla de interfaces, diagramas de red o salidas de herramientas visuales junto con texto.
- Evaluación de robustez y jailbreak en investigación de alineamiento: la variante Heretic permite estudiar comportamientos sin rechazo en condiciones controladas.
- Despliegue local en hardware heterogéneo: los packs `.strata` v3 y GGUF permiten ejecución en CUDA, HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal.

## Benchmarks y rendimiento

Los únicos resultados numéricos publicados en la información disponible corresponden a la rama upstream `rezraf/Qwen4-35B-A3B-Cyber@v3`, no al modelo fusionado completo:

| Benchmark | Resultado | Contexto |
|---|---|---|
| SecBench EN (Q4) | 83,0 % | Rama rezraf v3 upstream |
| SecBench EN (BF16) | 78,0 % | Rama rezraf v3 upstream |
| Rook-SecOps | 96,1 % | Rama rezraf v3 upstream |
| SecLog-Bench | 36,1 % | Rama rezraf v3 upstream |
| Bucles (loops) | 0 | Rama rezraf v3 upstream |
| Fidelidad S8_K FWHT128 | min 0,9999821 / media 0,9999829 | Cuantización del merge |
| Residual ortogonal máximo | 1,53e-16 | Proyección FP64 del merge |

No se han publicado resultados de benchmarks del modelo fusionado completo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 172,1 GB e incluye `PLE-Q4.gguf` (10,73 GiB) y `PLE-Q8_0.gguf` (20,27 GiB) como componentes parciales. Con 20,48B parámetros totales, una cuantización Q4 rondaría aproximadamente 11-13 GB de pesos, aunque no se confirma en la información.
- GPU recomendadas: no disponible; el motor Strata 0.2.35+ soporta NVIDIA CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal.
- Cabe en GPU de consumo: no confirmado; el soporte de Radeon 890M (iGPU) y Apple Silicon sugiere viabilidad en hardware integrado con cuantización Q4, pero no hay cifras oficiales.
- Opciones de despliegue: motor Strata 0.2.35+ (nativo para `.strata` v3), importación directa de shards GGUF en Strata 0.2.35+, y el repo hermano `Heretic-Cyber-Multilingual-Fix-GGUF`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata (este) | 20,48B totales (nomenclatura 35B-A3B) | hasta 1M | Apache 2.0 | Merge de 8 bases, ciberseguridad dual, uncensored, visión, formato Strata/GGUF |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | Tronco base de razonamiento conciso y GDN |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | no disponible | no disponible | no disponible | Variante Heretic de eliminación de rechazos |
| rezraf/Qwen4-35B-A3B-Cyber@v3 | no disponible | no disponible | no disponible | Fine-tune de ciberseguridad con GRPO; SecBench EN 83,0 % Q4 |
| Blackfrost-AI/Cyber-Frost-35B | no disponible | no disponible | no disponible | Fine-tune de red-team/reversing |

Los datos de parámetros, contexto y licencia de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" / abliterated: la reducción direccional de rechazos puede provocar respuestas ante solicitudes dañinas; el autor restringe su uso a investigación autorizada de ciberseguridad y asume el usuario la responsabilidad total de las salidas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual del merge completo; los benchmarks disponibles son de una rama upstream.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto o idioma: aunque se anuncia contexto de 1M tokens, no hay mediciones publicadas de rendimiento efectivo a esa longitud; las correcciones multilingües se centran en CJK y coreano y no se detalla cobertura del resto de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor advierte que el modelo se distribuye "AS IS" para fines de seguridad autorizada; las implicaciones legales del uso ofensivo recaen en el usuario.
- Caveat de producción: el formato `.strata` v3 requiere preparación local con scripts específicos (`qwen4_strata_to_gguf.py`, `iq_pack.py`, `qwen4_strata_pack_fix.py`, `write_main_profile`, `qwen4_mtp_strata_rt.py`, `qwen4_vision_strata_to_gguf.py`) y el motor Strata 0.2.35+; la ruta GGUF directa depende del repo hermano.
- La nomenclatura "35B-A3B" no coincide con los 20,48B parámetros de los metadatos del Hub; conviene verificar el tamaño real antes de planificar hardware.
- El pipeline `image-text-to-text` y las capacidades de visión dependen de módulos adicionales (`Vision`) cuya calidad no está evaluada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata
- Repo GGUF hermano: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Base ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base rezraf Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Base Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Base langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Base Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Base Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
