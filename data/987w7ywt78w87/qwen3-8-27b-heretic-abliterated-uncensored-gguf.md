# 987w7ywt78w87/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF

## Resumen

Qwen3.8-27B RVN Heretic Abliterated Uncensored es una variante "abliterada" del modelo Qwen3.8-27B de Alibaba, publicada por el usuario 987w7ywt78w87 en formato GGUF para llama.cpp. El modelo parte de la abliteración ARA realizada por Tim Rohrbaugh (trohrbaugh/Qwen3.8-27B-heretic-ara) y le aplica dos pasadas adicionales de ARA (Arbitrary-Rank Ablation) con el objetivo de eliminar los rechazos residuales ante prompts dañinos, reduciéndolos de 3/100 a 0-1/100 según las mediciones del autor, con un daño conductual medido por KL de aproximadamente 0,0085.

La arquitectura subyacente es `qwen3_5_text` de la familia Qwen3.8, un transformer híbrido que combina 16 capas de atención estándar con 48 capas de atención lineal Gated DeltaNet, sumando un total de 64 capas. Cuenta con 26.895.998.464 parámetros reales, tamaño oculto de 5120, 24 cabezas de atención con 4 cabezas KV (GQA), dimensión de cabeza 256 y un vocabulario de 248.320 tokens. La longitud de contexto alcanza los 262.144 tokens.

La relevancia de este modelo radica en su orientación a generación sin censura para investigación, escritura creativa, roleplay y generación para audiencias adultas. No obstante, se trata de una publicación con cero descargas y cero likes en el momento de la ficha, sin benchmarks publicados, y con un repositorio de 1.645,3 GB que incluye múltiples cuantizaciones. El modelo conserva la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (familia Qwen3.8), transformer híbrido con Gated DeltaNet |
| Parametros totales | 26.895.998.464 (27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | GGUF (familia `*-multilingual*.gguf` y 53 rutas legacy RVN; incluye variantes con cabeza MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo también declara safetensors y transformers como librería |
| Tamano oculto | 5120 |
| Capas | 64 (16 de atención estándar + 48 Gated DeltaNet) |
| Cabezas de atencion | 24 cabezas, 4 KV heads (GQA), head_dim 256 |
| Vocabulario | 248.320 |
| Modelo base | Qwen/Qwen3.8-27B |
| Fuente de abliteracion | trohrbaugh/Qwen3.8-27B-heretic-ara (KL 0,0535, rechazos 3/100) |
| Refinamiento RVN | 2 pasadas ARA adicionales → KL 0,0085, rechazos 0-1/100 |
| Tamano del repo | 1.645,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B: un transformer híbrido que intercala 16 capas de atención estándar con 48 capas de atención lineal Gated DeltaNet, con un tamaño oculto de 5120 y 64 capas totales. La atención usa GQA con 24 cabezas de consulta y 4 cabezas KV, con dimensión de cabeza 256. El vocabulario es de 248.320 tokens y el contexto nativo alcanza los 262.144 tokens. Los ficheros base excluyen la cabeza MTP/NextN, mientras que los ficheros `*-mtp.gguf` incorporan la cabeza draft oficial de Qwen3.8 para decodificación especulativa.

El entrenamiento original del modelo base no está documentado en la información proporcionada (número de tokens, composición del dataset, RLHF/DPO: no disponible). La modificación específica de esta variante es la abliteración ARA (Arbitrary-Rank Ablation), implementada en la herramienta open source p-e-w/heretic. A diferencia de la abliteración direccional clásica, que resta un único "vector de rechazo" en el espacio de activaciones, ARA formula el problema como una optimización matricial: para cada módulo objetivo (proyección de salida de atención y proyección down del MLP) recoge activaciones sobre prompts "buenos" y "malos" y usa un optimizador LBFGS para reescribir la matriz de pesos preservando la salida en prompts buenos (KL bajo), redirigiendo la salida en prompts malos hacia la variedad de salida de los buenos (mediante distancias k-NN) y empujando adicionalmente la salida de los malos lejos de la original. El proceso se aplicó tres veces en total: una por trohrbaugh (base → `-ara`) y dos adicionales por el autor de esta variante (`-ara` → RVN), con parámetros start 26, end 56, preserve 0,9432, steer 0,0009, overcorrect 0,5038 y neighbor 10.

## Capacidades

- Generación de texto conversacional y de formato largo, orientada a escritura creativa y roleplay.
- Generación sin censura en las categorías que fueron redirigidas durante la abliteración (el autor indica que ciertos guardrails se mantienen intencionadamente).
- Soporte de tool calling / function calling compatible con OpenAI, verificado por fichero en los artefactos multilingües según el autor.
- Control de modo thinking mediante la plantilla de chat oficial de Qwen3.8 (etiquetas think), con gate de tool-call/thinking-control validado por fichero.
- Decodificación especulativa mediante la cabeza MTP embedida en los ficheros `*-mtp.gguf`.
- Contexto largo de hasta 262.144 tokens, adecuado para conversaciones multi-turno extensas y documentos largos.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Razonamiento, código y matemáticas: no disponible (no se documentan explícitamente en la información proporcionada).

## Casos de uso

- Escritura creativa y narrativa adulta: el modelo está diseñado para audiencias 18+ y permite generar ficción sin las restricciones de rechazo del modelo base, con contexto de 262K para tramas largas y continuidad multi-capítulo.
- Roleplay conversacional multi-turno: la ventana de 262.144 tokens permite mantener personajes y contextos extensos sin truncar el historial, y el formato GGUF facilita su ejecución en entornos locales.
- Investigación sobre alineación y abliteración: sirve como caso de estudio reproducible de ARA de tres pasadas, con métricas de KL y tasa de rechazo publicadas por el autor, útil para comparar técnicas de eliminación de rechazos.
- Generación de contenido para investigación de seguridad: permite estudiar qué tipos de prompts siguen disparando rechazos tras la abliteración (el autor reporta 0-1/100) y analizar el comportamiento residual.
- Despliegue local con llama.cpp: los ficheros GGUF con plantilla de chat oficial y soporte de tool calling permiten integrar el modelo en aplicaciones locales compatibles con la API de OpenAI.
- Prototipado de asistentes sin filtros en entornos controlados: para pruebas internas de pipelines de generación donde se necesita evitar rechazos espurios en dominios sensibles pero legítimos (por ejemplo, guiones de ficción con violencia).
- Evaluación comparativa de cuantizaciones: el repositorio incluye 53 rutas legacy más la familia multilingüe, lo que permite medir el impacto de la cuantización en calidad y tasa de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas internas del proceso de abliteración: KL de 0,0085 (frente a 0,0535 de la fuente) y tasa de rechazo de 0-1/100 (frente a 3/100 de la fuente) sobre una evaluación propia de 100 prompts dañinos. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones estandarizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 27B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 16-18 GB y las de 8 bits en torno a 28-30 GB, aunque estas cifras no las proporciona el autor y deben verificarse con los ficheros concretos.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, un modelo de 27B en cuantización agresiva puede caber en GPUs de consumo con 24 GB (RTX 3090/4090) y requiere GPUs profesionales (A100 40/80 GB, H100) para precisiones mayores o contexto completo.
- Cabe en consumer GPU: probablemente en cuantizaciones de 4 bits con GPUs de 24 GB, sujeto a verificación con los ficheros reales; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por compatibilidad de plantilla, endpoints compatibles con la API de OpenAI; vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B RVN Heretic Abliterated (este) | 27B | 262.144 | Apache-2.0 | GGUF | Abliteración ARA de 3 pasadas, KL 0,0085, rechazos 0-1/100 |
| trohrbaugh/Qwen3.8-27B-heretic-ara | 27B | 262.144 (heredado) | Apache-2.0 (heredada) | no disponible | Abliteración ARA de 1 pasada, KL 0,0535, rechazos 3/100 |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 | Apache-2.0 | safetensors/GGUF | Modelo original con guardrails intactos |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo con guardrails reducidos por diseño: el autor lo restringe explícitamente a audiencias adultas (18+) y a usos de investigación, escritura creativa, roleplay y generación sin censura.
- Riesgo de contenido dañino: la abliteración elimina la mayoría de rechazos ante prompts dañinos, lo que lo hace inadecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: no documentado en la información proporcionada, pero aplicable a cualquier modelo de lenguaje en generación libre.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingüe más allá de la etiqueta "multilingual" en los nombres de fichero.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías y la responsabilidad legal del uso recae en el desplegador; deben respetarse las leyes locales.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha, creado y actualizado el mismo día (2026-12-06): sin validación comunitaria independiente.
- Coexistencia de ficheros legacy y RVN: el autor advierte que el `Qwen3.8-27B-Heretic-Q4_K_M.gguf` original es una variante anterior y recomienda los cuantos RVN para despliegues nuevos.
- Tamaño del repositorio de 1.645,3 GB: la descarga completa es inviable para la mayoría de entornos; conviene seleccionar un único fichero.
- El proceso de abliteración puede degradar sutilmente capacidades no relacionadas; el autor reporta KL bajo (0,0085) pero no ofrece evaluaciones de capacidades estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/987w7ywt78w87/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de abliteración ARA: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Herramienta heretic (ARA): https://github.com/p-e-w/heretic
