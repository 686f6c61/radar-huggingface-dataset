# mavis-ai/Qwen3.8-27B-Q4T

## Resumen

Qwen3.8-27B-Q4T es una compilación cuantizada del modelo multimodal Qwen3.8-27B de Alibaba Qwen, publicada por mavis-ai para su ejecución en el sistema cognitivo local R.E.V.I.S. sobre Apple Silicon. No se trata de un fine-tune ni de un modelo entrenado de nuevo: es un derivado cuantizado sin datos de calibración (data-free) del checkpoint oficial, redistribuido bajo licencia Apache 2.0. El modelo base es un transformer denso multimodal de 27B nominales con 64 capas que combina 48 capas Gated DeltaNet (atención lineal) con 16 capas de atención completa, tamaño oculto 5120, MLP intermedio 17408 y vocabulario de 248.320 tokens.

La particularidad técnica de esta build es el formato Q4T: las proyecciones MLP de las 64 capas se almacenan como tensores con codificación trellis de 4 bits (estilo EXL3, codebook MCG, receta `v3-gss110`), mientras que las proyecciones de atención y de Gated DeltaNet se guardan en 6 bits afines con grupo 64, y embeddings y LM head en 8 bits. El pack incluye además dos drafters de decodificación especulativa (DFlash 2 y MTP con su ProposalHead) que suman 3,41 GB.

Su relevancia es doble: por un lado, demuestra una receta de cuantización híbrida trellis+afín que reduce el peso a 18,13 GB manteniendo componentes sensibles en BF16 (torre de visión, proyecciones de selección de DeltaNet, normas); por otro, es un caso de empaquetado con dependencia de motor propietario. Los tensores trellis requieren kernels específicos y el modelo no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM, solo en R.E.V.I.S. v1.3.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 64 capas (48 Gated DeltaNet + 16 full attention), hidden 5120, MLP intermedio 17408 |
| Parametros totales | 14.526.483.696 (según safetensors del repo cuantizado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (según model card del base) |
| Tipos de cuantizacion | Q4T: MLP en trellis 4 bits (K4), proyecciones de atención y DeltaNet en 6 bits afín (grupo 64), embeddings y LM head en 8 bits afín (grupo 64), tensores DeltaNet sensibles y torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (core + 8 ficheros trellis), con drafters en safetensors; requiere motor R.E.V.I.S. |
| Tamano de pesos | 18,13 GB decimales (16,9 GiB) + 3,41 GB de drafters |
| Vocabulario | 248.320 tokens |
| Modalidades de entrada | texto, imagen, vídeo |
| KV cache | 8 bits en tiempo de ejecución |
| Libreria | trellis (motor propio R.E.V.I.S.) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida poco habitual: de sus 64 capas, 48 son Gated DeltaNet (una variante de atención lineal con estado recurrente y compuertas) y solo 16 son atención completa. Esta mezcla busca reducir el coste computacional y de memoria del contexto largo (262.144 tokens) manteniendo capacidad de atención global en puntos estratégicos de la red. El tamaño oculto es 5120 y el MLP intermedio 17408, con un vocabulario de 248.320 entradas. Es un modelo denso, no MoE, con capacidades multimodales (texto, imagen, vídeo) gracias a una torre de visión que en esta build se conserva íntegra en BF16.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. Lo que sí está documentado es el proceso de cuantización de esta build. Se trata de una receta fija y data-free: no hay conjunto de calibración, ni redondeo tipo Hessian, ni matriz de importancia, ni entrenamiento consciente de cuantización. Las MLP se codifican minimizando el MSE sobre pesos rotados (rotación Hadamard de 128 puntos con vectores de signo por canal `suh`/`svh`), y una regla explícita (R1) promociona a 8 bits cualquier tensor cuya tasa de error relativo supere 1,5 veces la mediana de su clase, lo que afecta a `out_proj` de DeltaNet en capas 0 y 1 y a `o_proj` de atención en la capa 3. La conversión se realizó leyendo el checkpoint oficial a través de su conversión BF16 MLX (`mlx-community/Qwen3.8-27B-bf16`), revisión `6f265714824f3c38d4452baa1628aef3d9b9aae9`.

El pack incluye decodificación especulativa con dos drafters: DFlash 2 (block drafter de 2,35 GB, 8 bits afín grupo 64) y MTP (0,50 GB) más su ProposalHead (0,56 GB). Los manifiestos del conversor (`quantization_policy.json`, `q4t_manifest.json`) advierten de que sus flags de verificación describen la conversión de bytes, no un forward real del motor; el soporte de inferencia llegó después, con R.E.V.I.S. v1.3.0.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 262.144 tokens.
- Comprensión de imágenes y vídeo como entrada (pipeline `image-text-to-text`), con torre de visión en BF16.
- Generación de código y matemáticas (capacidades heredadas del base Qwen3.8-27B; sin benchmarks publicados en esta build).
- Decodificación especulativa integrada mediante drafters DFlash 2 y MTP, orientada a reducir latencia en Apple Silicon.
- Soporte multilingüe: no documentado en esta ficha; los idiomas del base no se listan en la información disponible.
- Tool calling y function calling: no documentado explícitamente en la model card de esta build.
- Modo de razonamiento extendido: no documentado en la información disponible.
- Ejecución 100% local en Mac mediante R.E.V.I.S. v1.3.0+, sin dependencia de la nube.

## Casos de uso

- Asistente cognitivo local en Mac: el modelo está empaquetado específicamente para R.E.V.I.S., un "Cognitive OS" multi-agente local, por lo que su uso natural es como motor de razonamiento de agentes que operan sobre ficheros, correo y herramientas del sistema sin enviar datos a la nube.
- Análisis de documentos largos con imágenes: gracias a los 262.144 tokens de contexto y a la entrada multimodal, se puede ingerir un informe con gráficos o un vídeo de reunión y hacer preguntas sobre su contenido en una sola pasada.
- Procesamiento de vídeo y capturas para soporte técnico: la torre de visión en BF16 permite transcribir y razonar sobre capturas de pantalla o grabaciones de errores, útil en herramientas de diagnóstico local.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, encaja en flujos donde el código no puede salir del portátil; la decodificación especulativa con DFlash 2 y MTP reduce la latencia percibida en autocompletado.
- Automatización de agentes multi-paso: el contexto largo y la arquitectura híbrida DeltaNet+atención permiten mantener historiales de herramientas y observaciones extensos, adecuado para pipelines de agentes que encadenan decenas de llamadas.
- Prototipado e investigación sobre cuantización trellis: el pack incluye manifiestos completos (`q4t_manifest.json`, `quantization_policy.json`, `q4t_sources.json`, `q4t-split-lineage.json`) que lo convierten en material de referencia para estudiar recetas data-free con codebooks trellis.
- Inferencia offline en portátiles Apple Silicon: con 18,13 GB de pesos más 3,41 GB de drafters, es viable en equipos con 32 GB o más de memoria unificada, sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas multimodales para esta build cuantizada, ni comparaciones numéricas con el checkpoint BF16 original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,13 GB de pesos + 3,41 GB de drafters + KV cache en 8 bits; en la práctica se recomienda un Mac con 32 GB de memoria unificada como mínimo y 48-64 GB para contextos largos.
- GPU recomendadas: exclusivamente Apple Silicon (M-series). No hay soporte para A100, H100 ni RTX 4090 porque los kernels trellis solo existen en el motor R.E.V.I.S.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada suficiente; no en GPUs NVIDIA de consumo por falta de kernels.
- Opciones de despliegue: únicamente R.E.V.I.S. v1.3.0 o superior. No es compatible con `mlx-lm`, `mlx-vlm`, `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash 2 y MTP está pensada para acelerar la generación, pero no se publican cifras de tokens por segundo.
- Almacenamiento: el repo ocupa 21,6 GB; conviene reservar espacio adicional para el KV cache y los ficheros de configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| mavis-ai/Qwen3.8-27B-Q4T | 14,5B (safetensors) | 262.144 | Q4T trellis + afín | Apache 2.0 | Solo R.E.V.I.S. |
| Qwen/Qwen3.8-27B (base) | 27B nominales | 262.144 | BF16 safetensors | Apache 2.0 | transformers, vLLM, etc. |
| mlx-community/Qwen3.8-27B-bf16 | 27B nominales | 262.144 | BF16 MLX | Apache 2.0 | mlx-lm, mlx-vlm |
| Otras builds Q4/Q5 de la familia T | variable | 262.144 | trellis + afín | Apache 2.0 | Solo R.E.V.I.S. |

La comparación directa con alternativas de otros fabricantes no está disponible en la información proporcionada. Frente al base y a la conversión MLX, la build Q4T reduce el peso a 18,13 GB pero pierde portabilidad: solo funciona en el motor propietario del autor, mientras que el BF16 MLX corre en el stack estándar de Apple.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores trellis requieren kernels propios; el modelo no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM. Cualquier pipeline que dependa de esos motores queda descartado.
- Dependencia de un motor propietario: R.E.V.I.S. es un producto de mavis-ai; el modelo no es portable a otros entornos aunque la licencia sea Apache 2.0.
- Cuantización data-free: sin calibración ni QAT, la pérdida de calidad respecto al BF16 no está medida ni documentada con benchmarks; el riesgo de degradación en tareas sensibles (matemáticas, código) es desconocido.
- Idiomas no documentados: no se especifica qué lenguas soporta el base ni esta build; el rendimiento en castellano no está verificado.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad para esta cuantización.
- Sesgos: no se documentan sesgos conocidos del base ni de la build; la ausencia de información no implica ausencia de sesgos.
- Verificación de integridad: los flags de los manifiestos (`runtime_forward_verified`, `inference_test_run`) describen la conversión de bytes, no un forward real del motor; conviene validar el comportamiento en el propio R.E.V.I.S. antes de producción.
- Uso comercial: permitido por Apache 2.0, pero sujeto a los términos del modelo base y a la disponibilidad del motor R.E.V.I.S., que puede tener sus propias condiciones.
- Reputación del repo: 0 likes y 168 descargas en el momento de la ficha; es una build de nicho, no una distribución mainstream.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Qwen3.8-27B-Q4T
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Conversión BF16 MLX: https://huggingface.co/mlx-community/Qwen3.8-27B-bf16
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado en tags (arXiv:2602.06036): https://arxiv.org/abs/2602.06036
