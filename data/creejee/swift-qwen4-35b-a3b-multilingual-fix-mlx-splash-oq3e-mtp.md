# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp es una cuantización híbrida de 3 bits en formato MLX (Apple Silicon) del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, según indica el sufijo A3B del nombre. El repositorio lo publica el usuario CreeJee y combina mediante fusión (merge) cuatro modelos base: ukisai/Swift-Qwen4-35B-A3B, mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp y dos LoRA de corrección, Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA y LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA.

La propuesta técnica es un empaquetado "oQ3e-mtp": expertos MoE enrutados cuantizados a 3 bits y una tabla N-gram PLE a 4 bits con group_size=32, mientras que el tronco de atención y GDN (190 pesos) y el lm_head se fusionan en FP32 y se cuantizan una sola vez a 8 bits (group_size=64). El resultado ocupa unos 29,1 GiB en disco en 7 shards y unos 17,1 GiB residentes en memoria con la descarga a SSD del PLE activada, lo que permite ejecutarlo en Macs de 16-24 GB de memoria unificada.

Es relevante porque demuestra una vía práctica de llevar un MoE de 35B con visión y modo de razonamiento a hardware de consumo Apple Silicon, con verificación estática de fidelidad del merge y soporte de decodificación especulativa DFlash2 y MTP. El pipeline declarado es image-text-to-text (visión-lenguaje) y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con mezcla de expertos enrutados, pesos de atención/GDN y lm_head; pipeline image-text-to-text |
| Parámetros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | 3B (según sufijo A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Expertos MoE a 3 bits (oQ3e); PLE N-gram a 4 bits group_size=32; tronco y lm_head a 8 bits group_size=64; formato híbrido oQ3e-mtp |
| Idiomas soportados | no disponible (etiqueta "korean" y "multilingual-fix" en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors, 7 shards, ~29,1 GiB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con bloques de atención y GDN (según la model card, "trunk attention/GDN weights"). El paquete de CreeJee no entrena un modelo nuevo, sino que fusiona en FP32 dos LoRA de corrección sobre el modelo base Swift-Qwen4-35B-A3B: langleak-fix (Baguvics, scale=1.0) y Multilingual-Fix v3.2 (LPFchan, r=37, scale=0.80). Tras la fusión, el tronco (190 pesos de atención/GDN) y el lm_head se cuantizan una única vez a 8 bits con group_size=64.

La cuantización de expertos es específica: los expertos MoE enrutados se comprimen a 3 bits y la capa PLE (N-gram) a 4 bits con group_size=32, lo que reduce el peso en disco a ~29,1 GiB y la residencia a ~17,1 GiB con `qwen4_ple_ssd_offload: true`. La model card reporta una verificación estática del merge: 573 claves parcheadas en 191 módulos, 2.114 claves no objetivo idénticas byte a byte, y similitud coseno mínima de 0,999943 en el tronco cuantizado y 0,999883 en el tronco MLX. El repositorio incluye soporte de decodificación especulativa mediante DFlash2 (modelo RadixArk/Qwen4-35B-A3B-Dflash2) y MTP (1207), además de un modo híbrido "Splash" para Apple Silicon.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline conversational).
- Procesamiento de imagen y texto (image-text-to-text, etiqueta vision).
- Modo de razonamiento ("thinking") y modo agente, con parámetros de muestreo diferenciados: thinking/agent con temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7; no-thinking con temperature=0.70, top_p=0.80, top_k=20, repetition_penalty=1.05, presence_penalty=1.5.
- Capacidades multilingües reforzadas mediante el LoRA Multilingual-Fix y el tag "korean".
- Decodificación especulativa con DFlash2 y MTP para acelerar la inferencia.
- Corrección de "language leak" (fuga de idioma) mediante el LoRA langleak-fix.
- Soporte de cuantización KV en int8 (`--kv-format int8`) en el servidor Splash.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo ocupa ~17,1 GiB residentes con descarga del PLE a SSD, por lo que puede ejecutarse en Macs de 16-24 GB de memoria unificada para chat multi-turno sin conexión a la nube.
- Análisis de imágenes y documentos: al ser image-text-to-text, permite describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas en un flujo local de privacidad.
- Generación de código asistida en Apple Silicon: con modo agente y decodificación especulativa DFlash2, se integra en editores o pipelines locales para autocompletado y refactorización.
- Razonamiento multi-paso con modo thinking: los parámetros de muestreo específicos para thinking/agent permiten tareas de planificación y resolución de problemas con mayor profundidad de cadena de pensamiento.
- Aplicaciones multilingües con corrección de fuga de idioma: el LoRA langleak-fix y el Multilingual-Fix reducen la mezcla de idiomas en respuestas, útil para atención al cliente en coreano y otros idiomas.
- Despliegue en servidor local con Splash: el comando `splash serve ... --kv-format int8` habilita un endpoint compatible con el ecosistema oMLX para prototipos y demos.
- Evaluación de técnicas de cuantización MoE: investigadores pueden comparar la variante 3-bit (oQ3e-mtp) frente a 5, 6 y 8 bits del mismo autor para medir el impacto de la compresión en calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad del merge (similitud coseno mínima de 0,999943 en el tronco cuantizado y 0,999883 en el tronco MLX, 573 claves parcheadas en 191 módulos, 2.114 claves idénticas byte a byte), no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria: ~29,1 GiB en disco (7 shards) y ~17,1 GiB residentes con `qwen4_ple_ssd_offload: true`; recomendado para Macs de 16-24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 16-24 GB (variante oQ3e-mtp); el autor ofrece variantes oQ5e/oQ6e/oQ8e para 32-64 GB+.
- ¿Cabe en GPU de consumo? Sí, en Apple Silicon de 16 GB o más con la descarga del PLE a SSD activada; no está orientado a GPU NVIDIA (para CUDA existe la variante Basalt sm_120).
- Opciones de despliegue: oMLX / Splash (`splash serve CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp --kv-format int8`), con `trust_remote_code: true` y decodificación especulativa RadixArk/Qwen4-35B-A3B-Dflash2. El autor publica variantes GGUF (GSQ-RCO y Unsloth UD) para llama.cpp/Ollama y variantes Strata y Basalt para otros motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp (este) | 35B totales / 3B activos (sin verificar) | no disponible | 3-bit expertos + 4-bit PLE + 8-bit tronco | Apache 2.0 | MLX, Apple Silicon 16-24 GB |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp | 35B / 3B (sin verificar) | no disponible | 5-bit | Apache 2.0 | MLX, Apple Silicon 32 GB+ |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF | 35B / 3B (sin verificar) | no disponible | IQ2_S a IQ3_S + PLE Q8_0 | Apache 2.0 | GGUF, 8-16 GB VRAM |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF | 35B / 3B (sin verificar) | no disponible | UD-IQ4_XS a UD-Q8_K_XL | Apache 2.0 | GGUF, 20-48 GB VRAM |

Las alternativas comparables son las propias variantes del mismo autor para distintos motores y presupuestos de memoria; no se dispone de datos de benchmarks para comparar rendimiento entre ellas.

## Limitaciones y advertencias

- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo y no está verificado por el autor.
- La cuantización a 3 bits de los expertos MoE puede degradar la calidad frente a las variantes de 5, 6 u 8 bits; el autor no publica benchmarks comparativos.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones de contexto o idioma.
- La longitud de contexto no está disponible en la información proporcionada.
- Requiere `trust_remote_code: true` en oMLX/Splash, lo que implica ejecutar código del repositorio.
- Está orientado exclusivamente a Apple Silicon (MLX/Splash); para GPU NVIDIA o CPU convencional hay que usar las variantes GGUF, Strata o Basalt del mismo autor.
- El modelo es un merge de varios repositorios y LoRA; aunque se reporta verificación estática de fidelidad, no hay evaluación de calidad downstream publicada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base y LoRA fusionados (ukisai/Swift-Qwen4-35B-A3B, Baguvics, LPFchan) antes de producción.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante 5-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante 6-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante 8-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variante GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt (CUDA sm_120): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base MLX oQ3e-mtp: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo de decodificación especulativa DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
