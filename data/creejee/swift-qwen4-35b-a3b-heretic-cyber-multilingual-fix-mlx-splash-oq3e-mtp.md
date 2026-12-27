# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic-Cyber-Multilingual-Fix MLX Splash (`oQ3e-mtp`) es un derivado fusionado (merge) del modelo Qwen4-35B-A3B, una arquitectura MoE de la familia Qwen4, publicado por el usuario CreeJee en Hugging Face. El modelo combina en un único checkpoint varias ramas: un tronco base "Swift" con razonamiento conciso y recurrencia Gated DeltaNet congelada, una rama de eliminación de rechazo (Heretic), dos ramas de ciberseguridad (ofensiva/red-team y defensiva/blue-team/AppSec con GRPO anti-bucle) y correcciones multilingües anti-fuga para CJK y coreano.

El resultado es un modelo híbrido cuantizado a 3 bits en formato MLX (`oQ3e-mtp`), pensado para ejecutarse en Apple Silicon mediante `oMLX`/`Splash`, con decodificación especulativa DFlash2 y offload SSD de embeddings posicionales (PLE). El repositorio ocupa unos 31,3 GB en disco y el autor indica un consumo residente de aproximadamente 17,1 GiB con el offload activado, orientado a Macs de 16–24 GB de memoria unificada.

Su relevancia radica en que agrupa en un solo artefacto capacidades de ciberseguridad ofensiva y defensiva, visión (pipeline `image-text-to-text`), razonamiento con trazas concisas y soporte multilingüe, todo bajo licencia Apache 2.0, aunque con la advertencia explícita de que se distribuye "AS IS" para investigación autorizada y pruebas controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con recurrencia Gated DeltaNet (GDN) y módulos QSA; 150 módulos `linear_attn` recurrentes y 40 QSA según la model card |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | A3B (aproximadamente 3B activos, según el nombre del modelo; no verificado) |
| Longitud de contexto | 1M tokens (mencionado en la model card como "1M-context recurrence") |
| Tipos de cuantizacion | 3 bits en formato `oQ3e-mtp` (expertos a 3 bits); `lm_head` en 8 bits/S8_K; KV cache en int8 opcional |
| Idiomas soportados | No disponible de forma explícita; incluye correcciones multilingües para CJK y coreano (`korean`, `multilingual-fix`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, ~31,3 GB de payload tensorial, 3.260 claves) |

## Arquitectura y entrenamiento

El modelo parte de `ukisai/Swift-Qwen4-35B-A3B`, un Qwen4-35B-A3B MoE con módulos de atención recurrente Gated DeltaNet (`linear_attn`) y QSA. Sobre ese tronco se aplica una fusión ortogonal en doble subespacio (proyección FP64 con residual máximo de 1,53e-16) de varias ramas: `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (44 escritores 2D en capas L18–L39 para reducción direccional del rechazo), `Blackfrost-AI/Cyber-Frost-35B` (red-team/reversing, 160 matrices no recurrentes con SVD de rango 32), `rezraf/Qwen4-35B-A3B-Cyber` v3 (blue-team/AppSec/YARA con GRPO anti-bucle, escala 0,80), y las correcciones multilingües `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2, que actúan sobre 190 atenciones y el `lm_head`.

Los 150 módulos `linear_attn` recurrentes permanecen congelados respecto a las ediciones de ciberseguridad (134 intactos y 16 `out_proj` con Heretic+Baguvics), lo que según el autor preserva la recurrencia de contexto largo sin bucles. La model card reporta una envolvente de norma cero-bucle con `rel_L2` mínimo del 0,091 %, mediana del 0,303 % y máximo del 0,721 % en los 160 módulos Dual-Cyber, y una cuasi-ortogonalidad medida entre Cyber-Frost y rezraf v3 con coseno delta medio de 0,007137. No se detallan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con modo thinking (trazas concisas) y modo no-thinking.
- Capacidades de visión: el pipeline declarado es `image-text-to-text`.
- Ciberseguridad ofensiva (red-team): reversing, bug-hunting y análisis de vulnerabilidades.
- Ciberseguridad defensiva (blue-team): reglas de detección, análisis AppSec y generación de reglas YARA.
- Soporte multilingüe con correcciones anti-fuga para CJK y coreano.
- Tool calling y uso de herramientas (la rama rezraf v3 incorpora entrenamiento Fable-5 Coding/Tool-Use).
- Modo agente y razonamiento multi-paso con trazas de pensamiento.
- Decodificación especulativa mediante DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`).
- Comportamiento "uncensored/abliterated" por reducción direccional del rechazo.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio: el modelo puede revisar código y proponer hipótesis de explotación en entornos autorizados, apoyándose en la rama Cyber-Frost de reversing y bug-hunting.
- Generación de reglas YARA y detección: la rama rezraf con GRPO anti-bucle está orientada a producir reglas de detección y análisis de logs con trazas sin bucles repetitivos.
- CTF y formación en seguridad: sirve como asistente en retos de red-team y purple-team en entornos controlados, con contexto de hasta 1M tokens para volcar binarios o logs extensos.
- Análisis de código y AppSec en pipelines: con soporte de tool calling, puede integrarse en revisiones automatizadas de código para señalar patrones inseguros.
- Asistente multilingüe en macOS: gracias a las correcciones CJK/coreano y al despliegue MLX en Apple Silicon, es adecuado para aplicaciones locales en Mac de 16–24 GB.
- Experimentación con decodificación especulativa: útil para evaluar DFlash2 y el offload SSD de PLE en flujos de inferencia local.
- Investigación sobre alineación y refusal: la reducción direccional del rechazo lo convierte en objeto de estudio para medir efectos de abliteration en modelos MoE.

## Benchmarks y rendimiento

La model card cita resultados de la rama upstream `rezraf/Qwen4-35B-A3B-Cyber` v3, no del merge completo:

| Benchmark | Resultado | Notas |
|---|---|---|
| SecBench EN | 83,0 % (Q4) / 78,0 % (BF16) | Rama rezraf v3 upstream |
| Rook-SecOps | 96,1 % | Rama rezraf v3 upstream |
| SecLog-Bench | 36,1 % | Rama rezraf v3 upstream |
| Bucles | 0 | GRPO anti-bucle en rezraf v3 |

No se han publicado resultados de benchmarks del checkpoint fusionado completo en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 17,1 GiB residentes con `qwen4_ple_ssd_offload: true`; en disco, unos 31,3 GB (7 shards).
- Plataforma recomendada: Apple Silicon (MLX), Macs de 16–24 GB según el autor; también menciona 16–32 GB para activar el offload.
- GPU: no se indican GPU NVIDIA/AMD; el formato MLX está orientado a Apple Silicon.
- Despliegue: `oMLX`/`Splash` (`splash serve ... --kv-format int8`), con `trust_remote_code: true` y decodificación especulativa DFlash2.
- Parámetros de muestreo sugeridos: modo thinking/agente con `temperature=0.75`, `top_p=0.90`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=0.7`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp | 35B (A3B) | 1M | Ciberseguridad + uncensored + multilingüe, MLX 3-bit | Apache 2.0 | Hugging Face (728 descargas) |
| rezraf/Qwen4-35B-A3B-Cyber | 35B (A3B) | No disponible | Blue-team/AppSec/YARA con GRPO | No disponible | Hugging Face (upstream) |
| Blackfrost-AI/Cyber-Frost-35B | 35B (A3B) | No disponible | Red-team/reversing | No disponible | Hugging Face (upstream) |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B (A3B) | No disponible | Eliminación de rechazo (Heretic) | No disponible | Hugging Face (upstream) |

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": la reducción direccional del rechazo puede aumentar la probabilidad de respuestas dañinas o no alineadas.
- Riesgo de alucinación en contenido técnico de seguridad; los resultados de benchmarks citados provienen de la rama upstream, no del merge completo.
- Uso restringido por el autor a investigación autorizada, análisis de vulnerabilidades y laboratorios controlados; el usuario asume toda la responsabilidad sobre las salidas.
- Licencia Apache 2.0, pero con advertencia "AS IS" y sin garantías; conviene revisar obligaciones de atribución en uso comercial.
- Cuantización agresiva a 3 bits en expertos: puede degradar precisión frente a BF16.
- Dependencia de `trust_remote_code` y del ecosistema MLX/Splash, lo que limita su portabilidad fuera de Apple Silicon.
- El recuento de parámetros (35B/A3B) no está verificado por el autor y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Idiomas soportados no declarados de forma explícita; las correcciones CJK/coreano no garantizan cobertura completa.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Base `ukisai/Swift-Qwen4-35B-A3B`: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base `Blackfrost-AI/Cyber-Frost-35B`: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base `rezraf/Qwen4-35B-A3B-Cyber`: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Base `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp`: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- Base `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA`: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Base `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo de decodificación especulativa `RadixArk/Qwen4-35B-A3B-Dflash2`: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
