# mavis-ai/Qwen3.6-35B-MoE-Q3T

## Resumen

Qwen3.6-35B-MoE-Q3T es una compilación cuantizada del checkpoint oficial Qwen3.6-35B-A3B, un modelo multimodal de tipo Mixture of Experts desarrollado por Qwen (Alibaba). La cuantización la ha realizado el colectivo mavis-ai, que redistribuye el resultado bajo licencia Apache 2.0 sin reclamar autoría sobre el modelo subyacente. No se trata de un fine-tune: es una derivación puramente de pesos, sin datos de calibración ni entrenamiento de ningún tipo, generada a partir de la revisión `995ad96eacd98c81ed38be0c5b274b04031597b0`.

El modelo base presenta 40 capas, tamaño oculto de 2048, 256 expertos enrutados con 8 activos más un experto compartido, y una ventana de contexto de 262.144 tokens. Acepta texto, imágenes y vídeo como entrada. La particularidad de esta compilación es su formato Q3T, que combina expertos enrutados codificados con trellis a 3 bits (K3) con el resto de capas densas en affine de 6 bits (N6), logrando un peso total de 15,15 GB decimales (14,1 GiB) e incorporando borradores de decodificación especulativa (MTP y DFlash) en cuantización de 8 bits.

La relevancia de esta ficha radica en que el modelo no es ejecutable en los runners habituales: los expertos enrutados se almacenan como tensores trellis (`.trellis`, `.suh`, `.svh`) que requieren kernels de decodificación específicos, disponibles únicamente en el motor de inferencia propietario R.E.V.I.S. v1.3.4 o superior. Esto lo convierte en una pieza de ecosistema cerrado orientado a Apple Silicon, y es un dato crítico para cualquier evaluación de despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen3_5_moe), 40 capas, hidden size 2048, 256 expertos enrutados con 8 activos + 1 experto compartido |
| Parametros totales | 9.013.368.176 (pesos almacenados en safetensors); el modelo base se denomina 35B-A3B |
| Parametros activos | 8 de 256 expertos enrutados por token, mas el experto compartido (A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q3T: expertos enrutados en trellis 3 bits (K3, tiles 16x16, codebook MCG, rotacion Hadamard de 128 puntos); capas densas, atencion, experto compartido, embeddings y LM head en affine 6 bits (g64); routers, gates y torre de vision en BF16; KV cache en 8 bits en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (core + 8 shards de expertos), con manifiestos JSON auxiliares; requiere motor R.E.V.I.S. |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo Mixture of Experts con atención híbrida (atención completa y linear-attention, a juzgar por las proyecciones `in_proj_a`/`in_proj_b` que se mantienen en BF16). Cada token activa 8 de los 256 expertos enrutados más un experto compartido, lo que da lugar a la designación A3B del checkpoint original. La torre de visión procesa imágenes y vídeo, y el pipeline declarado es image-text-to-text.

Esta compilación concreta no aplica entrenamiento alguno: es una cuantización data-free. Los expertos enrutados se codifican con trellis de 3 bits minimizando el MSE de los pesos rotados, sin conjunto de calibración, sin redondeo Hessian, sin importance matrix y sin QAT. El resto de tensores lineales se cuantizan con `mx.quantize` (redondeo al más cercano) a 6 bits con grupo 64. Los routers y capas de selección se conservan en BF16 porque la decisión top-k es discontinua y no admite cuantización sin degradar la selección de expertos. La compilación incluye además tres borradores de decodificación especulativa: un drafter MTP de 8 bits con su `ProposalHead`, y un drafter de bloques DFlash de 8 bits, que suman 1,60 GB adicionales.

## Capacidades

- Generación de texto conversacional con contexto largo de hasta 262.144 tokens.
- Razonamiento multi-paso y descomposición de tareas complejas.
- Procesamiento de imágenes y vídeo como entrada (pipeline image-text-to-text).
- Capacidades de código y matemáticas heredadas del modelo base Qwen3.6.
- Soporte de tool calling y function calling, presumiblemente heredado del modelo base (no confirmado explícitamente en la model card de esta compilación).
- Modo de decodificación especulativa con borradores MTP y DFlash integrados, que acelera la generación en el motor R.E.V.I.S.
- Capacidades multilingües: no disponible en la información proporcionada.
- Etiquetas think para modo de razonamiento: no confirmado en esta compilación, aunque es habitual en la familia Qwen3.

## Casos de uso

- Asistente local en Mac con razonamiento multi-agente: el modelo está diseñado para R.E.V.I.S., un "Cognitive OS" local para IA multi-agéntica en Apple Silicon, donde su ventana de 262.144 tokens permite mantener el estado de varios agentes y herramientas en un único contexto.
- Análisis de documentos técnicos largos con imágenes: la combinación de contexto extendido y torre de visión permite procesar manuales, papers o informes con figuras en una sola pasada, algo útil para investigación y auditoría documental.
- Generación de código asistida en local: el modelo base Qwen3.6 tiene capacidades de código; en esta compilación se puede integrar en flujos de desarrollo sobre Mac sin enviar código a la nube, siempre que se use el motor R.E.V.I.S.
- Procesamiento de vídeo para descripción y resumen: el pipeline image-text-to-text acepta vídeo, lo que habilita tareas de captioning, resumen de reuniones grabadas o extracción de información de clips.
- Prototipado de agentes con tool calling: la decodificación especulativa con MTP y DFlash reduce la latencia de generación en el motor R.E.V.I.S., lo que hace viable iterar sobre pipelines de agentes que encadenan muchas llamadas cortas.
- Investigación sobre cuantización extrema: el formato Q3T (trellis 3 bits en expertos) es un caso de estudio para quienes investigan compresión data-free de MoE y decodificación especulativa en hardware de consumo Apple.

## Benchmarks y rendimiento

La model card menciona una tabla de distancias de distribución next-token (KLD frente a BF16) sobre 48 documentos y 17.877 posiciones puntuadas, con estratos WikiText-2, documentos técnicos y respuestas propias del modelo, pero el contenido de la tabla está truncado en la información disponible. No se han publicado resultados completos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/espacio en disco: 15,15 GB decimales (14,1 GiB) para los pesos principales, más 1,60 GB de borradores, total aproximado de 16,7 GB de repositorio.
- Hardware objetivo: Apple Silicon (el tag `apple-silicon` y el motor R.E.V.I.S. lo confirman). No hay soporte declarado para CUDA.
- GPU recomendadas: no disponible; el modelo no se ejecuta en vLLM, transformers, mlx-lm ni mlx-vlm.
- Cabe en consumer hardware Apple: sí, siempre que el equipo tenga memoria unificada suficiente (16,7 GB de pesos más KV cache en 8 bits y overhead del runtime; se recomienda al menos 32 GB de memoria unificada para contexto largo).
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior, que aporta los kernels de decodificación trellis.
- Latencia y throughput: no disponibles; la decodificación especulativa con MTP y DFlash está pensada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Ejecutable en |
|---|---|---|---|---|---|
| Qwen3.6-35B-MoE-Q3T (este) | 9,01B almacenados (base 35B-A3B) | 262.144 | Q3T trellis + affine 6 bits | Apache 2.0 | Solo R.E.V.I.S. |
| Qwen3.6-35B-A3B (base) | 35B totales, 3B activos | 262.144 | BF16 | Apache 2.0 | transformers, vLLM, etc. |
| Alternativas cuantizadas estándar de la familia Qwen3.6 | variable | 262.144 | GGUF/AWQ/GPTQ | Apache 2.0 | llama.cpp, vLLM, etc. |

No se dispone de datos de rendimiento comparativo publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM. Solo se ejecuta en R.E.V.I.S. v1.3.4 o superior, lo que limita gravemente su portabilidad y su uso en infraestructura estándar.
- La cuantización es data-free, sin calibración ni QAT: la degradación respecto a BF16 no está cuantificada en la información disponible (la tabla de KLD está truncada).
- El flag `runtime_forward_verified: false` del manifiesto indica que la conversión verificó los pesos efectivos, no una pasada forward real en el motor; conviene validar el comportamiento antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado específicamente en esta compilación.
- Sesgos conocidos del modelo base no documentados en esta model card.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingüe sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de un runtime propietario (R.E.V.I.S.) cuyo licenciamiento y condiciones deben revisarse por separado.
- El modelo se distribuye sin garantías y el autor de la cuantización declina cualquier responsabilidad sobre el modelo subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Qwen3.6-35B-MoE-Q3T
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X/Twitter de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado (arXiv:2602.06036): https://arxiv.org/abs/2602.06036
