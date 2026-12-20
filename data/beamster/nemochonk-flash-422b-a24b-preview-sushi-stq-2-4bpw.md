# beamster/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.4bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.4bpw es una cuantización del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario beamster y orientada al motor de inferencia nativo para Apple Silicon denominado sushi. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 422B parámetros totales y 24B activos por token, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text) y con una ventana de contexto de hasta 1.048.576 tokens.

La cuantización emplea el formato STQ (Sushi Tensor Quantization) a 2,40 bits por peso (esquema PAIR1) para los expertos enrutados, mientras que el tronco, el lm_head, los embeddings, la torre de visión Pixtral y la cabeza especulativa MTP usan formatos de mayor precisión (FAST6-G1 a 6,125 bpw y FAST8 a 8,125 bpw). El resultado ocupa 120,01 GB (111,77 GiB) en disco, lo que permite ejecutarlo íntegramente en memoria en Macs de 128 GB o más, algo inviable con el modelo sin cuantizar.

Su relevancia radica en que demuestra que un MoE de 422B parámetros puede desplegarse en hardware de consumo de gama alta (Apple Silicon) manteniendo una fidelidad alta respecto al modelo original: KLD media de 0,063459 y acuerdo top-1 del 94,00 % en la evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de visión Pixtral de 30 capas y cabeza especulativa MTP; 36 capas MoE con 512 expertos y top-10 |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | Hasta 1.048.576 tokens (caché KV FP8 DSA + indexador FP8; 7,7 KB/token, 8,4 KB/token con MTP) |
| Tipos de cuantizacion | STQ PAIR1 a 2,40 bpw (expertos enrutados); FAST6-G1 a 6,125 bpw SSPD1 (tronco, lm_head, embeddings, MTP); FAST8 a 8,125 bpw (torre de visión); BF16/F32 (routers, indexadores DSA, norms y convoluciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de sushi (STQ/PAIR1, FAST6-G1, FAST8); no compatible con safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 422B parámetros totales con 24B activos por token. La arquitectura combina 40 capas GDP y 12 capas DSA, además de expertos compartidos y latentes, con 36 capas MoE que contienen 512 expertos enrutados y selección top-10. Incluye una torre de visión Pixtral de 30 capas con 213 capas lineales (patch_conv y norms en BF16) y una cabeza especulativa MTP (Multi-Token Prediction) para decodificación especulativa.

La cuantización se ha realizado con el motor sushi (v1.11.1 o superior, requiere Apple Silicon con macOS 26.2 o posterior). Los expertos enrutados, que concentran la mayor parte del peso, se comprimen a 2,40 bits por peso mediante STQ PAIR1, ocupando 102,48 GB (95,44 GiB). El tronco, lm_head y tok_embeddings se almacenan en FAST6-G1 (6,125 bpw, 12,69 GB), la cabeza MTP en 3,23 GB y la torre de visión en FAST8 (1,73 GB). Los routers, indexadores DSA, norms y convoluciones permanecen en BF16/F32 (0,04 GB). No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso con ventana de contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de visión Pixtral de 30 capas.
- Razonamiento matemático y generación de código, con métricas de fidelidad específicas publicadas para las categorías code, math, reasoning y stem.
- Capacidades multilingües (categoría multilingual evaluada en la comparativa de calidad).
- Decodificación especulativa mediante cabeza MTP integrada, con caché KV en FP8.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso extendido: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac de 128 GB o más: el modelo mantiene un KLD de 0,01113 y un acuerdo top-1 del 98,44 % en la categoría code respecto al modelo sin cuantizar, por lo que es adecuado para autocompletado, revisión y generación de código sin depender de la nube.
- Análisis de documentos extensos y repositorios completos: la ventana de 1.048.576 tokens permite cargar libros técnicos, bases de código o expedientes completos en una sola pasada, con caché KV FP8 de 7,7 KB por token.
- Razonamiento matemático y científico asistido: las categorías math (KLD 0,01086, top-1 96,88 %) y stem (KLD 0,03195, top-1 96,68 %) muestran fidelidad alta, útil para resolución de problemas y verificación de derivaciones.
- Procesamiento de imagen y texto combinados: la torre Pixtral permite tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados y respuesta a preguntas visuales, todo en local.
- Investigación sobre cuantización extrema de MoE: el modelo sirve como referencia reproducible para estudiar el impacto de 2,40 bpw en expertos enrutados frente al modelo original, con métricas KLD, NLL y similitud coseno publicadas por categoría.
- Despliegue de IA generativa en entornos con requisitos de privacidad: al ejecutarse íntegramente en un Mac de 128 GB con `sysctl iogpu.wired_limit_mb=124000` y `--no-vision`, los datos no salen del equipo, lo que encaja en sectores regulados.
- Evaluación de decodificación especulativa: la cabeza MTP incluida permite medir ganancias de throughput en el motor sushi sin modificar el modelo base.

## Benchmarks y rendimiento

Evaluación de calidad del modelo cuantizado frente al modelo sin cuantizar (mistralai/NemoChonk-Flash-422B-A24B-Preview), sobre 16 prompts y 4.096 posiciones (3.517 posiciones hasta el primer EOS):

| Metrica | Valor |
|---|---|
| KLD media hasta primer EOS (3.517 posiciones) | 0,063459 |
| Top-1 agreement hasta primer EOS | 94,00 % |
| NLL hasta primer EOS | 0,289315 |
| Similitud coseno hasta primer EOS | 0,986359 |
| KLD en posiciones confiables (3.903/4.096) | 0,051483 |
| Top-1 agreement en posiciones confiables | 95,21 % |
| KLD media ventana completa (4.096 posiciones) | 0,064247 |
| Top-1 agreement ventana completa | 94,07 % |

Desglose por categoría:

| Categoria | KLD hasta primer EOS | KLD ventana completa | Top-1 agreement | Similitud coseno |
|---|---:|---:|---:|---:|
| code | 0,01113 | 0,01113 | 98,44 % | 0,99196 |
| math | 0,01086 | 0,01086 | 96,88 % | 0,99218 |
| story | 0,02299 | 0,02299 | 96,88 % | 0,98178 |
| reasoning | 0,02942 | 0,01846 | 95,51 % | 0,99009 |
| design | 0,03108 | 0,03108 | 94,92 % | 0,99069 |
| multilingual | 0,03164 | 0,08470 | 92,97 % | 0,97897 |
| stem | 0,03195 | 0,03195 | 96,68 % | 0,98927 |
| wikitext | 0,30280 | 0,30280 | 80,27 % | 0,97665 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores miden fidelidad de cuantización, no rendimiento de tareas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 120,01 GB (111,77 GiB) en disco; factura estática total en preflight de 114,2 GB con el modelo 100 % residente.
- Mac de 192 GB o 256 GB: ejecución 100 % residente sin ajustes, con visión, MTP y contexto de 256k o más (118,1 GB frente al límite de GPU de macOS de 144–240 GB).
- Mac de 128 GB: ejecución 100 % residente aplicando `sudo sysctl iogpu.wired_limit_mb=124000` y `--no-vision` (112,5 GB).
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el modelo requiere el motor sushi sobre Apple Silicon.
- Requisito de sistema: Apple Silicon con macOS 26.2 o posterior y sushi v1.11.1 o superior.
- Opciones de despliegue: únicamente el motor sushi (https://github.com/beamivalice/sushi); no hay soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la cabeza MTP está incluida para decodificación especulativa, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.4bpw | 422B totales / 24B activos | 1.048.576 tokens | Apache 2.0 | Hugging Face, motor sushi (Apple Silicon) | Cuantización STQ a 2,40 bpw, 120,01 GB en disco |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | 1.048.576 tokens | Apache 2.0 | Hugging Face | Modelo base sin cuantizar; requiere hardware de mayor capacidad |
| Otras cuantizaciones del mismo modelo base | 422B totales / 24B activos | no disponible | Apache 2.0 | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre modelos alternativos de la misma categoría (MoE de ~400B con visión) en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,40 bpw introduce degradación medible: el KLD en wikitext es de 0,30280 con solo un 80,27 % de acuerdo top-1, muy por debajo del resto de categorías; el modelo puede ser menos fiable en texto genérico y prosa.
- La categoría multilingual muestra un KLD en ventana completa de 0,08470 frente a 0,03164 hasta el primer EOS, lo que indica mayor deriva en contextos largos multilingües.
- El modelo solo puede ejecutarse con el motor sushi en Apple Silicon con macOS 26.2 o posterior; no es portable a GPUs NVIDIA ni a otros runtimes de inferencia.
- En Macs de 128 GB es necesario desactivar la torre de visión (`--no-vision`) y ajustar el límite de memoria cableada del GPU, lo que elimina las capacidades image-text-to-text en esa configuración.
- La caché KV en FP8 implica una precisión reducida en contextos muy largos; no se publican métricas de degradación específicas para ventanas de 1M tokens.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o tasa de alucinación en la información disponible.
- Sesgos conocidos: no disponibles; no se documenta la composición del dataset de entrenamiento del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base debe verificarse en el repositorio original; el formato de pesos propietario de sushi puede limitar la redistribución de derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del artefacto.
- Los datos de la model card están fechados en diciembre de 2026; conviene verificar la vigencia de las versiones de sushi y macOS indicadas.

## Enlaces

- Hugging Face: https://huggingface.co/beamster/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.4bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor sushi: https://github.com/beamivalice/sushi
- Documentación de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve: https://github.com/ddalcu/mlx-serve
