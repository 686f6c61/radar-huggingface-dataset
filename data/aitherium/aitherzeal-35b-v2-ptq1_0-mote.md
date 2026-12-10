# Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE

## Resumen

AitherZeal-35B v2 es un modelo de lenguaje multimodal de tipo Mixture-of-Ternary-Experts (MoTE) publicado por Aitherium, derivado del modelo base Qwen4-35B-A3B mediante destilación secuencial y entrenamiento consciente de cuantización (QAT). El artefacto que nos ocupa es una distribución en formato GGUF con cuantización ternaria PTQ1_0 que reduce los pesos de los expertos enrutados a 1,75 bits por peso, permitiendo ejecutar un modelo de 55.518.065.792 parámetros totales en aproximadamente 8,81 GiB de VRAM de GPU más 13,11 GiB de embeddings por capa en RAM del sistema.

El modelo está pensado para despliegue local en estaciones de trabajo y sistemas de memoria unificada, con soporte nativo de visión mediante proyectores `mmproj` y decodificación especulativa a través de una cabeza MTP (Multi-Token Prediction) de una capa. Incluye además una suite de artefactos complementarios (proyectores de visión en Q8_0 y F16, cabeza MTP ternaria) que lo convierten en un paquete completo para inferencia multimodal de largo contexto en hardware de consumo.

Su relevancia actual radica en que demuestra que un modelo MoE de 35B con capacidades agénticas y de visión puede servirse en una sola GPU de consumo (RTX 5090) con velocidades de decodificación superiores a 170 tok/s mediante decodificación especulativa, manteniendo paridad exacta en modo greedy. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Ternary-Experts (MoTE), transformer MoE con expertos cuantizados a 1,75 bpw |
| Parametros totales | 55.518.065.792 (según safetensors); etiquetado comercial como 35B-A3B |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, sin cifra exacta confirmada) |
| Longitud de contexto | no disponible (la model card menciona paridad lossless "through 16K context" en la cabeza MTP, no el contexto máximo del modelo) |
| Tipos de cuantizacion | PTQ1_0 (ternaria, GGUF type 143, block-512 Walsh-Hadamard rotation); embeddings por capa en Q5_0; proyectores de visión en Q8_0 y F16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos principales, MTP y mmproj) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen4-35B-A3B, una arquitectura de mezcla de expertos, y se transforma mediante un proceso de dos etapas: primero una destilación a nivel de secuencia con SFT, y después un entrenamiento consciente de cuantización (QAT) con profesor congelado y divergencia KL simétrica, dropout estocástico de router (p = 0,08) y exportación a escala entrenada en formato ternario PTQ1_0. Los expertos enrutados se comprimen a 1,75 bits por peso con rotación Walsh-Hadamard por bloques de 512, lo que permite reducir drásticamente la huella de memoria manteniendo el comportamiento del modelo profesor.

La distribución separa los pesos de GPU (8,81 GiB) de los embeddings por capa (Per-Layer Embeddings, 13,11 GiB en Q5_0 alojados en RAM del sistema), lo que da un GGUF total de 21,93 GiB. Incorpora además una cabeza de predicción multi-token (MTP) tipo Eagle de una sola capa y 252 MiB para decodificación especulativa, y proyectores de visión nativos con un ViT de 27 capas más un merger espacial 2×2. La model card cita soporte de decodificación especulativa, MTP y contexto largo como rasgos técnicos destacados, aunque no detalla el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento agéntico multi-paso: la model card reporta 250/345 (73,2%) en la suite determinista AitherBench de 345 tareas.
- Capacidades de codificación y edición de JSON/código, con velocidades de decodificación especulativa medidas de 168,17 tok/s en código y 179,33 tok/s en ediciones JSON/código.
- Visión nativa (image-text-to-text): OCR de planos de ingeniería y de indicadores, con 4/4 (100%) en las pruebas citadas.
- Decodificación especulativa mediante cabeza MTP con paridad lossless en modo greedy hasta 16K de contexto (18/18, 4.590/4.590 tokens, 0 diferencias).
- Soporte de contexto largo (citado como tag, sin cifra máxima confirmada).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de codificación local: el modelo puede integrarse en un IDE o CLI para autocompletado y edición de código, aprovechando la cabeza MTP que alcanza 168,17 tok/s en código sobre una RTX 5090, lo que reduce la latencia percibida en bucles de edición iterativa.
- Automatización agéntica de tareas: con un 73,2% en la suite AitherBench de 345 tareas, es adecuado para pipelines de agentes que ejecutan pasos múltiples sobre herramientas y ficheros en entornos controlados.
- Análisis de documentación técnica y planos: gracias a los proyectores de visión nativos y al OCR de planos de ingeniería e indicadores (4/4 en las pruebas citadas), puede extraer información estructurada de diagramas y esquemas.
- Edición estructurada de datos: la velocidad de 179,33 tok/s en ediciones JSON/código lo hace útil para tareas de transformación y reparación de JSON en producción, con decodificación especulativa que acelera la generación de estructuras repetitivas.
- Despliegue en estación de trabajo con memoria unificada: la separación entre pesos de GPU (8,81 GiB) y embeddings en RAM (13,11 GiB) permite ejecutarlo en equipos con una GPU de consumo y suficiente RAM de sistema, sin necesidad de clústeres multi-GPU.
- Procesamiento de conversaciones multi-turno de contexto largo: el soporte de contexto largo y la reutilización de Prefix-KV citada en las notas de campo del autor lo hacen apto para sesiones de 10 a 40 turnos en asistentes de codificación.
- Inferencia en navegador o entornos edge: aunque este artefacto concreto es GGUF para GPU, la familia incluye variantes sub-1-bit y ternarias para WebGPU/WASM, lo que permite desplegar la misma familia en navegador si se requiere.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| AitherBench (345 tareas deterministas) | 250/345 (73,2%) | Suite agéntica propia del autor |
| Decodificación especulativa en código | 168,17 tok/s | RTX 5090, cabeza MTP |
| Decodificación especulativa en JSON/código | 179,33 tok/s | RTX 5090, cabeza MTP |
| Paridad greedy con MTP | 18/18, 4.590/4.590 tokens, 0 diffs | Hasta 16K de contexto |
| Codificación de visión (warm) | 118,14–126,82 ms | Proyectores Q8_0/F16 |
| Decodificación con visión | 57,11–57,66 tok/s | RTX 5090 |
| Throughput E2E con visión | 132,93 tok/s | RTX 5090 |
| OCR de planos e indicadores | 4/4 (100%) | Pruebas citadas por el autor |
| Throughput daemon Rust `awzeal-d` | 174,37 tok/s mediana / 179,08 tok/s pico, batch=1 | RTX 5090, TTFT 140,53 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden de la model card del autor y de suites propias, no de evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,81 GiB para pesos de GPU, más 580,7 MiB (Q8_0) o 855,9 MiB (F16) para el proyector de visión, más 252 MiB para la cabeza MTP. Los embeddings por capa (13,11 GiB en Q5_0) residen en RAM del sistema.
- RAM de sistema: al menos ~13,11 GiB adicionales para los embeddings por capa, más overhead del runtime.
- GPU recomendadas: RTX 5090 (mediciones del autor); cabe en GPUs de consumo con 12-16 GiB de VRAM si se dispone de RAM suficiente para los embeddings.
- Cabe en consumer GPU: sí, en RTX 5090 y previsiblemente en RTX 4090 y GPUs con 12 GiB o más, según el reparto GPU/RAM descrito.
- Opciones de despliegue: daemon Rust propietario `awzeal-d` (GPL-3.0-only, binarios de 3,45 MiB x86_64 y 3,01 MiB aarch64); al ser GGUF, es compatible con el ecosistema llama.cpp/Ollama, aunque la model card no lo confirma explícitamente. Soporte de endpoints citado en los tags.
- Latencia y throughput: TTFT mediana de 140,53 ms y 174,37 tok/s mediana (179,08 pico) en batch=1 sobre RTX 5090 con `awzeal-d`; 168,17–179,33 tok/s con decodificación especulativa MTP; 132,93 tok/s E2E con visión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B v2 PTQ1_0 MoTE | 55.518.065.792 totales (etiquetado 35B-A3B) | no disponible | Ternaria 1,75 bpw | Apache-2.0 | Hugging Face, GitHub, WebGPU |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | BF16/FP16 estándar | Apache-2.0 | Hugging Face |
| AitherZeal-35B v2 LB2-v2 (misma familia) | 35B MoE | no disponible | Sub-1-bit (0,787 bpp), 5,207 GiB | Apache-2.0 | Hugging Face |
| AitherBits-4B-v2 PTQ1_0 (misma familia) | 4B | no disponible | Ternaria, 2,39 GiB | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (`language: en`); el rendimiento en castellano u otros idiomas no está garantizado.
- Datos de benchmarks propios: las cifras de AitherBench y de velocidad proceden del autor del modelo, sin validación independiente.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, requiere verificación en producción.
- Sesgos conocidos: no documentados en la model card.
- Contexto máximo: no se especifica la longitud máxima de contexto del modelo; solo se cita paridad de la cabeza MTP hasta 16K.
- Dependencia de tooling propio: las mediciones de rendimiento más altas se obtienen con el daemon Rust `awzeal-d`, de licencia GPL-3.0-only, lo que puede condicionar la integración en productos propietarios.
- Reparto GPU/RAM: el rendimiento depende de mantener los embeddings por capa en RAM rápida; configuraciones con poca RAM o ancho de banda limitado degradarán el throughput.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los artefactos auxiliares (por ejemplo, `awzeal-d` es GPL-3.0-only).
- Madurez: modelo publicado en diciembre de 2026 con pocas descargas (2.609) y un solo like, lo que sugiere escasa validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sub-1-bit WebGPU: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Variante ternaria 4B: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Daemon Rust `awzeal-d`: https://awzeal.a30.run/
- Blog técnico del daemon: https://blog.aitherium.com/blog/zero-python-3-plane-rust-core
- Notas de campo de codificación multi-turno: https://qwen4-35b.a30.run/
- Demo en navegador: https://aitherium.com/os
- Aplicación: https://app.aitherium.com
- Demo agéntica: https://live.agentvs.ai
- Portal de artefactos: https://artifacts.aitherium.com
- Manifiesto: https://artifact.aitherium.com/manifest.json
- GGUF sub-1-bit WebGPU: https://weights.aitherium.com/AitherZeal-35B-v2-LB2-v2.gguf
- GGUF ternario 4B WebGPU: https://weights.aitherium.com/AitherBits-4B-v2-Qwen35-PTQ1_0.gguf
- Streamer PLE: https://ple.a30.services
- Repositorio GitHub: https://github.com/Aitherium/aitherkvcache
- Release flagship 256E: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-ptq1-mote
- Release 128E pruned: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
- Release proyectores de visión: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-mmproj
- Blog capstone de la familia: https://blog.aitherium.com/blog/aitherzeal-35b-v2-and-aitherbits-4b-capstone-release
- Blog WebGPU en navegador: https://blog.aitherium.com/blog/running-35b-moe-in-browser-webgpu-awzeal-vs-prismml-bonsai
- Blog awzeal.wasm: https://blog.aitherium.com/blog/awzeal-wasm-4b-ternary-in-31kb-wasm-simd128
