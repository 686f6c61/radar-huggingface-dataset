# AegonInfer/Nemotron-Dory2.0-4B-aegon

## Resumen

Nemotron-Dory2.0-4B (Aegon) es un empaquetado `.aegon` v1 de cuantización 4 bits del modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, publicado por AegonInfer para su motor de inferencia en dispositivo Aegon, orientado a Android (Qualcomm Hexagon v75 NPU, Adreno Vulkan y CPU). El modelo original lo desarrolla NVIDIA Labs y emplea una arquitectura híbrida de decodificador con recurrencia latente elástica (looped Gated DeltaProduct más atención), con 4B parámetros y un número configurable de bucles por token (1 a 4; 2 por defecto).

Su relevancia radica en que lleva un modelo de 4B a un archivo de 2,28 GB con cuantización GPTQ grupo 32 simétrica de 4 bits (4,5 bits por peso), cargable por `mmap` sin copia y ejecutable sin SDK propietario en NPU y GPU de smartphones. Las mediciones en un Galaxy S24 Ultra alcanzan 208,4 tok/s de prefill y 13,4–14,0 tok/s de decodificación en Hexagon con `K=2`, cifras que permiten despliegues de IA generativa local en movilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido loopeado Gated DeltaProduct (GDP) + atención con recurrencia latente elástica (1–4 bucles por token, 2 por defecto) |
| Parámetros totales | 4B (según el nombre del modelo base; desglose exacto no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | q4: grupo 32 simétrico 4 bits SoA (Q4_G32, 4,5 bits/peso) con escalas FP16 alineadas a 128 bytes; GPTQ + búsqueda de escalas MSE, RMSNorm en FP32 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Archivo `.aegon` v1 (zero-copy, tensores alineados a 128 bytes, config y tokenizador embebidos); pesos fuente en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base combina capas de Gated DeltaProduct con recurrencia latente elástica y capas de atención en un decodificador híbrido. La innovación principal es el bucle configurable por token: `K` puede ir de 1 a 4, de modo que cada token se procesa con distinto coste computacional y precisión, permitiendo un intercambio directo entre calidad y latencia. Con `K=2` (valor por defecto) se ejecutan dos bucles por token.

Este repositorio no reentrena el modelo: empaqueta los safetensors BF16 oficiales de NVIDIA con calibración GPTQ y búsqueda de escalas MSE, con una mejora de divergencia KL de 0,171 a 0,060 con `K=2`. El archive alinea todos los tensores a 128 bytes y embebe config y tokenizador para arranque por `mmap` sin copia, diseñado para las rutas HMX/HVX de Hexagon, DP4A de Vulkan y NEON de CPU. No se detallan datos del corpus de entrenamiento ni el uso de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto con bucle adaptable (`K` de 1 a 4) que ajusta calidad frente a velocidad.
- Inferencia en dispositivo en Android: NPU Hexagon v75 (HMX/HVX), GPU Adreno vía Vulkan y CPU.
- Ejecución sin SDK propietario del fabricante, con `mmap` zero-copy desde el archive `.aegon`.
- Despliegue reproducible mediante `aegon-cli` con selección de backend (`--backend hexagon|vulkan`) y número de bucles (`--loops`).
- Capacidad de razonamiento y código: no disponible como declaración explícita en la model card.
- Tool calling, agentes y capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Asistentes locales en Android sin conexión: el archive de 2,28 GB se carga con `mmap` y se ejecuta en NPU o GPU del terminal, por lo que un asistente de texto puede funcionar íntegramente en el dispositivo con unos 2 GiB de RSS pico.
- Autocompletado y dictado asistido de baja latencia: con `K=1` en Hexagon se obtienen 301,9 tok/s de prefill y 19 tok/s de decodificación, adecuado para respuestas cortas interactivas.
- Redacción y resumen en movilidad: con `K=2` por defecto se mantiene una relación de 208,4 tok/s de prefill y 13,4 tok/s de decodificación, suficiente para generar resúmenes de varios párrafos en segundo plano.
- Inferencia en dispositivos sin GPU dedicada: la ruta Vulkan sobre Adreno 750 rinde 98 tok/s de prefill y 16,6 tok/s de decodificación con `K=2`, útil como alternativa cuando la NPU está ocupada.
- Procesado por lotes con restricciones de memoria: el pico de RSS medido es de 1,93 GiB en NPU y 2,33 GiB en GPU con `K=2`, lo que permite ejecutar el modelo en terminales de 8 GB de RAM.
- Experimentación con calidad frente a latencia: los cuatro niveles de `K` (de 8,4 a 19 tok/s de decodificación) permiten perfilar el modelo en un mismo dispositivo según el presupuesto de respuesta.
- Integración en pipelines de CI para validar cuantización: `manifest.json` publica checksums SHA-256 y los tamaños exactos permiten verificar la integridad del artefacto antes de desplegarlo.

## Benchmarks y rendimiento

Mediciones verificadas en Samsung Galaxy S24 Ultra (SM-S928U1, Snapdragon 8 Gen 3, Hexagon v75 + Adreno 750 Vulkan 1.3), `--temp 0`, sin SDK propietarios:

| Bucles (`K`) | Hexagon HMX prefill (1.159 tok) | Hexagon decode | Vulkan prefill (740 tok) | Vulkan decode | Peak RSS (NPU / GPU) |
|---|---|---|---|---|---|
| `K=1` | 301,9 tok/s | 19,0 tok/s | 125,6 tok/s | 23,0 tok/s | 1,93 / 2,30 GiB |
| `K=2` (defecto) | 208,4 tok/s | 13,4–14,0 tok/s | 98,0 tok/s | 16,6 tok/s | 1,93 / 2,33 GiB |
| `K=3` | 161,5 tok/s | 10,1 tok/s | 64,9 tok/s | 12,8 tok/s | 1,95 / 2,33 GiB |
| `K=4` | 132,7 tok/s | 8,4 tok/s | 46,0 tok/s | 9,6 tok/s | 1,95 / 2,33 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el archive `q4` ocupa 2.282.417.792 bytes (2,28 GB; 2,13 GiB). RSS pico medido: 1,93 GiB en NPU y 2,30–2,33 GiB en GPU.
- GPU/NPU recomendadas: Qualcomm Hexagon v75 con HMX/HVX (Snapdragon 8 Gen 3, verificado en Galaxy S24 Ultra) y GPU Adreno con Vulkan 1.3. En PC no se especifican requisitos.
- GPU de consumo: no hay datos para tarjetas de escritorio; el formato `.aegon` está orientado a Android. En GPUs de consumo x86 sería necesario reconvertir desde los safetensors BF16 del modelo base.
- Opciones de despliegue: motor Aegon (`aegon-cli`), con backends `hexagon` y `vulkan`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: de 8,4 a 19,0 tok/s de decodificación en Hexagon y de 9,6 a 23,0 tok/s en Vulkan según `K`; prefill de 132,7 a 301,9 tok/s en Hexagon y de 46,0 a 125,6 tok/s en Vulkan.

## Comparativa con modelos similares

No hay datos disponibles sobre modelos comparables en la información proporcionada. El repositorio solo referencia su modelo base, `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` (BF16 safetensors), que sirve como referencia de precisión original frente a la versión q4 empaquetada; no se publican métricas de calidad de ninguno de los dos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluación de sesgos.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de calidad que permitan estimar el impacto de la cuantización q4 (4,5 bits/peso) frente al BF16 original.
- Idiomas: no se declara la lista de idiomas soportados; la model card no aporta información al respecto.
- Contexto: la longitud máxima de contexto no está documentada en la información disponible.
- Licencia: OpenMDW-1.1; conviene revisar los términos completos antes de uso comercial y la atribución al modelo base de NVIDIA.
- Formato propietario: el archive `.aegon` v1 solo es utilizable con el motor Aegon; fuera de Android habría que reconvertir desde el BF16 del modelo base.
- Hardware restringido: las cifras de rendimiento corresponden a un Snapdragon 8 Gen 3; en otros SoC, con versiones distintas de Hexagon o Adreno, el rendimiento y el soporte real pueden variar.
- Metodología de medición: los benchmarks indican `--temp 0` y una longitud de prefill concreta; no se detallan los prompts ni la repetibilidad de las cifras.
- Popularidad y mantenimiento: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AegonInfer/Nemotron-Dory2.0-4B-aegon
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Aegon (motor de inferencia en dispositivo): https://aegoninfer.dev
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Manifiesto con checksums: https://huggingface.co/AegonInfer/Nemotron-Dory2.0-4B-aegon/blob/main/manifest.json
