# mavis-ai/Qwen3.6-35B-MoE-Q5T

## Resumen

mavis-ai/Qwen3.6-35B-MoE-Q5T es una build cuantizada del modelo multimodal Qwen3.6-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba Group. Se trata de un derivado cuantizado sin datos (data-free) que no ha pasado por ningún proceso de fine-tuning: es una conversión de pesos del checkpoint oficial a un formato propietario denominado Q5T, pensado para ejecutarse en Apple Silicon a través del motor de inferencia del sistema R.E.V.I.S., un "Cognitive OS" local para IA multiagente en Mac.

El modelo base es un MoE multimodal (texto, imagen y vídeo) de 40 capas, hidden size 2048, 256 expertos enrutados con 8 activos más un experto compartido, y una longitud de contexto de 262.144 tokens. La build Q5T combina expertos enrutados con trellis coding de 5 bits (K5) y módulos densos en 8 bits afines con group size 64 (N8), manteniendo routers, capas de selección y la torre de visión en BF16.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización poco habitual (trellis coding con rotación Hadamard y vectores de signo por canal) que no requiere calibración; por otro, advierte de una limitación crítica de compatibilidad: los tensores trellis requieren kernels específicos y el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM, solo en R.E.V.I.S. v1.3.4 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen3_5_moe), 40 capas, hidden size 2048, 256 expertos enrutados con 8 activos + 1 experto compartido |
| Parametros totales | 13.039.900.016 (según safetensors del repo); el modelo base se denomina 35B-A3B |
| Parametros activos | 8 expertos enrutados de 256 + experto compartido (el nombre del base indica ~3B activos; no se detalla el cómputo exacto) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q5T (K5 expertos enrutados trellis 5 bits + N8 denso 8 bits afín g64); familia T: Q5T, Q4T, Q3T |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (trellis-coded para expertos: `.trellis`, `.suh`, `.svh`; afín para densos); drafters en 8-bit affine g64 |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer MoE multimodal con 40 capas, hidden size 2048, 256 expertos enrutados (8 activos por token) más un experto compartido, y una ventana de contexto de 262.144 tokens. Acepta entradas de texto, imagen y vídeo. La arquitectura incluye capas de atención lineal (linear-attention) junto a atención estándar, y dispone de un cabezal MTP (multi-token prediction) que se usa como drafter para decodificación especulativa.

Esta build Q5T no aplica entrenamiento alguno: es una conversión data-free. Los expertos enrutados se almacenan como códigos trellis en teselas de 16x16 (5 bits por peso, codebook MCG), con una rotación Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`). La codificación minimiza el MSE sobre pesos rotados, sin conjunto de calibración, sin redondeo Hessian, sin importance matrix y sin quantization-aware training. El resto de módulos lineales (proyecciones de atención y atención lineal, experto compartido, embeddings y LM head) se cuantizan a 8 bits afines con group size 64 mediante `mx.quantize` (round to nearest). Se mantienen en BF16 el router (`mlp.gate`), `shared_expert_gate`, `in_proj_a`/`in_proj_b` de atención lineal, las normas y toda la torre de visión, porque la selección top-k de expertos es una decisión discontinua que no debe cuantizarse.

El bundle incluye drafters para decodificación especulativa: un MTP drafter Q8 (0,91 GB) con su `ProposalHead` (0,22 GB) y un DFlash block drafter Q8 (0,44 GB), atribuido a Z-Lab. La caché KV en runtime se gestiona a 8 bits.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo de hasta 262.144 tokens.
- Procesamiento multimodal de imagen y vídeo (pipeline `image-text-to-text`), con torre de visión en BF16.
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen3.6).
- Decodificación especulativa integrada mediante drafters MTP y DFlash, orientada a reducir latencia en Apple Silicon.
- Modo de razonamiento con etiquetas think (heredado del modelo base, no detallado en la model card de esta build).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta build; se desconoce si el formato trellis preserva el chat template completo (el repo incluye `chat_template.jinja`).
- Capacidades multilingües: no disponible.
- Ejecución 100% local en Mac a través de R.E.V.I.S.

## Casos de uso

- Asistentes locales en Mac para desarrolladores: el modelo puede ejecutarse íntegramente en Apple Silicon mediante R.E.V.I.S., sin enviar datos a la nube, lo que lo hace adecuado para entornos con requisitos de privacidad estrictos.
- Análisis de documentos técnicos largos: con 262.144 tokens de contexto puede ingerir manuales, papers o bases de código completas en una sola pasada y responder preguntas sobre ellos.
- Procesamiento de imágenes y vídeo en flujos locales: la torre de visión en BF16 permite tareas de image-text-to-text (descripción, extracción de información, VQA) sin depender de APIs externas.
- Agentes multi-paso en el entorno R.E.V.I.S.: el sistema está diseñado como "Cognitive OS" para IA multiagente, y este modelo actúa como motor cognitivo local para orquestar tareas encadenadas.
- Prototipado de aplicaciones con decodificación especulativa: los drafters MTP y DFlash incluidos permiten experimentar con aceleración de inferencia en hardware Apple.
- Evaluación de técnicas de cuantización trellis: investigadores interesados en cuantización data-free sin calibración pueden estudiar esta build como referencia práctica del formato Q5T.
- Sustituto de modelos en la nube para tareas de razonamiento y código en estaciones de trabajo Mac con suficiente memoria unificada.

## Benchmarks y rendimiento

La model card menciona una evaluación de distancia de distribución next-token (KLD frente a BF16) sobre 48 documentos y 17.877 posiciones puntuadas en tres estratos (WikiText-2, documentos técnicos y respuestas propias del modelo), con vocabulario completo y KV cache emulada a 8 bits. Sin embargo, el texto proporcionado se corta antes de mostrar los valores numéricos. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Peso total del repo: 25,4 GB (23,81 GB decimales / 22,2 GiB de pesos, más drafters de 1,60 GB en conjunto).
- Memoria unificada estimada: al menos ~24-28 GB libres para cargar pesos y drafters, más la caché KV a 8 bits; se recomienda 32 GB o más para contextos largos.
- Hardware objetivo: Apple Silicon (el tag `apple-silicon` y la dependencia de R.E.V.I.S. lo confirman); no se especifican modelos de chip concretos.
- GPU NVIDIA: no soportado actualmente; el modelo no funciona en vLLM, transformers, mlx-lm ni mlx-vlm.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior, cuyo motor de inferencia incluye los kernels de decodificación trellis.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mavis-ai/Qwen3.6-35B-MoE-Q5T | 13,04B en safetensors (base 35B-A3B) | 262.144 | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | 262.144 | Apache 2.0 | transformers, vLLM, mlx, etc. |
| Otras builds cuantizadas de Qwen3.6-35B-A3B | Variable según formato | 262.144 | Apache 2.0 (heredada) | Depende del formato (GGUF, MLX, etc.) |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas frente al modelo base u otras cuantizaciones.

## Limitaciones y advertencias

- Compatibilidad restringida: los expertos enrutados usan tensores trellis que requieren kernels específicos; el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM. Solo es utilizable en R.E.V.I.S. v1.3.4 o superior.
- No es un fine-tune: no se aplicó entrenamiento de ningún tipo; cualquier capacidad o sesgo proviene exclusivamente del modelo base.
- Cuantización data-free sin calibración: aunque la receta minimiza MSE sobre pesos rotados, no hay garantía de que el comportamiento en evaluación sea equivalente al BF16; la model card reconoce que la verificación de conversión no incluyó un forward pass del motor (`runtime_forward_verified: false`).
- Riesgo de alucinación: inherente al modelo base; no se documentan mitigaciones específicas en esta build.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingüe de esta cuantización.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara no tener titularidad sobre el modelo y redistribuye los derechos del equipo Qwen; conviene revisar la licencia del modelo base.
- El repo incluye archivos de manifiesto (`q4t_manifest.json`) con entradas de caché local que no forman parte del repositorio, lo que puede generar confusión al verificar checksums.
- El tag `4-bit` del repo no coincide exactamente con la receta descrita (K5 + N8); conviene tratarlo como etiqueta orientativa.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Qwen3.6-35B-MoE-Q5T
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado (arXiv:2602.06036): https://arxiv.org/abs/2602.06036
