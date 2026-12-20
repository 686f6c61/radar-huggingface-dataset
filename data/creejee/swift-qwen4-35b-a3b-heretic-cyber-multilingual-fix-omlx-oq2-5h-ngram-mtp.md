# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp es una cuantizacion de 2 bits (tier `oQ2.5h`) de un modelo MoE de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos, derivado de la familia Qwen4-MoE. Lo publica el usuario CreeJee en Hugging Face como un "graft" de una sola pasada sobre `Jundot/Qwen4-35B-A3B-oQ2.5h-ngram-mtp`, combinando cinco modelos base y LoRAs: Swift (razonamiento conciso), Baguvics y LPFchan v3.2 (correccion de fugas de caracteres CJK), OS-Software Heretic (reduccion direccional de rechazos) y Dual-Cyber v4 (Cyber-Frost-35B y rezraf Cyber v3).

El resultado es un modelo multimodal (pipeline `image-text-to-text`, con encoder de vision) orientado a ciberseguridad ofensiva y defensiva (red-team, blue-team, AppSec, reglas YARA), sin censura ("abliterated"/"uncensored") y con soporte multilingue reforzado. Su interes practico esta en el formato: usa `oqh-trellis` v2 de oMLX, exclusivo de Apple Silicon, con una tabla N-gram PLE en BF16 de 41,0 GB que se descarga a SSD y consume 0 GB de RAM residente, dejando solo unos 15,1 GB de pesos residentes en memoria unificada.

No es un modelo de proposito general para produccion en servidores Linux/NVIDIA: requiere oMLX v0.8.6rc2+ con motor MLX in-process, `trust_remote_code`, offload SSD de N-gram y decodificacion especulativa MTP activada. Incompatible con llama.cpp, vLLM, TGI o `mlx-lm` estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con capas GDN (frozen-GDN), encoder de vision, cabeza MTP y tabla PLE N-gram; formato `oqh-trellis` v2 (Metal Trellis `t6`, 8-bit affine en `lm_head` con `gs=64`) |
| Parametros totales | ~35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (segun nombre `A3B`; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Tier `oQ2.5h` (2,5 bits efectivos en expertos enrutados con Trellis `t6`); `lm_head` en 8-bit affine `gs=64`; tabla PLE N-gram en BF16 sin cuantizar; existen tiers hermanos `oQ2h`, `oQ3h`, `oQ4h`, `oQ6h` |
| Idiomas soportados | no disponibles (etiquetas: `multilingual-fix`, `korean`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (15 shards, ~56,1 GB totales; 8 shards de PLE BF16 de 41,0 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35B totales y ~3B activos, con capas de atencion y GDN (Gated Delta Network) congeladas en su mayoria (`150` modulos GDN frozen de `160` no recurrentes), encoder de vision y una cabeza MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion usa el formato propietario `oqh-trellis` v2 de oMLX con kernels Metal Trellis (`t6`) y un `imatrix` de cobertura de expertos del 99,96% sobre 1024 muestras en el modelo base `Jundot`.

El "graft" se aplica en una sola pasada en FP32/FP64 sobre los pesos cuantizados, con verificacion de coseno: `lm_head` (8-bit affine, `gs=64`) recibe Swift BF16 + LPFchan v3.2 (`r=37`, `scale=0.80`, cos 0.99879 en 223.789 filas activas); atencion/GDN estandar (130 modulos `>=128` filas `t6`/8-bit y 60 `in_proj_a/b`) recibe Swift BF16 + Baguvics (`r=16`, `scale=1.0`, cos minimo 0.999844); 44 escritores `L18..39` reciben OS-Software Heretic BF16; y 160 modulos no recurrentes reciben Dual-Cyber v4 (SVD rango 32 de Cyber-Frost-35B con Arm-1 restado, rezraf@v3 `r=32` `scale=0.80` y proyeccion ortogonal FP64). Los expertos enrutados `switch_mlp`, la cabeza MTP, el encoder de vision y los 8 shards PLE BF16 son byte-identicos al modelo `Jundot`.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento conciso (heredado de Swift).
- Capacidades multimodales de imagen a texto (`image-text-to-text`) mediante encoder de vision.
- Soporte multilingue reforzado, con correccion anti-fuga de caracteres CJK y enfasis en coreano.
- Ciberseguridad: analisis de vulnerabilidades, red-team, blue-team, purple-team, AppSec y generacion de reglas YARA.
- Reduccion direccional de rechazos ("Heretic"/"abliterated"), orientada a investigacion autorizada.
- Decodificacion especulativa mediante cabeza MTP (`mtp_enabled: true`).
- Tabla PLE N-gram en BF16 para precision de tokens raros, multilingue y codigo, con offload a SSD.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Auditoria de codigo con enfoque AppSec: el modelo puede revisar fragmentos de codigo y proponer vectores de ataque o parches, aprovechando el ajuste Dual-Cyber v4 sobre modulos no recurrentes y su ventana de contexto (longitud no disponible).
- Generacion de reglas YARA y firmas de deteccion: la etiqueta `yara` y el ajuste blue-team lo hacen adecuado para redactar reglas a partir de muestras o descripciones de malware en laboratorios controlados.
- Laboratorios de CTF y red-team: la reduccion de rechazos permite explorar tecnicas ofensivas en entornos autorizados sin que el modelo se bloquee en consultas tecnicas legitimas.
- Analisis de imagenes tecnicas: al ser `image-text-to-text`, puede describir capturas de paneles, diagramas de red o trazas para apoyar tareas de triaje.
- Asistencia multilingue en coreano y otros idiomas: el fix anti-CJK-leak y el enfasis en coreano permiten conversaciones y generacion de documentacion tecnica en esos idiomas.
- Razonamiento conciso en local sobre Apple Silicon: con ~15,1 GB de pesos residentes y 24 GB+ de memoria unificada, es viable en un Mac para tareas de analisis sin depender de la nube.
- Investigacion de seguridad con datos sensibles: al ejecutarse en local con oMLX, permite procesar muestras o logs que no pueden salir a un servicio externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM residente estimada: ~15,1 GB de pesos residentes para el tier `oQ2.5h`; la tabla PLE N-gram BF16 de 41,0 GB se descarga a SSD y consume 0 GB de RAM con `qwen4_ple_ssd_offload: true`.
- Memoria unificada recomendada: 24 GB+ en Mac (Apple Silicon).
- GPU recomendadas: exclusivamente Apple Silicon con Metal; no compatible con NVIDIA (A100, H100, RTX 4090) porque los kernels Metal Trellis de `oQh v2` no existen fuera de oMLX.
- Cabe en consumer GPU: no en GPUs NVIDIA; si en Mac con 24 GB+ de memoria unificada.
- Opciones de despliegue: oMLX v0.8.6rc2+ (v0.8.7+ recomendado) con motor MLX in-process (`external_engine: None`), `trust_remote_code: true`, `qwen4_ple_ssd_offload: true` y `mtp_enabled: true`. No compatible con `Splash`, `mlx-lm` estandar, llama.cpp, vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`oQ2.5h-ngram-mtp`) | ~35B totales / ~3B activos | no disponible | oQ2.5h (Trellis t6) + PLE BF16 | apache-2.0 | Solo oMLX (Apple Silicon) |
| Tier hermano `oQ2h-ngram-mtp` | ~35B / ~3B | no disponible | oQ2h | apache-2.0 | Solo oMLX; ~14,6 GB residentes |
| Tier hermano `oQ4h-ngram-mtp` | ~35B / ~3B | no disponible | oQ4h | apache-2.0 | Solo oMLX; ~22,4 GB residentes |
| `Jundot/Qwen4-35B-A3B-oQ2.5h-ngram-mtp` (base) | ~35B / ~3B | no disponible | oQ2.5h + PLE BF16 | apache-2.0 | Solo oMLX; sin ajustes Heretic/Cyber |

Los tiers hermanos permiten subir precision (oQ3h, oQ4h, oQ6h) a cambio de mas memoria residente (18,2 / 22,4 / 30,6 GB). No se dispone de comparativa con modelos de otra familia porque el formato es exclusivo de oMLX.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion; la reduccion de rechazos ("Heretic") puede aumentar la probabilidad de respuestas daninas si se usa fuera de contextos autorizados.
- Riesgo de alucinacion: no se han publicado evaluaciones; un modelo de 3B activos cuantizado a 2,5 bits tiene riesgo elevado de errores factuales y de codigo.
- Limitaciones de contexto o idioma: longitud de contexto no disponible; el soporte multilingue esta etiquetado pero sin evaluacion publicada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo esta liberado explicitamente para investigacion de seguridad autorizada; el autor advierte contra usos no autorizados.
- Caveat de produccion: requiere oMLX v0.8.6rc2+ con `trust_remote_code: true`, lo que implica ejecutar codigo remoto; no es desplegable en infraestructura NVIDIA/Linux estandar.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM; el repo ocupa 56,0 GB en disco por los shards PLE BF16.
- El modelo es un "graft" de cinco fuentes distintas con verificacion coseno, pero sin evaluacion funcional publicada de que las capacidades combinadas se preserven.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp
- Modelo base cuantizado: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2.5h-ngram-mtp
- Swift base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA anti-fuga CJK: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Heretic uncensored: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Cyber v3: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Tiers hermanos: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ2h-ngram-mtp , https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ3h-ngram-mtp , https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ4h-ngram-mtp , https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ6h-ngram-mtp
