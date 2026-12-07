# intel-ai/Wan2.2-T2V-A14B-Diffusers-NVFP4-AutoRound

## Resumen

Wan2.2-T2V-A14B-Diffusers-NVFP4-AutoRound es una versión cuantizada en NVFP4 (W4A4) del modelo de generación de vídeo texto-a-vídeo Wan2.2-T2V-A14B de Wan-AI, publicada por Intel AI mediante su herramienta AutoRound. El modelo original es un sistema de difusión con dos expertos transformer (arquitectura MoE de difusión) que genera vídeo de alta resolución a partir de descripciones textuales. Esta versión reduce los pesos y activaciones de ambos expertos a FP4 E2M1 con escalas de bloque FP8 E4M3, manteniendo intactos el codificador de texto, el VAE, los embeddings y las normas.

La relevancia de esta ficha radica en que demuestra que la cuantización agresiva a 4 bits (NVFP4) sobre un modelo de difusión de vídeo de 8.100 millones de parámetros puede preservar la calidad de generación con una degradación media de solo el 0,65 % en las métricas de VBench evaluadas. Esto abre la puerta a desplegar generación de vídeo de 720p en hardware Blackwell (B200) con menor huella de memoria y mayor throughput que la referencia BF16.

El checkpoint se distribuye en formato safetensors para la librería diffusers, con licencia Apache 2.0 heredada del modelo base, y está pensado para inferencia con vLLM-Omni usando atención TRTLLM_ATTN y GEMMs CUTLASS NVFP4 de FlashInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión con dos expertos transformer (MoE de difusión), pipeline WanPipeline |
| Parametros totales | 8.141.215.584 (8,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | NVFP4 W4A4: pesos y activaciones FP4 E2M1, grupo de 16, escalas de bloque FP8 E4M3, escalas globales FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato AutoRound), 8-bit en tags |
| Resolucion de video | 1280 × 720 (720p) |
| Fotogramas por generacion | 81 fotogramas a 16 fps (por defecto en el ejemplo) |
| Pasos de inferencia | 40 (configuracion evaluada) |

## Arquitectura y entrenamiento

El modelo base Wan2.2-T2V-A14B emplea una arquitectura de difusión con dos expertos transformer independientes (`transformer` y `transformer_2`), cada uno con 400 capas lineales cuantizadas en esta versión. Esta estructura de doble experto permite separar el modelado de distintas fases o escalas del proceso de difusión, una innovación propia de la familia Wan 2.2. El pipeline se expone a través de `WanPipeline` en diffusers.

La cuantización se realizó con AutoRound 0.17.0 usando el algoritmo RTN (round-to-nearest) puro, sin optimización de redondeo (`--disable_opt_rtn`, `--iters 0`). Se calibró con el dataset OpenS2V (32 muestras, batch de 1, 8 pasos de inferencia de calibración) para obtener las escalas globales estáticas de activación, mientras que las escalas de bloque se aplican de forma dinámica. Los pesos y activaciones de ambos expertos se cuantizan a FP4, pero el codificador de texto, el VAE, los embeddings, las normas y las proyecciones excluidas permanecen en precisión completa. No se aplicó RLHF ni DPO; es una transformación de compresión sobre el checkpoint original.

## Capacidades

- Generación de vídeo texto-a-vídeo a 1280 × 720 píxeles con 81 fotogramas a 16 fps.
- Control fino mediante prompt positivo, prompt negativo, guidance scale dual (4.0 / 3.0), boundary ratio (0.875) y flow shift (5.0).
- Generación determinista con semilla configurable.
- Soporte de inferencia con vLLM-Omni mediante endpoint `/v1/videos` y API Python offline.
- Aceleración hardware específica para NVIDIA Blackwell: atención TRTLLM_ATTN y GEMMs CUTLASS NVFP4 de FlashInfer.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües: no disponibles (el prompt de ejemplo usa inglés y el prompt negativo oficial está en chino).

## Casos de uso

- Generación de vídeo publicitario a 720p: el modelo produce clips de 81 fotogramas (unos 5 segundos a 16 fps) adecuados para anuncios cortos, con control de estilo mediante prompt negativo y guidance dual.
- Prototipado rápido de storyboards: estudios de animación pueden generar borradores de escenas a partir de descripciones textuales antes de pasar a producción, aprovechando la reducción de memoria de la cuantización NVFP4.
- Creación de contenido para redes sociales: clips verticales u horizontales de 5 segundos generados por lotes con semilla fija para reproducibilidad.
- Investigación en cuantización de modelos de difusión: sirve como referencia reproducible para comparar NVFP4 frente a BF16 en tareas de vídeo, con métricas VBench publicadas.
- Despliegue en infraestructura Blackwell: organizaciones con GPU B200 pueden servir el modelo vía vLLM-Omni para aplicaciones internas de generación de vídeo bajo demanda.
- Evaluación comparativa de pipelines de difusión: útil para medir el impacto de la cuantización W4A4 en consistencia de sujeto y calidad estética frente al modelo base.
- Generación de material didáctico o demostraciones técnicas: clips cortos controlados por prompt para documentación o presentaciones.

## Benchmarks y rendimiento

Evaluación con VBench 0.1.5 sobre 165 prompts (72 de `subject_consistency` y 93 de `overall_consistency`), un vídeo por prompt, resolución 1280 × 720, 81 fotogramas, 40 pasos, semilla 42, CFG 4.0/3.0. Los valores son fracciones; mayor es mejor.

| Metrica | BF16 | NVFP4 | Recuperacion |
|---|---:|---:|---:|
| imaging_quality | 0.721889 | 0.719336 | 99,65 % |
| aesthetic_quality | 0.622004 | 0.609699 | 98,02 % |
| motion_smoothness | 0.980194 | 0.980903 | 100,07 % |
| overall_consistency | 0.237381 | 0.238401 | 100,43 % |
| subject_consistency | 0.951550 | 0.947457 | 99,57 % |

El cambio relativo absoluto medio en estas cinco métricas es del 0,65 %. Se trata de una evaluación de subconjunto con un vídeo por prompt, no del protocolo completo de cinco muestras de VBench; no se reporta puntuación total de VBench.

## Requisitos de hardware

- VRAM estimada: el repo pesa 28,5 GB, por lo que la inferencia NVFP4 requiere del orden de 30 GB de VRAM para pesos y buffers, más memoria para activaciones y VAE. No se dispone de cifra oficial exacta.
- GPU recomendadas: NVIDIA B200 (entorno evaluado con CUDA 12.8.93). La aceleración NVFP4 con CUTLASS y TRTLLM_ATTN está orientada a arquitecturas Blackwell.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU sin soporte nativo NVFP4; el modelo depende de kernels específicos de Blackwell.
- Opciones de despliegue: vLLM-Omni (commit 7465c0f52), con `DIFFUSION_ATTENTION_BACKEND=TRTLLM_ATTN`; también API Python offline de vLLM-Omni. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Entorno evaluado: Python 3.12.3, PyTorch 2.14.0, vLLM 0.33.0, FlashInfer 0.7.2.post1.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-T2V-A14B-Diffusers-NVFP4-AutoRound (este) | 8,14 mil millones | 1280 × 720 | NVFP4 W4A4 | Apache 2.0 | Hugging Face, vLLM-Omni |
| Wan2.2-T2V-A14B-Diffusers (base BF16) | 8,14 mil millones | 1280 × 720 | BF16 | Apache 2.0 | Hugging Face, diffusers |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos de texto-a-vídeo de tamaño similar no está disponible en la información proporcionada. La referencia principal es el propio modelo base en BF16, frente al cual esta versión mantiene la calidad con un 0,65 % de degradación media.

## Limitaciones y advertencias

- Los vídeos generados pueden contener artefactos, contenido inexacto o sesgos heredados del modelo base.
- La evaluación cubre un subconjunto limitado de prompts y una sola semilla; pequeñas subidas en algunas métricas no demuestran una mejora general de calidad.
- No se reporta puntuación total de VBench ni evaluación con el protocolo completo de cinco muestras.
- La cuantización NVFP4 requiere hardware Blackwell y kernels específicos (TRTLLM_ATTN, CUTLASS NVFP4); no se garantiza funcionamiento en GPU Ampere o Ada.
- Es imprescindible mantener sin modificar los metadatos de cuantización exportados por AutoRound; alterarlos puede romper la inferencia.
- El modelo no es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.
- Idiomas soportados no documentados; el prompt negativo oficial está en chino y el ejemplo en inglés.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base y realizar pruebas de calidad y seguridad antes de desplegar en producción.
- No se han publicado datos de latencia ni throughput, lo que dificulta planificar capacidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intel-ai/Wan2.2-T2V-A14B-Diffusers-NVFP4-AutoRound
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
- Repositorio AutoRound de Intel: https://github.com/intel/auto-round
- vLLM-Omni (commit evaluado): https://github.com/vllm-project/vllm-omni/tree/7465c0f52bcb46a55f62c1b8613846cda30d0083
- Paper de AutoRound referenciado en tags: https://arxiv.org/abs/2309.05516
- Vídeo BF16 de referencia: https://huggingface.co/intel-ai/Wan2.2-T2V-A14B-Diffusers-NVFP4-AutoRound/resolve/main/assets/cat_boxing_bf16.mp4
- Vídeo NVFP4 de este modelo: https://huggingface.co/intel-ai/Wan2.2-T2V-A14B-Diffusers-NVFP4-AutoRound/resolve/main/assets/cat_boxing_nvfp4.mp4
