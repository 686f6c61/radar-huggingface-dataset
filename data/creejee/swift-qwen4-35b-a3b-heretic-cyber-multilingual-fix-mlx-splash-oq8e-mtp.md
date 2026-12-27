# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp es un checkpoint derivado de la familia Qwen4-35B-A3B, un modelo MoE (mixture of experts) publicado por CreeJee en Hugging Face el 13 de diciembre de 2026. Se construye como un merge ortogonal de multiples fuentes: el tronco de razonamiento conciso de ukisai/Swift-Qwen4-35B-A3B, la eliminacion de rechazos de OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, los ajustes de ciberseguridad ofensiva y defensiva de Blackfrost-AI/Cyber-Frost-35B y rezraf/Qwen4-35B-A3B-Cyber, y las correcciones multilingues anti-fuga de Baguvics y LPFchan.

El modelo esta especializado en ciberseguridad (red-team, blue-team, purple-team, AppSec, YARA) y en razonamiento sin filtros, con soporte multimodal imagen-texto y un formato de pesos MLX cuantizado a 8 bits (oQ8e-mtp) pensado para Apple Silicon. Emplea una arquitectura hibrida que combina capas recurrentes Gated DeltaNet con modulos de atencion QSA y expertos compartidos, con una ventana de contexto que el autor declara de hasta 1M tokens.

Su relevancia actual radica en que combina en un solo checkpoint capacidades de razonamiento conciso, eliminacion de rechazos, inteligencia de dominio en ciberseguridad y correccion multilingue (especialmente coreano) sin perder las propiedades de recurrencia del tronco original, algo poco habitual en merges de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet recurrente + atencion QSA + expertos compartidos (qwen4_moe) |
| Parametros totales | ~35B (segun nomenclatura 35B-A3B; recuento no verificado) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | Hasta 1M tokens (declarado por el autor) |
| Tipos de cuantizacion | 8-bit MLX (oQ8e-mtp); el autor menciona un prototipo 4-bit compartido |
| Idiomas soportados | Multilingue, con correccion especifica para coreano y CJK; lista completa no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, ~62.1 GB en disco |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE hibrido con 30 capas recurrentes Gated DeltaNet (150 modulos `linear_attn`), 40 modulos QSA y expertos compartidos. El merge aplica proyeccion ortogonal en FP64 sobre subespacios: los 160 modulos no recurrentes (QSA y shared_expert) reciben las ediciones de ciberseguridad y anti-loop, mientras que las 30 capas recurrentes Gated DeltaNet permanecen congeladas (16 de los 150 modulos `linear_attn.out_proj` provienen de la rama Heretic+Baguvics). Los 44 escritores 2D BF16 de la rama Heretic (capas L18..39) se protegen con proyeccion `(I - Q Q^T)` en FP64 sobre las 6 direcciones SVD principales.

El entrenamiento combina varias fuentes: el tronco Swift-Qwen4-35B-A3B (razonamiento conciso con trazas think mas cortas), la rama Heretic (reduccion de rechazos), Cyber-Frost-35B (red-team, reversing, bug-hunting) y rezraf Cyber v2/v3 (blue-team, AppSec, YARA, GRPO anti-loop con Fable-5 Coding/Tool-Use y Dr. GRPO). La correccion multilingue integra LoRAs de Baguvics y LPFchan v3.2 con una proyeccion `u_lang` en FP64 sobre 50 escritores no recurrentes y un `lm_head` cuantizado a 8 bits. El autor reporta residual ortogonal maximo de 1.63e-16, coseno de pesos minimo de 0.999885 en los 176 modulos parcheados y una envolvente de norma zero-loop con `rel_L2` mediana de 0.303%.

## Capacidades

- Generacion de texto y razonamiento conciso con modo think (trazas mas cortas que el modelo base).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Ciberseguridad ofensiva: reversing, red-team, bug-hunting, CTF.
- Ciberseguridad defensiva: AppSec, reglas YARA, blue-team, SecOps.
- Razonamiento multi-paso y soporte de codigo y tool calling (heredado de Fable-5 Coding/Tool-Use).
- Capacidades multilingues con correccion anti-fuga para coreano y CJK.
- Comportamiento sin filtros (uncensored/abliterated) orientado a investigacion local.
- Recurrencia de contexto largo con envolvente anti-loop validada por el autor.

## Casos de uso

- Analisis de vulnerabilidades en laboratorio autorizado: el modelo puede razonar sobre codigo y binarios con contexto de hasta 1M tokens, adecuado para revisiones de seguridad de codebases extensas.
- Generacion de reglas YARA y deteccion: la rama blue-team/AppSec permite redactar firmas de deteccion y reglas de correlacion en pipelines de SecOps.
- Red-team y CTF: las capacidades de reversing y bug-hunting lo hacen util en entornos de competicion y pruebas de penetracion con autorizacion.
- Analisis de logs de seguridad: el ajuste SecLog-Bench y anti-loop permite procesar trazas largas sin bucles degenerados.
- Investigacion local sin filtros: para estudios de alineacion, jailbreaks y comportamiento de modelos abliterated en Apple Silicon.
- Asistente de codigo multilingue: soporte de tool calling y correccion CJK para equipos que trabajan con documentacion en coreano.
- Prototipado en Mac: el formato MLX 8-bit con offload PLE a SSD (~36.3 GiB residentes) permite ejecutar un modelo de 35B en equipos Apple Silicon de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios del checkpoint en la informacion disponible. El autor cita cifras de los modelos base: SecBench EN 83.0% en Q4 y 78.0% en BF16, Rook-SecOps 96.1%, SecLog-Bench 36.1% y 0 loops, correspondientes a rezraf/Qwen4-35B-A3B-Cyber v3.

| Benchmark | Resultado citado | Fuente |
|---|---|---|
| SecBench EN (Q4) | 83.0% | rezraf Cyber v3 (base) |
| SecBench EN (BF16) | 78.0% | rezraf Cyber v3 (base) |
| Rook-SecOps | 96.1% | rezraf Cyber v3 (base) |
| SecLog-Bench | 36.1% | rezraf Cyber v3 (base) |
| Loops | 0 | rezraf Cyber v3 (base) |

## Requisitos de hardware

- VRAM/RAM estimada: ~36.3 GiB residentes con offload PLE a SSD en Apple Silicon; ~62.1 GB en disco para los 13 shards.
- GPU recomendadas: Apple Silicon de gama alta (formato MLX); el autor valida en Splash 1.7.6 con RadixArk/Qwen4-35B-A3B-Dflash2.
- GPU consumer: no cabe en RTX 4090 (24 GB) en 8-bit; requeriria cuantizacion adicional no incluida en este repo.
- Opciones de despliegue: MLX (libreria declarada), Splash; vLLM, llama.cpp, Ollama y TGI no estan indicados para este formato.
- Latencia y throughput: no disponibles; el autor menciona un prototipo 4-bit con cache de tronco 8-bit bit-identica pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Este checkpoint (CreeJee) | ~35B (A3B) | 1M | Ciberseguridad + uncensored + multilingue | Apache-2.0 | MLX 8-bit |
| ukisai/Swift-Qwen4-35B-A3B | ~35B (A3B) | no disponible | Razonamiento conciso | no disponible | no disponible |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | ~35B (A3B) | no disponible | Uncensored/abliterated | no disponible | no disponible |
| rezraf/Qwen4-35B-A3B-Cyber | ~35B (A3B) | no disponible | Ciberseguridad GRPO | no disponible | no disponible |
| Blackfrost-AI/Cyber-Frost-35B | ~35B (A3B) | no disponible | Red-team/reversing | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo sin filtros (uncensored/abliterated): no debe exponerse a usuarios finales no confiables; el autor lo restringe a investigacion autorizada.
- Riesgo de alucinacion en contenido tecnico de seguridad; las reglas YARA o analisis generados requieren validacion humana.
- La cuantizacion 8-bit MLX introduce perdida de fidelidad (coseno minimo 0.999885 reportado) y el modelo esta orientado a Apple Silicon, no a CUDA.
- El recuento de parametros no esta verificado; no debe inferirse VRAM a partir del nombre 35B-A3B.
- Lista de idiomas no disponible; la correccion se centra en coreano y CJK, el comportamiento en otros idiomas no esta documentado.
- Licencia Apache-2.0 heredada, pero los modelos base tienen licencias no disponibles; revisar antes de uso comercial.
- El contexto de 1M tokens es una declaracion del autor sin benchmark publico que lo respalde.
- Mezcla de multiples fuentes con posibles sesgos heredados de cada rama (Heretic, Cyber, multilingue).

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Base: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Base: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Base: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Checkpoint previo: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
