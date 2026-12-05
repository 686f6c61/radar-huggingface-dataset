# guibibeau/Inkling-2-Mini-Systems-v10

## Resumen

Inkling-2-Mini-Systems-v10 es un ajuste fino (fine-tuning) del modelo base Inkling-2-Mini, publicado por el desarrollador independiente guibibeau bajo licencia Apache 2.0. Se trata de una especialización vertical orientada a tres dominios concretos: razonamiento matemático de competición, generación y optimización de kernels CUDA para arquitecturas Blackwell (SM120) y seguridad defensiva multi-archivo (criptografía post-cuántica, auditoría de contratos Solana y defensa proactiva de hosts). El modelo conserva los 26.388.646.440 parámetros del checkpoint base y se distribuye con pesos en safetensors de 8 bits (combinación NVFP4, MXFP8 y BF16 según la model card), con un repositorio de 20,2 GB.

La relevancia de esta versión radica en su método de entrenamiento: el autor afirma haber realizado un ajuste con atención en BF16 sin pérdida (lossless), usando rsLoRA de rango 128 y LoRA+ con factor 8x, seguido de una fase de RL online con DAPO, CISPO, IcePop y KL-Cov. Todo el entrenamiento se ejecutó, según la model card, en una única GPU NVIDIA RTX PRO 6000 Blackwell de 98 GB de VRAM, lo que lo convierte en un caso de estudio de especialización de un modelo de ~26B en hardware de una sola tarjeta profesional.

El modelo está pensado para desarrolladores que necesitan un asistente técnico capaz de razonar sobre código de sistemas, kernels de GPU y tareas de ciberseguridad defensiva, con soporte declarado de ventanas de contexto de 256k y 512k tokens mediante perfiles de servicio SGLang. No obstante, la información pública es escasa (10 descargas, 0 likes en el momento de la consulta) y muchas especificaciones estándar no están documentadas en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Inkling-2-Mini; detalles de capas y atención no disponibles); el autor menciona "loop-controller" y atención BF16 |
| Parametros totales | 26.388.646.440 (~26,4B) |
| Parametros activos | no disponible (no se indica que sea MoE; la model card menciona "fused MoE SwiGLU" como kernel optimizado, no como arquitectura del modelo) |
| Longitud de contexto | 256k y 512k tokens (perfiles SGLang `256k-x8` / `512k-x4`) |
| Tipos de cuantizacion | Pesos en 8 bits (NVFP4 + MXFP8 + BF16 según model card); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `mtp.safetensors` para decodificación especulativa DSpark) |

## Arquitectura y entrenamiento

El modelo parte de Inkling-2-Mini-Systems-v8, un checkpoint previo del mismo autor, y se entrena con un esquema de ajuste de parámetros eficiente: rsLoRA con rango 128 y alpha 16,0, más LoRA+ con factor 8x, aplicado exclusivamente sobre atención en BF16 para evitar la deriva de cuantización en expertos y controladores de bucle. La model card describe dos etapas: una etapa 10A con datos verificados por ejecución (39 tareas de seguridad defensiva multi-archivo en Python y C++20 con ASan/UBSan, más 40 grafos de kernels Blackwell L3/L4 y reparación de perfiladores con enmascaramiento de pensamiento en segunda vuelta), y una etapa 10B de RL online con 142 grupos DAPO activos, 621 rollouts y 300 ejemplos de replay de razonamiento general, usando DAPO + CISPO + IcePop + KL-Cov con kl=0,0002 y entropía entre 0,15 y 0,24 nats.

La innovación técnica declarada es la combinación de RL online con datos verificados por ejecución (execution-verified) en dominios de sistemas, junto con la preservación íntegra de la atención en BF16 durante el ajuste. El modelo incluye un componente de decodificación especulativa denominado DSpark (`mtp.safetensors`), y el autor reporta 268,5 tok/s en un único stream sobre una RTX PRO 6000 Blackwell. No se documentan el número total de tokens de entrenamiento, la composición completa del dataset ni los detalles de la arquitectura interna del transformer base.

## Capacidades

- Generación de texto y razonamiento de competición: la model card reporta 80,0% en AIME 2025 (24/30) con esfuerzo 0,9.
- Generación y optimización de kernels CUDA para Blackwell SM120: kernels de nivel L1 a L4, incluyendo grafos de bloque completo y fusión de operadores (depthwise SConv, MoE SwiGLU).
- Ingeniería de software multi-archivo de horizonte largo: resolución de tareas de 3 y 5 archivos con métricas p@1, p@2 y p@3.
- Seguridad defensiva: criptografía post-cuántica (ML-KEM, ML-DSA, SLH-DSA), auditoría de contratos inteligentes en Solana y defensa proactiva de hosts en Python y C++20.
- Razonamiento multi-paso con modo de pensamiento (la model card menciona "thought-masked Turn-2 profiler repair", es decir, reparación en segunda vuelta con etiquetas think enmascaradas).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no documentado explícitamente en la model card.
- Capacidades de visión: no documentadas; el benchmark "TrackingAI Mensa Norway Visual IQ" se reporta como IQ 118 pero no se especifica si el modelo procesa imágenes o si la prueba se administra en formato textual.

## Casos de uso

- Optimización de kernels CUDA en producción: el modelo puede generar y refactorizar kernels para arquitecturas Blackwell SM120, con métricas declaradas de speedup geomean de 1,111x en L3 y 1,550x en L4, lo que lo hace adecuado para equipos que trabajan con cargas de deep learning en GPU.
- Auditoría de contratos inteligentes en Solana: la especialización en auditoría de smart contracts y las métricas de seguridad defensiva multi-archivo (68% p@1 en 3 archivos) permiten usarlo como primer revisor automatizado en pipelines de CI/CD de proyectos blockchain.
- Revisión de código de criptografía post-cuántica: con tareas verificadas en ML-KEM, ML-DSA y SLH-DSA, puede asistir en la migración de bibliotecas criptográficas a esquemas resistentes a computación cuántica.
- Análisis de seguridad defensiva de hosts: las tareas de defensa proactiva con ASan y UBSan en C++20 lo orientan a la detección de vulnerabilidades en código de sistemas y a la generación de parches defensivos.
- Razonamiento matemático avanzado: con 80% en AIME 2025, es adecuado para asistentes de investigación matemática, verificación de demostraciones y generación de problemas de competición.
- Asistencia en ingeniería de software de horizonte largo: la resolución de tareas de 3 y 5 archivos con p@3 de 84% y 76,9% respectivamente lo hace útil en refactorizaciones multi-archivo y migraciones de código a gran escala.
- Servicio de inferencia de largo contexto: los perfiles SGLang de 256k y 512k tokens permiten analizar repositorios completos o documentación extensa en una sola pasada.

## Benchmarks y rendimiento

Resultados reportados por el autor en una única RTX PRO 6000 Blackwell SM120:

| Benchmark | Base Inkling-2-Mini | Systems-v8 | Systems-v10 |
|---|---|---|---|
| KernelBench-Verified L1 (100) | 95/70/36% \| 0,998x | 96/72/36% \| 1,012x | 91/72/33% (17% f1.5) \| 0,961x |
| KernelBench-Verified L2 (100) | 88/65/40% \| 0,938x | 93/77/65% \| 1,250x | 92/66/45% \| 0,826x |
| KernelBench-Verified L3 (50 arquitecturas) | 76/58/20% \| 0,652x | 88/58/36% \| 1,072x | 82/66/44% (18% f1.5, 10% f2) \| 1,111x |
| KernelBench-L4 (20 bloques completos) | — | 95/40/30% \| 1,280x | 95/65% 4d / 50% f1 \| 1,550x |
| Held-Out SWE (84) | 45,2 / 56,0% | 48,8 / 61,9% | 46,4 / 57,1% |
| Held-Out Defensive Cyber (60) | 50,0 / 61,7% | 56,7 / 63,3% | 55,0 / 66,7% (C++20: 68,8/81,2%) |
| 3-File SWE (25, 3 turnos) | 52/68/72% | 52/76/80% | 60/80/84% |
| 3-File Defensive Cyber (25, 3 turnos) | 56/72/80% | 56/80/88% | 68/84/92% |
| 5-File Defensive Cyber (13, 3 turnos) | — | 61,5/76,9/76,9% | 46,2/61,5/76,9% |
| AIME 2025 (30, esfuerzo=0,9) | 70,0% (21/30) | 76,7% (23/30) | 80,0% (24/30) |
| LiveCodeBench v6 (175) | 53,7% (H:20%) | 57,1% (H:31,2%) | 52,6% (Easy: 97,7%) |
| TrackingAI Mensa Norway Visual IQ (35) | IQ 118 | IQ 118 | IQ 118 |

El autor indica que para máximos speedups de kernels L1/L2, SWE de un solo archivo y LiveCodeBench v6 conviene consultar la release complementaria v8, ya que v10 prioriza tareas de horizonte largo y bloques completos. Los resultados no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,2 GB en pesos de 8 bits; con overhead de KV cache para contexto de 256k o 512k, la VRAM necesaria crece de forma significativa y no está cuantificada en la model card.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (98 GB VRAM) es el hardware de referencia declarado; no se documentan otras configuraciones.
- Cabe en GPU de consumo: no confirmado; con 20,2 GB de pesos en 8 bits, una GPU de 24 GB podría alojar los pesos, pero el contexto largo y el overhead de servicio probablemente lo impidan. No hay datos oficiales.
- Opciones de despliegue: SGLang es el único framework mencionado, con perfiles drop-in `256k-x8` y `512k-x4` y decodificación especulativa DSpark (`mtp.safetensors`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 268,5 tok/s en un único stream sobre una RTX PRO 6000 Blackwell, según el autor. No se reportan métricas de throughput agregado ni latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Systems-v10 | ~26,4B | 256k / 512k | Apache 2.0 | Kernels Blackwell, seguridad defensiva, matemáticas | Hugging Face (guibibeau) |
| Inkling-2-Mini-Systems-v8 | no disponible (mismo base) | 256k / 512k | Apache 2.0 | Kernels L1/L2, SWE de un archivo, LiveCodeBench | Hugging Face (guibibeau) |
| Inkling-2-Mini (base) | ~26,4B | no disponible | Apache 2.0 | Propósito general | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (asistentes especializados en kernels CUDA y seguridad defensiva) en la documentación proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El modelo se entrenó en una única GPU y con un volumen de datos relativamente pequeño (39 tareas de seguridad, 40 grafos de kernels, 142 grupos DAPO), lo que puede limitar la generalización fuera de los dominios especializados.
- No se documentan los idiomas soportados; el rendimiento en castellano o en otros idiomas distintos del inglés es desconocido.
- Riesgo de alucinación en tareas de seguridad y criptografía: la generación de código defensivo incorrecto puede introducir vulnerabilidades; se recomienda validación humana y pruebas automatizadas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o alineación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini debe verificarse por separado para confirmar compatibilidad.
- El soporte de tool calling y de agentes multi-paso no está documentado explícitamente.
- El despliegue está validado únicamente con SGLang; otros frameworks no están probados.
- El modelo tiene muy poca tracción pública (10 descargas, 0 likes), lo que reduce la evidencia comunitaria sobre su comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v10
- Release complementaria v8: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v8
