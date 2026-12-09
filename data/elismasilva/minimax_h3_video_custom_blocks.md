# elismasilva/minimax_h3_video_custom_blocks

## Resumen

MiniMax-H3 custom blocks es un repositorio de bloques modulares para Diffusers, no un modelo con pesos propios. Lo publica el usuario elismasilva y contiene clases locales y bloques de pipeline que reproducen la implementación oficial del pipeline `minimax_h3` de Diffusers 0.43.0 para generación conjunta de vídeo y audio. Su propósito es permitir adaptaciones específicas del modelo orientadas a hardware de consumo, manteniendo trazabilidad frente al código original mediante commits que muestran cada cambio como un diff.

El repositorio no incluye pesos: los componentes se cargan desde `MiniMaxAI/MiniMax-H3`. La primera confirmación es el código fuente de Diffusers sin modificar; las posteriores añaden optimizaciones opcionales (precomputación exacta de AdaLN, encoder de texto reducido a las capas leídas, offload de chunks decodificados, chunking de feed-forward y normalización, residuales in-place, RoPE sin concatenación y selección de kernels de atención) que, con las opciones por defecto, producen resultados idénticos bit a bit al pipeline oficial.

Es relevante ahora porque aborda uno de los cuellos de botella del transformer de 33 B parámetros de MiniMax-H3: la proyección AdaLN, que concentra unos 13.0 B de parámetros (24.3 GiB en BF16, cerca del 40 % del transformer) y se recalcula en cada paso de inferencia. El enfoque modular permite revisar y comparar cada adaptación de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer 3D multimodal (vídeo y audio) con modulación AdaLN, empaquetado en el pipeline modular de Diffusers |
| Parametros totales | 33 B en el transformer (según la model card); el repositorio no contiene pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la cuantización se aplica fuera del código del modelo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en este repositorio; los pesos se cargan desde MiniMaxAI/MiniMax-H3 (formato no especificado) |

## Arquitectura y entrenamiento

El repositorio replica la arquitectura del pipeline `minimax_h3` de Diffusers 0.43.0: un transformer 3D que genera vídeo y audio de forma conjunta, con autoencoders separados para vídeo y audio (`autoencoder_kl_minimax_h3.py` y `autoencoder_kl_minimax_h3_audio.py`), un scheduler propio y un encoder de texto con 64 capas de condicionamiento. Los bloques cubren los flujos `t2va` (texto a vídeo y audio), `fl2va` (primer/último fotograma a vídeo y audio) y `ref2va` (referencia a vídeo y audio).

Cada bloque del transformer modula sus dos normalizaciones con seis parámetros (shift, scale y gate para atención y para feed-forward) obtenidos de una tabla `(timestep, modality)` calculada como `adaln_proj.linear(silu(temb))`. Esa proyección mapea 2688 entradas a 96 768 salidas, lo que supone 260 M parámetros por bloque y 13.0 B en los 50 bloques. La model card no aporta datos sobre el entrenamiento (número de tokens, composición del dataset, RLHF/DPO), por lo que esa información no está disponible.

Las innovaciones del repositorio son de inferencia, no de entrenamiento: precomputación exacta de AdaLN con tabla opcional guardada, variante `MiniMaxH3SplitAdaLNTransformer3DModel` que carga el checkpoint original sin las proyecciones AdaLN, encoder de texto que construye solo 51 de las 64 capas, offload de chunks decodificados a memoria host, denormalización de píxeles por lotes de fotogramas, chunking de filas en feed-forward y normalización, residuales in-place y RoPE sin concatenación. Todas producen salidas idénticas bit a bit salvo la selección de kernels de atención, que altera el orden de suma o la matemática.

## Capacidades

- Generación conjunta de vídeo y audio a partir de texto (`t2va`).
- Generación condicionada por primer y último fotograma (`fl2va`).
- Generación condicionada por imagen de referencia (`ref2va`).
- Carga de componentes con precisión BF16 mediante `load_components(dtype=torch.bfloat16)`.
- Optimizaciones opcionales activables por API: `precompute_adaln`, `adaln_table_path`, `enable_decoded_chunk_offload()`, `set_feed_forward_chunk_size(rows)`, `set_normalization_chunk_size(rows)`, `set_inplace_residuals()`, `set_rotary_without_concat()`, `set_attention_backend(...)` y `set_attention_dispatch_override(kernel)`.
- Selección de backend de atención de Diffusers o kernel por bloque.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Investigación sobre eficiencia en difusión: permite medir el impacto de cada optimización (AdaLN, chunking, offload) contra una línea base sin modificar, gracias a que cada cambio llega en su propio commit y con resultados idénticos bit a bit.
- Generación de vídeo con audio sincronizado en prototipos creativos: el flujo `t2va` produce ambos modales en una sola pasada, útil para demos de vídeo corto con banda sonora generada.
- Animación a partir de fotogramas clave: el flujo `fl2va` interpola entre un primer y un último fotograma, adecuado para storyboards y pruebas de continuidad visual.
- Transferencia de estilo o identidad con imagen de referencia: el flujo `ref2va` permite generar clips condicionados por una referencia visual concreta.
- Despliegue en hardware de consumo: las optimizaciones de memoria (offload de chunks decodificados, chunking de feed-forward y normalización) reducen los picos de activación y hacen viable ejecutar el pipeline en GPUs con menos VRAM que el baseline oficial.
- Auditoría de código de modelos: al partir del código oficial de Diffusers 0.43.0 y exponer cada adaptación como diff, sirve para revisar cambios de terceros antes de ejecutarlos con `trust_remote_code=True`.
- Integración en pipelines de Diffusers personalizados: los bloques modulares permiten sustituir componentes (transformer, VAEs, scheduler) manteniendo la interfaz del pipeline oficial `MiniMaxH3ModularPipeline`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las optimizaciones se miden contra la línea base sin modificar y que la mayoría produce salidas idénticas bit a bit, sin cifras de latencia, throughput ni métricas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia, solo las proyecciones AdaLN del transformer de 33 B ocupan 24.3 GiB en BF16, lo que exige GPUs de centro de datos para ejecutar el modelo completo sin cuantizar.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del transformer (33 B) se requiere al menos una GPU con 40-80 GB de VRAM para el modelo completo en BF16.
- Compatibilidad con GPU de consumo: no disponible. Las optimizaciones de memoria del repositorio están orientadas precisamente a reducir el consumo en hardware de consumo, pero no se publican cifras que confirmen qué tarjetas son suficientes.
- Opciones de despliegue: Diffusers 0.43.0 con `ModularPipelineBlocks.from_pretrained(..., trust_remote_code=True)` y `init_pipeline`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3 custom blocks (este repositorio) | 33 B (transformer) | no disponible | Apache 2.0 | Bloques de código en Hugging Face; pesos en MiniMaxAI/MiniMax-H3 |
| MiniMaxAI/MiniMax-H3 (oficial) | 33 B (transformer) | no disponible | no disponible en la información proporcionada | Pesos y pipeline oficial en Hugging Face |
| Otras alternativas de generación conjunta de vídeo y audio | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre este repositorio y el pipeline oficial más allá de la equivalencia bit a bit con las opciones por defecto.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin acceso a `MiniMaxAI/MiniMax-H3` no es funcional.
- `trust_remote_code=True` ejecuta código Python del repositorio; es imprescindible revisarlo antes de cargarlo.
- Si se inicializa el pipeline desde el índice oficial en lugar del `modular_model_index.json` local, se cargan las clases oficiales de Diffusers y las modificaciones locales se omiten silenciosamente.
- Al cargar desde una carpeta local, solo se copian al caché de módulos dinámicos las importaciones relativas directas del módulo de entrada; por eso `modular_blocks_minimax_h3.py` importa todos los módulos locales.
- La selección de kernels de atención puede cambiar el orden de suma o la matemática, por lo que deja de garantizar resultados idénticos bit a bit.
- La cuantización de pesos y la caché de pasos de bloques no forman parte de este repositorio; se aplican desde fuera del código del modelo.
- No se documentan sesgos, tasas de alucinación, limitaciones idiomáticas ni restricciones adicionales de la licencia Apache 2.0 más allá de las habituales.
- No hay datos publicados de calidad, latencia ni consumo de memoria, lo que dificulta evaluar el impacto real de las optimizaciones en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/elismasilva/minimax_h3_video_custom_blocks
- Pesos oficiales: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Issue de Diffusers referenciado (AdaLN): https://github.com/huggingface/diffusers/issues/15302
