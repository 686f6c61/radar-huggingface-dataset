# AutomatosX/AX-Clef-27B-MLX-AXQ-MXFP8

## Resumen

AX-Clef-27B-MLX-AXQ-MXFP8 es un checkpoint cuantizado en precisión mixta para Apple Silicon, derivado del modelo multimodal Cloudflare/clef (arquitectura Qwen3_5ForConditionalGeneration, densa, con torre de visión). Lo publica AutomatosX dentro de su familia de paquetes AXQuant (AXQ), una herramienta propia de cuantización que asigna precisiones distintas por tensor (afín de 8 bits y bf16) para ajustarse a un presupuesto de almacenamiento concreto. En este caso el presupuesto nominal es MXFP8, con un BPW medido de 8,7415 sobre el modelo principal y un tamaño de pesos de 29,89 GB.

El modelo resuelve un problema muy específico: permitir ejecutar un modelo denso de 27.356 millones de parámetros con una ventana configurada de 262.144 tokens en hardware Apple Silicon mediante MLX-LM, sin recurrir a pesos PyTorch ni GGUF. La ruta de lenguaje se cuantiza a 8 bits mientras la torre de visión se preserva en BF16 como sidecar (333 tensores, 460,73 M de parámetros, 0,92 GB). No hay sidecar MTP.

Es relevante ahora porque los paquetes AXQ de AutomatosX están en fase de reconstrucción: el propio autor advierte que este pack es evidencia de desarrollo y no un certificado de calidad, y que será reemplazado por una nueva revisión con el toolkit mejorado. Para quien evalúe el modelo, esto significa que los datos de integridad del artefacto son fiables, pero no existen métricas publicadas de retención de calidad, contexto largo ni velocidad de kernels.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso, ruta de texto optimizada, torre de visión) |
| Parámetros totales | 27.356.723.952 (27,36 B lógicos) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; límite práctico sujeto a memoria unificada |
| Tipos de cuantización | Precisión mixta AXQ: 8 bits afín (93,66 % de parámetros, 25,62 B) y bf16 (6,34 %, 1,73 B); tamaños de grupo 32; visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (no contiene PyTorch ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef emplea la arquitectura Qwen3_5ForConditionalGeneration en variante densa, con una ruta de texto y una torre de visión separada. AutomatosX no entrena ni afina el modelo: parte de la revisión `0b331204bb13fbd2ca93a64df1956f5b55478ce5` en BF16 y aplica su cuantizador AXQuant 2.1.0 con ámbito de optimización limitado a la ruta de texto. La asignación de precisión se basa en priors de arquitectura, sin calibración con datos, y se registraron 497 de 497 conversiones de módulos sin fallbacks.

La distribución resultante mantiene 25,62 B de parámetros en 8 bits afín y 1,73 B en bf16 como tensores protegidos, lo que da un BPW medido de 8,7415 frente a un BPW planificado ajustado por almacenamiento de 9,4439. La torre de visión queda íntegramente en BF16 como sidecar. No se incluye sidecar MTP (MTP present: False) ni manifiesto nativo validado para AX Engine, por lo que la aceleración MTP y la ejecución nativa en AX Engine no están establecidas. No hay información sobre volumen de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno sobre la ruta de lenguaje cuantizada.
- Procesamiento de visión: la torre visual se conserva en BF16, aunque la calidad visión-lenguaje no ha sido evaluada ni reclamada por el autor.
- Ventana de contexto configurada de 262.144 tokens, sujeta a la memoria unificada disponible en el equipo.
- Inferencia estándar de texto y backbone mediante MLX-LM.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio o decodificación especulativa: no disponible (audio presente: False; MTP no incluido).

## Casos de uso

- Prototipado local en Mac con MLX: cargar el checkpoint con `mlx_lm.generate` o la API de MLX-LM para validar prompts y flujos conversacionales en un equipo Apple Silicon antes de invertir en infraestructura GPU, aprovechando que el pack está pensado exactamente para ese runtime.
- Evaluación de cuantización en precisión mixta: comparar la salida de este pack MXFP8 (8,7415 BPW medidos) con los hermanos 4bit y 6bit del mismo modelo base para medir la degradación real en tareas propias, dado que el autor no publica curvas de retención de calidad.
- Procesamiento de documentos largos: con 262.144 tokens de contexto configurados, se puede ingerir un corpus extenso (contratos, informes, código de un repositorio) en una sola pasada, siempre que la memoria unificada del equipo lo permita.
- Experimentación multimodal controlada: usar el sidecar de visión en BF16 para probar descripciones de imágenes o extracción de información visual, asumiendo que la calidad visión-lenguaje no está certificada y requiere validación propia.
- Investigación sobre formatos de pesos MLX: servir como artefacto de referencia para estudiar cómo AXQuant distribuye precisiones por tensor (grupos de 32, mezcla de 8 bits y bf16) y cómo lo interpreta MLX-LM.
- Reproducibilidad de despliegues: fijar un commit del repositorio y usar el paquete como evidencia de conversión en pipelines internos de validación de cuantizaciones, dado que el autor mantiene registros de integridad del artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no publica evidencia de calidad frente a BF16 o líneas base uniformes, ni de contexto largo, velocidad de kernels o velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmación de benchmark.

## Requisitos de hardware

- VRAM equivalente: al ser MLX sobre memoria unificada, se requiere al menos el tamaño del checkpoint en disco y en memoria, aproximadamente 29,91 GB de descarga completa y 29,89 GB de pesos safetensors.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; no aplica a A100, H100 ni RTX 4090 porque el formato es MLX y no hay pesos PyTorch ni GGUF.
- Cabe en GPU de consumo: solo en equipos Apple con memoria unificada de 32 GB o superior; con 32 GB el margen es muy ajustado y el contexto práctico quedará muy por debajo de los 262.144 tokens configurados.
- Opciones de despliegue: MLX-LM (ruta validada para texto y backbone). AX Engine no está establecido porque no se incluye manifiesto nativo validado. vLLM, llama.cpp, Ollama y TGI no son compatibles con estos pesos.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad de kernels ni de MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Clef-27B-MLX-AXQ-MXFP8 | 27,36 B densos | 262.144 configurados | Safetensors MLX, 8,7415 BPW | Apache 2.0 | Evidencia de desarrollo; sin benchmarks publicados |
| AX-Clef-27B-MLX-AXQ-6bit | 27,36 B (base) | 262.144 configurados (base) | Safetensors MLX | Apache 2.0 | Mayor precisión media cerca del presupuesto de 6 BPW; BPW exacto a consultar |
| AX-Clef-27B-MLX-AXQ-4bit | 27,36 B (base) | 262.144 configurados (base) | Safetensors MLX | Apache 2.0 | Menor almacenamiento; el suelo de protección puede elevar el BPW real |
| Cloudflare/clef (BF16) | 27,36 B (base) | 262.144 configurados (base) | Safetensors BF16 | Apache 2.0 | Modelo de referencia sin cuantizar; calidad no comparada en esta ficha |

## Limitaciones y advertencias

- El autor califica el paquete como evidencia de desarrollo, no como certificado de calidad; será reconstruido y reemplazado por una nueva revisión, por lo que conviene fijar un commit.
- No hay métricas publicadas de retención de calidad frente a BF16 ni frente a cuantizaciones uniformes; cualquier afirmación de degradación o de equivalencia carece de respaldo en la información disponible.
- La calidad visión-lenguaje no ha sido evaluada ni reclamada, pese a incluir la torre de visión en BF16.
- No se incluye sidecar MTP ni manifiesto nativo de AX Engine, de modo que no hay aceleración MTP ni ejecución nativa validada.
- MLX-LM puede ignorar metadatos de runtime de AXQuant y sidecars opcionales, así que la inferencia estándar no demuestra calidad multimodal ni aceleración.
- La cuantización se planificó con priors de arquitectura y sin calibración, lo que puede producir un reparto de precisión subóptimo en tensores sensibles.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe sin evaluación propia.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información proporcionada; deben evaluarse antes de uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero el estado de desarrollo del pack traslada al usuario la responsabilidad de validar calidad y comportamiento.
- El contexto práctico está limitado por la memoria unificada del equipo, no por el valor configurado de 262.144 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Clef-27B-MLX-AXQ-MXFP8
- Modelo base Cloudflare/clef (revisión fijada): https://huggingface.co/Cloudflare/clef/tree/0b331204bb13fbd2ca93a64df1956f5b55478ce5
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Clef-27B-MLX-AXQ-4bit
- Hermano 6bit: https://huggingface.co/AutomatosX/AX-Clef-27B-MLX-AXQ-6bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Índice completo del catálogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
