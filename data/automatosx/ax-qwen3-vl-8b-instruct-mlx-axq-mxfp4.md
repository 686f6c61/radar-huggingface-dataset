# AutomatosX/AX-Qwen3-VL-8B-Instruct-MLX-AXQ-MXFP4

## Resumen

AX-Qwen3-VL-8B-Instruct-MLX-AXQ-MXFP4 es una cuantización mixta de Qwen3-VL-8B-Instruct realizada por AutomatosX mediante su toolkit AXQuant (AXQ) versión 1.9.0, orientada específicamente a Apple Silicon y al runtime MLX. El modelo base, desarrollado por Alibaba Qwen, es un transformer denso multimodal de tipo `Qwen3VLForConditionalGeneration` con 8.770 millones de parámetros lógicos, capaz de procesar texto e imagen (pipeline image-text-to-text) con una ventana de contexto configurada de 262.144 tokens.

El interés de este checkpoint reside en su estrategia de cuantización selectiva: el camino de lenguaje se comprime a una media medida de 6,1588 bits por peso (BPW), mientras que la torre de visión se preserva íntegramente en BF16 dentro de los shards principales. El resultado es un artefacto de 6,75 GB en safetensors MLX que reduce sustancialmente el espacio frente al modelo BF16 original, manteniendo la precisión de la parte visual, que es la más sensible a la cuantización agresiva.

Es importante señalar que el propio autor etiqueta el paquete como "evidencia de desarrollo, no certificado de calidad": no se publican métricas de calidad, de contexto largo ni de velocidad de kernels, y existe un aviso de reconstrucción futura con un toolkit mejorado. Por tanto, debe evaluarse como un artefacto experimental para pruebas en hardware Apple, no como un release de producción certificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (`Qwen3VLForConditionalGeneration`), camino de texto optimizado |
| Parametros totales | 8.767.123.696 (8,77B lógicos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; límite práctico dependiente de la memoria unificada |
| Tipos de cuantizacion | Mixta AXQ: `4bit` (6,95B params, 79,23%), `8bit` (622,33M, 7,10%), `bf16` (1,20B, 13,68%); métodos `affine`, `bf16`, `mxfp4`; group sizes 32 y 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (no incluye PyTorch ni GGUF) |
| BPW medido (modelo principal) | 6,1588 |
| BPW medido (total) | 6,1588 |
| Tamano de pesos safetensors | 6,75 GB |
| Descarga completa aproximada | 6,77 GB |
| Runtime primario | MLX-VLM |
| Vision | Presente (torre preservada en BF16) |
| Audio | No presente |
| MTP | No presente |
| Cuantizador | AXQuant 1.9.0 |
| Revision del modelo base | `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b` |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer denso con arquitectura `Qwen3VLForConditionalGeneration`, que combina un decodificador de lenguaje con una torre visual para entrada image-text-to-text. AutomatosX no reentrena el modelo: parte de la revisión BF16 del repositorio oficial de Qwen y aplica una cuantización post-entrenamiento con su toolkit AXQuant 1.9.0. La innovación técnica del paquete no está en el entrenamiento sino en el esquema de cuantización mixta: se asignan precisiones distintas por tensor (4 bits para la mayoría de pesos del camino de texto, 8 bits para un subconjunto protegido y BF16 para 1,20B parámetros, incluyendo la totalidad de la torre de visión), con el objetivo de acercarse a un presupuesto de almacenamiento de tipo MXFP4 sin degradar las partes críticas.

El autor documenta una auditoría de formato de runtime (2026-10-06) que confirma que no se requirió corrección del contenedor de cuantización y que esta familia no contiene tensores n-gram. El artefacto registra MLX 0.32.1 y AX Engine 7.5.7, pero no incluye un `model-manifest.json` nativo validado, por lo que la ejecución mediante AX Engine no está establecida; el camino soportado es MLX-VLM. No se publican datos sobre composición del dataset de entrenamiento, número de tokens, ni fases de RLHF/DPO, ya que corresponden al modelo base y no se detallan en esta ficha.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens configurados.
- Comprensión de imágenes y respuesta image-text-to-text (descripción, razonamiento visual, VQA).
- Razonamiento multimodal: combina información visual y textual en una misma secuencia.
- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct: razonamiento, código y matemáticas (no cuantificadas en esta ficha por falta de datos del autor).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.
- Audio: no soportado.

## Casos de uso

- Descripción y análisis de imágenes en local sobre Mac: el modelo carga la torre visual en BF16 y permite generar descripciones o responder preguntas sobre imágenes mediante MLX-VLM, sin enviar datos a la nube, lo que resulta adecuado para flujos con requisitos de privacidad.
- Asistencia documental con capturas y diagramas: al combinar visión y un contexto configurado de 262.144 tokens, puede procesar documentos extensos con figuras intercaladas y resumir o extraer información de ellos en una sola sesión (sujeto a la memoria unificada disponible).
- Prototipado de aplicaciones multimodales en Apple Silicon: su formato MLX safetensors y su tamaño de 6,77 GB lo hacen manejable para desarrolladores que iteran rápidamente en MacBook o Mac Studio con el stack `mlx-vlm`.
- Evaluación de esquemas de cuantización mixta: sirve como banco de pruebas para comparar el impacto de AXQ frente a los siblings 4bit y 6bit del mismo autor en tareas de visión y lenguaje.
- Automatización de accesibilidad: generación de texto alternativo para imágenes en catálogos o repositorios locales, ejecutándose en hardware de consumo sin GPU dedicada.
- Investigación en eficiencia de inferencia: útil para medir consumo de memoria unificada y latencia de un modelo de 8,77B con visión en distintos Mac, dado que el autor no publica cifras de velocidad y el investigador debe medirlas por su cuenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el paquete no publica evidencia medida de calidad, contexto largo, velocidad de kernels ni velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmación de benchmark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos ~7 GB solo para pesos; en la práctica se recomienda un mínimo de 16 GB de memoria unificada para contexto moderado y 32 GB o más para aprovechar ventanas largas.
- Hardware objetivo: Apple Silicon (serie M). No es un formato para GPU NVIDIA ni CUDA.
- GPU recomendadas: no aplica; el runtime es MLX sobre chips Apple (M1/M2/M3/M4 y variantes Pro/Max/Ultra).
- ¿Cabe en GPU de consumo? No en el sentido CUDA; sí en Mac de consumo con memoria unificada suficiente (M-series con 16 GB o más).
- Despliegue: MLX-VLM es el runtime primario documentado. No hay soporte GGUF, por lo que llama.cpp y Ollama no aplican directamente; vLLM y TGI tampoco, al ser formatos MLX.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Qwen3-VL-8B-Instruct-MLX-AXQ-MXFP4 (este) | 8,77B | 262.144 | MLX safetensors, 6,1588 BPW | Apache 2.0 | Cuantización mixta AXQ, visión en BF16, evidencia de desarrollo |
| AX-Qwen3-VL-8B-Instruct-MLX-AXQ-4bit (sibling) | 8,77B | 262.144 | MLX safetensors | Apache 2.0 | Presupuesto de almacenamiento menor; BPW exacto a consultar en su repo |
| AX-Qwen3-VL-8B-Instruct-MLX-AXQ-6bit (sibling) | 8,77B | 262.144 | MLX safetensors | Apache 2.0 | Mayor precisión media cerca del presupuesto de 6 BPW |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8,77B | 262.144 | BF16 PyTorch/safetensors | Apache 2.0 | Modelo original sin cuantizar; mayor tamaño en disco y memoria |

## Limitaciones y advertencias

- El autor califica el paquete como "evidencia de desarrollo, no certificado de calidad": no hay métricas publicadas de calidad, contexto largo ni velocidad.
- Existe un aviso de reconstrucción (2026-11-25): el pack se reconstruirá con un toolkit AXQuant mejorado y se reemplazará como nueva revisión; conviene fijar un commit concreto en despliegues reproducibles.
- No incluye `model-manifest.json` nativo validado, por lo que la ejecución con AX Engine no está establecida; solo MLX-VLM está documentado.
- La cuantización mixta a 6,1588 BPW puede introducir degradaciones en el camino de texto no medidas por el autor; la torre visual en BF16 mitiga el riesgo en tareas visuales, pero no lo elimina.
- Riesgo de alucinación inherente al modelo base Qwen3-VL-8B-Instruct; no se documentan evaluaciones específicas de fidelidad tras la cuantización.
- Idiomas soportados no documentados en esta ficha; deben verificarse contra la model card del modelo base.
- Soporte de tool calling, agentes y modo thinking no documentado en la información disponible.
- El límite práctico de contexto depende de la memoria unificada del equipo; 262.144 tokens es el máximo configurado, no una garantía operativa.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto experimental conviene validar calidad en el dominio propio antes de producción.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a GGUF sin reconversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3-VL-8B-Instruct-MLX-AXQ-MXFP4
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/tree/0c351dd01ed87e9c1b53cbc748cba10e6187ff3b
- Sibling 4bit: https://huggingface.co/AutomatosX/AX-Qwen3-VL-8B-Instruct-MLX-AXQ-4bit
- Sibling 6bit: https://huggingface.co/AutomatosX/AX-Qwen3-VL-8B-Instruct-MLX-AXQ-6bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Índice completo del catálogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
- Auditoría de runtime (referenciada en la model card): `runtime_audit.json` dentro del repositorio
