# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic Cyber Multilingual-Fix MLX Splash (oQ5e-mtp) es un checkpoint derivado del modelo Qwen4-35B-A3B en formato MLX, publicado por el usuario CreeJee. Se construye mediante un merge ortogonal en FP64 de siete modelos base: el tronco Swift-Qwen4-35B-A3B, la variante Heretic sin censura, dos fine-tunes de ciberseguridad (ofensiva y defensiva), una version cuantizada en MLX oQ5e-mtp y dos LoRA de correccion multilingue (anti-fuga en coreano y CJK). El resultado es un modelo MoE de 35B de parametros totales con 3B activos, orientado a razonamiento conciso, ciberseguridad de doble uso y despliegue local en Apple Silicon.

La relevancia del modelo radica en su estrategia de merge: congela por completo las 30 capas recurrentes Gated DeltaNet (150 modulos `linear_attn`) para preservar la recurrencia de contexto largo sin bucles, y aplica las ediciones de ciberseguridad y desbloqueo unicamente sobre los 160 modulos no recurrentes (QSA y `shared_expert`). El checkpoint se distribuye en cuantizacion de 5 bits para los expertos enrutados (grupo de 64, afina), con vision en BF16 y `lm_head` en 8 bits, ocupando aproximadamente 39,1 GiB en disco y unos 24,7 GiB residentes con offload SSD.

La ficha se publica con fecha de creacion 2026-12-19 y 218 descargas en el momento de la consulta. La licencia declarada es Apache 2.0, aunque el modelo incorpora pesos derivados de fine-tunes de terceros cuyas condiciones deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion QSA y capas recurrentes Gated DeltaNet (Frozen-GDN) |
| Parametros totales | 35B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | 3B (segun denominacion del modelo; recuento no verificado) |
| Longitud de contexto | 1M tokens (mencionado en la model card como contexto de la recurrencia) |
| Tipos de cuantizacion | 5-bit expertos enrutados (group_size=64, affine); 5-bit PLE (gs=32); 8-bit QSA/GDN/lm_head (gs=64); 8-bit shared_expert (gs=128); vision en BF16 |
| Idiomas soportados | No disponibles de forma oficial; incluye correcciones especificas para coreano y CJK |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 10 shards, ~48,7 GB de payload tensorial |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE hibrida de tipo Qwen4: combina atencion QSA (Quasi-Sparse Attention) en 40 modulos no recurrentes con 30 capas recurrentes Gated DeltaNet (150 modulos `linear_attn`), lo que permite mantener contexto de hasta 1M tokens con recurrencia lineal y trazas de razonamiento mas cortas (etiquetas think). Sobre el tronco `ukisai/Swift-Qwen4-35B-A3B` se aplica un merge ortogonal en FP64 con proyeccion `(I - Q Q^T)` para proteger los subespacios de los componentes fusionados.

Las ediciones de ciberseguridad provienen de dos fuentes: `Blackfrost-AI/Cyber-Frost-35B` (red-team, reversing, bug-hunting, con rango 32 SVD y pesos 0,35 en QSA y 0,25 en `shared_expert`) y `rezraf/Qwen4-35B-A3B-Cyber` v3 (blue-team, AppSec, YARA y GRPO anti-bucle, con escala 0,80). El desbloqueo proviene de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (44 escritores BF16, top-6 direcciones SVD de Heretic protegidas). Las correcciones multilingues combinan `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2, con proyeccion FP64 `u_lang` sobre 50 escritores no recurrentes para eliminar fugas de contenido Han.

La verificacion estatica reportada indica 3.260 claves tensoriales en 10 shards, 528 arrays parcheados (176 modulos x 3), 2.084 tensores no modificados byte-identicos y una fidelidad de cuantizacion 8-bit con coseno minimo de 0,999885 y medio de 0,999944. La envolvente de norma zero-loop de los 160 modulos Dual-Cyber tiene `rel_L2` minimo 0,091 %, mediana 0,303 % y maximo 0,721 %.

## Capacidades

- Generacion de texto y razonamiento conciso con trazas de pensamiento mas cortas (etiquetas think).
- Capacidades de vision: pipeline `image-text-to-text`, con torre de vision en BF16.
- Ciberseguridad de doble uso: red-team (reversing, bug-hunting, CTF), blue-team (AppSec, reglas YARA, SecOps) y purple-team.
- Soporte de tool calling y function calling (heredado de Fable-5 Coding/Tool-Use, segun la model card).
- Razonamiento multi-paso y agentes, con GRPO anti-bucle entrenado sobre los modulos no recurrentes.
- Capacidades multilingues con correccion anti-fuga para coreano y CJK.
- Contexto largo de hasta 1M tokens gracias a la recurrencia Gated DeltaNet congelada.
- Modo sin censura (Heretic) para investigacion local no alineada.
- Multi-Token Prediction (MTP) con 1.207 parametros en 8 bits para decodificacion especulativa.
- Compatibilidad con decodificacion especulativa dflash2 (segun tags).

## Casos de uso

- Laboratorios de seguridad autorizados y CTF: el modelo puede generar y analizar exploits, payloads y tecnicas de reversing en entornos controlados, aprovechando el fine-tune Cyber-Frost y rezraf v3 con GRPO anti-bucle para evitar bucles infinitos en tareas de analisis.
- Generacion de reglas YARA y deteccion Blue Team: el componente rezraf Cyber v3 (SecBench EN 83,0 % Q4 / 78,0 % BF16, Rook-SecOps 96,1 %) permite redactar firmas de deteccion y reglas de AppSec con cobertura de casos reales.
- Analisis de logs y SecOps: con SecLog-Bench reportado en 36,1 % y contexto de 1M tokens, el modelo puede procesar trazas extensas de eventos de seguridad y correlacionar alertas en una sola pasada.
- Asistente de codigo con tool calling en pipelines CI/CD: hereda capacidades de Fable-5 Coding/Tool-Use y puede integrarse en flujos de revision de codigo, generacion de parches y ejecucion de herramientas.
- Razonamiento multilingue para mercados coreanos y CJK: la correccion anti-fuga Han (0 fugas reportadas) lo hace adecuado para aplicaciones en coreano y chino donde otros modelos filtran tokens del idioma equivocado.
- Investigacion local en Apple Silicon: con ~24,7 GiB residentes y offload SSD, puede ejecutarse en Macs con 36-48 GB de memoria unificada para prototipado y evaluacion sin GPU dedicada.
- Analisis de imagenes en contexto de seguridad: el pipeline image-text-to-text permite interpretar capturas de pantalla, diagramas de red o capturas de trafico en tareas de documentacion y triaje.
- Evaluacion de robustez y red-teaming de otros modelos: el modo Heretic permite generar prompts adversarios y estudiar comportamientos de rechazo sin las restricciones habituales.

## Benchmarks y rendimiento

Los unicos datos de benchmarks disponibles provienen de los modelos base fusionados, no del checkpoint final:

| Benchmark | Modelo | Resultado |
|---|---|---|
| SecBench EN (Q4) | rezraf/Qwen4-35B-A3B-Cyber v3 | 83,0 % |
| SecBench EN (BF16) | rezraf/Qwen4-35B-A3B-Cyber v3 | 78,0 % |
| Rook-SecOps | rezraf/Qwen4-35B-A3B-Cyber v3 | 96,1 % |
| SecLog-Bench | rezraf/Qwen4-35B-A3B-Cyber v3 | 36,1 % |
| Bucles (loops) | rezraf/Qwen4-35B-A3B-Cyber v3 | 0 |

No se han publicado resultados de benchmarks del checkpoint final en la informacion disponible. Los datos de fidelidad de cuantizacion (coseno 0,999885 minimo, 0,999944 medio) y de norma zero-loop (rel_L2 maximo 0,721 %) son metricas de verificacion del merge, no de rendimiento en tareas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~39,1 GiB en disco para el checkpoint completo; ~24,7 GiB residentes con offload SSD de PLE.
- GPU recomendadas: no disponibles de forma especifica; el formato MLX esta orientado a Apple Silicon.
- Cabe en consumer GPU: el formato MLX no esta pensado para GPU NVIDIA; en Apple Silicon se recomienda un rango de 36-48 GB de memoria unificada (M2 Max, M3 Max, M4 Pro/Max).
- Opciones de despliegue: MLX (libreria nativa del checkpoint), con soporte de decodificacion especulativa MTP y dflash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp | 35B totales / 3B activos | 1M tokens | MoE hibrida, ciberseguridad dual, sin censura, MLX | Apache 2.0 | Hugging Face, 218 descargas |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | 1M tokens (heredado) | MoE hibrida base, razonamiento conciso | No disponible en la informacion | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | 35B totales / 3B activos | No disponible | MoE hibrida, ciberseguridad blue-team + GRPO | No disponible en la informacion | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 35B totales / 3B activos | No disponible | MoE hibrida, red-team y reversing | No disponible en la informacion | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / 3B activos | No disponible | MoE hibrida, desbloqueo Heretic | No disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos base declarados; no se dispone de datos de benchmarks comunes ni de modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo incorpora pesos derivados de fine-tunes de terceros (Cyber-Frost, rezraf Cyber, Heretic, LoRA multilingues) bajo licencia Apache 2.0 declarada; las condiciones reales de cada componente deben verificarse antes de uso comercial.
- El checkpoint esta explicitamente desbloqueado (Heretic) y orientado a ciberseguridad ofensiva; no debe exponerse sin filtros a usuarios finales no confiables.
- Riesgo de alucinacion en tareas de seguridad: los benchmarks del componente rezraf muestran SecLog-Bench en 36,1 %, lo que indica margen de mejora en analisis de logs.
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte documentado para GPU NVIDIA ni para frameworks como vLLM o TGI.
- La cuantizacion de 5 bits en expertos enrutados introduce perdida respecto a BF16 (coseno ~0,9989-0,9990), lo que puede afectar a tareas de precision numerica.
- El contexto de 1M tokens depende de la recurrencia Gated DeltaNet congelada; el comportamiento efectivo en tareas de recuperacion a esa longitud no esta verificado con benchmarks.
- La correccion multilingue se centra en coreano y CJK; el rendimiento en otros idiomas (castellano incluido) no esta documentado.
- El recuento de parametros (35B/3B) no esta verificado y procede de la denominacion del modelo.
- El modelo tiene 0 likes y 218 descargas, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Modelo base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- rezraf Cyber v3: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- MLX oQ5e-mtp: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp
- LoRA anti-fuga: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Checkpoint previo del autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
