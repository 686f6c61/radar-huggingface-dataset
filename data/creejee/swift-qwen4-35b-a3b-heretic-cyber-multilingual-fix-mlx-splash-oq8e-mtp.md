# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic-Cyber-Multilingual-Fix MLX Splash (oQ8e-mtp) es un checkpoint derivado y fusionado de la familia Qwen4-35B-A3B, publicado por el usuario CreeJee y orientado a Apple Silicon mediante la librería MLX. Combina en un único modelo de mezcla de expertos (MoE) varias ramas: razonamiento conciso del tronco Swift, eliminación de rechazos de tipo Heretic, ajuste fino dual de ciberseguridad (red-team y blue-team/AppSec con YARA) y correcciones multilingües anti-fuga para coreano y CJK. El resultado es un modelo de 35B parámetros totales con 3B activos aproximadamente (según el nombre y la arquitectura Qwen4 MoE) que conserva la recurrencia Gated DeltaNet congelada para mantener contexto largo sin bucles.

Su relevancia ahora radica en que demuestra una técnica de fusión ortogonal en FP64 que combina múltiples fine-tunes sin degradar la recurrencia ni reintroducir rechazos, y en que ofrece una variante cuantizada de 8 bits (oQ8e-mtp) pensada para ejecutarse en Mac con memoria unificada. Incluye además decodificación especulativa mediante módulos MTP y capacidad de visión (pipeline image-text-to-text). La licencia Apache 2.0 y el aviso explícito del autor sobre uso autorizado en seguridad lo convierten en una referencia para laboratorios locales de investigación ofensiva y defensiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas recurrentes Gated DeltaNet y módulos de atención QSA |
| Parametros totales | 35B (según denominación del checkpoint; recuento sin verificar) |
| Parametros activos | 3B (según denominación «A3B»; no disponible de forma verificada) |
| Longitud de contexto | Hasta 1M tokens reportados por el autor (recurrencia «Zero-Loop») |
| Tipos de cuantizacion | 8 bits (MLX oQ8e-mtp); el repo incluye también shards MLX |
| Idiomas soportados | No disponibles; el autor menciona correcciones específicas para coreano y CJK |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (13 shards, ~57,8 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es una fusión ortogonal multi-subespacio sobre el tronco Swift-Qwen4-35B-A3B. La arquitectura subyacente es Qwen4 MoE con capas recurrentes Gated DeltaNet (lineal, tipo SSM) y módulos de atención QSA. El autor congela el 100 % de los módulos recurrentes `linear_attn` (150 módulos; 16 de ellos `linear_attn.out_proj` procedentes de Heretic+Baguvics y 134 sin tocar) para preservar la recurrencia sin bucles a 1M de contexto, y aplica las ediciones de ciberseguridad únicamente sobre los 160 módulos no recurrentes (QSA y shared_expert). Las contribuciones de cada rama se ponderan de forma distinta: QSA con peso 0,35 y shared_expert con 0,25 para Cyber-Frost; escala 0,80 para rezraf; 1,0 para atención de las correcciones multilingües y 0,80 para `lm_head` de 8 bits. Los escritores 2D BF16 de Heretic se protegen con proyección ortogonal FP64 `(I - Q Q^T)` sobre las seis direcciones SVD principales.

El entrenamiento combina varios fine-tunes ya existentes: Cyber-Frost (red-team, reversing, bug-hunting), rezraf v3 con GRPO de código y uso de herramientas (zero-loop, SecBench EN 83 % en Q4 y 78 % en BF16), Heretic (eliminación de rechazos con 44 escritores), y correcciones anti-fuga de coreano/CJK procedentes de Baguvics y LPFchan v3.2. Los residuos de proyección ortogonal medidos son de máximo 1,63e-16 en FP64, y la envolvente de norma relativa L2 combinada se sitúa entre el 0,091 % mínimo, el 0,303 % mediano y el 0,721 % máximo. La near-ortogonalidad entre Cyber-Frost y rezraf v3 se mide con coseno medio de 0,007137. Incluye módulos MTP (multi-token prediction) para decodificación especulativa, con etiqueta `dflash2` en el autor.

## Capacidades

- Generación de texto y razonamiento conciso con trazas cortas mediante etiquetas think.
- Visión e imagen-texto (pipeline image-text-to-text), apto para tareas multimodales.
- Ciberseguridad ofensiva (red-team): reversing, bug-hunting, análisis de vulnerabilidades.
- Ciberseguridad defensiva (blue-team): reglas YARA, AppSec, detección log (SecLog-Bench).
- Modo «purple-team» con fusión de capacidades ofensivas y defensivas en una misma pasada.
- Contexto largo de hasta 1M tokens con recurrencia Gated DeltaNet sin bucles.
- Capacidades multilingües con corrección específica anti-fuga para coreano y CJK.
- Compatibilidad con tool calling y flujos agénticos (heredada del ajuste Fable-5 Coding/Tool-Use).
- Supresión de rechazos (estilo abliterated/Heretic) para uso en investigación no filtrada.
- Modo sin censura orientado a laboratorio de seguridad autorizado.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio: el modelo combina ajuste de bug-hunting con eliminación de rechazos para revisar código y hallar debilidades sin que el modelo se niegue a analizar código malicioso en un entorno controlado.
- Generación de reglas YARA y detección defensiva: los ajustes de rezraf (GRPO anti-bucle) y Cyber-Frost aportan cobertura de blue-team y AppSec, útil para pipelines de detección y respuesta.
- Ejercicios de red-team y CTF: la rama cyber sumada a la supresión de rechazos permite simular adversarios y planificar ataques sin interferencias de filtros en laboratorio.
- Análisis de logs y telemetría de seguridad: la especificación SecLog-Bench de rezraf v3 sugiere uso plausible en investigación de incidentes sobre grandes volúmenes de log con contexto extendido.
- Investigación multimodal local: al soportar image-text-to-text, se puede emplear en análisis de capturas, diagramas y documentación técnica con modelos de visión en Apple Silicon.
- Asistencia multilingüe con contexto largo: la corrección anti-fuga coreana y la ventana de 1M tokens lo hacen apto para resúmenes y extracción en coreano o CJK sin contaminación cruzada.
- Evaluación de técnica de fusión ortogonal: desarrolladores de IA pueden reproducir la técnica de merge de FP64 y medir envolventes de norma sobre sus propios checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos del modelo fusionado en la información disponible. El autor reporta cifras heredadas del modelo rezraf v3 upstream: SecBench EN 83,0 % en Q4 y 78,0 % en BF16, Rook-SecOps 96,1 %, SecLog-Bench 36,1 % y 0 bucles. El danés/norma relativos medidos en la fusión incluyen el coseno medio Cyber-Frost vs rezraf v3 de 0,006322 y 0,007137, y una envolvente zero-loop con rel_L2 máximo de 0,721 %.

## Requisitos de hardware

- Envolvente MLX: el repo pesa ~57,8 GiB en disco y unos 36,3 GiB residentes con PLE SSD Offload, lo que sugiere unas necesidades de memoria en inferencia alrededor de 36 GiB efectivos para el checkpoint oQ8e-mtp.
- Mac recomendados: Apple Silicon con memoria unificada de 64 GB o superior; el reparto SSD de PLE permite acercarse a 36–48 GB de RAM.
- En GPU NVIDIA no está optimizado (librería MLX), por lo que no hay cifras propias de VRAM; para despliegue fuera de Apple Silicon conviene acudir a las variantes GGUF (GSQ-RCO, Unsloth UD) publicadas por el mismo autor.
- Opciones de despliegue MLX: MLX-LM y el runtime MLX de Apple; variantes GGUF para llama.cpp/Ollama/LM Studio; las variantes Unified oMLX y Strata/Basalt del autor son también opciones de despliegue.
- Latencia y throughput: no disponibles de forma numérica; el modo 8 bits y la decodificación especulativa por MTP están pensados para reducir la latencia comparado con BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp | 35B totales / 3B activos (sin verificar) | 1M tokens (recurrente) | Apache 2.0 | Heretic + dual-cyber + multilingüe, MLX 8 bits | Repo Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | Tronco de razonamiento conciso Swift | Repo Hugging Face (upstream) |
| Blackfrost-AI/Cyber-Frost-35B | 35B | no disponible | no disponible | Cyber red-team | Upstream |
| rezraf/Qwen4-35B-A3B-Cyber (v3) | 35B | no disponible | no disponible | Cyber blue-team / GRPO | Upstream |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B | no disponible | no disponible | Supresión de rechazos | Upstream |

## Limitaciones y advertencias

- Riesgo de contenido inapropiado: el autor advierte explícitamente que no debe exponerse sin filtro a usuarios finales no confiables.
- Sesgos y alucinaciones: al combinar varios fine-tunes y eliminar mecanismos de rechazo, el modelo puede producir contenido plausible pero incorrecto en ciberseguridad (falsos positivos en YARA, recomendaciones inseguras).
- Licencia Apache 2.0 permite uso comercial, pero los checkpoints upstream incluidos en la fusión pueden tener sus propias condiciones; conviene revisar cada base model.
- Betas y límites de la fusión: la envolvente zero-loop y las proyecciones ortogonales se midieron en FP64 pero no hay garantías en cuantización 8 bits de que todos los módulos mantengan la ortogonalidad.
- Idiomas: no se ha verificado cobertura fuera de coreano/CJK; el resto de idiomas depende del tronco Qwen4 upstream.
- Plataforma: la librería MLX restringe el despliegue fuera de Apple Silicon; requiere recurrir a las variantes GGUF alternativas.
- Recuento de parámetros sin verificar por el autor; tampoco hay benchmarks independientes del modelo fusionado.
- Uso responsable: su uso previsto es de seguridad autorizada en laboratorio, y debe restringirse a entornos controlados.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Tronco base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Supresión de rechazos: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Red-team: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Blue-team/GRPO: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Fix multilingüe (Baguvics): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Fix multilingüe (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante MLX upstream: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Unified oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- GGUF Heretic-Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
