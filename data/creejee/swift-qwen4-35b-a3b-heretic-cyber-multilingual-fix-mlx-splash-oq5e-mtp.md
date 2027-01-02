# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp es un checkpoint derivado del modelo MoE Qwen4-35B-A3B, publicado por el usuario CreeJee en Hugging Face el 19 de diciembre de 2026. Se trata de un merge complejo en formato MLX (cuantizacion 5-bit con `oQ5e-mtp`) que combina varias lineas de trabajo sobre la base Qwen4-35B-A3B: una version "Swift" concisa en razonamiento, la variante "Heretic" con reduccion de rechazos (abliterated/uncensored), dos ajustes de ciberseguridad ofensiva y defensiva (`Cyber-Frost` y `rezraf Cyber`), correcciones multilingues y de fuga de idioma (`Multilingual-Fix`, `langleak-fix`) y una reconstruccion congelada de las capas recurrentes Gated DeltaNet (`Frozen-GDN`) para mitigar bucles de tool calling asociados a las etiquetas think.

El modelo esta disenado para ejecucion local en Apple Silicon mediante la libreria MLX y el pipeline `image-text-to-text` (multimodal con vision). Su proposito declarado es servir como asistente de investigacion en ciberseguridad autorizada (red team, blue team, purple team, AppSec, reglas YARA), manteniendo capacidades conversacionales multilingues. Es relevante ahora porque ilustra la practica emergente de merges quirurgicos con proyecciones ortogonales en precision FP64 sobre subespacios de pesos especificos (por ejemplo, `linear_attn.out_proj`, `self_attn.o_proj` y `shared_expert.down_proj`) para modular comportamiento sin reentrenar los expertos enrutados ni re-cuantizarlos.

Los parametros totales no aparecen verificados en la informacion disponible ("Alcance del recuento de parametros sin verificar"). El nombre sugiere 35B totales con A3B activos (MoE, aproximadamente 3B activos), y la longitud de contexto no se indica de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`) con capas recurrentes Gated DeltaNet (GDN) y modulos QSA; vision integrada (`image-text-to-text`) |
| Parametros totales | no disponible (no verificado; el nombre indica ~35B) |
| Parametros activos | no disponible (el nombre indica ~A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 5-bit; expertos MoE enroutados en 5-bit (`group_size=64`, affine); PLE en 5-bit (`gs=32`); vision en BF16; MTP `1207` en 8-bit; QSA/GDN/`lm_head` en 8-bit (`gs=64`); `shared_expert` en 8-bit (`gs=128`) |
| Idiomas soportados | no disponible (etiquetas: `multilingual-fix`, `langleak-fix`, `korean`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (10 shards, ~39.1 GiB en disco) |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B, un transformer MoE con 30 capas recurrentes Gated DeltaNet (`linear_attn.out_proj`), 256 expertos enrutados y expertos compartidos (`shared_expert`), ademas de un modulo de vision y cabezas MTP (multi-token prediction) para decodificacion especulativa. Sobre esta base se realizan varios merges sucesivos de LoRA y checkpoints:

- `Heretic` de OS-Software: reduccion direccional de rechazos mediante 44 "writers".
- `Cyber-Frost` de Blackfrost-AI y `Qwen4-35B-A3B-Cyber` de rezraf (r=32, alpha=32, entrenado con Fable-5 Coding/Tool-Use + Dr. GRPO), fusionados con doble proyeccion ortogonal en FP64 (residuo maximo `1.53e-16`, `cos(CF, RZ3) mean = 0.006322`).
- `Multilingual-Fix` (LPFchan) y `langleak-fix` (Baguvics) para mitigacion de fugas entre idiomas.
- Reconstruccion `C2_FrozenGDN_34`: 30/30 `linear_attn.out_proj` congelados en la mezcla `Heretic + Baguvics 1.0` y aplicacion de 34 "writers" ortogonalizados de `InfronAI/Qwen4-35B-A3B-Cyber` a factor 0.75 sobre `self_attn.o_proj` (10) y `shared_expert.down_proj` (24) en capas L12-L35, sin modificar ninguno de los 256 expertos enrutados. El cambio reduce la probabilidad de vaciado de las etiquetas think de cierre (`61.05% -> 1.95%` en `T9_post_int`; `53.39% -> 0.86%` en `T21_post_int`).
- Reemplazo posterior por `InfronAI/Qwen4-35B-A3B-Cyber` con factor 0.75, usando 64 writers residuales ortogonalizados respecto a `u_lang`, `rx[layer]` y los 6 principales vectores SVD de `Heretic`.

La cuantizacion de expertos enrutados se aplica directamente desde el checkpoint BF16 original de `ukisai/Swift-Qwen4-35B-A3B` con similitud coseno `~0.9989-0.9990` y sin re-cuantizar tras los merges. El modulo de vision permanece en BF16.

## Capacidades

- Generacion de texto y conversacion multiturno con estilo de razonamiento conciso (`Swift`).
- Razonamiento con etiquetas think integradas; reduccion de bucles cortocircuitados asociados a tool calling gracias a `Frozen-GDN`.
- Capacidades multimodales: entrada de imagen y texto (`image-text-to-text`, tag `vision`).
- Ciberseguridad ofensiva y defensiva: red team, blue team, purple team, AppSec, generacion de reglas YARA, analisis de vulnerabilidades y tareas tipo SecOps.
- Reduccion direccional de rechazos (`Heretic`/`abliterated`), lo que permite contenido sin filtros sobre temas tecnicos sensibles.
- Soporte multilingue con mitigaciones especificas (`Multilingual-Fix`, `langleak-fix`), mencionando coreano.
- Decodificacion especulativa mediante MTP (`1207`, 8-bit).
- Integracion en el ecosistema MLX para Apple Silicon, con offload de N-gramas en SSD.

## Casos de uso

- Laboratorios autorizados de red team: el modelo puede generar hipotesis de explotacion y tecnicas de reconocimiento sin los rechazos tipicos de modelos alineados, siempre dentro de un entorno de pruebas autorizado.
- Ingenieria de deteccion defensiva: redaccion de reglas YARA/Sigma y correlacion de eventos SecOps, aprovechando el ajuste GRPO anti-bucle del linaje `rezraf Cyber`.
- Investigacion de vulnerabilidades y analisis de CVE: interpretacion de parches y generacion de analisis tecnico (por ejemplo, analisis de CVE tipo Samba citados en la model card).
- Asistencia de codigo en pipelines de CI/CD: el soporte MTP y tool calling permite respuestas cortas y secuenciales; la reduccion de vaciado de think (del 61% al 1.95% en T9_post_int) disminuye bucles en flujos multi-paso.
- Asistente local multimodal en Apple Silicon: entrada de imagen (capturas de texto, diagramas de red) y texto para analisis de configuraciones o logs con `~24.7 GiB` residentes en 36-48 GB de memoria unificada.
- Generacion multilingue: soporte de coreano y mitigacion de fuga entre idiomas para aplicaciones de traduccion tecnica o documentacion de seguridad.
- Investigacion alineada y evaluacion de sesgos: el checkpoint sirve para estudiar efectos de ablacion direccional y proyecciones ortogonales en comportamiento.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de la model card, no benchmarks estandar publicos:

| Prueba | Resultado reportado | Contexto |
|---|---|---|
| `T9_post_int` `P(</think>)` | `61.05% -> 1.95%` (`0.65%` pre-recal) | Tras reconstruccion `C2_FrozenGDN_34` |
| `T21_post_int` `P(</think>)` | `53.39% -> 0.86%` | Tras reconstruccion `C2_FrozenGDN_34` |
| Poisonsting #1 (bucles) | `1/40 -> 0/40` en `preserve_thinking=True` y `False` | Tras actualizacion a `InfronAI/Qwen4-35B-A3B-Cyber` x 0.75 |
| Cyber (tareas resueltas) | `12/15 -> 15/15` | Mismo cambio |
| SecBench EN (linaje `rezraf v3`) | `83.0%` Q4 / `78.0%` BF16 | Dato del modelo fuente `rezraf/Qwen4-35B-A3B-Cyber` |
| Rook-SecOps (linaje `rezraf v3`) | `96.1%` | Dato del modelo fuente |
| SecLog-Bench (linaje `rezraf v3`) | `36.1%` | Dato del modelo fuente |
| Similitud coseno de cuantizacion | `~0.9989-0.9990` | Expertos enrutados 5-bit respecto de BF16 |

No hay resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- Checkpoint completo: `~39.1 GiB` en disco en 10 shards (formato MLX).
- Memoria residente estimada: `~24.7 GiB` con offload de N-gramas de PLE en SSD.
- Equipo objetivo declarado: Apple Silicon con 36-48 GB de memoria unificada (rango optimo indicado por el autor).
- GPU NVIDIA o AMD: el checkpoint MLX no es directamente ejecutable; el autor enlaza hubs GGUF y un hub ROCm (`Unified-Radiance`, `IQ2R-V4-MTP` a `IQ4R-V4-DFlash2`) para otras plataformas.
- Opciones de despliegue: MLX (nativo en Apple Silicon), con alternativas GGUF (llama.cpp/Ollama) y ROCm via los hubs enlazados; vLLM no se menciona en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp (este) | ~35B MoE (A3B segun nombre), contexto no disponible | Merge Heretic + Dual-Cyber + Multilingual-Fix + Frozen-GDN, cuantizado MLX 5-bit/MTP | Apache 2.0 | Hugging Face, 536 descargas, 0 likes (2027-01-02) |
| `CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX` | Misma base; tiers `oQh v2` | Version unificada (3 tracks x 5 tiers) | Apache 2.0 (segun hub fuente) | Hugging Face |
| `CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance` | Misma base; rungs `IQ2R` a `IQ4R` | Version ROCm/AMD con runtime PEFT LoRA | Apache 2.0 (segun hub fuente) | Hugging Face |
| `rezraf/Qwen4-35B-A3B-Cyber` | Base Qwen4-35B-A3B (A3B) | Fine-tuning ciberseguridad (r=32/alpha=32, Dr. GRPO) | No disponible | Hugging Face |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` | Base Qwen4-35B-A3B | Reduccion de rechazos (44 writers) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo descensurado y con reduccion de rechazos: no debe exponerse sin filtros a usuarios finales no confiables.
- Uso previsto exclusivamente para investigacion y ciberseguridad autorizadas; el autor advierte explicitamente contra uso malicioso.
- El contenido generado puede ser sensible (explotacion, reversing); requiere governance y auditoria en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks propios son mediciones internas del autor.
- Contexto e idiomas soportados no estan documentados de forma oficial; solo se menciona mitigacion multilingue y coreano.
- La cuantizacion 5-bit introduce degradacion menor (similitud coseno ~0.9989-0.9990), aunque puede afectar a tareas sensibles.
- El modelo es un merge de modelos cuyos origenes no siempre comparten licencia explicita en la informacion disponible; la ficha reporta Apache 2.0, pero conviene verificar la licencia de cada ancestro en produccion.
- Recuento de parametros no verificado ("unverified parameters count"): no asumir 35B/A3B como dato oficial.
- La arquitectura GDN con writers congelados puede limitar la adaptabilidad a tareas fuera de los dominios de los merges.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- `CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX`: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- `CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance`: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- GGUF Multilingual-Fix GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- GGUF Multilingual-Fix Unsloth-UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- GGUF Heretic-Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- GGUF Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- GGUF Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- `rezraf/Qwen4-35B-A3B-Cyber`: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- `Blackfrost-AI/Cyber-Frost-35B`: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA`: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- `ukisai/Swift-Qwen4-35B-A3B`: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base `mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp`: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp
- Banner del autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp/blob/main/ukisai-banner.png
- Donacion del autor: https://buymeacoffee.com/creejee
