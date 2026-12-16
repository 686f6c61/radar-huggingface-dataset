# mavis-ai/Gemma4-31B-Q3T

## Resumen

mavis-ai/Gemma4-31B-Q3T es una cuantización de tipo Q3T del modelo multimodal Gemma 4 31B (google/gemma-4-31B-it), publicada por mavis-ai como derivado sin entrenamiento adicional. El modelo base es un transformer denso de 31.000 millones de parámetros con 60 capas (50 de atención de ventana deslizante con ventana de 1.024 tokens y 10 de atención completa), tamaño oculto 5.376, capa MLP intermedia de 21.504 y vocabulario de 262.144 tokens. Acepta texto, imágenes y vídeo, y su longitud de contexto es de 262.144 tokens.

La particularidad de esta build es que las proyecciones MLP de las 60 capas se almacenan como tensores con codificación trellis (3 bits por peso, códec MCG estilo EXL3, receta v3-gss115) con rotación Hadamard de 128 puntos y vectores de signo por canal, mientras que las proyecciones de atención (q, k, v, o) usan cuantización afín de 6 bits con tamaño de grupo 64 y los embeddings (LM head atado) son afín de 8 bits. El pack incluye además un drafter MTP de decodificación especulativa en 8 bits (Draft-Q8 más ProposalHead, 0,63 GB en total).

Es relevante porque no requiere datos de calibración (data-free) y reduce el peso a 17,35 GB decimales (16,2 GiB), pero exige kernels específicos: los tensores trellis (.trellis, .suh, .svh) solo se decodifican con Q.E.L.V.A.R.I., el motor de inferencia de R.E.V.I.S. (versión 1.3.4 o posterior), una aplicación local para macOS/Apple silicon. No funciona actualmente en mlx-lm, mlx-vlm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (50 capas de atención sliding-window de 1.024 tokens + 10 de atención completa), 60 capas, hidden size 5376, MLP intermedio 21504 |
| Parametros totales | 31B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q3T: MLP en trellis K3 (3 bits/peso), proyecciones de atención afín 6 bits (g64), embeddings/LM head afín 8 bits (g64), norms y layer_scalar en BF16, vision tower y proyección multimodal en BF16, KV cache en 8 bits en tiempo de ejecución |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con licencia enlazada de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | Safetensors (model-core y 8 shards model-trellis), más drafts/ en safetensors para el drafter MTP |
| Tamaño de pesos | 17,35 GB decimales (16,2 GiB); repo de 18,0 GB |
| Pipeline | image-text-to-text |
| Librería | trellis |
| Modelo base | google/gemma-4-31B-it (revisión fuente ba74f5b6) |
| Drafter incluido | MTP Draft-Q8 (0,51 GB) + ProposalHead (0,12 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de Google DeepMind con 60 capas: 50 emplean atención de ventana deslizante (sliding-window attention) de 1.024 tokens y 10 emplean atención completa, lo que reduce el coste de atención en secuencias largas manteniendo acceso global en capas seleccionadas. El tamaño oculto es 5.376, la capa MLP intermedia es de 21.504 y el vocabulario de 262.144 tokens. La torre de visión y la proyección multimodal se conservan en BF16, de modo que las capacidades de imagen y vídeo no se degradan por la cuantización.

Esta build no es un fine-tune: no se aplicó ningún entrenamiento. La cuantización Q3T es una receta fija y data-free, sin conjunto de calibración, sin redondeo Hessiano, sin matriz de importancia y sin quantization-aware training. Las 180 proyecciones MLP (gate, up, down de las 60 capas) se codifican con trellis K3 (3 bits por peso, códec MCG estilo EXL3, receta v3-gss115) con rotación Hadamard de 128 puntos y vectores de signo por canal (suh, svh); la codificación minimiza el MSE de los pesos rotados. Las proyecciones de atención se cuantizan con mx.quantize (round to nearest) a afín de 6 bits con grupo 64. Existe una regla R1 que almacenaría en 8 bits cualquier tensor MLP cuyo error relativo de codificación trellis superase 1,5 veces la mediana de su clase, pero ningún tensor de este pack la activa. El bundle incluye un drafter MTP de decodificación especulativa (Draft-Q8 con ProposalHead) para acelerar la generación.

## Capacidades

- Generación de texto multimodal: entrada de texto, imágenes y vídeo (pipeline image-text-to-text).
- Razonamiento y conversación multi-turno con ventana de contexto de hasta 262.144 tokens.
- Procesamiento de imagen y vídeo mediante torre de visión en BF16.
- Decodificación especulativa integrada mediante drafter MTP (Draft-Q8 + ProposalHead), incluido en el repositorio.
- Capacidades multilingües: no se detallan los idiomas soportados en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Ejecución 100 % local en Apple silicon a través de R.E.V.I.S. (Cognitive OS multiagente para Mac), versión 1.3.4 o superior.

## Casos de uso

- Asistentes locales multimodales en Mac: el modelo puede gestionar conversaciones multi-turno con imágenes y vídeo en local gracias a su ventana de 262.144 tokens y a la torre de visión en BF16, sin enviar datos a la nube.
- Análisis de documentos extensos con imágenes: informes, contratos o papers con figuras que caben en el contexto de 262.144 tokens, combinando extracción de texto y comprensión visual.
- Agentes autónomos locales en R.E.V.I.S.: el modelo actúa como cerebro de un sistema multiagente en macOS, con decodificación especulativa MTP para reducir la latencia en cadenas de razonamiento largas.
- Prototipado de pipelines image-text-to-text en Apple silicon: desarrolladores que necesitan un modelo de 31B con visión y contexto largo en un Mac con memoria unificada suficiente, sin depender de GPUs dedicadas.
- Descripción y etiquetado de vídeo: la entrada de vídeo y el contexto largo permiten resumir o anotar clips con múltiples fotogramas en una sola pasada.
- Evaluación de cuantización trellis: el pack sirve como referencia reproducible (con SHA256SUMS, quantization_policy.json y q4t_manifest.json) para investigar la pérdida de calidad de la codificación K3 frente a las variantes Q4T y Q5T del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 17,35 GB decimales (16,2 GiB) más 0,63 GB del drafter MTP; con KV cache en 8 bits y contexto largo, se recomienda al menos 32 GB de memoria unificada en Apple silicon para uso cómodo.
- GPU recomendadas: Apple silicon con memoria unificada amplia (Mac con 32 GB o más). No hay soporte documentado para GPUs NVIDIA (A100, H100, RTX 4090) porque los kernels trellis solo existen en Q.E.L.V.A.R.I.
- Cabe en consumer GPU: no en el sentido habitual; requiere Apple silicon y R.E.V.I.S. v1.3.4 o posterior.
- Opciones de despliegue: únicamente R.E.V.I.S. v1.3.4+ con el motor Q.E.L.V.A.R.I. No es compatible actualmente con mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponibles; el drafter MTP incluido está pensado para acelerar la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-31B-Q3T | 31B (denso) | 262.144 | Trellis K3 + afín 6/8 bits | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ (Apple silicon) |
| google/gemma-4-31B-it | 31B (denso) | 262.144 | BF16 original | Gemma 4 License | Ecosistema estándar (transformers, etc.) |
| Gemma4-31B Q4T (misma familia) | 31B (denso) | 262.144 | Trellis K4 + afín 6/8 bits | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |
| Gemma4-31B Q5T (misma familia) | 31B (denso) | 262.144 | Trellis K5 + afín 8 bits | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |

La comparativa con modelos de otros autores de tamaño similar no está disponible en la información proporcionada. Dentro de la propia familia T, Q3T es la variante más agresiva en compresión (K3 en MLP), Q4T usa K4 y Q5T usa K5 con proyecciones de atención en 8 bits.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores trellis (.trellis, .suh, .svh) requieren los kernels de Q.E.L.V.A.R.I.; el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Dependencia de plataforma: solo está soportado en R.E.V.I.S. v1.3.4 o posterior, sobre Apple silicon.
- Cuantización agresiva: el MLP en 3 bits (K3) puede degradar la calidad respecto al checkpoint BF16 original; no se han publicado benchmarks que cuantifiquen la pérdida.
- Sin calibración: la receta es data-free, por lo que no hay ajuste a datos de evaluación ni garantías de comportamiento en dominios específicos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos publicados sobre tasas de alucinación de esta build.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia: el pack se redistribuye bajo Apache 2.0, pero el modelo base remite a la Gemma 4 License (https://ai.google.dev/gemma/docs/gemma_4_license); conviene revisar ambas antes de uso comercial.
- El recuento de parámetros de 31B proviene del nombre del modelo base y no está verificado; no debe inferirse VRAM a partir de él.
- Los flags de los ficheros de conversión (product_loader, runtime_forward_verified, inference_test_run) describen la verificación de bytes del paso de conversión, no una pasada forward de Q.E.L.V.A.R.I.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-31B-Q3T
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado en tags: arxiv:2607.02770
