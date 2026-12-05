# Level5Tech/clef-flash-FP8

## Resumen

clef-flash-FP8 es una compilación cuantizada en FP8 (W8A8) del modelo Cloudflare/clef-flash, un modelo multimodal de 9B parámetros (9.409.813.744 según los pesos safetensors) orientado a tareas de decisión y conversación con entrada imagen-texto. Lo publica Level5Tech (Aleks Blagojevich y Trevor Sunderland) como material reproducible del artículo "The Noise Floor of a Quantization Comparison", que mide la deriva introducida por el motor de inferencia, reinicios, tamaño de lote y kernels frente a los efectos reales de la cuantización a 8 y 4 bits. No es una release oficial de Cloudflare.

La compilación está pensada para vLLM y se generó con llm-compressor. Mantiene en BF16 las partes sensibles a la precisión: la cabeza de esquema conjunta (joint schema head), la torre de visión, las normas y las proyecciones de puerta del Gated DeltaNet. El resto de pesos lineales se cuantizan a FP8, lo que reduce el tamaño del repositorio a 12,2 GB frente a los aproximadamente 18,8 GB que ocuparían los pesos en BF16.

Su relevancia es doble: por un lado ofrece una alternativa de despliegue más ligera del modelo base bajo licencia Apache-2.0; por otro, sirve como referencia metodológica para quien necesite evaluar si una diferencia de calidad observada entre builds cuantizados se debe a la cuantización o al ruido del propio stack de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5) con Gated DeltaNet y torre de visión; cabeza de esquema conjunta |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 W8A8 (generado con llm-compressor); capas críticas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia qwen3_5 según los tags de Hugging Face y combina atención con capas Gated DeltaNet, una torre de visión para entrada image-text-to-text y una cabeza de esquema conjunta que probablemente estructura la salida para tareas de decisión. La compilación FP8 conserva en BF16 la torre de visión, las normas, la cabeza de esquema y las proyecciones de puerta del Gated DeltaNet, y cuantiza el resto de matrices lineales a FP8 con activaciones también en 8 bits (W8A8).

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La contribución técnica de esta release no es el entrenamiento sino la metodología de cuantización y su evaluación: el artículo adjunto cuantifica la deriva por motor, reinicio, lote y kernel, y publica recetas y salidas por registro en el repositorio clef-quant-bench, lo que permite reproducir la comparación entre las seis builds de la colección.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text).
- Salida estructurada mediante cabeza de esquema conjunta, orientada a tareas de decisión.
- Razonamiento de varios pasos y uso como modelo de decisión en pipelines.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Clasificación y decisión multimodal: el modelo puede recibir pares imagen-texto y emitir una decisión estructurada gracias a su cabeza de esquema conjunta, útil en triaje de documentos escaneados o verificación de formularios.
- Despliegue en vLLM con FP8: al estar construido con llm-compressor y pensado para vLLM, encaja en servicios de inferencia que ya explotan kernels FP8 en GPU Ada Lovelace o Hopper para reducir VRAM y aumentar throughput.
- Evaluación de cuantización: sirve como build de referencia para medir la deriva frente a BF16 y frente a las versiones de 4 bits de la misma colección, usando las recetas y salidas publicadas en clef-quant-bench.
- Asistentes conversacionales con contexto visual: la torre de visión en BF16 permite mantener calidad en la interpretación de imágenes dentro de diálogos multi-turno.
- Automatización de back-office: extracción de datos de capturas o documentos y conversión a esquemas estructurados para su volcado en sistemas internos.
- Prototipado e investigación: al ser Apache-2.0 y caber en una sola GPU de 24 GB en FP8, es viable para experimentación académica sin clústeres dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El artículo asociado mide deriva de cuantización (diferencias entre builds y ruido de motor), no puntuaciones absolutas en MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: unos 12,2 GB solo para pesos en FP8; con caché KV y overhead de vLLM, entre 14 y 18 GB según longitud de contexto y lote.
- GPU recomendadas: H100, L40S, L4 y A100 para FP8 nativo; en Ampere (A100) el soporte FP8 es emulado o limitado según kernel.
- Consumer GPU: cabe en RTX 4090 (24 GB) y RTX 4080 Super (16 GB) con margen ajustado; en 12 GB no es viable sin cuantización adicional.
- Despliegue: vLLM es el motor objetivo declarado; llama.cpp, Ollama y TGI no están confirmados para este formato compressed-tensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| clef-flash-FP8 (este) | 9,4B | no disponible | imagen-texto | Apache-2.0 | safetensors FP8 |
| Cloudflare/clef-flash (base) | 9,4B | no disponible | imagen-texto | Apache-2.0 | safetensors BF16 |
| Otras builds de la colección Level5 | 9,4B | no disponible | imagen-texto | Apache-2.0 | safetensors 4/8 bits |

No se dispone de datos de rendimiento comparado con modelos de otras familias; la comparación natural es contra el modelo base y las seis builds de la colección del mismo autor.

## Limitaciones y advertencias

- No es una release oficial de Cloudflare; los pesos han sido modificados por cuantización, como indica el NOTICE.
- La cuantización FP8 introduce una deriva medible frente al modelo base; el artículo cuantifica esa deriva, pero no garantiza paridad exacta en todas las tareas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado para este build.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide planificar despliegues multilingües o de contexto largo con garantías.
- Compatibilidad de motores limitada: el formato compressed-tensors está orientado a vLLM; otros motores pueden requerir conversión.
- Uso comercial permitido por Apache-2.0, pero conviene revisar el LICENSE y NOTICE incluidos en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Level5Tech/clef-flash-FP8
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Artículo: https://arxiv.org/abs/2611.15671
- Repositorio de benchmarks y recetas: https://github.com/Level5Tech/clef-quant-bench
- Colección con las seis builds: https://huggingface.co/collections/Level5Tech/the-noise-floor-of-a-quantization-comparison-6afd62e8288cc5e14becefaf
- Release archivada: https://doi.org/10.5281/zenodo.24184497
