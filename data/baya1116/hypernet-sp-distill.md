# baya1116/hypernet-sp-distill

## Resumen

HyperNet-SP es un experimento de investigación no oficial desarrollado por el usuario baya1116 que explora la compresión de contexto mediante soft-prompts en modelos pequeños de razonamiento. El proyecto parte de DeepSeek-R1-Distill-Qwen-1.5B y le acopla un módulo externo denominado AttnPoolSP (un pooler de 3 capas de cross-attention con unos 75M de parámetros) que comprime todo el contexto distante en 32 vectores de soft-prompt que el LLM lee como prefijo. De este modo, la huella de KV cache se mantiene acotada de forma constante (O(1) respecto a la longitud total) en lugar de crecer linealmente con la transcripción.

El problema que aborda es el coste de memoria en cadenas de razonamiento largas: un modelo de razonamiento que genera CoT extensos acumula un KV cache enorme. La propuesta es que un pooler externo resuma el contexto antiguo en 32 vectores, dejando solo una ventana reciente de tokens en crudo. El LLM se adapta a leer ese prefijo comprimido mediante QLoRA (r=64) y posteriormente un fine-tune completo (FFT), entrenando con entropía cruzada sobre corpus CoT de DeepSeek-R1.

El resultado es un modelo de 1.5B parámetros con licencia MIT, orientado a inferencia local en Apple Silicon mediante MLX en 4 bits, que alcanza aproximadamente 36 tok/s en un MacBook de 8 GB. La compresión es lossy para hechos literales (nombres propios, números exactos), por lo que el autor recomienda mantener una ventana reciente amplia (rw≈1000) para preservar detalles verbatim. Es un proyecto de portafolio de investigación, no un modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base DeepSeek-R1-Distill-Qwen-1.5B) + pooler externo AttnPoolSP de 3 capas de cross-attention |
| Parámetros totales | 1.5B (LLM base) + ~75M (pooler) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana reciente configurable (rw, p. ej. 1000 tokens) + 32 vectores de soft-prompt; buffer distante acotado por maxD |
| Tipos de cuantización | MLX 4-bit (q-bits 4, group-size 64); pooler en fp32 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors, MLX, ONNX; student.pt (3.55 GB) + pooler.pt (303 MB) |

## Arquitectura y entrenamiento

La arquitectura combina el LLM base DeepSeek-R1-Distill-Qwen-1.5B con un pooler externo AttnPoolSP de aproximadamente 75M de parámetros y 3 capas de cross-attention. El pooler recibe el contexto distante (todo lo anterior a la ventana reciente) y lo comprime en 32 vectores de soft-prompt mediante 32 query vectors aprendidos que hacen cross-attend sobre los tokens distantes. El LLM solo atiende a la query, los 32 vectores SP, los rw tokens recientes en crudo y el chunk actual, de modo que el KV footprint es O(1) en la longitud total.

El buffer distante está acotado por maxD; cuando se desborda, se descartan los tokens con menor masa de cross-attention del pooler (eviction basada en masa), conservando aquello que el pooler realmente utiliza. El entrenamiento se realiza en dos fases: primero QLoRA con r=64 (adaptador de 295 MB), después un fine-tune completo (FFT) que produce el modelo final. El objetivo es entropía cruzada simple sobre corpus CoT de DeepSeek-R1, sin profesor separado, ya que el propio corpus es la fuente de destilación. La co-entrenamiento es necesaria porque un LLM congelado no lee bien las salidas del pooler y el rendimiento se estanca.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento larga (chain-of-thought) en un solo turno.
- Razonamiento multi-turno con estado transportado entre turnos mediante los vectores de soft-prompt.
- Compresión de contexto distante en 32 vectores, con footprint de KV constante.
- Razonamiento matemático (el autor recomienda añadir la instrucción de razonar paso a paso y poner la respuesta final en `\boxed{}`).
- Modo de razonamiento forzado: la respuesta debe empezar con la etiqueta think para evitar respuestas vacías en saludos.
- Inferencia local en Apple Silicon mediante MLX 4-bit (~36 tok/s en MacBook de 8 GB).
- No se documenta soporte de tool calling, function calling, visión ni audio.

## Casos de uso

- Razonamiento matemático local en portátil: el modelo resuelve problemas aritméticos y algebraicos con CoT paso a paso en un MacBook de 8 GB, gracias a la cuantización MLX 4-bit y al pooler en fp32 que evita problemas de precisión en atención fp16.
- Conversaciones multi-turno con contexto largo: el estado se transporta entre turnos mediante los 32 vectores de soft-prompt, permitiendo diálogos extendidos sin que el KV cache crezca linealmente; requiere ventana reciente amplia (rw≈1000) para preservar detalles verbatim.
- Investigación sobre compresión de contexto: sirve como banco de pruebas para estudiar el equilibrio entre compresión y retención (el dial rw) y la fidelidad frente a atención completa.
- Despliegue en entornos con memoria acotada: útil cuando el hardware no puede sostener un KV cache proporcional a la longitud de la transcripción, ya que el buffer distante está acotado por maxD con eviction por masa.
- Prototipado de asistentes de razonamiento en Apple Silicon: el pipeline MLX (build_fft_hf.py, convert, gen_mlx.py, sp_mlx.py, mt_mlx.py) permite ejecutar baterías de problemas autoevaluados localmente.
- Experimentación educativa sobre soft-prompts y cross-attention: el pooler AttnPoolSP y su port a MLX (verificado a 2e-7) son material reutilizable para estudiar prefijos comprimidos en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una "batería de razonamiento" de 6 problemas autoevaluados (`sp_mlx.py`) y una "long-CoT rally" multi-turno (`mt_mlx.py`), pero no se proporcionan puntuaciones numéricas. Sí se indica un throughput de aproximadamente 36 tok/s en un MacBook de 8 GB con MLX 4-bit, frente a 2–5 s/token en fp16 con swapping.

## Requisitos de hardware

- VRAM estimada: el modelo final ocupa 3.55 GB (student.pt) más 303 MB (pooler.pt) en precisión original; la conversión MLX 4-bit produce aproximadamente 1 GB de salida.
- Cabe en GPU consumer: sí, en Apple Silicon con 8 GB de memoria unificada (MacBook de 8 GB documentado).
- GPU recomendadas: Apple Silicon (MLX) es el objetivo principal; no se documentan requisitos para CUDA. bitsandbytes 4-bit es solo CUDA y el autor lo descarta por el swapping en 8 GB.
- Opciones de despliegue: MLX y mlx-lm (conversión a 4-bit), scripts propios gen_mlx.py, sp_mlx.py, mt_mlx.py y chat_mlx2.py; también se distribuyen formatos ONNX y safetensors.
- Latencia y throughput: ~36 tok/s en MacBook de 8 GB con MLX 4-bit; un turno de razonamiento tarda entre 10 y 60 s (ocasionalmente más), con timeout externo de 240 s y límite de salida de 2000 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperNet-SP (este) | 1.5B + ~75M pooler | Ventana reciente configurable + 32 SP | Compresión de contexto con soft-prompts | MIT | Hugging Face (baya1116) |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | Contexto nativo de Qwen (no detallado en la información) | Destilado de razonamiento CoT | no disponible en la información | Hugging Face (deepseek-ai) |
| Qwen2.5-1.5B | 1.5B | no disponible en la información | LLM generalista | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La compresión es lossy para hechos literales: nombres propios y números exactos se pierden si no permanecen en la ventana reciente en crudo.
- Existe un suelo de fidelidad medible frente a atención completa; no es equivalente a un modelo con contexto completo.
- El modelo base es un destilado de razonamiento, no un modelo de chat: sin forzar la etiqueta think al inicio, puede devolver respuestas vacías (por ejemplo, en saludos).
- El límite de salida de 2000 tokens por turno es load-bearing: una generación libre sin tope rompe el multi-turno al inundar la ventana acotada y el soft-prompt.
- La ventana reciente amplia (rw≈1000) es necesaria para el seguimiento de contexto multi-turno; con ventanas pequeñas el rendimiento se degrada.
- Solo soporta inglés según la model card.
- Proyecto de investigación no oficial, sin pipeline declarado y con 0 descargas en el momento de la consulta; no está pensado para producción.
- El repositorio es muy grande (1998.8 GB) y contiene archivos de archivo y experimentos intermedios, lo que complica su uso directo.
- No se documentan sesgos específicos ni evaluaciones de alucinación; al ser un destilado de CoT, mantiene los riesgos de alucinación del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baya1116/hypernet-sp-distill
- Directorio latest: https://huggingface.co/baya1116/hypernet-sp-distill/tree/main/latest
- Proyecto charlm-agent: https://huggingface.co/baya1116/charlm-agent
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
