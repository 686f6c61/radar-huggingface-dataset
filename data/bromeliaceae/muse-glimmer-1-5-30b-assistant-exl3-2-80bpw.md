# bromeliaceae/Muse-Glimmer-1.5-30B-assistant-exl3-2.80bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-exl3-2.80bpw es un repositorio de cuantización EXL3 (ExLlamaV3) a 2,80 bits por peso del drafter DFlash-2 asociado a Muse Glimmer 1.5, el modelo de lenguaje causal de 30.000 millones de parámetros desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026. El repositorio pertenece al usuario bromeliaceae y deriva del modelo base `meta-models/Muse-Glimmer-1.5-30B`, cuya arquitectura es un transformer causal denso con un codificador de percepción ViT-G/14 de aproximadamente 1.800 millones de parámetros para entradas de imagen y vídeo.

La relevancia de esta ficha radica en que el artefacto no es el modelo principal, sino un componente auxiliar de decodificación especulativa (drafter) empaquetado en formato EXL3 a 2,80 bpw. Según los metadatos del Hub, el repositorio contiene 572.632.576 parámetros de pesos completos y ocupa 1,1 GB, lo que concuerda con un drafter de unos 2.800 millones de parámetros cuantizado agresivamente (la model card del modelo base describe el drafter DFlash-2 como un módulo de 5 capas y ~2,8B parámetros en W4A16).

El interés práctico es doble: por un lado, permite acelerar la inferencia del modelo principal de 30B mediante decodificación especulativa en entornos con memoria limitada; por otro, el modelo base destaca por su contexto de más de 1 millón de tokens, su soporte multimodal nativo (texto, imagen y vídeo de entrada) y su orientación a flujos agénticos y de programación, con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafter DFlash-2 (transformer causal ligero, 5 capas) para decodificación especulativa; modelo base: transformer causal denso con codificador de percepción ViT-G/14 |
| Parámetros totales | 572.632.576 parámetros de pesos en el repositorio (drafter cuantizado); modelo base: ~29,6B (incluyendo codificador visual) |
| Parámetros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 1M+ tokens (modelo base) |
| Tipos de cuantización | EXL3 a 2,80 bits por peso (este repositorio); el modelo base ofrece NVFP4 e INT4 (INT4w/INT8a) vía QAD |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el drafter DFlash-2 en formato EXL3 a 2,80 bpw, pensado para acompañar a Muse-Glimmer-1.5-30B en pipelines de decodificación especulativa. La model card del modelo base describe el drafter como un módulo de aproximadamente 2,8B parámetros y 5 capas, entrenado con cuantización consciente (QAT W4A16) sobre atención, MLP y proyección de características, sin cuantizar activaciones ni caché KV. Este repositorio aplica una cuantización posterior más agresiva (EXL3 2,80 bpw) para reducir aún más la huella de memoria.

El modelo base, sobre el que se apoya el drafter, es un transformer causal denso de 29,6B parámetros con dimensión oculta 6656, 52 capas, patrón de atención `[Local, Local, Local, Global]` repetido, ventana deslizante de 2048 tokens, atención con compuerta, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968, codificación posicional RoPE (θ = 500.000, solo en capas locales) y vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales). Incluye un codificador de percepción ViT-G/14 de ~1,8B parámetros, 50 capas, anchura 1536 y patch de 14, con hasta 4.096 tokens visuales por imagen.

En cuanto al entrenamiento, la model card indica datos multimodales de fuentes públicas, de terceros y de productos de Meta, con corte de conocimiento el 28 de febrero de 2026. Se menciona destilación consciente de cuantización (QAD) para las variantes NVFP4 e INT4 del modelo base, y decodificación especulativa con drafters DFlash-2. No se detallan el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en el modelo base; el drafter acelera la generación mediante propuestas de tokens verificadas por el modelo principal.
- Razonamiento de múltiples pasos y flujos agénticos, con trazas de razonamiento más concisas según la model card del modelo base.
- Generación y edición de código en tareas complejas de programación.
- Llamada a herramientas (tool calling) y uso de funciones, con secuencias de llamadas más breves.
- Soporte multimodal de entrada: texto, imagen y vídeo (el modelo base; el drafter asiste la decodificación de texto).
- Manejo de contexto largo de más de 1 millón de tokens para flujos de trabajo prolongados.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Aceleración de inferencia local del modelo de 30B: el drafter EXL3 a 2,80 bpw se usa junto a Muse-Glimmer-1.5-30B para decodificación especulativa, reduciendo la latencia por token en GPU de consumo con poca VRAM disponible para el módulo auxiliar.
- Asistentes de programación en IDE: el modelo base completa tareas de código de varios pasos y el drafter acelera la generación de tokens en entornos locales con contexto de 1M+ tokens para repositorios completos.
- Agentes autónomos de larga duración: flujos que encadenan llamadas a herramientas durante muchas iteraciones se benefician del contexto extendido y de trazas de razonamiento más cortas, con el drafter reduciendo el coste computacional por paso.
- Atención al cliente multimodal: el modelo base acepta imágenes y vídeo como entrada, lo que permite gestionar consultas con capturas de pantalla o clips, manteniendo conversaciones multi-turno largas gracias a la ventana de 1M+ tokens.
- Análisis de documentos extensos: resumen y extracción de información sobre contratos o informes de cientos de miles de tokens, con el drafter mejorando el throughput en despliegues con recursos limitados.
- Despliegue en hardware no Blackwell: el formato EXL3 permite ejecutar el drafter en GPUs con poca memoria, complementando las variantes NVFP4 e INT4 del modelo base en entornos Apple, AMD, Intel o NVIDIA pre-Blackwell.
- Prototipado de pipelines de decodificación especulativa: investigadores pueden evaluar el impacto de cuantizaciones agresivas (2,80 bpw) del drafter en la tasa de aceptación y en la latencia final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card del modelo base sí menciona pérdidas medias de precisión de las variantes cuantizadas del modelo principal (1,3 % para NVFP4 y 2,0 % para INT4 frente al modelo BF16), pero no se ofrecen métricas específicas del drafter EXL3 a 2,80 bpw ni resultados de MMLU, HumanEval, GSM8K u otros conjuntos.

## Requisitos de hardware

- VRAM estimada para el drafter: el repositorio ocupa 1,1 GB en disco; en inferencia EXL3 a 2,80 bpw se espera una huella de aproximadamente 1-2 GB, dependiendo del runtime y de los buffers.
- VRAM estimada para el modelo base de 30B: no disponible en la información proporcionada; las variantes NVFP4 e INT4 del modelo base tienen un consumo de memoria similar según la model card.
- GPU recomendadas: el modelo base acelera NVFP4 en NVIDIA Blackwell (Tensor Cores nativos) e INT4/INT8 en Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, AMD/Intel GPUs y CPUs. El drafter EXL3 requiere un runtime compatible con ExLlamaV3.
- GPU de consumo: el drafter cabe holgadamente en cualquier GPU de consumo moderna; el modelo base de 30B cuantizado a 4 bits se sitúa en el rango de 24 GB de VRAM, aunque este dato no está confirmado en la información disponible.
- Opciones de despliegue: ExLlamaV3 (formato EXL3), `muse-inference` (motor oficial basado en PyTorch, ExecuTorch y Helion con servidor HTTP local, tool calling y multi-sesión), y runtimes con soporte para NVFP4/INT4 en el caso del modelo base.
- Latencia y throughput: no disponible. La decodificación especulativa con DFlash-2 se presenta como mecanismo de aceleración en hardware de consumo, sin cifras concretas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-exl3-2.80bpw (este repo) | 572,6M (drafter) | 1M+ (modelo base) | Texto/imagen/vídeo entrada (base) | Apache 2.0 | Hugging Face, 8 descargas |
| Muse-Glimmer-1.5-30B (base, BF16) | ~29,6B | 1M+ | Texto/imagen/vídeo entrada | Apache 2.0 | Hugging Face (colección Muse Glimmer 1.5) |
| Muse-Glimmer-1.5-30B NVFP4 | ~29,6B | 1M+ | Texto/imagen/vídeo entrada | Apache 2.0 | Hugging Face (colección Muse Glimmer 1.5) |
| Muse-Glimmer-1.5-30B INT4 (INT4w/INT8a) | ~29,6B | 1M+ | Texto/imagen/vídeo entrada | Apache 2.0 | Hugging Face (colección Muse Glimmer 1.5) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, modalidades, licencia y disponibilidad. No se identifican en la información modelos de terceros directamente comparables al drafter DFlash-2.

## Limitaciones y advertencias

- Este repositorio contiene solo el drafter, no el modelo de lenguaje completo; no puede usarse de forma autónoma para generar texto sin Muse-Glimmer-1.5-30B.
- La cuantización EXL3 a 2,80 bpw es más agresiva que la W4A16 con la que se entrenó el drafter (QAT), por lo que la tasa de aceptación de tokens puede degradarse respecto a la versión de referencia; no hay datos publicados que lo cuantifiquen.
- La model card advierte de que el soporte nativo de Muse Glimmer 1.5 aún no ha llegado a los motores upstream y remite a una guía temporal de inicio; la integración en producción puede requerir pasos adicionales.
- Sesgos conocidos: no disponible en la información proporcionada; al entrenarse con datos de productos y servicios de Meta y de terceros, es esperable heredar sesgos de esas fuentes, aunque no se documentan.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento del modelo base, no detalladas.
- El repositorio tiene 8 descargas y 0 likes, lo que sugiere una validación comunitaria muy limitada; no hay evidencia pública de pruebas en producción.
- La fecha de creación (diciembre de 2026) y el corte de conocimiento del modelo base (febrero de 2026) implican que el modelo puede desconocer eventos posteriores a esa fecha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bromeliaceae/Muse-Glimmer-1.5-30B-assistant-exl3-2.80bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper del codificador de percepción (arxiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper sobre cuantización de caché KV (arxiv:2609.19969): https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Blog de NVIDIA sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
