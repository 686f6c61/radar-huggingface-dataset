# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix (MLX Splash, `oQ6e-mtp`) es una fusión de pesos publicada por CreeJee sobre la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal con pipeline `image-text-to-text`. El repositorio combina, en una pasada única en FP32 desde BF16 puro, la variante Heretic v3 de OS-Software (44 tensores de proyección ortogonalizados frente a rechazos en las capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados), el parche langleak-fix de Baguvics (escala 1.0) y Multilingual-Fix v3.2 de LPFchan (rango 37, escala 0.80 sobre `lm_head`), todo ello sobre el esqueleto cuantizado de `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp`.

El resultado es una build híbrida para Apple Silicon con expertos MoE en 6 bits, PLE en 6 bits y tronco, cabeza y MTP en 8 bits, distribuida en 10 shards con unos 45,4 GiB en disco y unos 28,7 GiB residentes cuando se activa la descarga a SSD de PLE. Incorpora decodificación especulativa DFlash2, cabezas MTP y modo thinking, y está pensada para Macs de 48 a 64 GB de memoria unificada.

Su relevancia actual radica en que agrupa en un solo artefacto tres ajustes que normalmente se distribuyen por separado (eliminación parcial de rechazos, corrección multilingüe y corrección de fugas de idioma) junto con una cuantización de 6 bits específica para MLX, lo que permite ejecutar un MoE de 35B totales en hardware de consumo Apple con memoria unificada en lugar de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) Qwen4, con tronco transformer, cabezas MTP y PLE; cuantización MLX |
| Parametros totales | 35B (según el identificador del modelo; el recuento de parámetros de la plataforma no está verificado) |
| Parametros activos | A3B, es decir, 3B activos por token (según el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e-mtp: expertos MoE en 6 bits, PLE en 6 bits, tronco/cabeza/MTP en 8 bits (`gs=64`); KV cache en int8 opcional |
| Idiomas soportados | no disponible en la model card (etiquetas: `korean`, `multilingual-fix`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 10 shards, ~45,4 GiB en disco |

## Arquitectura y entrenamiento

El modelo es un MoE Qwen4 de 35B parámetros totales con 3B activos, adaptado a MLX para Apple Silicon. La build parte del esqueleto `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp` (oMLX v0.8.6rc2, revisión `27789b3b79`) y aplica una fusión en pasada única desde BF16 puro: 44 tensores de proyección en BF16 de las capas 18 a 39 procedentes de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` se combinan con Baguvics langleak-fix v1.0 en FP32 y se cuantizan a 8 bits (`gs=64`), parcheando 132 arrays de tensores. La verificación estática reporta un coseno mínimo posterior a la cuantización de 0,999932 y una media de 0,999956, con un mínimo T1 previo a escritura de 0,993984. Ninguno de los 40 expertos enrutados se modifica.

La innovación técnica principal es la ausencia de doble cuantización: la fusión se hace en FP32 antes de escribir los pesos cuantizados, en lugar de cuantizar por etapas. Además, el artefacto incluye decodificación especulativa DFlash2 (con el modelo `RadixArk/Qwen4-35B-A3B-Dflash2`), 1207 cabezas MTP y descarga a SSD del módulo PLE (`qwen4_ple_ssd_offload: true`), que reduce la memoria residente de ~45,4 GiB en disco a ~28,7 GiB en RAM. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en las etapas base.

## Capacidades

- Generación de texto conversacional multi-turno con modo thinking y modo no-thinking, con parámetros de muestreo diferenciados para cada uno.
- Procesamiento de imagen y texto (`image-text-to-text`), con capacidades de visión integradas en el pipeline declarado.
- Razonamiento multi-paso y uso como agente, con cabezas MTP y decodificación especulativa DFlash2 para acelerar la generación.
- Capacidades multilingües reforzadas mediante el parche Multilingual-Fix v3.2 (rango 37, escala 0.80 sobre `lm_head`) y la corrección de fugas de idioma langleak-fix.
- Reducción sustancial o eliminación de rechazos integrados de seguridad (variante Heretic v3), orientada a escritura creativa y evaluación de alineamiento.
- Soporte de tool calling y function calling: no disponible explícitamente en la model card; las etiquetas incluyen `conversational` y `merge`, pero no se detalla la interfaz de herramientas.
- Soporte de audio: no disponible.

## Casos de uso

- Escritura creativa sin restricciones de rechazo: la variante Heretic v3 elimina parte de los rechazos integrados, lo que permite generar narrativa, diálogo y guiones en dominios donde los modelos alineados suelen declinar; requiere revisión humana por la ausencia de salvaguardas.
- Evaluación de alineamiento y seguridad: el artefacto sirve como material de investigación para medir cuánto cambia el comportamiento de un MoE de 35B cuando se ortogonalizan 44 tensores de proyección en las capas 18 a 39 sin tocar los expertos.
- Asistente multilingüe en local para Apple Silicon: el parche Multilingual-Fix v3.2 y langleak-fix corrigen fugas de idioma y calidad en idiomas distintos del inglés, y la build de 6 bits cabe en Macs de 48 a 64 GB con ~28,7 GiB residentes.
- Atención al cliente automatizada multi-turno: el modelo es conversacional y admite modo thinking con `temperature=0.75`, `top_p=0.90`, `top_k=20`, `repetition_penalty=1.05` y `presence_penalty=0.7`; la longitud de contexto no está documentada, por lo que el dimensionado de la ventana debe validarse antes de producción.
- Análisis de imágenes con descripción textual: el pipeline `image-text-to-text` permite tareas de captioning, extracción de información de capturas y diálogo sobre imágenes en local, sin depender de API externa.
- Generación de código y agentes en pipelines locales: la decodificación especulativa DFlash2 con 1207 cabezas MTP acelera la generación de secuencias largas, adecuada para bucles de agente y edición de código en estación de trabajo Apple.
- Investigación de cuantización MLX: el artefacto documenta una fusión en pasada única desde BF16 con verificación de coseno (mínimo 0,999932), útil como referencia reproducible para estudiar el impacto de cuantizar a 6 y 8 bits tras fusionar pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye métricas de verificación de la fusión (coseno mínimo posterior a cuantización de 0,999932, media de 0,999956, mínimo T1 previo a escritura de 0,993984) y datos de tamaño (10 shards, ~45,4 GiB en disco, ~28,7 GiB residentes con descarga de PLE a SSD), no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Memoria residente estimada: ~28,7 GiB con `qwen4_ple_ssd_offload: true`; ~45,4 GiB en disco en 10 shards.
- Hardware recomendado: Mac con 48 a 64 GB de memoria unificada (Apple Silicon). La model card indica que en Macs de 16 a 32 GB conviene activar la descarga de PLE a SSD.
- GPU dedicadas (A100, H100, RTX 4090): no aplica a este artefacto, que es MLX para Apple Silicon; la matriz del autor ofrece variantes GGUF y Basalt (`sm_120` CUDA) para otros entornos.
- Cabe en GPU de consumo: sí, en el sentido de memoria unificada de Mac; no se documenta compatibilidad con GPU NVIDIA para esta build concreta.
- Opciones de despliegue: `splash serve CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp --kv-format int8` con `trust_remote_code: true` y decodificación especulativa `RadixArk/Qwen4-35B-A3B-Dflash2`; requiere oMLX/Splash v0.8.6rc2 o superior.
- Latencia y throughput: no disponibles; la model card solo menciona el uso de DFlash2 y MTP como mecanismos de aceleración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix oQ6e-mtp (este) | 35B totales, 3B activos | no disponible | sin benchmarks publicados | Apache 2.0 | MLX/Splash, Apple Silicon |
| Swift-Qwen4-35B-A3B-oQ6e-mtp (mlx-community, esqueleto base) | 35B totales, 3B activos | no disponible | sin benchmarks publicados | Apache 2.0 (según repositorio base) | MLX, Apple Silicon |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales, 3B activos | no disponible | sin benchmarks publicados | no disponible | base de la fusión Heretic |
| Swift-Qwen4-35B-A3B-Multilingual-Fix (variantes oQ3e/oQ5e/oQ8e) | 35B totales, 3B activos | no disponible | sin benchmarks publicados | Apache 2.0 | MLX/Splash, 16 a 64 GB+ |

La comparativa se limita a variantes de la misma familia Qwen4-35B-A3B publicadas por el mismo autor y por los repositorios base; no se dispone de datos de benchmarks que permitan comparar rendimiento frente a modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; la eliminación de rechazos puede aumentar la probabilidad de respuestas sesgadas o inapropiadas en dominios sensibles.
- Riesgo de alucinación: no se han publicado evaluaciones; al tratarse de una fusión de pesos sin benchmarks, el impacto de la fusión sobre la fidelidad factual no está medido.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y los idiomas soportados no se detallan; las etiquetas mencionan coreano y corrección multilingüe, pero no hay lista oficial.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la propia model card declara el artefacto como material de investigación y uso creativo, con responsabilidad total del usuario sobre las salidas.
- Caveats para producción: la variante Heretic v3 reduce o elimina rechazos integrados de seguridad, por lo que no es adecuada para despliegues orientados al público sin filtros externos; requiere `trust_remote_code: true`, oMLX/Splash v0.8.6rc2 y el modelo DFlash2 para la decodificación especulativa; el recuento de parámetros de la plataforma no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM; la build está orientada exclusivamente a Apple Silicon.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Esqueleto base: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- Base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variantes MLX/Splash de la misma familia: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp , https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp , https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp , https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variante GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt (CUDA sm_120): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Verificación estática de la fusión: ./verification/mlx_heretic_oQ6e_mtp_static_verify.json (ruta relativa dentro del repositorio)
- Modelo de decodificación especulativa DFlash2: RadixArk/Qwen4-35B-A3B-Dflash2 (referenciado en la model card, sin URL directa)
