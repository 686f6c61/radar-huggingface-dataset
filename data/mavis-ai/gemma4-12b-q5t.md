# mavis-ai/Gemma4-12B-Q5T

## Resumen

Gemma4-12B-Q5T es una cuantización derivada del modelo multimodal denso Gemma 4 12B (checkpoint `google/gemma-4-12B-it`), publicada por mavis-ai bajo licencia Apache 2.0. No es un fine-tune: se trata de una conversión sin datos de calibración (data-free) que comprime las proyecciones MLP de las 48 capas con codificación trellis de 5 bits (K5) y mantiene las proyecciones de atención, embeddings y LM head en 8 bits afines con grupo de 64.

El paquete incluye además un drafter de decodificación especulativa basado en MTP (Multi-Token Prediction) en 8 bits, con su cabeza de propuesta, pensado para acelerar la inferencia en Apple Silicon. El conjunto de pesos ocupa 9,05 GB (8,4 GiB) y el drafter 0,58 GB adicionales.

Su relevancia es limitada fuera de su ecosistema: los tensores MLP se almacenan en formato trellis propietario (`.trellis`, `.suh`, `.svh`) y requieren los kernels de Q.E.L.V.A.R.I., el motor de inferencia de R.E.V.I.S. (v1.3.4 o superior). No funciona con `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM, lo que restringe su uso a la aplicación R.E.V.I.S. en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal Gemma 4 (48 capas: 40 de atención con ventana deslizante de 1.024 tokens + 8 de atención completa; hidden size 3840; MLP intermedio 15360) |
| Parametros totales | 12B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q5T: MLP en trellis K5 (5 bits/peso, codebook MCG estilo EXL3, receta `v3-gss1075`, rotación Hadamard de 128 puntos); proyecciones de atención y embeddings/LM head en 8 bits afines (grupo 64); normas y escalares en BF16; embedders de visión y audio en BF16; KV cache en 8 bits en tiempo de ejecución |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (1 archivo core de 3,73 GB + 6 archivos trellis de 0,89 GB cada uno), más drafter MTP en `drafts/` |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B, un transformer denso multimodal con 48 capas, de las cuales 40 emplean atención con ventana deslizante de 1.024 tokens y 8 atención completa, con un tamaño oculto de 3840, tamaño intermedio MLP de 15360 y vocabulario de 262.144 tokens. Acepta texto, imágenes y vídeo como entrada (el modelo base también admite audio, pero Q.E.L.V.A.R.I. no lo procesa). No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La cuantización Q5T es una receta fija y data-free: las proyecciones gate, up y down de las 48 capas (144 tensores) se codifican en trellis de 5 bits minimizando el error MSE sobre los pesos rotados con una rotación Hadamard de 128 puntos y vectores de signo por canal, sin conjunto de calibración, redondeo Hessiano ni entrenamiento con conciencia de cuantización. Las proyecciones q/k/v/o de atención y los embeddings se cuantizan a 8 bits afines con `mx.quantize` (redondeo al más cercano). La regla R1 (almacenar en 8 bits afines cualquier tensor MLP con error relativo MSE superior a 1,5 veces la mediana de su clase) no se aplicó a ningún tensor de este paquete. Se incluye un drafter MTP `Draft-Q8` con `ProposalHead` para decodificación especulativa, con 0,46 GB y 0,12 GB de pesos respectivamente.

## Capacidades

- Generación de texto conversacional y multimodal (entrada de texto, imagen y vídeo).
- Razonamiento, código y matemáticas heredados del modelo base Gemma 4 12B (sin benchmarks publicados en esta ficha).
- Decodificación especulativa mediante el drafter MTP incluido, orientada a reducir la latencia en Apple Silicon.
- Contexto largo de hasta 262.144 tokens.
- Capacidad de audio en el modelo base, no soportada por el motor Q.E.L.V.A.R.I.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistentes locales en macOS con R.E.V.I.S.: el modelo está diseñado para ejecutarse íntegramente en local dentro del sistema operativo cognitivo R.E.V.I.S. (v1.3.4+), aprovechando el drafter MTP para acelerar la generación en Apple Silicon.
- Análisis de documentos e imágenes en local: al aceptar entrada de texto e imagen con 262.144 tokens de contexto, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones extensas sin salir del equipo.
- Procesamiento de vídeo de corta duración: la entrada de vídeo permite resumir o etiquetar clips dentro de flujos locales de R.E.V.I.S., aunque la ventana de atención deslizante de 1.024 tokens en 40 capas condiciona el detalle en secuencias muy largas.
- Conversaciones multi-turno con historial extenso: el contexto de 262.144 tokens permite mantener sesiones largas con memoria de conversación sin truncar, útil en asistentes personales o de atención al cliente en local.
- Flujos multi-agente locales: R.E.V.I.S. está orientado a IA multi-agéntica; este modelo puede actuar como agente generador en pipelines orquestados en Mac, con la decodificación especulativa reduciendo el coste por paso.
- Prototipado de cuantización trellis: el paquete incluye manifiestos (`quantization_policy.json`, `q4t_manifest.json`, `dense_affine_manifest.json`) que documentan la receta, útil para investigadores que estudien codificación trellis sin calibración en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 9,05 GB (8,4 GiB) para el modelo principal más 0,58 GB del drafter MTP; el repositorio completo ocupa 9,7 GB.
- VRAM/unified memory estimada: no disponible de forma oficial; por el tamaño de pesos, se necesita al menos ~10-11 GB de memoria unificada para cargar pesos y KV cache en 8 bits, más margen para el contexto.
- GPU recomendadas: Apple Silicon (el paquete está etiquetado `apple-silicon` y depende de los kernels de Q.E.L.V.A.R.I.); no hay soporte documentado para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada suficiente (no se especifican modelos concretos de chip).
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior con el motor Q.E.L.V.A.R.I.; no es compatible con `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.
- Latencia y throughput: no disponibles; la decodificación especulativa con el drafter MTP está pensada para mejorarlos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-12B-Q5T | 12B (denso) | 262.144 | Q5T (trellis K5 + 8-bit afín) | Apache 2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. |
| google/gemma-4-12B-it (base) | 12B (denso) | 262.144 | BF16 original | Licencia Gemma 4 | Ecosistema estándar (transformers, etc.) |
| Otras cuantizaciones de Gemma 4 12B (p. ej. MLX o GGUF) | 12B (denso) | 262.144 | 4-8 bits afines | Según autor | `mlx-lm`, `llama.cpp`, etc. |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad muy restringida: los tensores MLP en formato trellis exigen los kernels de Q.E.L.V.A.R.I. y no funcionan en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM; solo se ejecuta en R.E.V.I.S. v1.3.4 o superior.
- El modelo no ha sido validado con un forward pass de Q.E.L.V.A.R.I. durante la conversión; los manifiestos del conversor verifican los bytes almacenados frente a la especificación, no la inferencia.
- La cuantización es data-free y sin entrenamiento con conciencia de cuantización, por lo que puede degradar la calidad respecto al BF16 original, especialmente en tareas sensibles a precisión; no se publican evaluaciones que lo cuantifiquen.
- El modelo base admite audio, pero Q.E.L.V.A.R.I. no lo procesa.
- No se especifican idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación no evaluado en esta ficha; aplican los riesgos habituales de un modelo de 12B cuantizado a 5 bits en MLP.
- La licencia declarada es Apache 2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene revisar las condiciones del modelo base antes de uso comercial.
- El recuento de parámetros de 12B no está verificado y no debe inferirse de él el tamaño de pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-12B-Q5T
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X (Twitter) de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado en tags: arxiv:2607.02770
