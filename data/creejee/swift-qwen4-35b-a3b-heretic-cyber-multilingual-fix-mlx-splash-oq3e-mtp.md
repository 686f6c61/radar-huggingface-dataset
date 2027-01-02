# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen
CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp es un modelo derivado de Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos) que fusiona, mediante proyecciones ortogonales en FP64, múltiples fine-tunes especializados: reducción de rechazos no deseados (variante Heretic), especialización en ciberseguridad ofensiva y defensiva (Cyber-Frost y rezraf Cyber), y correcciones de fuga multilingüe. Lo publica el usuario CreeJee sobre los modelos base de UkisAI, Blackfrost-AI, rezraf, mlx-community, Baguvics y LPFchan.

La distribución está optimizada para Apple Silicon mediante la librería MLX y una cuantización de 3 bits de expertos (oQ3e-mtp), con un tamaño en disco de 31,3 GB y un pipeline image-text-to-text que incluye capacidades de visión. La relevancia del modelo radica en combinar razonamiento en modo pensamiento, soporte multilingüe corregido, y una especialización doble en ciberseguridad (red-team, blue-team, purple-team, AppSec, reglas YARA) sin las restricciones de rechazo habituales, lo que lo hace útil para investigación autorizada en seguridad.

El repositorio se distribuye bajo licencia Apache 2.0, está diseñado para ejecutarse en Macs con 16–24 GB de memoria unificada y su author advierte explícitamente de que su uso debe limitarse a fines autorizados de ingeniería de seguridad y experimentación controlada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con módulos recurrentes linear_attn (GDN) en 150 módulos, atención estándar en capas selectivas, expertos enrutados (256 expertos enrutados + expertos compartidos), con soporte de visión (image-text-to-text) |
| Parametros totales | 35.000 millones (según nombre del modelo; alcance sin verificar por el autor) |
| Parametros activos | 3.000 millones (según nombre del modelo; sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ3e-mtp (3-bit en expertos), pesos MLX safetensors; requiere flag qwen4_ple_ssd_offload: true para offload a SSD |
| Idiomas soportados | No disponibles de forma oficial; tags indican korean y multilingual-fix (corrección de fuga de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, ~29,1 GiB en disco, 31,3 GB de repo total) |

## Arquitectura y entrenamiento
El modelo es una fusión ortogonal (v3) de siete modelos base: ukisai/Swift-Qwen4-35B-A3B, OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, Blackfrost-AI/Cyber-Frost-35B, rezraf/Qwen4-35B-A3B-Cyber, mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp, Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA y LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA. La arquitectura subyacente Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados, expertos compartidos y módulos linear_attn con GDN (gated delta network) en 150 capas recurrentes. El merge aplica proyecciones ortogonales FP64 (residuo máximo 1,53e-16) sobre escritores del residual stream: 30 linear_attn.out_proj, 10 self_attn.o_proj y 24 mlp.shared_expert.down_proj, manteniendo congelados los 150 módulos GDN del modelo Heretic. En la versión C2_FrozenGDN_34 (1 de enero de 2027) se reduce la probabilidad de etiquetas think prematuras del 61,05% al 1,95% en T9_post_int y del 53,39% al 0,86% en T21_post_int.

Los modelos upstream incorporan técnicas de reducción de rechazos (abliteration/uncensoring, variante Heretic), especialización en ciberseguridad con Dr. GRPO y secuencias de razonamiento (Fable-5 Coding/Tool-Use), y corrección de fuga de idioma (langleak-fix, Multilingual-Fix v3.2). La cuantización oQ3e-mtp emplea 3 bits en expertos y soporta multi-token prediction (MTP) y dflash2 splash decoding en Apple Silicon.

## Capacidades
- Generación de texto y razonamiento en modo pensamiento (etiquetas think con baja tasa de cortocircuito tras el rebuild C2_FrozenGDN_34).
- Comprensión de imágenes y texto (pipeline image-text-to-text, tag vision).
- Ciberseguridad: red-team, blue-team y purple-team, AppSec, generación de reglas YARA, análisis de vulnerabilidades (resultados: Cyber 15/15, Samba CVE-2007-2447 PASS).
- Tool calling y function calling (upstream rezraf Cyber con Fable-5 Coding/Tool-Use).
- Razonamiento multi-paso y uso en agentes (modo preservado con preserve_thinking=True/False).
- Multilingüe con corrección específica de fugas de idioma (incluye coreano, CJK y cirílico en sanity checks).
- Sin restricciones de rechazo (uncensored/abliterated), orientado a investigación autorizada.
- Decodificación especulativa MTP y dflash2 splash para aceleración en Apple Silicon.

## Casos de uso
- Análisis de vulnerabilidades y red-team autorizado: permite generar y revisar exploits en laboratorios controlados (CVE-2007-2447, SecBench), con rechazo reducido y sin loops de ensayo (0/40 en Poisonsting).
- Generación de reglas YARA y detección blue-team: el modelo puede redactar firmas y reglas de detección para pipelines SIEM/SOAR en operaciones defensivas.
- Aplicaciones purple-team: simulaciones de ataque y defensa conjuntas sobre el mismo modelo, aprovechando la fusión dual Cyber-Frost + rezraf.
- Documentación de AppSec y revisión de código: revisión de código y explicación de vulnerabilidades en lenguajes múltiples con soporte tool-use.
- Despliegue local en Apple Silicon: ejecución en Macs con 16–24 GB de memoria unificada mediante MLX (oMLX/Splash) con offload a SSD.
- Investigación académica en seguridad: evaluación de modelos abliterados, análisis de sesgos de rechazo y estudios de fuga de idioma en entornos reproducibles.
- Prototipado multimodal: tareas image-text-to-text en local (análisis de capturas, OCR, descripción de imágenes en contexto técnico).

## Benchmarks y rendimiento
El autor reporta resultados parciales en la model card del upstream rezraf/Qwen4-35B-A3B-Cyber v3 y de esta versión fusionada:

| Benchmark | Resultado | Notas |
|---|---|---|
| SecBench (EN) | 83,0% (Q4) / 78,0% (BF16) | upstream rezraf Cyber v3 |
| Rook-SecOps | 96,1% | upstream rezraf Cyber v3 |
| SecLog-Bench | 36,1% | upstream rezraf Cyber v3, 0 loops |
| Poisonsting loops | 1/40 → 0/40 | tras rebuild C2_FrozenGDN_34 |
| Cyber suite | 12/15 → 15/15 | con Samba CVE-2007-2447 PASS |
| Sanity | 15/15 | |
| P(etiqueta think) T9_post_int | 61,05% → 1,95% | tras Frozen-GDN rebuild |
| P(etiqueta think) T21_post_int | 53,39% → 0,86% | tras Frozen-GDN rebuild |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: ~17,1 GiB residentes con qwen4_ple_ssd_offload activado (target Apple Silicon 16–24 GB de memoria unificada); ~29,1 GiB en disco en 7 shards.
- GPU recomendadas: Apple Silicon (M-series) es el entorno objetivo (librería MLX). No hay datos para GPUs NVIDIA; por el tamaño nominal de 35B MoE con 3-bit serían posibles A100/H100, pero no está verificado por el autor.
- Consumer GPU: el formato MLX safetensors no es directamente portable a CUDA; para modelos equivalentes en GGUF o IQ se dispone en otros repositorios del mismo autor (no este).
- Opciones de despliegue: MLX (oMLX / Splash) en Apple Silicon; requiere offload a SSD (qwen4_ple_ssd_offload: true) para caber en 16–24 GB. No vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. El modelo incorpora MTP y dflash2 splash decoding para acelerar la inferencia.
- Sampling recomendado: temperature=0,7, top_p=0,95, top_k=20, repetition_penalty=1,05.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp (este) | 35B total / 3B activos | no disponible | Apache 2.0 | MLX (Apple Silicon) | Cuantización 3-bit expertos, MTP, visión, dual-cyber + Heretic |
| CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX | 35B / 3B | no disponible | Apache 2.0 | MLX (Apple Silicon) | Versión unificada sin fusión dual-cyber, 5 tiers |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / 3B | no disponible | no disponible | varios formatos | Upstream Cyber, SecBench EN 83,0% Q4 |
| Blackfrost-AI/Cyber-Frost-35B | 35B / 3B | no disponible | no disponible | varios | Upstream de ciberseguridad |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | no disponible | varios | Upstream Heretic (abliterado) |

No se dispone de comparativa cuantitativa con modelos de otros fabricantes de tamaño similar en la información disponible.

## Limitaciones y advertencias
- Sesgos conocidos: el autor no documenta sesgos culturales, de género ni políticos. La reducción de rechazos (abliteration) puede aumentar la probabilidad de respuestas dañinas no solicitadas.
- Riesgo de alucinación: habitual en modelos abliterados; la Luisiana upstream SecLog-Bench (36,1%) sugiere margen de mejora en tareas técnicas.
- Limitaciones de contexto y idioma: longitud de contexto no documentada; la corrección multilingual-fix se declara activa, pero los idiomas oficialmente soportados no se enumeran.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor la distribuye "AS IS" y restringe su uso a investigación autorizada de seguridad y experimentación controlada; los usuarios asumen toda la responsabilidad.
- Caveat para producción: solo formato MLX y requiere Apple Silicon con 16–24 GB de memoria y offload a SSD; no verificado en CUDA/vLLM. Los parámetros "35B-A3B" proceden del nombre y no están verificados por el autor.
- El modelo está fusionado a partir de siete bases y usa proyecciones ortogonales que pueden introducir degradaciones no medibles en benchmarks generales; el autor no publica MMLU/HumanEval/GSM8K.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Versión unificada MLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Versión unificada ROCm: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- GGUF Heretic-Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- GGUF Multilingual-Fix GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- GGUF Multilingual-Fix Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Upstream: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Upstream: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Upstream: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Upstream: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Upstream MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- Upstream LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Upstream LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Donaciones del autor: https://buymeacoffee.com/creejee
