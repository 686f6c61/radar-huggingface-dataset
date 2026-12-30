# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic Multilingual-Fix MLX Splash (`oQ6e-mtp`) es una cuantización en 6 bits del modelo Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos. La publicación corre a cargo del usuario CreeJee, que parte de los modelos base `ukisai/Swift-Qwen4-35B-A3B`, `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp` y de los LoRA de corrección `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`.

El objetivo del modelo es ofrecer una versión sin filtros de rechazo (abliterated/heretic) y con correcciones de idioma, adaptada a Apple Silicon mediante el formato MLX y el runtime oMLX/Splash. Incluye capacidades de visión (pipeline `image-text-to-text`), decodificación especulativa mediante MTP (Multi-Token Prediction) y DFlash2, y una compresión selectiva de expertos a 6 bits.

Es relevante porque demuestra el ecosistema de fusiones y derivados no oficiales sobre modelos abiertos, permitiendo ejecutar un MoE de formato grande en equipos Mac con 48-64 GB de memoria unificada. La licencia declarada es Apache 2.0, aunque el propio autor advierte de que las protecciones de seguridad han sido reducidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, con módulos de visión y MTP |
| Parámetros totales | ~35B (35.000 millones) |
| Parámetros activos | ~3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits (oQ6e-mtp): expertos MoE en 6 bits, trunk/head/MTP en 8 bits, PLE en 6 bits; también existen variantes 3, 5 y 8 bits |
| Idiomas soportados | no disponibles (incluye corrección multilingüe vía LoRA) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors, 10 shards, ~45,4 GiB en disco |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE con 35B parámetros totales y 3B activos por token, lo que permite un coste de cómputo por token relativamente bajo pese al tamaño total. Sobre el modelo base se aplican fusiones en una sola pasada: los 44 tensores de proyección Heretic en BF16 (capas 18 a 39, sin tocar los 40 expertos enrutados) se fusionan con `Baguvics v1.0` en FP32, y posteriormente se cuantizan a 8 bits con `gs=64`. Según la model card, el coseno mínimo tras la cuantización es de 0,999932 (media 0,999956), lo que indica una degradación muy baja.

El término "Heretic v3" describe el proceso de ortogonalización de rechazos (refusal-orthogonalized), una técnica de abliteration que reduce la tendencia del modelo a negarse a responder. También se integran `LPFchan Multilingual-Fix v3.2` con `rank=37, scale=0.80` sobre `lm_head`, orientado a corregir fugas entre idiomas, y `Baguvics langleak-fix` con `scale=1.0`. El modelo conserva la cabecera de predicción multi-token (MTP) y se recomienda el modelo `RadixArk/Qwen4-35B-A3B-Dflash2` para decodificación especulativa.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. Tampoco se especifican las innovaciones de atención concreta.

## Capacidades

- Generación de texto conversacional multi-turno.
- Capacidades de visión: acepta imágenes además de texto (`image-text-to-text`).
- Razonamiento y modo agente (thinking/agent mode) con parámetros de muestreo recomendados (`temperature=0.75`, `top_p=0.90`).
- Decodificación especulativa mediante MTP y DFlash2.
- Corrección multilingüe mediante LoRA dedicado, con énfasis especial en coreano y mitigación de fugas entre idiomas.
- Reducción sustancial de rechazos de seguridad (comportamiento no censurado), útil para investigación de alineación.
- Cuantización para Apple Silicon con soporte de descarga en SSD de módulos PLE (`qwen4_ple_ssd_offload: true`).

## Casos de uso

- Evaluación de alineación y seguridad: el modelo sirve para estudiar cómo varía la tasa de rechazos tras aplicar técnicas de abliteration, comparando respuestas antes y después de fusionar los tensores Heretic.
- Escritura creativa sin filtros: permite generar narrativa exenta de negativas automáticas en entornos locales controlados, útil para autores que necesitan explorar temas que los modelos alineados rechazan.
- Procesamiento de imágenes y texto en Mac: con el pipeline `image-text-to-text`, se puede construir un asistente que describa o analice imágenes localmente en Apple Silicon sin enviar datos a la nube.
- Aplicaciones multilingües corregidas: gracias al LoRA Multilingual-Fix v3.2, es adecuado para sistemas que operan con varios idiomas y donde el modelo base tiende a filtrar contenido en el idioma equivocado, como atención al cliente o traducción.
- Investigación de cuantización MoE: el modelo y sus variantes (3, 5, 6 y 8 bits) permiten analizar cómo afecta la cuantización selectiva de expertos a la calidad de un MoE de 35B en memoria unificada.
- Despliegue local en equipos de escritorio Apple: con 48-64 GB de memoria unificada y PLE SSD offload, se puede ejecutar un modelo de ~45 GiB en disco con ~28,7 GiB residentes para tareas de razonamiento general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa ~45,4 GiB en disco y requiere ~28,7 GiB residentes con PLE SSD offload activado. El autor recomienda equipos Mac con 48-64 GB de memoria unificada. En Macs de 16-32 GB se recomienda activar `qwen4_ple_ssd_offload: true`.
- GPU recomendadas: Apple Silicon (M-series) con 48-64 GB de memoria unificada; no se indican GPU NVIDIA concretas (A100, H100, RTX 4090) en la información.
- Cabe en GPU de consumo: no en tarjetas NVIDIA de consumo estándar; sí en Apple Silicon con memoria unificada amplia.
- Opciones de despliegue: oMLX/Splash (runtime nativo MLX), con el comando `splash serve CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp --kv-format int8`. Se requiere `trust_remote_code: true`. Existen variantes GGUF (`GSQ-RCO`, `Unsloth UD`) para llama.cpp, pero no forman parte del repositorio MLX descrito.
- Latencia y throughput: no disponibles. Se menciona decodificación especulativa con DFlash2 y MTP para mejora de rendimiento, sin cifras publicadas.
- La versión base de runtime indicada es oMLX v0.8.6rc2; algunas variantes del ecosistema requieren oMLX v0.8.9+.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Cuantización | Notas |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp | 35B totales / 3B activos | MLX safetensors | Apache 2.0 | 6 bits (oQ6e-mtp) | Fusión Heretic + Multilingual-Fix, visión, MTP/DFlash2 |
| mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp | 35B / 3B | MLX | Apache 2.0 | 6 bits | Esqueleto oficial del que se parte, sin las fusiones heretic |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | no disponible | no disponible | Modelo base del componente Heretic |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | no disponible | Modelo base general |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: al ser una versión abliterated, se eliminan o reducen los mecanismos de seguridad, lo que aumenta el riesgo de generar contenido dañino, sesgado u ofensivo. El autor lo distribuye solo para investigación, evaluación de alineación, escritura creativa y experimentación local controlada.
- Riesgo de alucinación: no se han publicado tasas de alucinación; al ser un MoE con 3B activos por token, conviene validar en tareas críticas.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible en la información; los idiomas soportados tampoco están listados con precisión, aunque se menciona corrección multilingüe y coreano.
- Restricciones de licencia: Apache 2.0, pero el propio modelo advierte de que el uso comercial de un modelo sin protecciones de seguridad puede acarrear responsabilidades. La cláusula "AS IS" exime de garantías.
- Caveats de producción: requiere `trust_remote_code: true` en oMLX/Splash; el despliegue está orientado a Apple Silicon con MLX, no a GPU NVIDIA estándar; el modelo es una fusión experimental de terceros y no tiene validaciones oficiales de Qwen. La versión de runtime que pide es específica (oMLX v0.8.6rc2 o superior en algunas variantes), lo que aumenta la fragilidad de mantenimiento.
- El recuento de parámetros figura como no verificado en Hugging Face, y el autor recomienda no inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Portafolio unificado MLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- GGUF Heretic Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Variante 3-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante 5-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante 8-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Modelos base: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp, https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B, https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA, https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo de decodificación especulativa DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Fichero de verificación estática: ./verification/mlx_heretic_oQ6e_mtp_static_verify.json (relativo al repo)
