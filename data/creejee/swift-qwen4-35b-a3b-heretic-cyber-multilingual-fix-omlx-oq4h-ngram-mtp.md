# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ4h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic + Dual-Cyber (v4) Multilingual-Fix es un modelo derivado de la familia Qwen4 de 35B de parámetros totales con arquitectura MoE (35B-A3B indica 35B totales y 3B activos por token, según la nomenclatura del autor), publicado por el usuario CreeJee. Se trata de una fusión de múltiples variantes: el ajuste conciso de razonamiento de ukisai/Swift-Qwen4-35B-A3B, los parches anti-fuga CJK de Baguvics y LPFchan, la reducción de rechazos de OS-Software Heretic, y los ajustes de ciberseguridad de Blackfrost-AI Cyber-Frost-35B y rezraf/Qwen4-35B-A3B-Cyber. El resultado es un modelo multimodal (pipeline image-text-to-text) orientado a investigación de ciberseguridad autorizada.

La distribución concreta es un cuantizado de 4 bits en formato propietario oMLX `oQh v2` Trellis, con un motor de inferencia específico (oMLX v0.8.6rc2 o superior) y una tabla N-gram PLE en BF16 de 41,0 GB que se descarga a SSD y no ocupa RAM residente. Los pesos residentes reales son aproximadamente 22,4 GB, lo que permite ejecutarlo en Mac con 36 GB o más de memoria unificada. El repositorio completo ocupa 63,5 GB en disco.

Es relevante ahora porque combina varias técnicas de personalización (abliteration/refusal reduction, corrección multilingüe anti-fuga, ajuste ciber) sobre un modelo MoE multimodal de última generación, aunque su formato propietario y su dependencia de un runtime concreto limitan su portabilidad fuera del ecosistema MLX de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), multimodal image-text-to-text, con capas GDN (frozen-gdn) y MTP head |
| Parametros totales | 35B (según nomenclatura del ID; recuento sin verificar) |
| Parametros activos | 3B (A3B, según nomenclatura del ID; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4h (4 bits, Trellis t6), lm_head 8-bit affine (gs=64); familia disponible en oQ2h, oQ2.5h, oQ3h, oQ4h y oQ6h |
| Idiomas soportados | no disponible (etiqueta multilingual-fix y korean en tags) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato oMLX oqh-trellis v2, 16 shards) |

## Arquitectura y entrenamiento

El modelo parte de Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp, un cuantizado oQ4h con matriz de importancia (imatrix) de 1024 muestras y 99,96% de cobertura de expertos, en formato omlx_oqh versión 2. Sobre esa base se injertan en una sola pasada (single-pass FP32/FP64) los ajustes de los modelos base listados: el razonamiento conciso de Swift, los parches anti-fuga CJK de Baguvics y LPFchan v3.2, la reducción de rechazos Heretic en 44 módulos escritores de capas L18 a L39, y el ajuste Dual-Cyber v4 con 160 módulos no recurrentes y 150 módulos GDN congelados, aplicando SVD de rango 32 de Cyber-Frost-35B y rezraf@v3 con proyección ortogonal FP64.

Los expertos enrutados (switch_mlp), la cabeza MTP, el codificador de visión y los 8 shards de la tabla PLE N-gram en BF16 (41,0 GB) se mantienen byte a byte idénticos al modelo base Jundot. El autor reporta cosenos de similitud mínimos de 0,999844 en los módulos parcheados y 0,99879 en las filas activas de lm_head. La innovación técnica principal es el uso de una tabla N-gram PLE en BF16 descargada a SSD (0 GB de RAM residente) que preserva precisión en tokens raros, multilingüe y código, junto con decodificación especulativa MTP (Lightning MTP). No se dispone de datos sobre el número de tokens de entrenamiento ni de la composición del dataset.

## Capacidades

- Generación de texto, razonamiento conciso (estilo Swift) y código.
- Procesamiento multimodal image-text-to-text (codificador de visión incluido).
- Soporte multilingüe con correcciones anti-fuga CJK y énfasis en coreano.
- Capacidades de ciberseguridad: análisis de vulnerabilidades, reglas de detección blue-team, reglas YARA, ejercicios red-team y purple-team y AppSec.
- Modo sin censura (abliterated/heretic) con reducción direccional de rechazos.
- Decodificación especulativa mediante MTP (Multi-Token Prediction).
- No se especifica soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio autorizado: el modelo puede revisar fragmentos de código y proponer hipótesis de explotación en entornos CTF o red-team controlados, gracias al ajuste Dual-Cyber v4.
- Generación de reglas YARA y firmas de detección: útil para equipos blue-team que necesitan redactar reglas a partir de muestras o descripciones de malware.
- Revisión de seguridad de aplicaciones (AppSec): análisis estático asistido de código fuente para localizar patrones inseguros, aprovechando el ajuste cibernético y el soporte de código.
- Asistencia multilingüe en coreano y otros idiomas: la corrección anti-fuga CJK y el parche multilingüe reducen mezclas indeseadas de idiomas en respuestas largas.
- Investigación de alineación y seguridad de IA: al ser un modelo abliterated, sirve para estudiar el efecto de la reducción de rechazos sobre el comportamiento y la seguridad.
- Análisis de imágenes técnicas en contexto de seguridad: el pipeline image-text-to-text permite describir capturas de paneles, diagramas de red o interfaces de herramientas de seguridad.
- Experimentación local en Apple Silicon: con 22,4 GB de pesos residentes y descarga de la tabla PLE a SSD, es viable en Mac de 36 GB o más para prototipado sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM residente estimada: aproximadamente 22,4 GB para los pesos oQ4h; la tabla PLE N-gram BF16 de 41,0 GB se descarga a SSD y no consume RAM residente si se activa `qwen4_ple_ssd_offload`.
- Memoria unificada recomendada: 36 GB o más en Mac (el autor indica 36 GB+ para oQ4h; 24 GB+ para oQ2h/oQ2.5h; 32 GB+ para oQ3h; 48 GB+ para oQ6h).
- GPU: el formato oMLX oQh v2 Trellis requiere el motor MLX de Apple; no es compatible con Splash ni con mlx-lm estándar. No se indica soporte para GPU NVIDIA (A100, H100, RTX 4090).
- Despliegue: exclusivamente oMLX v0.8.6rc2+ (v0.8.7+ recomendado) con `external_engine: None`, `trust_remote_code: true`, `qwen4_ple_ssd_offload: true` y `mtp_enabled: true`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B Heretic-Cyber oQ4h (este) | 35B totales / 3B activos (sin verificar) | no disponible | oMLX oQh v2 Trellis, 4 bits | apache-2.0 | Solo ecosistema oMLX/MLX |
| Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp | 35B totales / 3B activos (sin verificar) | no disponible | oMLX oQh v2 Trellis, 4 bits | no disponible | oMLX/MLX |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | no disponible | MLX |
| Blackfrost-AI/Cyber-Frost-35B | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | no disponible | MLX |

Los cuatro son variantes de la misma familia Qwen4-35B-A3B; este modelo integra los ajustes de los tres anteriores en un único paquete cuantizado, a costa de depender de un runtime propietario.

## Limitaciones y advertencias

- El modelo está abliterated/uncensored: reduce los rechazos de forma direccional, lo que aumenta el riesgo de generar contenido dañino o inapropiado fuera de contextos de seguridad autorizados.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y los ajustes derivados pueden tener condiciones adicionales no detalladas en la información disponible.
- Formato propietario oMLX oQh v2: no ejecutable en vLLM, llama.cpp, Ollama ni TGI; requiere oMLX v0.8.6rc2+ y `trust_remote_code: true`, lo que implica ejecutar código remoto.
- El repositorio ocupa 63,5 GB en disco por la tabla PLE BF16 de 41,0 GB; sin la descarga a SSD activada, la memoria requerida sería inviable en equipos de consumo.
- El recuento de parámetros (35B/3B) procede del nombre del modelo y está sin verificar; no debe inferirse VRAM a partir de él.
- Sesgos conocidos: no disponibles.
- Longitud de contexto e idiomas exactos: no disponibles.
- El autor declara que el uso está destinado estrictamente a ingeniería de seguridad autorizada, análisis de vulnerabilidades, reglas blue-team y laboratorios CTF/red-team.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ4h-ngram-mtp
- Modelo base Jundot: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp
- Tier oQ2h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ2h-ngram-mtp
- Tier oQ2.5h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp
- Tier oQ3h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ3h-ngram-mtp
- Tier oQ6h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ6h-ngram-mtp
- Swift base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Corrección multilingüe LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Qwen4-35B-A3B-Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
