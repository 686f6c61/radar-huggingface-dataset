# mavis-ai/Gemma4-12B-Q5T

## Resumen

Gemma4-12B-Q5T es una cuantización derivada del modelo multimodal denso Gemma 4 12B instruct de Google DeepMind, publicada por mavis-ai para su entorno R.E.V.I.S. (un "Cognitive OS" local para IA multiagente en Mac). No es un fine-tune: se trata de una conversión data-free del checkpoint oficial `google/gemma-4-12B-it` (revisión `707f0a3b`), redistribuida bajo licencia Apache 2.0, que combina una cuantización trellis de 5 bits en las proyecciones MLP con 8 bits afines en atención y embeddings. El paquete incluye además un drafter de decodificación especulativa (MTP) de 0,58 GB.

El modelo base es un transformer denso de 48 capas (40 de atención con ventana deslizante de 1.024 tokens y 8 de atención completa), tamaño oculto 3.840, MLP intermedio de 15.360 y vocabulario de 262.144 tokens, con una longitud de contexto declarada de 262.144 tokens. Acepta texto, imágenes y vídeo como entrada (y audio, aunque el motor R.E.V.I.S. todavía no lo admite). Los pesos cuantizados ocupan 9,05 GB (8,4 GiB).

La relevancia de esta ficha es doble: por un lado, muestra una receta de cuantización poco habitual (trellis EXL3-style con rotación Hadamard) aplicada a un modelo multimodal grande; por otro, ilustra un caso de empaquetado propietario, ya que los tensores MLP se almacenan en formatos trellis (`.trellis`, `.suh`, `.svh`) que requieren kernels específicos y no funcionan en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM. El modelo solo se ejecuta en R.E.V.I.S. v1.3.4 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4): 48 capas (40 sliding-window de 1.024 tokens + 8 full attention), hidden size 3.840, MLP intermedio 15.360 |
| Parametros totales | 6.123.237.424 (según safetensors del repo) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (según model card) |
| Tipos de cuantizacion | Q5T: MLP en trellis K5 (5 bits, codebook MCG estilo EXL3, receta `v3-gss1075`, rotación Hadamard de 128 puntos); proyecciones de atención q/k/v/o en 8 bits afín, group size 64; embeddings y LM head en 8 bits afín, group size 64; normas y `layer_scalar` en BF16; embedders de visión y audio en BF16; KV cache en 8 bits en tiempo de ejecución |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (core + 6 ficheros trellis), más drafter MTP en safetensors; requiere motor R.E.V.I.S. |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de Gemma 4 con 48 capas, de las cuales 40 usan atención de ventana deslizante de 1.024 tokens y 8 usan atención completa, con tamaño oculto de 3.840 y MLP de 15.360. El vocabulario es de 262.144 tokens y el contexto declarado alcanza 262.144 tokens. La entrada admite texto, imágenes y vídeo, además de audio (no soportado por el motor actual). No hay torre de visión separada: los embedders de visión y audio y sus proyecciones se mantienen en BF16.

Esta publicación no aplica ningún entrenamiento: es una cuantización data-free del checkpoint oficial. La receta Q5T es fija y se elige por regla escrita, no por evaluación: las proyecciones gate/up/down de las 48 capas (144 tensores) se codifican en trellis de 5 bits con codebook MCG estilo EXL3, rotación Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`); la codificación minimiza el MSE sobre pesos rotados, sin conjunto de calibración, sin redondeo Hessiano, sin importance matrix y sin QAT. Las proyecciones de atención y los embeddings se cuantizan a 8 bits afín (group size 64) con `mx.quantize` desde BF16. La regla R1 permite almacenar en 8 bits afín cualquier tensor MLP cuya tasa de error trellis supere 1,5 veces la mediana de su clase, pero ningún tensor de este paquete la activa. El paquete incluye un drafter MTP `Draft-Q8` con `ProposalHead` para decodificación especulativa.

## Capacidades

- Generación de texto conversacional y razonamiento en un modelo instruct multimodal.
- Procesamiento de imágenes y vídeo como entrada (pipeline `image-text-to-text`).
- Entrada de audio en el modelo base, aunque el motor R.E.V.I.S. no la acepta todavía.
- Contexto largo de hasta 262.144 tokens, útil para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa integrada mediante el drafter MTP incluido, orientada a reducir latencia en Apple silicon.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo se distribuye específicamente para R.E.V.I.S., descrito como un entorno de IA multiagente local, pero no se detallan capacidades concretas de agentes en la model card.

## Casos de uso

- Asistencia conversacional local en Mac: el paquete está pensado para R.E.V.I.S. en Apple silicon, de modo que un asistente multi-turno puede ejecutarse íntegramente en local con un contexto de hasta 262.144 tokens para mantener historiales largos.
- Análisis de documentos e imágenes en escritorio: al aceptar image-text-to-text, permite extraer información de capturas, PDFs escaneados o fotografías dentro de un flujo local sin enviar datos a la nube.
- Procesamiento de vídeo para resumen o descripción: la entrada de vídeo del modelo base permite generar descripciones o resúmenes de clips en un pipeline local, aunque el rendimiento real dependerá del motor.
- Agentes multi-paso en un "Cognitive OS": R.E.V.I.S. está orientado a IA multiagente; el modelo puede actuar como motor de razonamiento de agentes que coordinen tareas locales, con decodificación especulativa para reducir latencia.
- Prototipado de investigación en cuantización trellis: el paquete documenta la receta (K5, Hadamard, `suh`/`svh`) y los manifiestos de conversión, lo que lo hace útil para estudiar la calidad de cuantizaciones data-free en modelos multimodales.
- Evaluación de decodificación especulativa en Apple silicon: el drafter MTP incluido permite medir la ganancia de throughput de la decodificación especulativa frente a la generación autoregresiva estándar en hardware Mac.
- Despliegue de un modelo de 12B en un equipo de sobremesa: con 9,05 GB de pesos y KV cache de 8 bits, es viable en Macs con memoria unificada suficiente, siempre que se use el motor compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 9,05 GB de pesos (8,4 GiB) más el drafter MTP (0,58 GB) y la KV cache en 8 bits; el consumo total depende de la longitud de contexto.
- Hardware objetivo: Apple silicon (el paquete está etiquetado `apple-silicon` y pensado para R.E.V.I.S. en Mac); se requiere memoria unificada suficiente para pesos, drafter y KV cache.
- GPU NVIDIA: no disponible; el modelo no funciona en vLLM, `transformers` ni `mlx-lm`/`mlx-vlm` por los tensores trellis.
- ¿Cabe en GPU de consumo? No hay información que confirme compatibilidad con GPUs de consumo; el soporte documentado es únicamente el motor R.E.V.I.S. v1.3.4 o superior.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4+ (motor de inferencia propio con kernels trellis). No compatible con llama.cpp, Ollama, TGI, vLLM, `mlx-lm` ni `mlx-vlm`.
- Latencia y throughput: no disponibles; se menciona decodificación especulativa mediante MTP, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-12B-Q5T | 6,12 B (según safetensors) | 262.144 | Texto, imagen, vídeo (audio en base) | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |
| google/gemma-4-12B-it (base) | no disponible en la información | 262.144 | Texto, imagen, vídeo, audio | Licencia Gemma 4 | Hugging Face, ecosistema estándar |
| Otras cuantizaciones del mismo base (p. ej. GGUF/MLX) | no disponible | 262.144 | Según base | Según base | `llama.cpp`, `mlx-lm`, etc. |

No se dispone de datos de benchmarks ni de especificaciones completas de alternativas en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores MLP trellis requieren kernels específicos; el modelo no se ejecuta en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM, solo en R.E.V.I.S. v1.3.4 o superior.
- Empaquetado propietario: el formato `.trellis`/`.suh`/`.svh` y el motor de inferencia son de mavis-ai, lo que limita la portabilidad y la reproducibilidad fuera de ese entorno.
- Cuantización data-free: sin calibración ni QAT, la pérdida de calidad respecto al BF16 no está cuantificada en la model card; no hay benchmarks publicados.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingüe.
- Tool calling y capacidades de agente: no documentadas explícitamente.
- Audio: el modelo base lo admite, pero el motor R.E.V.I.S. no lo acepta todavía.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben asumirse los del modelo base Gemma 4.
- Licencia: Apache 2.0 con enlace a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base antes de desplegarlo en producción.
- Madurez: 246 descargas y 0 likes en el momento de la consulta; el paquete es reciente (diciembre de 2026) y su soporte depende de una versión concreta del motor.
- Los flags de los manifiestos (`runtime_forward_verified`, `inference_test_run`) describen la verificación de bytes de la conversión, no una pasada forward del motor; el soporte llegó después con R.E.V.I.S. v1.3.4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Gemma4-12B-Q5T
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper de referencia (arXiv): arxiv:2607.02770
