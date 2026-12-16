# mavis-ai/Gemma4-31B-Q5T

## Resumen

Gemma4-31B-Q5T es una cuantización derivada del modelo multimodal denso Gemma 4 31B de Google DeepMind, publicada por mavis-ai para su sistema R.E.V.I.S. (un "Cognitive OS" local para IA multiagente en Mac). El paquete incluye el modelo base cuantizado junto con un drafter de decodificación especulativa (MTP) y una cabeza de propuesta, con un tamaño total de pesos de 24,67 GB (23,0 GiB).

La particularidad técnica es el formato Q5T: las proyecciones MLP de las 60 capas se almacenan como tensores codificados en trellis (5 bits por peso, codebook MCG estilo EXL3) y el resto de proyecciones en 8 bits afines con grupo 64. Esto obliga a usar los kernels de decodificación trellis de Q.E.L.V.A.R.I., el motor de inferencia integrado en R.E.V.I.S. v1.3.4 o posterior, por lo que el modelo no es ejecutable en mlx-lm, mlx-vlm, transformers ni vLLM.

El modelo base mantiene una ventana de contexto de 262.144 tokens y entrada multimodal (texto, imágenes y vídeo), con 60 capas que combinan 50 de atención de ventana deslizante (1.024 tokens) y 10 de atención completa. La cuantización es data-free: no se aplicó calibración, redondeo Hessian, matriz de importancia ni entrenamiento de ningún tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (60 capas: 50 sliding-window attention de 1.024 tokens + 10 full attention; hidden size 5376; MLP intermediate size 21504) |
| Parametros totales | 31B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q5T: MLP en trellis K5 (5 bits/peso, codebook MCG, receta v3-gss1075, rotación Hadamard de 128 puntos); proyecciones de atención 8-bit affine g64; embeddings/LM head 8-bit affine g64; normas y escalares en BF16; vision tower y proyección multimodal en BF16; KV cache 8-bit en tiempo de ejecución |
| Idiomas soportados | No disponible (la model card no los detalla) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (core de 11,66 GB + 8 ficheros trellis de 1,74 GB y 0,87 GB), más drafter MTP Draft-Q8 y ProposalHead en `drafts/` |
| Vocabulario | 262.144 tokens |
| Tamano de pesos | 24,67 GB decimales (23,0 GiB); drafter 0,63 GB adicionales |
| Entrada | Texto, imágenes y vídeo (pipeline image-text-to-text) |
| Libreria | trellis (requiere Q.E.L.V.A.R.I. / R.E.V.I.S. v1.3.4+) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de 60 capas con hidden size 5376, MLP intermediate size 21504 y vocabulario de 262.144 tokens. La atención alterna 50 capas de ventana deslizante de 1.024 tokens con 10 capas de atención completa, lo que reduce el coste de atención en contextos largos manteniendo capacidad de recuperación global. El vision tower y la proyección multimodal se conservan en BF16 sin cuantizar.

La cuantización Q5T es una receta fija y data-free definida por reglas escritas, no por evaluación: las 180 proyecciones MLP (gate, up y down de las 60 capas) se codifican en trellis K5 con codebook MCG estilo EXL3, rotación Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`); la codificación minimiza el MSE sobre los pesos rotados, sin conjunto de calibración. Las proyecciones q/k/v/o y los embeddings (LM head atado) se cuantizan a 8-bit affine con grupo 64 mediante `mx.quantize` (round to nearest). La regla R1 almacenaría en 8-bit affine cualquier tensor MLP cuyo error relativo de codificación trellis superase 1,5 veces la mediana de su clase, aunque ningún tensor del paquete cae bajo esa regla. No se aplicó ningún tipo de entrenamiento: es una derivación cuantizada del checkpoint oficial (revisión fuente `ba74f5b6`).

Como innovación destacable, el paquete incluye un drafter de decodificación especulativa MTP (Draft-Q8 más ProposalHead, 0,63 GB en total) que acelera la generación en Apple silicon. El core y los ficheros trellis están separados para que Q.E.L.V.A.R.I. mapee los tensores MLP de forma independiente.

## Capacidades

- Generación de texto conversacional en pipeline image-text-to-text.
- Comprensión multimodal: entrada de texto, imágenes y vídeo mediante el vision tower en BF16.
- Contexto largo de 262.144 tokens, útil para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificación especulativa mediante el drafter MTP incluido (Draft-Q8 + ProposalHead).
- Razonamiento y generación de código heredados del modelo base Gemma 4 31B-it (instrucción ajustada).
- Capacidades multilingües: no detalladas en la información disponible.
- Soporte de tool calling y agentes: no confirmado en la model card; el sistema R.E.V.I.S. está orientado a IA multiagente, pero no se documentan capacidades específicas del modelo.

## Casos de uso

- Asistentes locales en Mac con R.E.V.I.S.: el modelo está diseñado específicamente para el Cognitive OS multiagente de mavis-ai, ejecutándose 100 % en local en Apple silicon con el motor Q.E.L.V.A.R.I. y el drafter MTP para reducir latencia.
- Análisis de documentos largos: con 262.144 tokens de contexto, puede procesar contratos, informes o bases de código extensas en una sola pasada sin troceado.
- Procesamiento de imágenes y vídeo en local: el pipeline image-text-to-text permite describir, resumir o extraer información de contenido visual sin enviar datos a la nube, gracias al vision tower en BF16.
- Conversaciones multi-turno con memoria extensa: la combinación de contexto largo y KV cache en 8-bit permite mantener sesiones largas con huella de memoria controlada.
- Prototipado de agentes locales en Apple silicon: el ecosistema R.E.V.I.S. está pensado para flujos multiagente; el modelo actúa como cerebro con decodificación especulativa para respuestas interactivas.
- Evaluación de cuantizaciones trellis: para investigadores interesados en esquemas de cuantización sin calibración (trellis K5 + Hadamard), este paquete sirve como referencia reproducible con manifiestos y sumas SHA-256 documentadas.
- Inferencia con requisitos de privacidad estrictos: al ser 100 % local y con licencia Apache 2.0, encaja en entornos donde no se permite salida de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 24,67 GB (23,0 GiB) más 0,63 GB del drafter MTP; con KV cache en 8-bit y contexto de 262.144 tokens, se recomienda al menos 32 GB de memoria unificada, y 48-64 GB para contextos muy largos.
- Plataforma objetivo: Apple silicon (Mac), según los tags `apple-silicon` y el requisito de ejecutar R.E.V.I.S. v1.3.4 o posterior con el motor Q.E.L.V.A.R.I.
- GPU recomendadas: no disponible para CUDA; el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM por los kernels trellis propietarios.
- Cabe en consumer GPU: no aplica en el estado actual; en Mac, equipos con 32 GB o más de memoria unificada (por ejemplo, Mac Studio o MacBook Pro con M-series de gama alta).
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4+ (motor Q.E.L.V.A.R.I.); no compatible con llama.cpp, Ollama, TGI ni vLLM.
- Latencia y throughput: no disponibles; la decodificación especulativa con el drafter MTP está pensada para mejorarlos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| Gemma4-31B-Q5T (este) | 31B (sin verificar) | 262.144 | Texto, imagen, vídeo | Apache 2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. |
| google/gemma-4-31B-it | 31B | 262.144 | Texto, imagen, vídeo | Licencia Gemma 4 | transformers, vLLM, MLX |
| Gemma4-31B-Q4T | 31B | 262.144 | Texto, imagen, vídeo | Apache 2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. |
| Gemma4-31B-Q3T | 31B | 262.144 | Texto, imagen, vídeo | Apache 2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. |

Frente al checkpoint oficial, la versión Q5T reduce el tamaño de pesos a 24,67 GB con pérdida de precisión en MLP (5 bits trellis) y proyecciones (8 bits), a cambio de una incompatibilidad total con el ecosistema estándar de inferencia. Dentro de la familia T, Q4T usa K4 y proyecciones de atención de 6 bits, y Q3T usa K3, con menor tamaño y mayor degradación.

## Limitaciones y advertencias

- Compatibilidad muy restringida: los tensores MLP en formato trellis (`.trellis`, `.suh`, `.svh`) solo se decodifican con Q.E.L.V.A.R.I. en R.E.V.I.S. v1.3.4+; no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Cuantización data-free sin calibración: la pérdida de calidad respecto al BF16 original no está medida con benchmarks publicados.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de evaluación para esta cuantización.
- Idiomas soportados no documentados en la información disponible.
- Aunque la licencia declarada es Apache 2.0, el modelo deriva de Gemma 4 de Google y la model card enlaza la licencia de Gemma 4; conviene revisar los términos aplicables antes de uso comercial.
- El recuento de parámetros de 31B procede del nombre del modelo y está sin verificar; no debe inferirse VRAM a partir de él.
- Los flags del conversor (`product_loader`, `runtime_forward_verified`, etc.) describen la verificación de bytes contra la especificación, no una pasada forward real en Q.E.L.V.A.R.I.
- El drafter MTP añade 0,63 GB y requiere cargarse junto al modelo para aprovechar la decodificación especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Gemma4-31B-Q5T
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado (arXiv 2607.02770): https://arxiv.org/abs/2607.02770 (referencia tomada de los tags; no verificada en la información proporcionada)
