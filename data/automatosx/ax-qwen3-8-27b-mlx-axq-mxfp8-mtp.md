# AutomatosX/AX-Qwen3.8-27B-MLX-AXQ-MXFP8-MTP

## Resumen

AX-Qwen3.8-27B-MLX-AXQ-MXFP8-MTP es un checkpoint cuantizado de Qwen/Qwen3.8-27B, preparado por AutomatosX con su toolkit AXQuant (AXQ) para su ejecución en Apple Silicon mediante MLX. El modelo base es un transformer denso de 27.360 millones de parámetros con arquitectura `Qwen3_5ForConditionalGeneration`, que incluye una torre de visión y una cabeza de predicción multi-token (MTP). El pack cuantiza la ruta de lenguaje a precisión mixta mientras conserva en BF16 la cabeza MTP y la torre de visión.

El interés de este checkpoint es práctico: reduce el peso del modelo a 29,51 GB en safetensors (8,3813 bits por peso en el modelo principal, 8,4978 contando MTP) manteniendo una ventana de contexto configurada de 262.144 tokens. Está pensado para desarrolladores que quieran ejecutar un modelo de ~27B con visión y contexto largo en hardware Apple Silicon usando MLX-LM, sin depender de GPUs NVIDIA.

Conviene subrayar que el propio autor lo etiqueta como evidencia de desarrollo y no como release certificado: no publica métricas de calidad, velocidad de kernels ni exactitud de MTP, y anuncia una reconstrucción futura del pack. Es, por tanto, un artefacto útil para experimentación y evaluación, no para producción sin validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`Qwen3_5ForConditionalGeneration`), con torre de visión y cabeza MTP |
| Parametros totales | 27.356.723.952 (27,36B lógicos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; el límite práctico depende de la memoria unificada |
| Tipos de cuantizacion | Precisión mixta AXQ con clase de presupuesto MXFP8; 8,3813 BPW medidos en el modelo principal, 8,4978 BPW totales con MTP; base de precisión AXQ 16p0bpw; plan de almacenamiento previsto 9,2238 BPW |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors para MLX (no incluye pesos PyTorch ni GGUF) |
| Tamano de pesos | 29,51 GB en safetensors; descarga completa ~29,54 GB |
| Modelo base | Qwen/Qwen3.8-27B (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) |
| Cuantizador | AXQuant 1.9.0 |
| Runtime principal | MLX-LM (registrado con MLX 0.32.1 y MLX-LM 0.31.3) |
| MTP / vision / audio | MTP presente; visión presente; audio ausente |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de la familia Qwen3.5, con ruta de texto y torre de visión integradas en una arquitectura de generación condicional. Sobre esa base, AutomatosX aplica cuantización de precisión mixta: no se usa una precisión uniforme para todos los tensores, sino que los tensores protegidos se mantienen en mayor precisión (hasta BF16) mientras el resto se comprime para alcanzar un presupuesto de almacenamiento determinado. La clase del pack es MXFP8, con una base de precisión AXQ de 16p0bpw y un BPW medido de 8,3813 en el modelo principal.

La cabeza de predicción multi-token (MTP) y la torre de visión se conservan en BF16, ya sea dentro del checkpoint o en sidecars vinculados (`mtp.safetensors`, `vision.safetensors`). El autor no publica datos sobre el corpus de entrenamiento del modelo base (número de tokens, composición, uso de RLHF/DPO), por lo que esa información debe consultarse en la model card de Qwen/Qwen3.8-27B. Tampoco se documentan innovaciones de decodificación más allá de la propia MTP; el pack no incluye un `model-manifest.json` nativo validado para AX Engine, de modo que la ejecución nativa en AX Engine no está establecida.

## Capacidades

- Generación de texto conversacional y de propósito general, con pipeline declarado `text-generation`.
- Razonamiento y respuesta multi-turno, apoyados en una ventana de contexto configurada de 262.144 tokens.
- Procesamiento de imágenes mediante la torre de visión preservada en BF16 (siempre que el runtime cargue el sidecar correspondiente).
- Predicción multi-token (MTP) para acelerar la decodificación, disponible solo en runtimes que carguen `mtp.safetensors` (oMLX 0.6.3rc2 o superior, MTPLX); MLX-LM estándar no lo carga.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; depende del modelo base y del prompt.
- Modo thinking: no documentado en la información disponible.
- Audio: no soportado (campo `Audio present: False`).

## Casos de uso

- Asistente conversacional local en Mac: ejecución con MLX-LM sobre Apple Silicon para conversaciones multi-turno con contexto largo, aprovechando los 262.144 tokens configurados para mantener historiales extensos sin truncar.
- Análisis de documentos largos: resumen y extracción de información sobre contratos, informes o código fuente que superen decenas de miles de tokens, gracias a la ventana de contexto y a la reducción de memoria del pack de 8,38 BPW.
- Prototipado de aplicaciones con visión: descripción de imágenes, extracción de texto de capturas o preguntas sobre diagramas, siempre que se use un runtime que cargue el sidecar de visión; útil para demos en portátiles Apple sin GPU dedicada.
- Evaluación de cuantización en investigación: el pack sirve como referencia para medir la degradación de calidad de AXQ frente al modelo BF16 original en tareas propias, dado que el autor no publica métricas de calidad.
- Generación de código asistida en local: integración en editores o scripts de MLX-LM para autocompletado y explicación de fragmentos, con la ventaja de no enviar código a servicios externos.
- Aceleración de inferencia con MTP: despliegue en oMLX o MTPLX para aprovechar la cabeza de predicción multi-token y reducir la latencia de decodificación en tareas de generación larga.
- Base para pipelines de agentes experimentales: uso del modelo como motor de razonamiento en flujos multi-paso ejecutados íntegramente en hardware local, con la cautela de validar tool calling por cuenta propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el pack no publica evidencia medida de calidad, contexto largo, velocidad de kernels ni velocidad de MTP, y que la etiqueta AXQ no debe interpretarse como una afirmación de rendimiento.

## Requisitos de hardware

- VRAM/memoria: al ser un pack MLX para Apple Silicon, el requisito es memoria unificada. Los pesos ocupan 29,51 GB, por lo que se necesita un Mac con al menos 32 GB de memoria unificada para cargar el modelo; 48 GB o 64 GB dan margen para contexto largo y sidecars.
- GPU recomendadas: chips Apple M-series (M1/M2/M3/M4, preferiblemente variantes Pro, Max o Ultra). No está diseñado para GPUs NVIDIA; no se incluyen pesos PyTorch ni GGUF.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos con 32 GB o más de memoria unificada; no aplica a GPUs de consumo NVIDIA con este formato.
- Opciones de despliegue: MLX-LM para inferencia de texto estándar; oMLX 0.6.3rc2 o superior y MTPLX para cargar los sidecars de MTP y visión. AX Engine no está validado para este pack.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad ni de aceleración por MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Qwen3.8-27B-MLX-AXQ-MXFP8-MTP | 27,36B | 262.144 | Safetensors MLX, MLX-LM / oMLX | Apache 2.0 | 8,38 BPW medidos; visión y MTP; evidencia de desarrollo |
| AX-Qwen3.8-27B-MLX-AXQ-6bit-MTP (mismo autor) | 27,36B | 262.144 | Safetensors MLX | Apache 2.0 | Mayor precisión media cerca del presupuesto de 6 BPW; consultar BPW exacto |
| AX-Qwen3.8-27B-MLX-AXQ-4bit-MTP (mismo autor) | 27,36B | 262.144 | Safetensors MLX | Apache 2.0 | Menor almacenamiento; consultar BPW exacto |
| Qwen/Qwen3.8-27B (modelo base) | 27,36B | 262.144 | Pesos originales BF16 | Apache 2.0 | Referencia de calidad sin cuantizar; requiere mucha más memoria |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este pack con el de los modelos anteriores.

## Limitaciones y advertencias

- El autor califica el pack como evidencia de desarrollo, no como release certificado; no hay métricas publicadas de calidad, contexto largo, velocidad ni exactitud de MTP.
- Está anunciada una reconstrucción del pack con el toolkit AXQuant mejorado; los archivos actuales pueden cambiar, por lo que conviene fijar un commit en despliegues reproducibles.
- Solo funciona en el ecosistema MLX/Apple Silicon; no hay pesos GGUF ni PyTorch, lo que excluye su uso directo en vLLM, TGI o llama.cpp.
- MLX-LM estándar puede ignorar los metadatos de AXQuant y los sidecars opcionales, de modo que la aceleración MTP y la calidad visión-lenguaje no están garantizadas con el comando básico.
- No se incluye un `model-manifest.json` nativo validado, por lo que la ejecución en AX Engine no está establecida.
- La cuantización de precisión mixta puede introducir degradación de calidad respecto al modelo BF16; debe evaluarse en las tareas propias antes de usarlo en producción.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en este pack.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento multilingüe con pruebas propias.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y verificarse las condiciones del modelo base.
- El límite práctico de contexto depende de la memoria unificada disponible, no solo del valor configurado de 262.144 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3.8-27B-MLX-AXQ-MXFP8-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Qwen3.8-27B-MLX-AXQ-4bit-MTP
- Hermano 6bit: https://huggingface.co/AutomatosX/AX-Qwen3.8-27B-MLX-AXQ-6bit-MTP
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Índice completo del catálogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
- Auditoría de formato en tiempo de ejecución: `runtime_audit.json` (incluido en el repositorio)
