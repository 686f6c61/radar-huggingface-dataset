# mavis-ai/Gemma4-12B-Q6T

## Resumen

mavis-ai/Gemma4-12B-Q6T es una cuantización derivada del modelo multimodal denso google/gemma-4-12B-it, publicada por mavis-ai para su sistema R.E.V.I.S. (un "Cognitive OS" local para Mac con Apple Silicon). El paquete no es un fine-tune: es una conversión data-free del checkpoint oficial (revisión `707f0a3b`) en la que las proyecciones MLP se almacenan como tensores con codificación trellis de 6 bits y las proyecciones de atención y los embeddings se guardan en 8 bits afines con grupo de 64.

El modelo base es un transformer denso de 48 capas con 40 capas de atención de ventana deslizante (ventana de 1.024 tokens) y 8 capas de atención completa, tamaño oculto 3.840, dimensión intermedia MLP de 15.360 y vocabulario de 262.144 tokens. Acepta texto, imagen y vídeo (y audio en el modelo base, aunque el motor Q.E.L.V.A.R.I. no lo admite) y declara una longitud de contexto de 262.144 tokens.

Su relevancia es acotada pero específica: demuestra un formato de cuantización poco habitual (trellis-coded MLP con rotación Hadamard y vectores de signo por canal) que reduce el peso a 10,11 GB decimales (9,4 GiB) e incluye un drafter MTP de decodificación especulativa de 0,58 GB. La contrapartida es una compatibilidad muy restringida: no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM, solo en R.E.V.I.S. v1.3.4 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (gemma4_unified): 48 capas (40 sliding-window de 1.024 tokens + 8 de atención completa), hidden size 3.840, MLP intermedio 15.360, vocabulario 262.144 |
| Parametros totales | 12B nominales según el nombre y el modelo base; el recuento exacto no está verificado en la información disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q6T: MLP en trellis K6 (6 bits/peso, codebook MCG estilo EXL3, receta `v3-gss100`, rotación Hadamard de 128 puntos y vectores de signo por canal); proyecciones de atención q/k/v/o en 8-bit affine group size 64; `embed_tokens` (LM head atado) en 8-bit affine group size 64; normas, `layer_scalar` y embedders de visión/audio en BF16; KV cache en 8 bits en tiempo de ejecución |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors divididos: `model-core-00001-of-00001.safetensors` (3,73 GB) + 6 ficheros `model-trellis-0000{1..6}-of-00006.safetensors` (1,06 GB cada uno, 8 capas por fichero); drafter MTP en `drafts/` |
| Tamano de pesos | 10,11 GB decimales (9,4 GiB); drafter MTP Draft-Q8 + ProposalHead: 0,58 GB adicionales |
| Libreria / runtime | trellis; requiere R.E.V.I.S. v1.3.4+ con el motor Q.E.L.V.A.R.I. |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 10,7 GB |

## Arquitectura y entrenamiento

El checkpoint base es un transformer denso de 48 capas con atención híbrida: 40 capas usan atención de ventana deslizante de 1.024 tokens y 8 capas usan atención completa, lo que permite alcanzar un contexto declarado de 262.144 tokens manteniendo acotado el coste de la mayoría de las capas. El tamaño oculto es 3.840, la dimensión intermedia del MLP es 15.360 y el vocabulario de 262.144 tokens con embeddings atados a la LM head. El modelo es multimodal: recibe texto, imagen y vídeo, y el checkpoint original también admite audio, aunque el motor de inferencia Q.E.L.V.A.R.I. no acepta esa modalidad.

Esta ficha corresponde a una cuantización, no a un entrenamiento. La conversión es data-free: no se usó conjunto de calibración, ni redondeo con Hessian, ni matriz de importancia, ni quantización-aware training. Las 144 matrices MLP (gate, up y down de las 48 capas) se codifican en trellis de 6 bits con codebook MCG estilo EXL3 (receta `v3-gss100`), aplicando previamente una rotación Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`); el codificador minimiza el MSE sobre los pesos rotados. Las proyecciones de atención y los embeddings se cuantizan a 8 bits afines con grupo de 64 mediante `mx.quantize` con redondeo al más cercano. La regla R1 del conversor (almacenar en 8 bits cualquier tensor MLP cuyo error relativo de MSE supere 1,5 veces la mediana de su clase) marcó una matriz, `gate_proj` de la capa 10, pero el paquete la mantiene en K6 igual que las otras 143. El paquete incluye además un drafter MTP de decodificación especulativa (Draft-Q8 más ProposalHead) para acelerar la generación.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Comprensión de imagen y vídeo (pipeline `image-text-to-text`); el modelo base admite audio, pero Q.E.L.V.A.R.I. no lo acepta.
- Razonamiento y matemáticas como capacidades esperables del modelo base Gemma 4 12B-it; no se publican evaluaciones específicas en la información disponible.
- Decodificación especulativa mediante el drafter MTP incluido (Draft-Q8 + ProposalHead), orientada a reducir latencia en Apple Silicon.
- Contexto largo de hasta 262.144 tokens declarados, aprovechando la combinación de capas sliding-window y de atención completa.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada (no se documenta en la model card).
- Capacidades multilingües: no disponible (no se declara lista de idiomas).

## Casos de uso

- Asistentes conversacionales locales en Mac: el paquete está pensado para R.E.V.I.S., un sistema de agentes 100 % local en Apple Silicon; el modelo gestiona conversaciones multi-turno con la plantilla de chat incluida y un contexto declarado de 262.144 tokens.
- Análisis de documentos e imágenes en local: al ser un modelo image-text-to-text con embedders de visión en BF16, puede describir o extraer información de capturas, diagramas o páginas escaneadas sin enviar datos a la nube.
- Procesamiento de vídeo de corta duración: el modelo base acepta vídeo como entrada, útil para resumen o etiquetado de clips en flujos locales.
- Generación asistida con baja latencia en Apple Silicon: el drafter MTP incluido (0,58 GB) permite decodificación especulativa, adecuada para chat interactivo donde la latencia percibida importa.
- Agentes locales con contexto largo: la ventana declarada de 262.144 tokens permite mantener historiales extensos o documentos completos en memoria, con KV cache cuantizada a 8 bits para contener el consumo.
- Evaluación de formatos de cuantización: el paquete incluye manifiestos (`quantization_policy.json`, `q4t_manifest.json`, `dense_affine_manifest.json`, `q4t_sources.json`) y sumas SHA-256, lo que lo hace útil para reproducir y auditar el proceso de conversión trellis.
- Prototipado multimodal en investigación sobre Mac: para equipos que ya usan R.E.V.I.S. y quieren un VLM de 12B con pesos de 10,11 GB sin depender de servicios externos.

## Benchmarks y rendimiento

La model card menciona una sección de benchmarks ("the figures under Benchmarks are this pack's"), pero los valores concretos no están incluidos en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 10,11 GB decimales (9,4 GiB) y el drafter MTP añade 0,58 GB; hay que sumar la KV cache en 8 bits, cuyo tamaño depende del contexto usado (no se publica cifra concreta). Como referencia orientativa, un contexto corto debería caber en configuraciones de 16 GB de memoria unificada, y contextos largos exigirán 24 GB o más; son estimaciones, no datos del autor.
- GPU recomendadas: el paquete está diseñado para Apple Silicon (tags `apple-silicon`), con R.E.V.I.S. v1.3.4+ como único runtime conocido. No hay soporte documentado para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: solo en equipos Apple Silicon con memoria unificada suficiente; no se documenta funcionamiento en GPUs NVIDIA o AMD de consumo.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior con el motor Q.E.L.V.A.R.I. (kernels de decodificación trellis). No funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM, según la propia model card.
- Latencia y throughput: no disponible. La decodificación especulativa con el drafter MTP está pensada para mejorar la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-12B-Q6T | 12B (denso) | 262.144 | Safetensors trellis Q6T; solo R.E.V.I.S. / Q.E.L.V.A.R.I. | Apache 2.0 | Hugging Face (626 descargas) |
| google/gemma-4-12B-it | 12B (denso) | 262.144 | Safetensors BF16; `transformers`, vLLM, etc. | Licencia Gemma 4 | Hugging Face (modelo oficial) |
| Otras cuantizaciones de Gemma 4 12B (Q4T/Q5T de la misma familia, `mlx-lm`/GGUF) | 12B (denso) | 262.144 | Trellis o GGUF/MLX según build | Apache 2.0 / Gemma 4 | Hugging Face |

Frente al checkpoint oficial, esta build reduce el peso a 10,11 GB y añade decodificación especulativa, pero pierde portabilidad: el modelo oficial se ejecuta en `transformers` y vLLM, mientras que esta versión queda atada a R.E.V.I.S. Frente a cuantizaciones GGUF o MLX estándar, el formato trellis K6 ofrece 6 bits por peso en el MLP con rotación Hadamard, pero exige kernels propios. No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad muy restringida: no se ejecuta en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM; requiere R.E.V.I.S. v1.3.4+ con Q.E.L.V.A.R.I. Esto invalida su uso en la mayoría de pipelines de producción estándar.
- La modalidad de audio del modelo base no está soportada por Q.E.L.V.A.R.I.
- Cuantización data-free sin calibración: no hay garantía de que el error de cuantización sea despreciable en todas las tareas; la regla R1 marcó `gate_proj` de la capa 10 como tensor de mayor error, que se mantiene en K6.
- Los flags de los manifiestos (`runtime_forward_verified`, `inference_test_run`) describen la verificación de bytes de la conversión, no un forward pass real en Q.E.L.V.A.R.I.; la carga solo se valida desde R.E.V.I.S. v1.3.4.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de fiabilidad en la información disponible; son los heredados del modelo base Gemma 4 12B-it.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe concreta.
- Licencia: el paquete se redistribuye como Apache 2.0, pero enlaza a la licencia de Gemma 4 de Google; conviene revisar los términos del modelo base antes de uso comercial.
- El autor declara no tener propiedad sobre el modelo y que no es un fine-tune; cualquier uso en producción debe considerar que es una build de terceros con 626 descargas y 0 likes, sin validación comunitaria amplia.
- El recuento de parámetros de 12B no está verificado en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-12B-Q6T
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado en los tags: arxiv:2607.02770
