# Kawlyn/ring-mini-2.0-q4_k_m-loom

## Resumen

Ring-mini-2.0 (`Q4_K_M`, Thinking) es un paquete de inferencia nativo de HRX Loom (v0.3.0) publicado por Kawlyn para el modelo `inclusionAI/Ring-mini-2.0` de Ant Group. El modelo base es un Mixture-of-Experts (MoE) de razonamiento con 16 000 millones de parámetros totales y 1400 millones activos, orientado a tareas de razonamiento complejo y generación de código.

Este repositorio no almacena pesos GGUF propios: `model.json.lock` fija el archivo `Ring-mini-2.0-Q4_K_M.gguf` (9,23 GiB) del repositorio oficial `inclusionAI/Ring-mini-2.0-GGUF` en el commit `e058bacd93ac6566889f6cc810f35cdbc2500e3a`. El paquete aporta kernels específicos para GPUs AMD RDNA4 (`gfx12-generic`) y RDNA3 (`gfx11-generic`), junto con dos perfiles de configuración: `chat-16gb` (contexto de 32K, `rows=4`) y `chat-8gb` (contexto de 8K, `rows=1`).

Su relevancia actual reside en que habilita la ejecución de un MoE de razonamiento de 16B en GPUs de consumo AMD mediante Lemonade Server, con carga en frío de 1,67 s y velocidades de decodificación de hasta 292,3 tok/s en una RX 9070 XT, superando en throughput a ROCm b12973 y Vulkan en esa misma GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia bailingmoe2 |
| Parametros totales | 16B (16 000 millones) |
| Parametros activos | 1,4B (1400 millones) |
| Longitud de contexto | 32K (`chat-16gb`) / 8K (`chat-8gb`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (referenciado externamente; no almacenado en el repo). Kernels nativos HRX Loom v0.3.0 para RDNA4 (`gfx12-generic`) y RDNA3 (`gfx11-generic`) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura MoE `bailingmoe2` con 256 expertos, enrutamiento top-4 por grupos de 8 con Wave32, función sigmoide con sesgo, 1 experto compartido, 1 capa densa inicial y Rotary Position Embedding (RoPE) parcial 64/128. Los 16B parámetros totales se activan solo parcialmente (1,4B por token), lo que reduce el coste de memoria y cómputo por token a pesar del tamaño total.

El repositorio de Kawlyn es un paquete de despliegue (bundle) de HRX Loom v0.3.0 para Lemonade Server, no un modelo reentrenado. Incluye kernels específicos para AMD RDNA4 (`gfx12-generic`) y RDNA3 (`gfx11-generic`), y perfiles de ejecución predefinidos (`chat-16gb` con 32K de contexto y `rows=4`; `chat-8gb` con 8K y `rows=1`). El modelo base está etiquetado como modelo de razonamiento (`reasoning`) con modo thinking. No se ha publicado información sobre datos de entrenamiento, número de tokens o proceso de alineación (RLHF/DPO) en la información disponible.

## Capacidades

- Razonamiento complejo con modo thinking (etiquetas think), según las etiquetas y el título del repositorio.
- Generación de texto y código: el benchmark reporta decodificación en tareas "Essay / Code" con velocidades distintas por tarea.
- Procesamiento con ventana de contexto de hasta 32K tokens en el perfil `chat-16gb`.
- Ejecución optimizada específicamente en GPUs AMD RDNA4 y RDNA3 mediante kernels nativos HRX Loom.
- Soporte de integración con Lemonade Server (`lemonade pull Kawlyn/ring-mini-2.0-q4_k_m-loom`).
- Soporte de tool calling / function calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU AMD de gama consumer: el paquete está diseñado para RX 9070 XT (RDNA4) y arquitecturas RDNA3 mediante Lemonade Server, con kernels específicos y perfiles de 16 GB y 8 GB de VRAM, lo que permite ejecutar un MoE de 16B en hardware de escritorio.
- Asistentes de razonamiento en local: el modo thinking (etiquetas think) y el contexto de 32K lo hacen adecuado para tareas de análisis de documentos largos sin dependencia de la nube.
- Generación de código asistida: la decodificación de 292,3 tok/s en tareas de código en RX 9070 XT lo hace viable para autocompletado y generación de código interactiva en agentes de desarrollo locales.
- Procesamiento de contexto largo en iGPU: el perfil `chat-8gb` con 8K de contexto y el rendimiento registrado en Radeon 780M (44,0/44,7 tok/s) permiten ejecutarlo en portátiles o equipos sin GPU dedicada potente.
- Inferencia de bajo consumo energético: el benchmark muestra 2,804 tok/s/W en Vulkan en RX 9070 XT (89,1 W), lo que lo hace apto para entornos con límites térmicos o energéticos estrictos.
- Integración en pipelines de Lemonade Server: el comando `lemonade pull` permite automatizar la descarga y despliegue del bundle en entornos de desarrollo, facilitando pruebas y benchmarking reproducibles.

## Benchmarks y rendimiento

Datos publicados por el autor en Lemonade Server 2026.51.5, comparando Loom v0.3.0 con ROCm b12973 y Vulkan en RX 9070 XT y Vulkan en Radeon 780M:

| Metric | RX 9070 XT · Loom v0.3.0 | RX 9070 XT · ROCm b12973 | RX 9070 XT · Vulkan0 | Radeon 780M iGPU · Vulkan1 |
|---|---:|---:|---:|---:|
| Cold Load | 1,67 s | 5,83 s | 6,03 s | 8,94 s |
| Essay / Code Decode | 285,6 / 292,3 tok/s | 197,3 / 229,4 tok/s | 258,9 / 261,2 tok/s | 44,0 / 44,7 tok/s |
| 1K / 8K Prefill | 14 320 / 16 976 tok/s | 9 922 / 10 277 tok/s | 7 051 / 8 477 tok/s | 1 173 tok/s (1K) |
| Power Efficiency | 1,218 tok/s/W (218,6 W) | 1,289 tok/s/W (163,4 W) | 2,804 tok/s/W (89,1 W) | (APU) |
| Peak VRAM | 12,18 GiB | 12,50 GiB | 12,11 GiB | (GTT+UMA) |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: pico de 12,18 GiB en RX 9070 XT con Loom v0.3.0 (12,50 GiB con ROCm, 12,11 GiB con Vulkan). El bundle ofrece un perfil `chat-16gb` (32K de contexto) y otro `chat-8gb` (8K, `rows=1`).
- GPU recomendadas: AMD RX 9070 XT (RDNA4, `gfx1201`) y GPUs RDNA3 (`gfx1103`). Compatibilidad con NVIDIA u otras arquitecturas: no disponible en esta información.
- iGPU: Radeon 780M APU con memoria unificada (GTT+UMA), 44,0/44,7 tok/s de decodificación y 1 173 tok/s de prefill a 1K.
- Opciones de despliegue: Lemonade Server con HRX Loom v0.3.0 (`lemonade pull Kawlyn/ring-mini-2.0-q4_k_m-loom`), kernels RDNA4/RDNA3. Otras opciones (vLLM, llama.cpp, Ollama, TGI): no disponible para este bundle.
- Latencia y throughput: carga en frío de 1,67 s; decodificación de 285,6/292,3 tok/s y prefill de 14 320/16 976 tok/s en RX 9070 XT con Loom; 44,0/44,7 tok/s en Radeon 780M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kawlyn/ring-mini-2.0-q4_k_m-loom (este paquete) | 16B totales / 1,4B activos | 32K (`chat-16gb`) / 8K (`chat-8gb`) | 285,6/292,3 tok/s decodificación en RX 9070 XT con Loom | MIT | Hugging Face, Lemonade Server |
| inclusionAI/Ring-mini-2.0 (modelo base) | 16B totales / 1,4B activos | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| inclusionAI/Ring-mini-2.0-GGUF (pesos Q4_K_M) | 16B totales / 1,4B activos | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (commit `e058bacd...`) |

Alternativas adicionales de la misma categoría: no disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos GGUF; depende de `inclusionAI/Ring-mini-2.0-GGUF` en un commit específico (`e058bacd93ac6566889f6cc810f35cdbc2500e3a`). Si ese repositorio o commit cambian o se retiran, el bundle puede no resolver.
- Los kernels están limitados a AMD RDNA4 (`gfx12-generic`) y RDNA3 (`gfx11-generic`). Su uso en otras arquitecturas no está documentado.
- Solo se ofrece cuantización Q4_K_M; no hay datos sobre otras cuantizaciones ni sobre degradación de calidad asociada.
- No se han publicado datos sobre idiomas soportados, sesgos ni tasas de alucinación en la información disponible.
- El rendimiento reportado (benchmarks de Lemonade Server) proviene del autor del bundle y no de una evaluación independiente.
- La licencia MIT se indica en las etiquetas y en la cabecera del README; conviene verificar que se aplique al modelo base y a los datos de entrenamiento, no solo al bundle.
- El contexto máximo efectivo depende del perfil elegido (32K en `chat-16gb`, 8K en `chat-8gb`); no se ha validado el rendimiento más allá de los 8K en prefill en los benchmarks publicados.

## Enlaces

- Repositorio Hugging Face del bundle: https://huggingface.co/Kawlyn/ring-mini-2.0-q4_k_m-loom
- Repositorio del modelo base: https://huggingface.co/inclusionAI/Ring-mini-2.0
- Repositorio de pesos GGUF: https://huggingface.co/inclusionAI/Ring-mini-2.0-GGUF
- Dashboard de benchmarks RX 9070 XT: https://kawlyn.github.io/rx9070xt-loom-models/
- Comparativa multi-GPU e iGPU: https://kawlyn.github.io/rx9070xt-loom-models/multi-gpu.html
- Repositorio GitHub: https://github.com/kawlyn/rx9070xt-loom-models
