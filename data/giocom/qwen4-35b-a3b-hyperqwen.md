# giocom/Qwen4-35B-A3B-HyperQwen

## Resumen

Qwen4-35B-A3B-HyperQwen es una cuantización comunitaria del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario giocom. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a servir el modelo en una única GPU de consumo de 24 GB, en concreto una RTX 3090. Parte de la release NVFP4 de RadixArk (RadixArk/Qwen4-35B-A3B-NVFP4, revisión `b5e5f103`) y aplica una mezcla de formatos: expertos enrutados en NVFP4, capas densas y LM head en int8 weight-only, embeddings en NVFP4 y proyecciones GDN en int4 vía GPTQ.

El modelo base es un MoE de la familia Qwen4 con 35B de parámetros nominales y 3B activos por token (de ahí el sufijo A3B), lo que explica que el checkpoint real en safetensors sume 56.823.261.843 parámetros totales al incluir la tabla PLE n-gram y la capa MTP. La relevancia de esta ficha es doble: por un lado documenta una receta de cuantización agresiva para hardware limitado; por otro, advierte de que los pesos solo cargan en un stack muy concreto (vLLM nightly con el patch series del repositorio HyperQwen), no en vLLM, SGLang ni transformers estándar.

La licencia es Apache-2.0, heredada del modelo original y de la release NVFP4. El repositorio ocupa 44,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con capas GDN y capa MTP; pesos cuantizados |
| Parámetros totales | 56.823.261.843 (safetensors, incluye tabla PLE y MTP) |
| Parámetros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (expertos enrutados y embeddings), int8 weight-only ModelOpt INT8_PB_WO con grupos de 128 (capas densas y LM head), int4 GPTQ (proyecciones GDN de entrada y salida) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards principales de 21,7 GB, más `ple-ngram.safetensors` de 20,5 GB y `w4_gptq.safetensors` de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B de parámetros y 3B activos, e incorpora capas GDN (proyecciones que esta conversión cuantiza aparte en int4) y una capa MTP (multi-token prediction) que el autor cuantiza con los mismos esquemas que el resto. La conversión parte de la release NVFP4 de RadixArk, generada con NVIDIA Model Optimizer, y se realiza con el script `qwen4/scripts/convert_q4.py` usando las opciones `--mtp quant --lm-head int8 --embed nvfp4 --dense int8`.

El sidecar int4 se genera con `w4_calibrate.py` y `gptq_w4.py`, calibrado sobre 311.366 tokens compuestos por fragmentos de 14 libros de Project Gutenberg, artículos de Wikipedia en ocho idiomas, código Python y documentos Markdown. No hay información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. La innovación técnica destacable es la mezcla de precisiones por tipo de capa para encajar en 24 GB de VRAM, junto con el uso de decodificación especulativa mediante el drafter DFlash2 en modo MTP.

## Capacidades

- Generación de texto en modo chat y completado, servido a través de la API OpenAI de `vllm serve` en `127.0.0.1:8000` con el nombre de modelo `qwen4`.
- Razonamiento y matemáticas: el autor reporta 400 tok/s en modo un usuario para prosa matemática y de código.
- Generación de código: 400 tok/s en código y 589 tok/s en problemas de HumanEval (657 tok/s con el drafter DFlash2).
- Decodificación especulativa con MTP y drafter DFlash2 para reducir latencia en un solo usuario.
- Servicio concurrente: aproximadamente 2.820 tok/s agregados sobre 96 peticiones concurrentes en una RTX 3090 a 270 W.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Servicio de chat en una sola GPU de consumo: el modelo cabe en una RTX 3090 de 24 GB con 40 GB de memoria de host libre, lo que permite desplegar un MoE de 35B en estaciones de trabajo sin GPU de datacenter.
- Generación de código en local para equipos pequeños: con 400 tok/s en modo un usuario y 589 tok/s en HumanEval, es adecuado para asistentes de programación interactivos servidos desde una única tarjeta.
- Evaluación de problemas de código tipo HumanEval: el throughput medido en esa tarea permite ejecutar suites de evaluación internas con latencia baja.
- Inferencia concurrente para prototipos de producto: los ~2.820 tok/s agregados sobre 96 peticiones lo hacen válido para demos multiusuario o entornos de staging con carga moderada.
- Investigación en cuantización: sirve como referencia reproducible de una receta mixta NVFP4/int8/int4 con scripts de conversión y calibración publicados.
- Despliegue con Docker Compose: el repositorio incluye `qwen4/docker-compose.yml` con modos `conc` (concurrencia) y `mtp` (un usuario, respuesta más rápida), útil para entornos con NVIDIA Container Toolkit.
- Pruebas de decodificación especulativa: el modo MTP con DFlash2 permite medir el impacto del drafter en latencia por token frente al modo concurrente.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de throughput del autor, no resultados de calidad en benchmarks estándar.

| Métrica | Valor |
|---|---|
| Throughput agregado (96 peticiones concurrentes, RTX 3090 a 270 W) | ~2.820 tok/s |
| Throughput un usuario, prosa | 230 tok/s |
| Throughput un usuario, matemáticas y código | 400 tok/s |
| Throughput un usuario, HumanEval | 589 tok/s |
| Throughput un usuario, HumanEval con drafter DFlash2 | 657 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: una GPU NVIDIA de 24 GB es suficiente según el autor (RTX 3090 verificada).
- Memoria de host: 40 GB libres; la tabla `ple-ngram.safetensors` de 20,5 GB permanece en memoria de host.
- Disco: 45 GB libres.
- Controlador: CUDA 13.
- GPU recomendadas: RTX 3090 (probada); otras tarjetas de 24 GB no están documentadas en la información disponible.
- Despliegue: exclusivamente vLLM nightly con el patch series `qwen4/` del repositorio HyperQwen (PR 499, rama `qwen4-35b-a3b-sm86`). vLLM estándar, SGLang y transformers no leen estos formatos.
- Opciones de instalación: Docker Compose con NVIDIA Container Toolkit, o entorno virtual con `uv` y `nvcc` en el PATH.
- Latencia y throughput: ver tabla de benchmarks; el modo MTP ofrece la respuesta individual más rápida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HyperQwen | 56,8B totales / 3B activos | no disponible | NVFP4 + int8 + int4 | Apache-2.0 | Hugging Face (0 descargas) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | NVFP4 | Apache-2.0 (según modelo base) | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | no disponible | pesos originales | Apache-2.0 | Hugging Face |

La comparativa de rendimiento frente a estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo carga en un stack específico: vLLM nightly con el patch series del repositorio HyperQwen; no funciona en vLLM estándar, SGLang ni transformers.
- El patch series aún no está fusionado (PR 499), por lo que la reproducibilidad depende de una rama temporal.
- Requiere CUDA 13 y 40 GB de memoria de host, lo que limita su despliegue en entornos con menos recursos.
- La cuantización mixta NVFP4/int8/int4 puede degradar la calidad respecto al modelo original; no se publican evaluaciones de calidad que lo cuantifiquen.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible, aunque es inherente a los modelos generativos.
- Idiomas soportados: no declarados.
- Longitud de contexto: no disponible, lo que impide planificar cargas con ventanas largas.
- Uso comercial: permitido por Apache-2.0, pero la licencia cubre el modelo y la release NVFP4; las conversiones añadidas por este repositorio se declaran bajo la misma licencia.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/giocom/Qwen4-35B-A3B-HyperQwen
- Modelo base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
- README de la pista Qwen4: https://github.com/syv-ai/HyperQwen/blob/main/qwen4/README.md
- Pull request 499: https://github.com/syv-ai/HyperQwen/pull/499
