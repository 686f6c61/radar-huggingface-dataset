# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp es una fusión de modelos derivada de la familia Qwen4-35B-A3B (arquitectura MoE) distribuida por el usuario CreeJee en Hugging Face. El repositorio combina en una sola pasada cinco linajes: el esqueleto cuantizado `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` (expertos MoE en 8 bits), el derivado `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (abliteración o eliminación selectiva de rechazos en 44 tensores de proyección), dos LoRA de corrección (`Baguvics/...-langleak-fix` y `LPFchan/...-Multilingual-Fix`) y la base `ukisai/Swift-Qwen4-35B-A3B`.

El objetivo declarado es ofrecer un modelo multimodal (pipeline image-text-to-text) con menores rechazos integrados de seguridad, mejora multilingüe y corrección de fugas de idioma, empaquetado en formato MLX de 8 bits y optimizado para Apple Silicon con memoria unificada. La fusión se realizó en FP32 a partir de pesos BF16 puros y se volvió a cuantizar en una única pasada (grupo `gs=64`), con una similitud coseno mínima de peso de 0.999932 tras la cuantización.

Es relevante como caso de estudio de la cadena de herramientas de cuantización y fusión de modelos MoE para Mac: demuestra un flujo reproducible (verificación estática JSON incluida, decodificación especulativa con DFlash2, offload de embeddings posicionales PLE a SSD y 13 shards de ~57,8 GiB en disco). El modelo está pensado para investigación en alineación y experimentación local controlada, no para despliegues comerciales sin cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) sobre transformador, multimodal image-text-to-text |
| Parametros totales | 35B (según el nombre del checkpoint; recuento no verificado) |
| Parametros activos | 3B (según el nombre "A3B"; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQ8e-mtp): expertos MoE en 8 bits, PLE en 8 bits, trunk/head/MTP en 8 bits, grupo gs=64; mezcla FP32 a partir de BF16 |
| Idiomas soportados | no disponibles en metadatos; incluye corrección multilingüe y etiqueta "korean" |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (13 shards, ~57,8 GiB en disco) |

## Arquitectura y entrenamiento

El checkpoint es una **fusión de modelos (merge)** y no un entrenamiento desde cero. La arquitectura de base es `qwen4_moe`: un modelo Mixture-of-Experts del que el nombre indica 35B parámetros totales y 3B activos, con capacidades de visión (pipeline `image-text-to-text`) y soporte de decodificación especulativa vía MTP (Multi-Token Prediction) y DFlash2. La fusión parte del esqueleto cuantizado MLX `oQ8e-mtp` y aplica, en una pasada FP32 desde BF16 puro, los 44 tensores de proyección BF16 del linaje Heretic v3 (capas 18..39, sin tocar los 40 expertos enrutados), el LoRA `Baguvics v1.0` de corrección de fugas de idioma con `scale=1.0` y el LoRA `LPFchan Multilingual-Fix v3.2` (rango 37, escala 0.80, sobre `lm_head`). Después se recuantiza a 8 bits (grupo 64), con verificación estática que reporta similitud coseno mínima de 0.999932 y media de 0.999956.

El componente "Heretic v3" consiste en una ortogonalización de rechazos (abliteración) que reduce o elimina los rechazos de seguridad integrados del modelo. El componente "Multilingual-Fix" busca mitigar la contaminación cruzada de idiomas (language leak), y el "langleak-fix" corrige fugas en el uso de la etiqueta de idioma. No se documentan en la información disponible datos de entrenamiento como número de tokens, composición de datasets ni fases de RLHF/DPO/GRPO. Se menciona que el paquete MLX soporta PLE SSD offload (`qwen4_ple_ssd_offload: true`), decodificación especulativa con `RadixArk/Qwen4-35B-A3B-Dflash2` y cuantización KV a int8.

## Capacidades

- Generación de texto conversacional multi-turno.
- Capacidades multimodales: entrada image-text-to-text según el pipeline declarado (visión).
- Modo de razonamiento ("Thinking") y modo agente, con parámetros de muestreo diferenciados: Thinking/Agent con `temperature=0.75`, `top_p=0.90`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=0.7`; Non-Thinking con `temperature=0.70`, `top_p=0.80`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=1.5`.
- Corrección multilingüe (Multilingual-Fix) y mitigación de fugas entre idiomas (langleak-fix); la etiqueta `korean` indica soporte reforzado en coreano.
- Reducción de rechazos de seguridad (abliteración Heretic v3), orientada a escritura creativa y evaluación de alineación.
- Soporte de decodificación especulativa mediante MTP y DFlash2.
- Despliegue con cuantización int8 de KV cache y offload de PLE a SSD.

## Casos de uso

- Investigación en alineación y robustez: el modelo sirve para estudiar cómo la abliteración de tensores de capas 18..39 afecta a comportamientos de rechazo, manteniendo el resto de la red sin modificar; útil en estudios reproducibles con la verificación estática adjunta.
- Evaluación de fugas de idioma (language leak): el doble LoRA `langleak-fix` y `Multilingual-Fix` permite medir si las respuestas mantienen el idioma solicitado en entornos conversacionales multilingües.
- Escritura creativa local: el modelo reduce rechazos, lo que permite generar ficción o guiones con temáticas que otros checkpoints filtrarían; adecuado para pruebas de estilo y coherencia narrativa en entornos controlados.
- Experimentación en Apple Silicon: el empaquetado MLX `oQ8e-mtp` con PLE SSD offload permite ejecutar un MoE de ~35B en Macs con 64 GB+ de memoria unificada, sirviendo para prototipar aplicaciones multimodales locales.
- Agentes conversacionales con visión: el pipeline `image-text-to-text` y el modo agente habilitan prototipos de asistentes que combinan imagen y texto en Mac locales, siempre con supervisión humana.
- Integración en pipelines de evaluación comparativa: junto con el resto de la matriz (oQ3e/oQ5e/oQ6e/oQ8e, GGUF y Trellis), permite medir el impacto de cada nivel de cuantización en calidad y latencia sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el paquete MLX oQ8e-mtp ocupa ~57,8 GiB en disco y requiere ~36,3 GiB residentes en memoria unificada con `qwen4_ple_ssd_offload: true`; sin offload, la huella será mayor y no está documentada en la información disponible.
- Hardware recomendado: Mac con Apple Silicon y 64 GB o más de memoria unificada (flagship). Se menciona soporte para 16–32 GB empleando PLE SSD offload, con degradación esperada.
- GPU consumer NVIDIA: no aplica al formato MLX; para GPUs NVIDIA existe la variante GGUF (`Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF`) con niveles `UD-IQ4_XS` a `UD-Q8_K_XL` (20–48 GB+ VRAM) y `GSQ-RCO` (`IQ2_S` a `IQ3_S`, 8–16 GB+ VRAM).
- Opciones de despliegue: `splash serve ... --kv-format int8` (motor Splash/oMLX para Apple Silicon); se debe activar `trust_remote_code: true` y seleccionar `RadixArk/Qwen4-35B-A3B-Dflash2` para decodificación especulativa. Se mencionan también variantes GGUF para llama.cpp/Ollama y un paquete `Strata`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Este checkpoint (CreeJee ... oQ8e-mtp) | 35B/3B activos (no verificado) | no disponible | Apache 2.0 | MLX 8-bit | Sin benchmarks publicados |
| `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` | 35B/3B (base del esqueleto) | no disponible | Apache 2.0 (según metadatos del repo) | MLX 8-bit | Base sin abliteración ni LoRA multilingüe |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B/3B (base) | no disponible | no disponible | safetensors | Modelo base sin fusiones |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` | 35B/3B | no disponible | no disponible | safetensors | Solo componente Heretic, sin Multilingual-Fix |

## Limitaciones y advertencias

- El modelo está explícitamente marcado como "uncensored / abliterated": los rechazos de seguridad integrados se han reducido o eliminado, por lo que puede producir contenido inapropiado; el editor original lo destina a investigación, evaluación de alineación y escritura creativa en entornos controlados.
- Riesgo de alucinación no cuantificado en la información disponible; al tratarse de una fusión sin benchmarks, la degradación de calidad respecto al base no está medida.
- La fusión combina cinco linajes distintos (esqueleto MLX 8-bit, Heretic, dos LoRA y base ukisai); la interacción entre correcciones no está verificada más allá de la similitud coseno de cuantización (0.999932 mínima), que no mide calidad funcional.
- La cuantización a 8 bits con grupo 64 introduce error numérico; no se documenta evaluación de perplejidad ni de benchmarks tras la recuantización.
- Licencia Apache 2.0: permite uso comercial, pero el uso comercial de un modelo abliterado requiere revisión legal y de política de contenido propia; el propio modelo card advierte que los usuarios asumen toda la responsabilidad.
- Contexto máximo no disponible: no se puede planificar despliegues con ventanas largas sin conocerlo.
- Idiomas soportados no disponibles más allá de las etiquetas (multilingüe, coreano); no se garantiza cobertura para el castellano.
- Compatibilidad restringida a Apple Silicon/MLX para este checkpoint (requiere Splash/oMLX y `trust_remote_code`), lo que limita el despliegue en infraestructura NVIDIA o Linux.
- La memoria reportada (~36,3 GiB residentes) requiere Mac de 64 GB+; en equipos de 16–32 GB el offload a SSD implica penalización de latencia no cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Modelos base:
  - https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
  - https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
  - https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
  - https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
  - https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Paquete unificado Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Variante GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Variante GGUF Multilingual-Fix GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante GGUF Multilingual-Fix Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Modelo de decodificación especulativa referenciado: RadixArk/Qwen4-35B-A3B-Dflash2 (no se proporciona enlace directo en la información disponible)
- Verificación estática incluida en el repo: `verification/mlx_heretic_oQ8e_mtp_static_verify.json`
