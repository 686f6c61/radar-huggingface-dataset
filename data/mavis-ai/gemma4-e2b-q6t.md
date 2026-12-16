# mavis-ai/Gemma4-E2B-Q6T

## Resumen

mavis-ai/Gemma4-E2B-Q6T es una cuantización sin datos de calibración del modelo multimodal google/gemma-4-E2B-it, publicada por mavis-ai para su sistema R.E.V.I.S. (un entorno cognitivo local para Mac con Apple Silicon). El modelo conserva la arquitectura original de Gemma 4 E2B: 35 capas (28 de atención de ventana deslizante de 512 tokens y 7 de atención completa, con las últimas 20 reutilizando K/V de capas anteriores), dimensión oculta 1536, MLP de 6144 en las capas 0-14 y 12288 en las capas 15-34, vocabulario de 262144 tokens y contexto de 131072 tokens.

La particularidad de esta ficha es su formato Q6T: las proyecciones MLP (gate, up y down de las 35 capas) se almacenan como tensores codificados con trellis de 6 bits (K6, estilo EXL3, con rotación Hadamard de 128 puntos y vectores de signo por canal), mientras que las proyecciones de atención, las proyecciones de entrada por capa y los embeddings se guardan en 8 bits afín con grupo de 64. El resultado son 5.39 GB (5.0 GiB) de pesos, acompañados de un drafter MTP Q8 de 0.09 GB para decodificación especulativa.

Es relevante ahora porque demuestra un enfoque de cuantización extremo (6 bits en los tensores más grandes) sin conjunto de calibración, pero con una contrapartida importante: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM, sino solo en R.E.V.I.S. v1.3.4 o superior, cuyo motor Q.E.L.V.A.R.I. incluye los kernels de decodificación trellis.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso con embeddings de entrada por capa; 35 capas (28 sliding-window de 512 tokens + 7 full attention; las últimas 20 reutilizan K/V) |
| Parámetros totales | no disponible (el recuento del repo es sin verificar y el autor advierte de no inferir tamaño de pesos ni VRAM a partir de él) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 131072 tokens |
| Tipos de cuantización | Q6T: MLP en trellis K6 (6 bits, codebook MCG estilo EXL3, receta v3-gss100, rotación Hadamard 128 puntos), atención y embeddings en 8 bits afín (grupo 64), normas y layer_scalar en BF16, torres de visión y audio en BF16, KV cache en 8 bits en tiempo de ejecución |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (core + 5 shards trellis) + drafter MTP Q8 en drafts/ |
| Tamaño de pesos | 5.39 GB decimales / 5.0 GiB (+ 0.09 GB del drafter) |
| Librería | trellis |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-E2B-it |
| Entradas | texto, imágenes, vídeo (el modelo base acepta audio, pero Q.E.L.V.A.R.I. no) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 E2B: un modelo multimodal denso con embeddings de entrada por capa, 35 capas con atención híbrida (28 capas de ventana deslizante de 512 tokens y 7 de atención completa), reutilización de K/V en las últimas 20 capas, dimensión oculta 1536, MLP de tamaño intermedio 6144 en las capas 0-14 y 12288 en las capas 15-34, y vocabulario de 262144 tokens. Incluye torres de visión y audio, aunque el motor de inferencia Q.E.L.V.A.R.I. solo acepta texto, imagen y vídeo.

Este repositorio no es un fine-tune: no se aplicó ningún tipo de entrenamiento. Es una derivada cuantizada sin datos a partir de una copia MLX del checkpoint BF16 oficial (la revisión upstream de esa copia no está registrada). La receta Q6T es fija por clase de módulo: los 105 tensores MLP (gate, up, down de las 35 capas) se codifican con trellis de 6 bits minimizando el MSE sobre los pesos rotados, sin conjunto de calibración, sin redondeo Hessian, sin importance matrix y sin QAT. La regla R1 (pasar a 8 bits afín cualquier tensor MLP cuyo error relativo de MSE supere 1.5x la mediana de su clase) se evalúa pero ningún tensor de este pack la activa. El paquete incluye un drafter MTP Q8 (8 bits afín, grupo 64) para decodificación especulativa.

## Capacidades

- Generación de texto conversacional en modalidad image-text-to-text.
- Comprensión de imágenes y vídeo como entrada (la torre de audio existe en el modelo base, pero Q.E.L.V.A.R.I. no la acepta).
- Contexto largo de 131072 tokens, útil para documentos extensos o conversaciones multi-turno.
- Decodificación especulativa mediante el drafter MTP Q8 incluido en el paquete.
- KV cache en 8 bits en tiempo de ejecución para reducir memoria durante la inferencia.
- Pensamiento multi-paso y agentes: el modelo está diseñado para R.E.V.I.S., un sistema multiagente local.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo está empaquetado específicamente para R.E.V.I.S. en macOS, con pesos de 5.0 GiB y KV cache de 8 bits, lo que permite ejecutar un modelo multimodal de 131072 tokens de contexto en equipos de escritorio con memoria unificada.
- Análisis de documentos e imágenes en local: al aceptar texto e imagen con contexto de 131072 tokens, puede procesar capturas, diagramas o páginas escaneadas junto con texto largo sin salir del equipo.
- Sistemas multiagente locales: R.E.V.I.S. está orientado a IA multiagente; este modelo puede actuar como agente con decodificación especulativa para reducir latencia en cadenas de razonamiento.
- Procesamiento de vídeo de corta duración: la entrada de vídeo permite resumir o etiquetar clips en flujos locales de análisis de medios.
- Prototipado de investigación en cuantización extrema: el paquete incluye manifiestos (quantization_policy.json, q4t_manifest.json, q4t_sources.json, dense_affine_manifest.json) y sumas SHA-256 que permiten reproducir y auditar la receta Q6T.
- Evaluación de decodificación especulativa con MTP: el drafter Q8 incluido permite medir ganancias de throughput frente a decodificación autoregresiva estándar en el motor Q.E.L.V.A.R.I.
- Despliegue en entornos con restricciones de memoria: 5.0 GiB de pesos más 0.09 GB de drafter encajan en equipos con 16 GB de memoria unificada, aunque la ventana de 131072 tokens exige gestionar el KV cache con cuidado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 5.39 GB (5.0 GiB) de pesos más 0.09 GB del drafter MTP; el KV cache en 8 bits añade memoria proporcional a la longitud de contexto utilizada (no se proporciona cifra concreta).
- GPU recomendadas: Apple Silicon exclusivamente, ya que el modelo requiere los kernels trellis de Q.E.L.V.A.R.I. dentro de R.E.V.I.S. v1.3.4 o superior; no se especifican modelos de chip concretos.
- GPU consumer: no funciona en GPUs NVIDIA ni en mlx-lm, mlx-vlm, transformers o vLLM; solo en Mac con Apple Silicon mediante R.E.V.I.S.
- Opciones de despliegue: R.E.V.I.S. v1.3.4+ (motor Q.E.L.V.A.R.I.). No compatible con llama.cpp, Ollama, TGI, vLLM, mlx-lm ni mlx-vlm.
- Latencia y throughput: no disponibles; el paquete incluye decodificación especulativa con drafter MTP Q8, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-E2B-Q6T | no disponible (base E2B) | 131072 | safetensors trellis (Q6T) | apache-2.0 | Solo R.E.V.I.S. v1.3.4+ |
| google/gemma-4-E2B-it | no disponible | 131072 | safetensors BF16 | Gemma 4 (enlace en la ficha) | Hugging Face, ecosistema estándar |
| Otras cuantizaciones de Gemma 4 E2B | no disponible | 131072 | GGUF, MLX, etc. | según autor | mlx-lm, llama.cpp, Ollama |

La comparativa se limita al modelo base y a cuantizaciones genéricas porque no se dispone de datos de benchmarks ni de especificaciones de terceros en la información proporcionada. La diferencia clave frente al base es el tamaño (5.0 GiB frente al BF16) y la incompatibilidad con el ecosistema estándar de inferencia.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores MLP usan codificación trellis (.trellis, .suh, .svh) que exige los kernels de Q.E.L.V.A.R.I.; el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM, solo en R.E.V.I.S. v1.3.4 o superior.
- La verificación del conversor comprobó los bytes almacenados frente a la especificación, no una pasada forward completa de Q.E.L.V.A.R.I.; el autor indica que Q.E.L.V.A.R.I. lo carga desde R.E.V.I.S. v1.3.4.
- El audio no está soportado por Q.E.L.V.A.R.I. aunque el modelo base lo acepte.
- No hay datos de benchmarks ni de idiomas soportados; el riesgo de alucinación y los sesgos no están documentados en la información disponible.
- La revisión upstream de la copia MLX desde la que se convirtió el checkpoint BF16 no está registrada, lo que dificulta la trazabilidad exacta del origen.
- La licencia apache-2.0 se acompaña de un enlace a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base antes de desplegarlo en producción.
- El recuento de parámetros del repositorio está sin verificar y el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- El modelo no ha recibido entrenamiento alguno; es una derivada cuantizada sin calibración, por lo que la degradación de calidad frente al BF16 no está cuantificada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-E2B-Q6T
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado en tags (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
