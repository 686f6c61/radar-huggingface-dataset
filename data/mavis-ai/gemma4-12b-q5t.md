# mavis-ai/Gemma4-12B-Q5T

## Resumen

Gemma4-12B-Q5T es una cuantización derivada del modelo multimodal denso Gemma 4 12B de Google, publicada por mavis-ai para su motor de inferencia local R.E.V.I.S. sobre Apple Silicon. No es un fine-tune: se trata de una conversión sin datos de calibración que comprime las proyecciones MLP mediante codificación trellis de 5 bits (K5) y mantiene las proyecciones de atención y los embeddings en 8 bits afines, reduciendo el peso a 9,05 GB (8,4 GiB) frente al checkpoint original en BF16.

El modelo base tiene 48 capas (40 de atención de ventana deslizante de 1.024 tokens y 8 de atención completa), tamaño oculto 3840, tamaño intermedio MLP de 15360, vocabulario de 262.144 tokens y una longitud de contexto de 262.144 tokens. Acepta texto, imágenes y vídeo (y audio en el modelo base, aunque el motor R.E.V.I.S. todavía no lo admite). El pack incluye un drafter de decodificación especulativa MTP (`Draft-Q8` más `ProposalHead`, 0,58 GB) que acelera la generación.

La relevancia de esta ficha es doble: por un lado, documenta un formato de cuantización poco habitual (trellis) que busca mejor relación calidad/tamaño que las cuantizaciones afines convencionales; por otro, advierte de una restricción de compatibilidad importante: los tensores trellis requieren kernels específicos y el modelo no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM, solo en R.E.V.I.S. v1.3.4 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4): 48 capas (40 sliding-window de 1.024 tokens + 8 full attention), hidden size 3840, MLP intermedio 15360 |
| Parametros totales | 6.123.237.424 (según safetensors); el modelo base se comercializa como "12B" |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q5T: MLP en trellis K5 (5 bits, codebook MCG estilo EXL3, receta `v3-gss1075`, rotación Hadamard de 128 puntos y vectores de signo por canal); proyecciones de atención 8-bit affine g64; embeddings y LM head 8-bit affine g64; normas y `layer_scalar` en BF16; embedders de visión y audio en BF16; KV cache 8-bit en runtime |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors divididos: `model-core` (3,73 GB) + 6 archivos trellis de 0,89 GB; drafter MTP en `drafts/` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de 48 capas con un esquema híbrido de atención: 40 capas usan atención de ventana deslizante de 1.024 tokens y 8 capas usan atención completa, lo que permite un contexto de 262.144 tokens con un coste de atención contenido. El vocabulario es de 262.144 tokens y el tamaño oculto de 3840 con MLP de 15360. La entrada es texto, imagen y vídeo, con embedders multimodales propios (sin torre de visión separada) que en este pack se conservan en BF16.

Esta publicación concreta no entrena nada: es una cuantización data-free del checkpoint `google/gemma-4-12B-it` (revisión `707f0a3b`). Las 144 proyecciones MLP (gate, up y down de las 48 capas) se codifican como trellis de 5 bits por peso con un codebook MCG al estilo EXL3, aplicando antes una rotación Hadamard y vectores de signo por canal; el encoder minimiza el MSE sobre los pesos rotados, sin conjunto de calibración, sin redondeo Hessiano, sin matriz de importancia y sin QAT. Las proyecciones de atención y los embeddings se cuantizan a 8 bits afines con grupo 64 mediante `mx.quantize` (redondeo al más cercano). La regla R1 del conversor permite almacenar en 8 bits cualquier tensor MLP cuyo error relativo MSE supere 1,5 veces la mediana de su clase, aunque en este pack no se activó para ningún tensor. El bundle incluye además un drafter MTP de decodificación especulativa (`Draft-Q8` de 0,46 GB más `ProposalHead` de 0,12 GB) para acelerar la inferencia.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens).
- Razonamiento y respuesta a instrucciones (el checkpoint base es la variante `-it`).
- Comprensión de imágenes y vídeo como entrada (pipeline `image-text-to-text`).
- Entrada de audio en el modelo base; el motor R.E.V.I.S. no la acepta todavía.
- Decodificación especulativa mediante el drafter MTP incluido, que acelera la generación.
- Capacidades multilingües: no disponibles en la documentación proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card menciona un "Cognitive OS for Multi-Agentic AI", pero no detalla capacidades específicas del modelo.

## Casos de uso

- Asistente local en Mac para desarrollo: el pack está pensado para R.E.V.I.S. sobre Apple Silicon, de modo que un desarrollador puede ejecutar un modelo multimodal de contexto largo sin enviar datos a la nube.
- Análisis de documentos largos con imágenes: con 262.144 tokens de contexto y entrada de imagen, se pueden procesar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Comprensión de vídeo para resúmenes o descripciones: el modelo acepta vídeo como entrada, útil para generar descripciones o extraer información de clips.
- Prototipado de agentes multi-paso: el ecosistema R.E.V.I.S. está orientado a IA multiagéntica local, y el drafter MTP reduce la latencia en cadenas de generación.
- Evaluación de cuantizaciones trellis: investigadores pueden comparar la calidad de Q5T frente a cuantizaciones afines convencionales del mismo modelo base en tareas de razonamiento y multimodalidad.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local y con licencia Apache 2.0, encaja en escenarios donde no se permite externalizar datos.
- Chat conversacional con contexto muy largo: atención al cliente o asistencia técnica con historiales extensos gracias a la ventana de 262.144 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección "Benchmarks" que queda truncada en el texto proporcionado ("The question these figures answer is"), por lo que no hay cifras verificables.

## Requisitos de hardware

- Peso en disco: 9,05 GB (8,4 GiB) para el modelo principal más 0,58 GB del drafter MTP.
- VRAM/RAM estimada para inferencia: al menos ~10-12 GB considerando pesos y overhead; el KV cache en 8 bits reduce el consumo con contextos largos, pero a 262.144 tokens el coste de KV sigue siendo significativo.
- GPU recomendadas: no hay datos específicos; el pack está orientado a Apple Silicon (memoria unificada). Para GPUs NVIDIA no hay soporte documentado.
- ¿Cabe en GPU de consumo? Probablemente en GPUs con 12-16 GB o más de VRAM, pero no hay confirmación del autor.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior. No funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM debido a los kernels trellis necesarios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-12B-Q5T | 6.123.237.424 (safetensors) | 262.144 | Trellis K5 + 8-bit | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |
| google/gemma-4-12B-it | No disponible en la información | 262.144 | BF16 | Gemma 4 License / Apache 2.0 | transformers, vLLM, etc. |
| Otras cuantizaciones del mismo base (Q4T, Q6T del mismo autor) | Mismo base | 262.144 | Trellis K4/K6 + affine | Apache 2.0 | Solo R.E.V.I.S. |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Compatibilidad muy restringida: los tensores trellis requieren kernels propietarios del motor R.E.V.I.S.; el modelo no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.
- Cuantización data-free: sin calibración ni QAT, la degradación de calidad respecto al BF16 no está cuantificada en la información disponible.
- La model card advierte de que la verificación del conversor comprobó los bytes almacenados contra la especificación, no un forward pass del motor; el soporte del motor llegó después, con R.E.V.I.S. v1.3.4.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación específica publicada para esta cuantización.
- Sesgos conocidos: no documentados en la información proporcionada.
- La licencia Apache 2.0 se aplica a esta redistribución, pero el modelo base remite a la licencia de Gemma 4 de Google; conviene revisar sus términos para uso comercial.
- El pack incluye archivos de procedencia (`q4t_manifest.json`, `q4t_sources.json`, `q4t-split-lineage.json`) que documentan la conversión; útil para auditoría, pero no sustituye a una evaluación empírica.
- Sin descargas ni likes en el momento de la consulta: ecosistema muy incipiente y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Gemma4-12B-Q5T
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X (Twitter) de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado en los tags (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
