# mavis-ai/Gemma4-26B-MoE-Q4T

## Resumen

Gemma4-26B-MoE-Q4T es una compilación cuantizada del modelo multimodal Gemma 4 26B A4B de Google DeepMind, publicada por mavis-ai para su plataforma R.E.V.I.S., un sistema operativo cognitivo local para Mac orientado a IA multiagente. El modelo base es un transformer MoE multimodal que acepta texto, imágenes y vídeo, con 30 capas, tamaño oculto de 2816, 128 expertos enrutados (8 activos por token) y una ventana de contexto de 262 144 tokens. La versión Q4T aplica una receta de cuantización sin datos (data-free) que reduce el peso a 15,65 GB decimales (14,6 GiB), pensada para ejecutarse en Apple Silicon.

La relevancia de esta ficha radica en dos aspectos. Primero, documenta un formato de cuantización poco habitual: los expertos enrutados se almacenan como tensores con codificación trellis de 4 bits (K4) y el resto de capas lineales en affine de 6 bits con grupo 64 (N6), con routers y torre de visión en BF16. Segundo, el paquete incluye drafters de decodificación especulativa (MTP y DFlash) en 8 bits que aceleran la inferencia. El resultado es un artefacto de despliegue muy específico: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM, y requiere el motor de inferencia propietario de R.E.V.I.S. v1.3.0 o posterior.

Conviene subrayar que no se trata de un fine-tune: no hubo entrenamiento de ningún tipo, solo conversión de pesos desde el checkpoint oficial (revisión `462a98a12e28e2cbcfccaf78fe41e3e50235e6ae`). El número de parámetros reportado en safetensors (9 237 780 046) corresponde a los tensores efectivamente almacenados tras la cuantización y el empaquetado trellis, no al recuento nominal del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto, imagen y vídeo); 30 capas, hidden size 2816, 128 expertos enrutados con 8 activos |
| Parametros totales | 9 237 780 046 (tensores almacenados en safetensors); modelo base nominal 26B A4B |
| Parametros activos | A4B (aproximadamente 4B activos por token, según nomenclatura del modelo base) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | Q4T: expertos enrutados K4 (trellis 4 bits, codebook MCG, tiles 16x16, rotación Hadamard de 128 puntos, vectores de signo por canal); capas lineales densas N6 (affine 6 bits, grupo 64); routers, normas y torre de visión en BF16; drafters en 8 bits affine g64; KV cache en 8 bits en tiempo de ejecución |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (core + 6 ficheros de expertos), con tensores trellis `.trellis`, `.suh`, `.svh`; requiere decodificación trellis específica |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 30 capas, dimensión oculta 2816 y 128 expertos enrutados de los que se activan 8 por token, lo que da la designación A4B (aproximadamente 4B parámetros activos). Incorpora una torre de visión y una proyección multimodal que procesan imágenes y vídeo junto con texto, y el LM head está atado a los embeddings de tokens. La ventana de contexto alcanza 262 144 tokens.

Esta publicación es exclusivamente una conversión de pesos: no hubo entrenamiento, fine-tune, RLHF ni DPO en este repositorio. La receta Q4T es fija y sin datos de calibración: los expertos enrutados se codifican con trellis de 4 bits sobre tiles de 16x16 con un codebook MCG, rotación Hadamard de 128 puntos y vectores de signo por canal, minimizando el error cuadrático medio sobre pesos rotados; no se emplean conjuntos de calibración, redondeo tipo Hessian, matrices de importancia ni entrenamiento consciente de cuantización. El ancho de experto 704 se almacena con padding a 768 por no ser múltiplo de 128. Las proyecciones de atención, el MLP denso y los embeddings se cuantizan a 6 bits affine con grupo 64 mediante `mx.quantize` (redondeo al más cercano). Los routers, normas, escalares de capa y la torre de visión se mantienen en BF16 porque la selección top-k de expertos es una decisión discontinua que no admite cuantización sin degradación.

Como innovación destacable, el paquete incluye tres drafters de decodificación especulativa: un drafter MTP de Google DeepMind en 8 bits (0,45 GB) con su ProposalHead (0,12 GB), y un drafter de bloques DFlash de Z-Lab en 8 bits (0,50 GB), que suman 1,11 GB. Además, el tokenizer publicado se ha corregido añadiendo 70 piezas de etiquetas HTML (ids 168-237) procedentes del SentencePiece de referencia de Google, marcadas como `special: false`, para que secuencias como `</div>` se codifiquen como una pieza completa en lugar de fragmentarse.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262 144 tokens.
- Comprensión de imágenes y vídeo mediante torre de visión en BF16 y proyección multimodal.
- Razonamiento y respuesta a instrucciones heredados del checkpoint `gemma-4-26B-A4B-it`.
- Decodificación especulativa integrada mediante drafters MTP y DFlash, que acelera la generación en el motor R.E.V.I.S.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo está empaquetado para R.E.V.I.S., un sistema multiagente, pero no se detallan capacidades específicas de agentes en la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo cabe en 14,6 GiB de pesos y se ejecuta íntegramente en Apple Silicon mediante R.E.V.I.S., lo que permite conversaciones multi-turno privadas sin conexión a la nube.
- Análisis de documentos largos: con 262 144 tokens de contexto, se pueden procesar contratos, informes o bases de código extensas en una sola pasada sin truncar.
- Procesamiento de imágenes y vídeo en local: la torre de visión en BF16 permite describir, clasificar o extraer información de capturas, fotografías y fotogramas de vídeo dentro de un flujo de trabajo de escritorio.
- Automatización multiagente en estación de trabajo: al estar empaquetado para R.E.V.I.S., encaja como motor cognitivo de agentes que orquestan tareas locales, con decodificación especulativa para reducir latencia.
- Prototipado de aplicaciones multimodales sin GPU dedicada: sirve para validar pipelines image-text-to-text en un Mac antes de migrar a infraestructura con GPUs NVIDIA.
- Investigación sobre cuantización trellis: el repositorio incluye manifiestos (`q4t_manifest.json`, `dense_n6_manifest.json`, `q4t-split-lineage.json`) y checksums que permiten estudiar la receta K4/N6 y verificar la integridad de los tensores.
- Evaluación de decodificación especulativa: los drafters MTP y DFlash incluidos permiten medir el impacto de la decodificación especulativa sobre el throughput en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de benchmarks, pero el contenido proporcionado se interrumpe antes de incluir cifras, por lo que no se reproducen números.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 15,65 GB decimales (14,6 GiB) de pesos, más 1,11 GB de drafters y la caché KV en 8 bits en tiempo de ejecución; el consumo total dependerá de la longitud de contexto.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente para alojar pesos, drafters y caché KV; no se especifican modelos de chip concretos en la información disponible.
- GPU NVIDIA: no se indica compatibilidad; el modelo no funciona en vLLM ni en transformers, por lo que A100, H100 o RTX 4090 no son opciones documentadas.
- GPU de consumo: no disponible; la única vía documentada es R.E.V.I.S. v1.3.0 o posterior en Mac.
- Opciones de despliegue: exclusivamente el motor de inferencia integrado en R.E.V.I.S. v1.3.0 o posterior. No es compatible con mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponibles; la decodificación especulativa con MTP y DFlash está pensada para mejorar la velocidad, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-26B-MoE-Q4T | 26B nominales, ~4B activos; 9,24B tensores almacenados | 262 144 | Texto, imagen, vídeo | Apache 2.0 | Solo R.E.V.I.S. v1.3.0+ |
| google/gemma-4-26B-A4B-it | 26B nominales, ~4B activos | 262 144 | Texto, imagen, vídeo | Licencia Gemma 4 (Apache 2.0 según el autor) | transformers, vLLM, mlx y otros |
| Gemma 4 26B A4B en otros formatos cuantizados | 26B nominales, ~4B activos | 262 144 | Texto, imagen, vídeo | Según el publicador | mlx-lm, llama.cpp, etc., según formato |

La comparativa se limita al modelo base y a sus derivados cuantizados, ya que no se dispone de datos de rendimiento de esta compilación frente a alternativas de otros fabricantes. La diferencia clave frente al checkpoint original es el tamaño reducido (15,65 GB frente al peso BF16 del base) y la incompatibilidad con los runners estándar.

## Limitaciones y advertencias

- Compatibilidad restringida: no se ejecuta en mlx-lm, mlx-vlm, transformers ni vLLM; requiere R.E.V.I.S. v1.3.0 o posterior, lo que limita su uso a ese ecosistema.
- Licencia: el repositorio se redistribuye como Apache 2.0, pero la model card enlaza la licencia de Gemma 4 de Google (`license_link`); conviene verificar los términos aplicables al uso comercial del modelo base.
- Verificación: el manifiesto del conversor registra `runtime_forward_verified: false`, es decir, la conversión verificó los pesos efectivos, no una pasada forward completa en el motor; la validación funcional queda del lado del runtime.
- Riesgo de alucinación: no se documenta ninguna mitigación específica; es un riesgo inherente a los modelos de lenguaje y no hay datos de evaluación en la información disponible.
- Sesgos: no disponibles; no se publica información sobre sesgos conocidos del modelo base ni de esta cuantización.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad en castellano u otras lenguas.
- Cuantización agresiva: los expertos enrutados a 4 bits trellis y las capas densas a 6 bits pueden degradar la calidad frente al checkpoint BF16; no se publican métricas que cuantifiquen esa pérdida.
- Tokenizer modificado: se añadieron 70 piezas de etiquetas HTML; aunque el cambio está documentado, cualquier comparación con el tokenizer original debe tenerlo en cuenta.
- Contexto largo: la caché KV en 8 bits a 262 144 tokens consume memoria adicional no cuantificada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Gemma4-26B-MoE-Q4T
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Sitio oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Actualizaciones en X: https://x.com/mavis_ai_jp
- Paper de referencia (arXiv 2602.06036): https://arxiv.org/abs/2602.06036
- Paper de referencia (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
