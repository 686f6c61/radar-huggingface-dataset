# empero-ai/Quark-150M-1M-RL

## Resumen

Quark-150M-1M-RL es un modelo de lenguaje conversacional de aproximadamente 165 millones de parámetros (140 millones sin contar los embeddings) desarrollado por empero-ai. Se trata del checkpoint Quark-150M-1M-SFT tras un proceso de aprendizaje por refuerzo con GRPO, orientado a reforzar habilidades verificables como el seguimiento de instrucciones, las matemáticas, el código y el uso de herramientas, manteniendo el estilo del modelo SFT. Su rasgo más distintivo es una ventana de contexto de 1.048.576 tokens, inusualmente grande para su tamaño.

El modelo emplea una arquitectura transformer decoder-only híbrida de 16 capas que combina 12 capas con atención de ventana deslizante sobre los últimos 256 tokens y 4 capas con atención causal completa (grouped-query attention). Esta combinación mantiene un estado de inferencia pequeño: solo las 4 capas globales conservan una caché key/value completa, mientras que las locales retienen 255 tokens de claves/valores y un estado de convolución de 3 tokens. Incluye además un monólogo privado de razonamiento y soporte de llamada a herramientas.

Es relevante ahora como artefacto de investigación sobre modelos de lenguaje pequeños: explora dinámicas de entrenamiento, contexto largo y aprendizaje por refuerzo partiendo de un modelo base de 150M. El autor advierte explícitamente que el entrenamiento continúa y que se trata de un snapshot, no de una versión final, y que no ha sido evaluado para uso en producción. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only híbrido (12 capas de atención local con ventana deslizante + 4 capas de atención global GQA) |
| Parametros totales | 165.254.528 (140,0M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only híbrido de 16 capas, anchura 768, 12 cabezas de atención (tamaño de cabeza 64) y embeddings de entrada/salida atados. Las 12 capas locales aplican atención de ventana deslizante sobre los últimos 256 tokens con RoPE, QK-norm y un attention sink aprendido por cabeza; en paralelo corre una convolución causal corta de doble compuerta (kernel 4) y ambas se mezclan por canal. Las 4 capas globales (una cada cuatro) usan atención causal completa con grouped-query attention (12 cabezas de consulta, 4 de clave/valor) con RoPE y QK-norm. Cada atención posterior a la primera mezcla sus valores con los de la primera capa mediante una compuerta por token y por cabeza (gated value residuals). El flujo residual usa actualizaciones escaladas por profundidad con RMSNorm antes y después de cada subcapa (sandwich norm) y se mantiene en float32 incluso con pesos en bfloat16. El MLP es de tipo gated con compuerta squared-ReLU y tamaño oculto 2048. El tokenizador es BPE a nivel de byte con 32.768 tokens (tabla de embeddings rellenada a 32.896) y cada etiqueta de chat es un único token.

El entrenamiento parte de Quark-150M-1M-SFT y aplica GRPO con ventajas relativas al grupo, muestras on-policy a temperatura 1 y una pequeña penalización KL hacia el modelo SFT para preservar su estilo. Hasta la fecha del checkpoint se han ejecutado 924 pasos, con prompts y sesiones de herramientas de hasta 1M tokens de contexto. Las recompensas son mayoritariamente comprobaciones programáticas (respuestas exactas, reglas de instrucción y formato, tests unitarios y comprobaciones de ficheros en sandboxes), complementadas con jueces LLM para calidad de chat, escritura creativa y respuestas de investigación web. Las tareas cubren seguimiento de instrucciones y formato, matemáticas y puzles de razonamiento, código y pequeñas tareas de software en sandboxes reales, uso de herramientas y tareas de terminal (en el formato propio de Quark y en formatos de harnesses de agentes de código habituales), investigación web, recuperación en contexto largo, preguntas trampa, identidad y valores, y escritura creativa. La dificultad de las tareas se adaptó al modelo a medida que mejoraba. El modelo base acumula aproximadamente 507B tokens de preentrenamiento y 116B de SFT antes del RL.

## Capacidades

- Generación de texto conversacional en formato de chat, con respuestas multi-turno.
- Monólogo privado de razonamiento (etiquetas de pensamiento delimitadas por `[MONOLOGUE]`): el modelo decide cuándo pensar o se le puede forzar con `enable_thinking=True`.
- Llamada a herramientas (tool calling) en el formato propio de Quark y en formatos de harnesses de agentes de código habituales.
- Tareas de terminal y uso de herramientas en entornos tipo agente.
- Razonamiento matemático y resolución de puzles.
- Generación de código y pequeñas tareas de software verificables mediante tests.
- Recuperación de información en contexto largo (hasta 1M tokens).
- Seguimiento de instrucciones y cumplimiento de reglas de formato.
- Investigación web (respuestas apoyadas en búsqueda).
- Escritura creativa.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación sobre modelos de lenguaje pequeños: el checkpoint permite estudiar dinámicas de RL con GRPO sobre un modelo de 150M, comparando el SFT con el RL en las mismas tareas y midiendo la evolución de la precisión y del formato de las respuestas.
- Procesamiento de documentos muy largos: con 1.048.576 tokens de contexto, puede resumir, extraer información o responder preguntas sobre libros completos, expedientes o bases de código extensas en una sola pasada, algo inviable para modelos de su tamaño con ventanas convencionales.
- Experimentos de recuperación en contexto largo: útil para evaluar técnicas de needle-in-a-haystack y de atención sobre documentos masivos con un modelo de bajo coste computacional.
- Agentes de código ligeros en sandbox: su soporte de tool calling y de tareas de terminal permite integrarlo en harnesses de agentes para tareas de edición de ficheros y ejecución de tests en entornos aislados, con la ventaja de un estado de inferencia reducido.
- Prototipado de asistentes conversacionales: sirve para validar pipelines de chat, formato de mensajes y flujos de razonamiento antes de escalar a modelos mayores, gracias a su bajo requisito de memoria.
- Evaluación de formatos de herramientas: al soportar tanto su formato propio como formatos de harnesses comunes, permite comparar la robustez de distintos esquemas de function calling en un modelo pequeño.
- Docencia y experimentación con RL: su licencia Apache 2.0 y su tamaño permiten reproducir y modificar el pipeline de GRPO en hardware modesto.

## Benchmarks y rendimiento

Resultados medidos por el autor con lm-evaluation-harness 0.4.13, transformers 5.23, pesos en float32 y decodificación greedy, sobre la suite interna de tareas (20 áreas, cuatro muestras por tarea a temperatura 1), del modelo SFT (paso 0) a este checkpoint (paso 924):

| Metrica | Quark-150M-1M-SFT (paso 0) | Quark-150M-1M-RL (paso 924) |
|---|---|---|
| Respuestas correctas | 9,4% | 40,2% |
| Respuestas bien formadas | 87,4% | 94,2% |
| Respuestas truncadas por límite de longitud | 9,3% | 4,6% |

La model card anuncia una comparativa con SmolLM2-135M-Instruct, gemma-3-270m-it y LFM2.5-230M en benchmarks retenidos, pero los datos de esa tabla no están disponibles en la información proporcionada. No se han publicado en la información disponible resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en float32, el modelo ocupa aproximadamente 0,66 GB; en bfloat16, alrededor de 0,33 GB. A ello hay que sumar la caché key/value, que solo crece en las 4 capas globales, y el estado de las capas locales (255 tokens de claves/valores más 3 tokens de convolución), lo que mantiene el coste de memoria muy contenido incluso con contextos largos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente por memoria; para contextos de 1M tokens conviene una GPU con suficiente VRAM para la caché de las capas globales (A100, H100 o RTX 4090 con 24 GB).
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con al menos 4-8 GB de VRAM para contextos moderados.
- Opciones de despliegue: transformers (librería declarada, con código personalizado `custom_code`); no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI. Dado que el modelo requiere código personalizado para su arquitectura híbrida, la compatibilidad con esos motores no está garantizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Quark-150M-1M-RL | 165,3M | 1.048.576 | Apache 2.0 | en | Híbrido local/global, monólogo privado y tool calling; snapshot de RL en curso |
| Quark-150M-1M-SFT | 165,3M | 1.048.576 | Apache 2.0 | en | Modelo base de este checkpoint, sin RL |
| SmolLM2-135M-Instruct | 135M | no disponible en la información | Apache 2.0 | en | Alternativa de tamaño similar; resultados comparativos no disponibles |
| gemma-3-270m-it | 270M | no disponible en la información | Gemma (términos propios) | multilingüe | Alternativa algo mayor; resultados comparativos no disponibles |
| LFM2.5-230M | 230M | no disponible en la información | no disponible en la información | no disponible en la información | Alternativa de tamaño similar; resultados comparativos no disponibles |

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no es un producto y que no ha sido evaluado para uso en producción.
- Entrenamiento en curso: es un snapshot de una ejecución de RL; se publicarán checkpoints nuevos y los resultados pueden variar entre revisiones. Conviene fijar una revisión para reproducibilidad.
- Seguridad no evaluada: aunque se entrenó con conversaciones de valores y seguridad, su seguridad no ha sido evaluada y puede producir texto sesgado o dañino.
- Errores factuales y de razonamiento: como cualquier modelo pequeño, comete errores y puede alucinar; no debe usarse para decisiones que afecten a personas.
- Idioma: solo se declara inglés; el rendimiento en castellano no está garantizado ni documentado.
- Contexto: aunque la ventana es de 1M tokens, no se documenta la degradación del rendimiento en longitudes extremas más allá de las tareas internas de recuperación.
- Licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja el despliegue sin evaluación y salvaguardas propias.
- Compatibilidad: requiere código personalizado (`custom_code`), lo que puede limitar el soporte en motores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/Quark-150M-1M-RL
- Modelo base SFT: https://huggingface.co/empero-ai/Quark-150M-1M-SFT
- SmolLM2-135M-Instruct (comparativa): https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- gemma-3-270m-it (comparativa): https://huggingface.co/google/gemma-3-270m-it
