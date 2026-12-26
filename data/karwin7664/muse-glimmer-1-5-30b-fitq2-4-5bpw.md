# karwin7664/Muse-Glimmer-1.5-30B-FITQ2-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-4.5bpw es un checkpoint cuantizado del modelo multimodal text-only y vision de `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario karwin7664 el 26 de diciembre de 2026 bajo licencia Apache-2.0. El modelo original emplea una arquitectura de tipo trellis quantized (según los metadatos del repositorio) y está orientado a tareas image-text-to-text y conversacionales con soporte de visión.

La cuantización se realizó con el formato FITQ 2.0 (`v2.0.1`), un esquema trellis de 4.50 bits por peso con redondeo bidireccional `H_out`, pensado para ajustarse a GPUs de 24 GB. Según la model card, el checkpoint ocupa 16{,}74 GiB de pesos totales en GPU (incluyendo 1{,}35 GiB de visión en fq6), lo que deja 15{,}39 GiB de margen en el caso text-only para caché KV de contexto largo. El repositorio sigue la librería `trellis` y se distribuye en formato safetensors.

Su relevancia inmediata es limitada: el repositorio tiene 0 descargas y 0 likes, el modelo base (`meta-models/Muse-Glimmer-1.5-30B`) no tiene información pública verificable en la información disponible, y el soporte nativo de inferencia FITQ 2.0 en el ecosistema CUDAXceed está anunciado como objetivo para la versión `v1.1` (aún no disponible). El tooling de verificación y conversión (`Morrowmake/fitq`) sí está disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Trellis quantized (arquitectura base no disponible; etiqueta `muse_glimmer`) |
| Parámetros totales | 5.504.723.856 (según metadatos del Hub; el nombre indica 30B, discrepancia no resuelta) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FITQ 2.0 trellis, 4,50 bpw con redondeo bidireccional `H_out`; visión en fq6 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (LICENSE preservada del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe únicamente el proceso de cuantización, no la arquitectura del modelo base. El checkpoint ha sido producido con `Morrowmake/fitq` `v2.0.1`, un cuantizador trellis abierto con soporte de conversión, verificación de integridad y evaluación de referencia. La cuantización emplea redondeo bidireccional `H_out` y una asignación en dos niveles: los pesos de texto permanecen en FITQ 4,50 bpw y los de visión se mantienen en fq6 para preservar precisión multimodal. El resultado ocupa 16,74 GiB en GPU, con 15,39 GiB en modo text-only.

No se dispone de información sobre datos de entrenamiento del modelo base (número de tokens, composición del dataset) ni sobre técnicas de alineación (RLHF, DPO). El autor afirma haber evaluado el checkpoint cuantizado directamente contra el modelo BF16 de referencia mediante `fitq eval`, pero no se publican resultados numéricos de esa evaluación.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Procesamiento image-text-to-text (pipeline declarado `image-text-to-text`), con rama de visión preservada a mayor precisión (fq6).
- Cuantización a 4,50 bpw orientada a GPUs de 24 GB con margen para contexto largo en texto.
- Verificación de integridad del checkpoint y evaluación de referencia con `Morrowmake/fitq`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional multimodal en una GPU de 24 GB: el checkpoint cabe en 16,74 GiB totales, por lo que un RTX 4090 o similar puede ejecutar diálogo image-text-to-text con margen de ~7 GB para activaciones y KV cache.
- Descripción de imágenes y análisis visual en pipelines de preprocesado: la rama de visión en fq6 mantiene mayor precisión que una cuantización agresiva uniforme.
- Evaluación y benchmarking de esquemas de cuantización trellis: el checkpoint incluye tooling de verificación (`fitq`) para comparar contra el BF16 de referencia antes de adoptar FITQ 2.0 en producción.
- Reproducción de investigaciones sobre cuantización orientada a GPUs de consumo: el checkpoint sirve como punto de partida para validar el impacto de 4,50 bpw frente a formatos como GGUF Q4_K_M en modelos multimodales.
- Integración futura en el ecosistema CUDAXceed: una vez disponible el soporte nativo FITQ 2.0 (objetivo `v1.1`), el modelo podrá desplegarse en GPUs NVIDIA de arquitecturas Volta, Turing, Ampere, Ada y Blackwell a través de los forks respectivos.
- Pruebas de long-context en modo text-only: los 15,39 GiB libres permiten experimentar con contextos extensos en GPUs de 24 GB, aunque la longitud de contexto oficial del modelo base no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación contra el BF16 de referencia con `fitq eval`, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada: 16,74 GiB para pesos totales (texto + visión en fq6); 15,39 GiB en modo text-only.
- GPU recomendadas: RTX 4090, L40S, RTX 6000 Ada y cualquier GPU con al menos 24 GB para el caso completo; A100/H100 con amplio margen.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) y en GPUs de 24 GB o superior; no cabe en GPUs de 16 GB o inferior sin cuantización adicional.
- Opciones de despliegue: `trellis` (librería declarada en el Hub), `Morrowmake/fitq` para verificación y evaluación; soporte nativo de inferencia en CUDAXceed y forks anunciado como objetivo para `v1.1`. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2-4.5bpw | 5.504.723.856 (metadatos) | No disponible | No disponible | Apache-2.0 | Disponible en HF; inferencia FITQ 2.0 pendiente (`v1.1`) |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | No disponible | No disponible | No disponible | Apache-2.0 | Modelo base; formato BF16 sin cuantizar |
| Alternativas de cuantización trellis (p. ej., GGUF Q4) | No disponible | No disponible | No disponible | Varía | No disponible para este modelo |

No se dispone de modelos directamente comparables en la información proporcionada: el modelo base no está documentado públicamente en los datos disponibles y no hay benchmarks publicados que permitan comparar con alternativas del mismo tamaño.

## Limitaciones y advertencias

- Sesgos: no documentados en el repositorio; al no publicarse datos de entrenamiento del modelo base, no es posible evaluar sesgo inherente.
- Riesgo de alucinación: no cuantificado; no hay evaluación publicada.
- Contexto e idiomas: longitud de contexto e idiomas soportados no disponibles, lo que impide validar uso multilingüe o de contextos largos sin pruebas propias.
- Licencia: Apache-2.0 permite uso comercial y modificaciones; se recomienda revisar el LICENSE del modelo base antes de producción.
- Caveat de producción: el soporte nativo de inferencia FITQ 2.0 en CUDAXceed está anunciado como objetivo para `v1.1` y no está disponible hoy; solo el tooling de verificación (`Morrowmake/fitq`) está operativo. El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción.
- Discrepancia de parámetros: el nombre indica 30B pero los metadatos del Hub reportan 5.504.723.856 parámetros; conviene verificar antes de dimensionar infraestructura.
- Rendimiento de cuantización: no se han publicado métricas de degradación frente al BF16 de referencia, a pesar de que la model card menciona una evaluación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ2-4.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- CUDAXceed (hub de inferencia): https://github.com/wjsghk7664/CUDAXceed
- Simulador interactivo de GPU y setup: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
- Forks por arquitectura: VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, BlackwellXceed-Dense, VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed (todos en https://github.com/wjsghk7664/)
- FITQ converter y verifier: https://github.com/Morrowmake/fitq
