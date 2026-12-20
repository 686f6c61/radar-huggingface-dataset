# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen
Este checkpoint es un merge de pesos en formato MLX (6 bits en los expertos enrutados, variante `oQ6e-mtp`) construido por el usuario CreeJee a partir de siete modelos base derivados de la familia Qwen4-35B-A3B. Combina tres ejes: razonamiento conciso tipo "Swift", eliminación de rechazos mediante la técnica Heretic (abliterated/uncensored) y especialización dual en ciberseguridad ofensiva y defensiva (red-team, reversing, AppSec, reglas YARA).

El modelo parte de una arquitectura MoE con capas recurrentes Gated DeltaNet congeladas durante las ediciones de ciberseguridad, lo que según el autor preserva el comportamiento de contexto largo sin bucles. Se distribuye en 10 shards safetensors con un payload total de tensor de 48.716.665.466 bytes y un tamaño de repositorio de 82,3 GB, y está pensado para ejecutarse en Apple Silicon mediante MLX.

Su relevancia actual radica en que agrupa en un único checkpoint capacidades que normalmente requieren varios modelos: razonamiento con etiquetas think, visión (pipeline `image-text-to-text`), corrección de fugas multilingües (especialmente coreano/CJK) y conocimiento específico de seguridad, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Qwen4 con capas recurrentes Gated DeltaNet (`linear_attn`) y módulos QSA + `shared_expert`; 150 módulos `linear_attn` y 40 QSA según la model card |
| Parametros totales | 35B en la denominación del modelo; recuento no verificado por Hugging Face |
| Parametros activos | A3B (aproximadamente 3B activos según la denominación); no disponible el desglose oficial |
| Longitud de contexto | 1M tokens (mencionado en la model card como "1M-context recurrence") |
| Tipos de cuantizacion | 6 bits en expertos enrutados (`oQ6e-mtp`), `lm_head` en 8 bits; el resto en BF16 según la descripción del merge |
| Idiomas soportados | No disponibles de forma oficial; la model card menciona corrección multilingüe con foco en coreano/CJK |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, 3.260 claves, 48.716.665.466 bytes de payload |

## Arquitectura y entrenamiento
El modelo es un merge de pesos (no un entrenamiento desde cero) que combina siete checkpoints: `ukisai/Swift-Qwen4-35B-A3B` como tronco de razonamiento conciso, `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` para reducción de rechazos (44 escritores 2D en capas L18..L39), `Blackfrost-AI/Cyber-Frost-35B` y `rezraf/Qwen4-35B-A3B-Cyber` para ciberseguridad dual, `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` para corrección de fugas lingüísticas, y `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp` como esqueleto cuantizado.

La innovación técnica declarada es una proyección ortogonal en FP64 sobre subespacios duales: las 150 capas recurrentes `linear_attn` se mantienen congeladas frente a las ediciones de ciberseguridad (16 de ellas `out_proj` byte-idénticas), mientras que los 160 módulos no recurrentes (QSA y `shared_expert`) reciben la mezcla con escalas diferenciadas (QSA 0,35; `shared_expert` 0,25; `linear_attn` 0,0). La model card reporta una residual máxima de proyección de 1,63e-16, una cosine de pesos tras el parcheo de 176 módulos de 0,999944 de media (mínimo 0,999885) y una envolvente de norma rel_L2 entre 0,091 % y 0,721 %. No se documentan datos de entrenamiento (número de tokens, composición del dataset ni si hubo RLHF/DPO) más allá de referencias al método Dr. GRPO en el modelo upstream `rezraf`.

## Capacidades
- Generación de texto y razonamiento conciso con etiquetas think (traza más corta que el modelo base, según la model card).
- Capacidades de visión: el pipeline es `image-text-to-text`, con soporte de entrada de imagen y texto.
- Conocimiento de ciberseguridad ofensiva: red-team, reversing, bug-hunting y análisis de vulnerabilidades.
- Conocimiento de ciberseguridad defensiva: AppSec, generación de reglas YARA y detección estilo Blue Team.
- Modo "purple team": combinación de perspectivas ofensiva y defensiva en un mismo checkpoint.
- Reducción de rechazos (uncensored/abliterated) mediante la técnica Heretic.
- Corrección multilingüe con protección anti-fuga en coreano y CJK.
- Contexto largo de hasta 1M tokens con recurrencia Gated DeltaNet sin bucles declarados.
- Soporte de tool calling y uso de herramientas según la model card (referencia a "Fable-5 Coding/Tool-Use" en el upstream `rezraf`).
- Capacidad de agentes y razonamiento multi-paso implícita en el contexto largo y el modo de razonamiento.

## Casos de uso
- Análisis de vulnerabilidades en laboratorio autorizado: el modelo puede revisar fragmentos de código y binarios para identificar patrones de explotación, apoyándose en su ajuste específico de reversing y bug-hunting.
- Generación de reglas YARA y firmas de detección: útil para equipos Blue Team que necesitan producir reglas a partir de muestras o descripciones de malware, con el ajuste defensivo de `rezraf Cyber`.
- Ejercicios de red-team y CTF: el modelo mantiene conocimiento ofensivo sin los rechazos habituales, adecuado para entornos controlados de formación y competición.
- Revisión de seguridad de aplicaciones (AppSec): integrable en pipelines de revisión de código para señalar patrones inseguros y proponer mitigaciones, gracias a su conocimiento de AppSec y tool calling.
- Asistente local en Apple Silicon para investigación de seguridad: al estar en formato MLX con cuantización 6 bits en expertos, puede ejecutarse en equipos Mac con memoria unificada suficiente, con un consumo residente declarado de aproximadamente 28,7 GiB usando offload SSD de PLE.
- Análisis multilingüe de documentación técnica: la corrección anti-fuga en coreano y CJK permite procesar informes y documentación en esos idiomas sin contaminación de contenido.
- Razonamiento con contexto largo sobre expedientes de incidentes: la ventana de 1M tokens permite cargar logs extensos y correlacionar eventos en una sola pasada.
- Investigación de alineamiento y comportamiento de modelos: al ser un modelo abliterated, sirve como objeto de estudio para medir efectos de la reducción de rechazos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks propios del modelo fusionado en la información disponible. La model card cita métricas de los modelos upstream, que se recogen a continuación como referencia y no como rendimiento verificado de este checkpoint:

| Metrica | Valor | Origen |
|---|---|---|
| SecBench EN (Q4) | 83,0 % | `rezraf/Qwen4-35B-A3B-Cyber` v3 |
| SecBench EN (BF16) | 78,0 % | `rezraf/Qwen4-35B-A3B-Cyber` v3 |
| Rook-SecOps | 96,1 % | `rezraf/Qwen4-35B-A3B-Cyber` v3 |
| SecLog-Bench | 36,1 % | `rezraf/Qwen4-35B-A3B-Cyber` v3 |
| Bucles detectados | 0 | `rezraf/Qwen4-35B-A3B-Cyber` v3 |
| Cosine de pesos tras parcheo (176 módulos) | 0,999944 media / 0,999885 mín. | Verificación del merge |
| Residual máxima de proyección FP64 | 1,63e-16 | Verificación del merge |

## Requisitos de hardware
- VRAM/memoria estimada: la model card indica aproximadamente 45,4 GiB en disco y aproximadamente 28,7 GiB residentes con offload SSD de PLE; el repositorio completo ocupa 82,3 GB.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (chips de la serie M con memoria unificada); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada de 32 GB o superior, siempre que se use el offload de PLE; en 24 GB no hay datos que confirmen que quepa.
- Opciones de despliegue: MLX (librería `mlx`), con verificación del autor en "Splash 1.7.6" sobre Apple Silicon; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (CreeJee Swift-Qwen4-35B-A3B Heretic-Cyber-MLX) | 35B (A3B) | 1M | Razonamiento + uncensored + ciberseguridad dual + multilingüe, MLX 6-bit | Apache 2.0 | Hugging Face, 1.023 descargas |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B (A3B) | 1M | Razonamiento conciso, sin especialización en seguridad | no disponible | Hugging Face |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` | 35B (A3B) | 1M | Reducción de rechazos (Heretic) | no disponible | Hugging Face |
| `rezraf/Qwen4-35B-A3B-Cyber` | 35B (A3B) | no disponible | Ciberseguridad ofensiva/defensiva con GRPO | no disponible | Hugging Face |

## Limitaciones y advertencias
- El modelo está explícitamente abliterated y uncensored: la model card advierte de que no debe exponerse sin filtros a usuarios finales no confiables.
- Uso restringido a investigación de seguridad autorizada, análisis de vulnerabilidades, reglas Blue Team, laboratorios CTF/red-team e investigación local no alineada.
- Riesgo elevado de alucinación en contenido técnico de seguridad: al combinar varios fine-tunes de dominio, las respuestas pueden mezclar conocimiento de distintos upstreams.
- Los benchmarks citados pertenecen a los modelos base, no al merge; el rendimiento real de este checkpoint no está verificado de forma independiente.
- El recuento de parámetros de 35B/A3B no está verificado por Hugging Face y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La licencia Apache 2.0 aplica al checkpoint, pero los modelos base pueden tener condiciones adicionales no detalladas en la información disponible.
- Compatibilidad limitada al ecosistema MLX/Apple Silicon; no hay documentación de despliegue en GPU NVIDIA ni en servidores x86.
- La corrección multilingüe se centra en coreano y CJK; el soporte para otros idiomas no está documentado.
- El tamaño del repositorio (82,3 GB) y los 10 shards complican la descarga y el almacenamiento en entornos con espacio limitado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Modelo base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo base Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo base Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Modelo base MLX oQ6e-mtp: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- LoRA de corrección de fugas: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Checkpoint previo del mismo autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
