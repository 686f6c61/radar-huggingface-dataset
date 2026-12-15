# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic Multilingual-Fix MLX Splash (oQ8e-mtp) es una derivación cuantizada en 8 bits del modelo MoE Qwen4-35B-A3B, publicada por el usuario CreeJee sobre el ecosistema MLX de Apple Silicon. Combina en una sola pasada de fusión tres linajes de adaptación: la ortogonalización de rechazos Heretic v3 de OS-Software (44 tensores de proyección BF16 en las capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados), el parche langleak-fix de Baguvics (escala 1.0) y el Multilingual-Fix v3.2 de LPFchan (rango 37, escala 0.80, sobre `lm_head`). El resultado es un modelo multimodal texto-imagen conversacional con las salvaguardas estándar sustancialmente reducidas o eliminadas.

El modelo parte del esqueleto `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp`, con expertos MoE y PLE en 8 bits, tronco, cabeza y MTP también en 8 bits, distribuido en 13 shards que ocupan unos 57,8 GiB en disco y unos 36,3 GiB en memoria residente si se activa el offload a SSD del PLE (`qwen4_ple_ssd_offload: true`). Está pensado para Mac con 64 GB o más de memoria unificada, e incluye decodificación especulativa mediante DFlash2 y MTP.

Su relevancia es acotada pero clara: cubre un nicho de experimentación local en Apple Silicon con un MoE multimodal de gran tamaño, cuantizado agresivamente, con correcciones multilingües y sin las restricciones de rechazo del modelo original. La licencia es Apache 2.0, aunque el propio autor la restringe explícitamente a investigación y evaluación de alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`), multimodal texto-imagen |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; MoE con 40 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (`oQ8e-mtp`): expertos MoE y PLE en 8 bits, tronco/cabeza/MTP en 8 bits, `gs=64`; también existen variantes 3, 4 y 6 bits en el mismo linaje |
| Idiomas soportados | no disponibles (incluye parche Multilingual-Fix v3.2 y tag `korean`) |
| Licencia | apache-2.0 (con aviso de uso exclusivo para investigación) |
| Formato de pesos | safetensors (formato MLX, 13 shards, ~57,8 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros totales y 3B activos por token, y 40 expertos enrutados. El modelo incluye una componente PLE (probablemente "parallel linear experts" o similar, según la nomenclatura del autor) que puede descargarse a SSD mediante `qwen4_ple_ssd_offload`, lo que reduce la memoria residente de ~57,8 GiB a ~36,3 GiB. El pipeline es `image-text-to-text`, por lo que incorpora codificador visual y capacidad de razonamiento sobre imágenes.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el proceso de fusión en una sola pasada: los 44 tensores de proyección BF16 de Heretic v3 (capas 18 a 39) se fusionan con el parche de Baguvics en FP32 y se cuantizan a 8 bits con `gs=64`, parcheando 132 arrays de tensores. El autor reporta un coseno mínimo posterior a la cuantización de 0,999932 y medio de 0,999956, con un mínimo pre-escritura T1 de 0,993984, lo que indica una degradación numérica muy baja. El modelo soporta decodificación especulativa con DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`) y MTP (multi-token prediction).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento multimodal texto-imagen (pipeline `image-text-to-text`).
- Modo de pensamiento (thinking) y modo agente, con parámetros de muestreo diferenciados: `temperature=0.75`, `top_p=0.90`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=0.7` en modo thinking/agente; `temperature=0.70`, `top_p=0.80`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=1.5` en modo no-thinking.
- Decodificación especulativa mediante DFlash2 y MTP para acelerar la inferencia.
- Capacidades multilingües mejoradas mediante el parche Multilingual-Fix v3.2 y el parche langleak-fix.
- Comportamiento sin rechazos (uncensored/abliterated): las salvaguardas integradas están sustancialmente reducidas o eliminadas.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor menciona "Agent Mode" con parámetros de muestreo específicos, pero no detalla el mecanismo.

## Casos de uso

- Investigación de alineación y evaluación de rechazos: el modelo sirve para estudiar cómo la ortogonalización Heretic v3 (44 tensores de proyección en capas 18 a 39) afecta a la tasa de rechazo y a la calidad de las respuestas, comparando contra el modelo base sin modificar.
- Escritura creativa sin restricciones: para generar narrativa, guiones o diálogo donde las salvaguardas estándar bloquean contenido legítimo, aprovechando que el modelo elimina los rechazos integrados y mantiene el parche multilingüe.
- Experimentación local en Apple Silicon: con 36,3 GiB residentes y offload de PLE a SSD, cabe en Mac de 64 GB o más, lo que permite probar un MoE multimodal de 35B sin GPU dedicada.
- Evaluación de cuantización 8 bits en MoE: el autor documenta métricas de fidelidad (coseno mínimo 0,999932) que permiten estudiar el impacto de la cuantización `oQ8e` con `gs=64` sobre expertos y PLE.
- Pruebas de decodificación especulativa: el modelo está preparado para DFlash2 y MTP, por lo que sirve para medir ganancias de throughput en MLX/Splash con `kv-format int8`.
- Análisis multilingüe comparativo: el parche Multilingual-Fix v3.2 y el tag `korean` permiten evaluar si las correcciones multilingües sobre `lm_head` (rango 37, escala 0.80) mejoran el rendimiento en idiomas distintos del inglés.
- Desarrollo de pipelines de visión-lenguaje en local: al ser `image-text-to-text`, se puede usar para descripción de imágenes, extracción de información de capturas o documentos escaneados en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor solo reporta métricas internas de fidelidad de la fusión y cuantización: coseno mínimo posterior a la cuantización de 0,999932, coseno medio de 0,999956 y mínimo pre-escritura T1 de 0,993984, sobre 132 arrays de tensores parcheados. No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~36,3 GiB residentes con `qwen4_ple_ssd_offload: true`; ~57,8 GiB en disco (13 shards). Sin offload, la memoria residente sería mayor, aunque el autor no da la cifra exacta.
- Hardware recomendado: Mac con 64 GB o más de memoria unificada ("64+ GB Mac Flagship"). El autor menciona que en Mac de 16 a 32 GB hay que activar el offload de PLE a SSD.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX (Apple Silicon). Existen variantes GGUF y Basalt (CUDA `sm_120`) en el mismo linaje para otros entornos.
- Cabe en GPU de consumo: no en el formato MLX; las variantes GGUF del linaje (`IQ2_S` a `UD-Q8_K_XL`) cubren rangos de 8 a 48 GB de VRAM según el autor.
- Opciones de despliegue: `splash serve` (oMLX/Splash) con `--kv-format int8`; requiere `trust_remote_code: true` y seleccionar `RadixArk/Qwen4-35B-A3B-Dflash2` para decodificación especulativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B Heretic Multilingual-Fix oQ8e-mtp (este) | 35B totales / 3B activos | no disponible | sin benchmarks públicos; coseno de cuantización 0,999932 | Apache 2.0 (uso restringido a investigación por el autor) | MLX, 13 shards, ~57,8 GiB |
| Swift-Qwen4-35B-A3B Multilingual-Fix oQ8e-mtp (track estándar) | 35B / 3B | no disponible | sin benchmarks públicos | Apache 2.0 | MLX, mismo esqueleto sin Heretic |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | sin benchmarks públicos | no disponible | base del componente Heretic v3 |
| mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp | 35B / 3B | no disponible | sin benchmarks públicos | no disponible | esqueleto MLX 8 bits original |

La comparativa se limita al linaje del propio modelo, ya que no hay datos públicos de benchmarks ni de modelos externos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: las salvaguardas integradas están sustancialmente reducidas o eliminadas. El autor lo declara apto solo para investigación, evaluación de alineación, escritura creativa y experimentación local controlada, y exime de responsabilidad sobre las salidas.
- Riesgo de alucinación: no hay datos de benchmarks que permitan acotarlo; al tratarse de una fusión de parches sobre un modelo base, la fidelidad semántica no está verificada más allá del coseno de cuantización.
- Licencia: Apache 2.0 nominal, pero el aviso del autor restringe el uso a investigación y evaluación, lo que puede entrar en conflicto con un uso comercial directo.
- Longitud de contexto e idiomas soportados: no disponibles; el parche Multilingual-Fix sugiere mejoras en idiomas distintos del inglés, pero no hay cifras.
- Formato exclusivo MLX: requiere Apple Silicon y `trust_remote_code: true`; no es directamente desplegable en CUDA sin recurrir a las variantes GGUF o Basalt del linaje.
- Memoria: ~36,3 GiB residentes con offload de PLE; sin él, el requisito es mayor y no está cuantificado. En Mac de 16 a 32 GB el offload es obligatorio.
- Recuento de parámetros no verificado: el tamaño de 35B/3B proviene del nombre del modelo, no de un recuento confirmado.
- Repositorio con 2 descargas y 0 likes en el momento de la consulta: ecosistema muy pequeño, sin validación comunitaria ni informes de terceros.
- El modelo base incluye el tag `korean`, pero no se especifica el resto de idiomas cubiertos.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Modelo base (track estándar): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Componente Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Variante oQ3e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante 4bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit
- Variante oQ6e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Verificación estática: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp/blob/main/verification/mlx_heretic_oQ8e_mtp_static_verify.json
- DFlash2 para decodificación especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
