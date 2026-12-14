# brandonmusic/Inkling2-mini-variable-looped-transformer-Flare

## Resumen

Inkling2-mini-variable-looped-transformer-Flare es un paquete de ejecución distribuido por brandonmusic para el modelo de investigación `thinkingmachines/TML-d24-varloop-research`, desarrollado por Thinking Machines Lab. No se trata de un modelo nuevo entrenado desde cero, sino de una preparación de runtime lista para desplegar en una única GPU NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB) mediante el motor propietario Hyperflare (Flare). El paquete incluye pesos, kernels CUDA compilados, gráficas CUDA capturadas y firmas, de modo que no hay compilación ni ajuste en el arranque.

El modelo subyacente es un transformer decoder-only de tipo MoE con 24 capas, 26.4B parámetros totales y 5.4B activos en tres pasadas fijas, con 128 expertos enrutados y 8 activos por token. Su rasgo arquitectónico distintivo es el bloque central con pesos compartidos que se repite un número variable de pasadas (entrenado con 1 a 5, post-entrenado con 3), con mezcla de estados ocultos entre pasadas mediante compuertas de rango 64. A tres pasadas, cada token ejecuta 48 visitas de capa.

Es relevante ahora por su combinación de contexto extremo (1.048.576 tokens por petición), capacidades multimodales texto-imagen, decodificación especulativa adaptativa y un formato de pesos de precisión mixta nativa (NVFP4 para expertos en capas 0-19, MXFP8 en capas 20-23, BF16 para densas y visión). Su principal restricción es que solo puede cargarse con Hyperflare: Transformers, vLLM, SGLang y llama.cpp no son compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE con bloque central de pesos compartidos y pasadas variables (looped transformer) |
| Parametros totales | 26.4B |
| Parametros activos | 5.4B (a 3 pasadas fijas) |
| Longitud de contexto | 1.048.576 tokens por petición; prefill en fragmentos de 8.192 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, capas 0-19), MXFP8 (expertos enrutados, capas 20-23), BF16 (pesos densos y visión), FP8 E4M3 para caché KV; sin recuantización |
| Idiomas soportados | no disponible |
| Licencia | Local Inference Lab License 1.0 (lil-license-1.0); modelo base Apache-2.0 sujeto a la Acceptable Use Policy de Thinking Machines |
| Formato de pesos | Formato propietario Hyperflare (no compatible con safetensors estándar, GGUF, vLLM, SGLang ni llama.cpp); incluye `mtp.safetensors` para la cabeza draft |
| Capas | 24 (capas 0-5 y 18-23 ejecutan una vez; capas 6-17 con pesos compartidos y repetición) |
| Expertos | 128 enrutados, 8 activos por token |
| Ancho oculto | 2.304 |
| Vocabulario | 200.058 tokens |
| Vision tower | 23 capas BF16, ancho 1.024, parches de 20x20 px fusionados 2x2 en un token por celda de 40x40 px |
| Cabeza draft | 3 capas MTP, hasta 7 tokens draft por ronda |
| Requisitos de hardware | 1x RTX PRO 6000 Blackwell 96 GB (SM120), Linux x86-64, glibc 2.39+, driver CUDA 13.2, 22.6 GB de disco |
| Concurrencia | Hasta 32 peticiones simultáneas |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 24 capas con mezcla de expertos (128 expertos, 8 activos por token). Las capas 0-5 y 18-23 se ejecutan una sola vez, mientras que las capas centrales 6-17 comparten pesos y se repiten un número configurable de pasadas. Las pasadas no se encadenan secuencialmente: cada una parte de la salida de la capa 5 y mezcla el bloque central de la pasada anterior y el estado oculto final del bucle mediante compuertas de mensaje aprendidas de rango 64. El modelo fue entrenado con 1 a 5 pasadas y post-entrenado con 3, configuración que se fija en este paquete.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en la información proporcionada. La innovación técnica documentada incluye la decodificación especulativa adaptativa con una cabeza draft MTP de 3 capas que toma estados ocultos en las visitas de capa 5, 23, 41 y 48 y propone hasta 7 tokens por ronda, con una tasa de borradores aceptados del 43.1 % en el brazo regular y del 34.2 % en el brazo A. El paquete Flare añade kernels CUDA precompilados, gráficas CUDA capturadas y una caché KV en FP8 E4M3 sin recuantización.

## Capacidades

- Generación de texto conversacional multi-turno con separación de `reasoning_content` respecto a `content` en la API.
- Razonamiento con modo thinking activable y control mediante `reasoning_effort` (incluido `none`).
- Procesamiento de imágenes: pipeline image-text-to-text con vision tower de 23 capas BF16.
- Tool calling y function calling, con soporte de llamadas en paralelo, manejo de errores de herramienta y `apply_patch` personalizado.
- Razonamiento agéntico multi-paso verificado en suite propia de 3 ensayos por caso.
- Contexto extremo de hasta 1.048.576 tokens por petición, con prefill fragmentado en bloques de 8.192 tokens.
- Decodificación especulativa adaptativa con hasta 7 tokens draft por ronda.
- Salida de logprobs por prompt mediante `--prompt-logprobs`.
- API compatible con OpenAI bajo `/v1` con nombre de modelo `TML-d24-varloop-research`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de repositorios completos: con 1.048.576 tokens de contexto y prefill a 19.802 tok/s en prompts de 128K, el modelo puede ingerir bases de código extensas y responder preguntas cruzadas entre ficheros sin recuperación externa.
- Agentes de herramientas en producción: el soporte verificado de tool calling multi-turno, llamadas paralelas y manejo de errores permite construir orquestadores que encadenan APIs externas con razonamiento intermedio.
- Document Intelligence multimodal: el pipeline image-text-to-text y la suite de visión (15 de 15 comprobaciones superadas) lo hacen apto para extracción de datos de documentos escaneados, tablas e imágenes combinadas con texto.
- Asistencia conversacional de baja latencia: 227.3 tok/s en decodificación con una petición y 2.135.7 tok/s agregados con 32 peticiones permiten desplegar chat multi-usuario en una sola GPU.
- Auditoría de contexto largo: la prueba needle-in-a-haystack con 12 de 12 aciertos hasta 1.036.894 tokens respalda tareas de verificación normativa, contractual o de registros extensos.
- Generación de código asistida: con 320.6 tok/s de mediana en prompts de código (Sieve) y 303.2 tok/s en pruebas tipo Tetris con thinking activo, es viable como backend de autocompletado y generación en IDE.
- Evaluación de razonamiento científico: GPQA Diamond al 81.3 % y MMLU-Pro al 81.2 % lo sitúan como candidato para asistentes de investigación y validación de hipótesis.
- Despliegue en infraestructura de una sola GPU: al cargar 30.00 GiB con 61.9 GiB disponibles para caché KV (3.440.640 tokens), permite servir cargas de trabajo de contexto masivo sin clúster multi-GPU.

## Benchmarks y rendimiento

Medidos el 2026-11-21 sobre el paquete `gb202-tp1-202611212301` (velocidad) y `gb202-tp1-202611211545` (calidad, mismos pesos y precisión).

| Prueba | Resultado |
|---|---|
| Perplejidad (pasaje inglés de 2.048 tokens) | 2.860029 (referencia Transformers BF16: 2.855019, +0.18 %) |
| GPQA Diamond (198 preguntas, 1 ejecución) | 161/198, 81.3 % (IC 95 %: 75.3-86.1 %) |
| MMLU-Pro (1.000 preguntas, 1 ejecución) | 812/1.000, 81.2 % (IC 95 %: 78.7-83.5 %) |
| BFCL v4 tool calling (4.441 casos) | no-live 75.71 %, live 68.76 %, multi-turno 36.00 % |
| Needle in a haystack (hasta 1.036.894 tokens) | 12 de 12 encontrados |
| Suite de visión Inkling-2 | 15 de 15 superadas |
| Tool calling multi-turno (`agentic_suite.py`, 3 ensayos/caso) | PASS (3/3 chat, Responses function, error de herramienta, `apply_patch`, paralelo) |
| Invariancia causal en fronteras de 16 tokens (L = 65..117) | Diferencia máxima de logprob 6e-6 |
| Decodificación, 1 petición (0 contexto) | 227.3 tok/s |
| Decodificación, 2 / 4 / 8 peticiones | 368.0 / 599.0 / 884.5 tok/s |
| Decodificación, 16 / 32 peticiones | 1.559.0 / 2.135.7 tok/s |
| Decodificación, 1 petición a 32K / 128K contexto | 216.8 / 192.5 tok/s |
| Procesamiento de prompt, 8K / 64K / 128K | 27.130 / 23.004 / 19.802 tok/s |
| Borradores aceptados | 43.1 % (brazo regular), 34.2 % (brazo A) |
| Memoria cargada (límite 92 GiB) | 30.00 GiB (20.9 GiB de pesos) |
| Caché KV junto a pesos (límite 92 GiB) | 61.9 GiB (3.440.640 tokens KV) |
| Arranque (caché de página vacía / recarga en caliente) | 6.1 s en frío (pesos 1.8 s) / 6.2 s en caliente |

## Requisitos de hardware

- VRAM: 30.00 GiB cargados con límite de 92 GiB (20.9 GiB de pesos), más 61.9 GiB disponibles para caché KV.
- GPU obligatoria: 1x NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB). El paquete está compilado para esta arquitectura; no se documenta soporte para A100, H100 ni otras GPUs.
- No cabe en GPUs de consumo convencionales (RTX 4090, 5090) por arquitectura de kernels y requisito de memoria.
- Sistema: Linux x86-64, glibc 2.39+, driver CUDA 13.2, 22.6 GB de disco.
- Despliegue: exclusivamente mediante el ejecutable Hyperflare incluido; no compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Throughput: hasta 2.135.7 tok/s agregados con 32 peticiones; 227.3 tok/s en una sola petición sin contexto.
- Latencia de arranque: 6.1 s en frío y 6.2 s en recarga en caliente sobre NVMe PCIe 5.0.
- Concurrencia máxima: 32 peticiones simultáneas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A nivel estructural, las alternativas de la misma categoría (MoE de ~25-30B con contexto largo y capacidades multimodales) no pueden contrastarse aquí con cifras verificables. Cabe señalar que este paquete no es comparable en portabilidad con modelos distribuidos en safetensors o GGUF: su formato Hyperflare lo ata a una GPU y un runtime concretos, mientras que alternativas como los MoE abiertos en formato estándar pueden desplegarse en vLLM, SGLang o llama.cpp.

## Limitaciones y advertencias

- El modelo base es una variante de investigación y Thinking Machines no lo recomienda para uso en producción.
- Formato propietario: no se puede cargar con Transformers, vLLM, SGLang ni llama.cpp, lo que bloquea la portabilidad y la integración con ecosistemas estándar.
- Dependencia de hardware único: requiere una RTX PRO 6000 Blackwell (SM120); no hay soporte documentado para otras GPU.
- Licencia Local Inference Lab 1.0 con cláusulas no detalladas en la información disponible; el modelo base Apache-2.0 queda sujeto además a la Acceptable Use Policy de Thinking Machines, que aplica a todo uso del paquete. Verificar compatibilidad antes de uso comercial.
- Idiomas soportados no documentados; el único benchmark de perplejidad reportado es en inglés.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks de conocimiento (GPQA, MMLU-Pro) son de una sola ejecución, con intervalos de confianza amplios.
- BFCL v4 multi-turno con 36.00 % indica margen de mejora claro en tool calling conversacional.
- El rendimiento reportado se midió con overclock de memoria (+6000 MHz) y tarjeta dedicada; en condiciones estándar puede diferir.
- GPQA Diamond, MMLU-Pro, BFCL v4 y needle-in-a-haystack se midieron en un paquete previo (`gb202-tp1-202611211545`) y no se repitieron en el paquete de velocidad.
- Los benchmarks de velocidad y los de calidad se ejecutaron en dos variantes distintas de la RTX PRO 6000 (600 W y Max-Q 300 W respectivamente).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brandonmusic/Inkling2-mini-variable-looped-transformer-Flare
- Guía de configuración gb202: https://huggingface.co/brandonmusic/Inkling2-mini-variable-looped-transformer-Flare/blob/gb202/README.md
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Licencia (LICENSE): https://huggingface.co/brandonmusic/Inkling2-mini-variable-looped-transformer-Flare/blob/main/LICENSE
- Créditos (CREDITS.md): https://huggingface.co/brandonmusic/Inkling2-mini-variable-looped-transformer-Flare/blob/main/CREDITS.md
