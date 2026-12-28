# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA es un paquete de pesos cuantizados de manera extrema (1,9 bits por peso) del modelo mixtura de expertos mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario abliter8-ai. El modelo original, desarrollado por Mistral, cuenta con 95.200 millones de parámetros totales, de los que aproximadamente 6.700 millones se activan por token, y acepta texto e imagen como entrada con una ventana de contexto de 1.048.576 tokens.

La cuantización emplea FITQ 2.0 (Fewest-Instruction Trellis Quantisation) con una asignación mixta de bitrate de 1,8907 bpw, empaquetada en el formato propietario `.strata` para el motor Strata sobre GPUs AMD Radeon con ROCm. El paquete ocupa 24,50 GiB para los pesos principales (25,35 GiB con los ficheros auxiliares) e incluye un cabezal de predicción multi-token propio (`s125`) que borradoriza hasta 5 tokens.

Su relevancia radica en que demuestra que un modelo MoE de arquitectura híbrida Mamba-2, DSA y Latent MoE con 512 expertos puede ejecutarse con menos de 2 bits por peso en hardware de memoria unificada como Strix Halo (gfx1151), con una degradación de perplejidad de 1,7674 frente a los 1,8399 de la referencia EXL3 de 1,94 bpw. La licencia del modelo base (mistral-5-ecosystem-open-weight-license) se hereda y condiciona su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (Mamba-2 + DSA + Latent MoE), 40 bloques, 512 expertos enrutados con 10 seleccionados por token y 1 experto compartido |
| Parametros totales | 95.200 millones |
| Parametros activos | Aproximadamente 6.700 millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FITQ 2.0 (Fewest-Instruction Trellis Quantisation), 1,8907 bpw mixto |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (heredada del modelo base) |
| Formato de pesos | `.strata` (motor Strata nativo en ROCm/HIP; no hay GGUF ni safetensors publicados) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida de 40 bloques que combina capas Mamba-2 (mezclador de estado) con DSA (atención de espárceza dinámica) y capas Latent MoE con 512 expertos enrutados, de los que 10 se activan por token más uno compartido. El checkpoint original de Mistral incorpora un cabezal de predicción multi-token (MTP) que prefiere 3 tokens por adelantado. Aproximadamente 6.700 millones de los 95.200 millones de parámetros se usan por token.

La versión publicada en este repositorio cuantiza los pesos mediante FITQ 2.0 con pocos bits por peso (1,8907 bpw) y añade un cabezal MTP propio entrenado por abliter8-ai, denominado `s125`, que llega a predecir hasta 5 tokens por paso. El paquete está optimizado para Strix Halo (gfx1151) y otras arquitecturas RDNA (gfx1030, gfx1100 y gfx1200) con ROCm. No se detallan en la información proporcionada el volumen total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con ventana de contexto de más de un millón de tokens.
- Procesamiento de imágenes como entrada (pipeline `image-text-to-text`).
- Capacidad de predicción multi-token con el cabezal `s125` (hasta 5 tokens) y con el MTP nativo de Mistral (3 tokens).
- Comportamiento sin rechazos: métrica de refusal del 0,0 % reportada por el autor en el arnés Uniform 4K posterior a la corrección del parser.
- Soporte de razonamiento de tipo "thinking" con etiquetas think (el arnés de evaluación incluye razonamiento matemático y de código).
- Capacidades multilingües: no disponible.
- Soporte de tool calling y agentes: no disponible explícitamente en la documentación, aunque incluye un fichero AGENTS.md de configuración.

## Casos de uso

- Inferencia de contexto largo en documentos jurídicos o técnicos: aprovecha la ventana de 1.048.576 tokens para resumir o consultar expedientes completos sin trocear, con un coste de memoria contenido gracias a 6.700 millones de parámetros activos y 1,9 bpw.
- Despliegue local en equipos Strix Halo: el paquete de 25,35 GiB cabe en la memoria unificada de una AMD Radeon 8060S (gfx1151) y permite ejecutar un MoE de 95B en un portátil o mini-PC sin GPU dedicada de gran formato.
- Asistente multimodal de mesa: la entrada conjunta de texto e imagen permite transcripción de capturas, resúmenes de documentos escaneados y respuesta sobre gráficos en entornos de escritorio.
- Evaluación de calidad de cuantizaciones extremas: útil a investigadores que quieran reproducir el trade-off entre bitrate y perplejidad/KLD frente a referencias EXL3.
- Generación de código y matemáticas en producción acotada: el arnés Uniform 4K reporta 5/10 en LiveCodeBench y 9/10 en MATH tras la corrección del parser, suficiente para validaciones internas y prototipado.
- Servicio de seguimiento de instrucciones: los 10/10 en IFEval permiten usar el modelo en tareas de formateo, extracción estructurada y generación de respuestas controladas.
- Aceleración con decodificación especulativa en GPU AMD: el cabezal `s125` incluido reduce latencia por token con un coste adicional de 0,82 GiB.

## Benchmarks y rendimiento

| Metric | NemoChonk FITQ2 1.9bpw | Control EXL3 1.94 bpw |
|---|---|---|
| Perplejidad (PPL) | 1,7674 | 1,8399 |
| KLD mediana | 0,02572 (-31,9 %) | — |
| KLD media | 0,13307 (-19,6 %) | 0,16549 |
| MTP-2 (predicción multi-token) | 54,40 % (2,09 tok/round) | — |
| Uniform 4K (post-fix) | 85,0 % (34/40) | — |
| Refusal | 0,0 % | — |
| LiveCodeBench (LCB) | 5/10 | — |
| MATH | 9/10 | — |
| MMLU | 10/10 | — |
| IFEval | 10/10 | — |
| Throughput Radeon 8060S | 37,6 / 38,6 tok/s; 62,8 pp512 s1; 848–910 pp/s | — |

Las cifras corresponden al arnés STRATA-HIP 4×10 y al run registrado del autor sobre AMD Radeon 8060S (Strix Halo, gfx1151) con ROCm y la versión `strata-fitq2-radeon-bccc7c17da`. El autor advierte de que el registro contiene un resultado distinto para una de las comprobaciones.

## Requisitos de hardware

- VRAM estimada: el peso total de los archivos es de 25,35 GiB, por lo que se requiere al menos 26–28 GiB de memoria para pesos más el espacio de activaciones y caché KV.
- GPU recomendadas: AMD Radeon 8060S (Strix Halo, gfx1151) con memoria unificada; también compatible con RDNA de escritorio gfx1030, gfx1100 y gfx1200 según el autor.
- Compatibilidad con GPU de consumo: el paquete está pensado para equipos con memoria unificada de 32 GiB o más; no se indica soporte en GPUs NVIDIA ni en CUDA.
- Opciones de despliegue: motor Strata (repositorio strata-fitq2-radeon) sobre ROCm/HIP. No hay estimaciones para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 37,6 / 38,6 tok/s en generación, prefill de 848–910 pp/s con doseladas de 512 entrenos (pp512 s1 = 62,8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Bits por peso | Licencia | Motor / formato |
|---|---|---|---|---|---|
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1.048.576 | Original (no cuantizado) | mistral-5-ecosystem-open-weight-license | Mistral, checkpoint original |
| abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | 95,2B | 1.048.576 | 8 bpw EXL3 | mistral-5-ecosystem-open-weight-license | EXL3 |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 | No disponible | 1.048.576 | No disponible | No disponible | Borrador opcional |
| Este paquete (FITQ2 1.9bpw STRATA) | 95,2B / 6,7B activos | 1.048.576 | 1,8907 bpw | mistral-5-ecosystem-open-weight-license | Strata / ROCm |

## Limitaciones y advertencias

- La cuantización a 1,8907 bpw degrada la fidelidad frente al modelo original: aunque mejora a la referencia EXL3 de 1,94 bpw, la perplejidad y el KLD siguen siendo métricas de compresión y no equivalen a evaluación completa del modelo sin cuantizar.
- El formato `.strata` es propietario y depende del motor Strata sobre ROCm en GPUs AMD; no hay conversiones a GGUF o safetensors, lo que bloquea su uso en stacks basados en CUDA.
- La ausencia de rechazos (0,0 %) es un comportamiento característico del ajuste; debe revisarse el filtrado de contenido en producción para casos sensibles.
- La licencia heredada del modelo base (mistral-5-ecosystem-open-weight-license) impone condiciones de uso comercial que no se detallan en la información proporcionada; es obligatorio revisar el LICENSE.md antes de desplegar.
- No se dispone de información sobre idiomas soportados ni sobre sesgos específicos del modelo.
- El autor indica que el registro de resultados contiene una discrepancia en una de las comprobaciones del arnés; las métricas deben interpretarse con cautela.
- El tamaño en disco (25,35 GiB) exige al menos 32 GiB de memoria unificada en Strix Halo; no se recomienda en equipos con menos memoria.
- El modelo base tiene fecha de creación reciente y muy pocas descargas; no existe una comunidad que valide los resultados a la fecha de esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor Strata en GitHub: https://github.com/abliter8-ai/strata-fitq2-radeon
- Colección FITQ2 Mistral 5 Nano: https://huggingface.co/collections/abliter8-ai/fitq2-mistral-5-nano-6b2e6160fcb7fc2add767397
- Borrador DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Versión EXL3 8 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Script de entrenamiento MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
