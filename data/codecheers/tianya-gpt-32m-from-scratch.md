# codecheers/Tianya-GPT-32M-From-Scratch

## Resumen

Tianya-GPT-32M-From-Scratch es un modelo de lenguaje minúsculo entrenado desde cero por el desarrollador independiente codecheers, sin partir de ningún peso preentrenado ni de APIs de terceros. Se trata de un GPT de estilo nanoGPT escrito en unas 190 líneas de PyTorch puro, con 32,51 millones de parámetros, 8 capas, 8 cabezas de atención, dimensión de modelo de 512 y una FFN de tipo SwiGLU con dimensión intermedia de 1280. Incorpora RoPE para posiciones, RMSNorm y ataduras de pesos entre la embedding de entrada y la capa de salida.

El modelo está especializado en el dominio del foro chino Tianya (天涯), concretamente en hilos de discusión macroeconómica y social: vivienda, inflación, urbanismo, clases medias y crítica social. Para ello entrena un tokenizador BPE propio de 16.384 tokens sobre ese corpus, con soporte de ByteFallback y codificación sin pérdida de puntuación de ancho completo, que fusiona como tokens únicos términos como 房地产 (inmobiliario), 通货膨胀 (inflación) o 韭菜 (literalmente "cebollino", usado como argot para inversor minorista).

Su relevancia es fundamentalmente educativa y de experimentación: sirve como demostración práctica de la ley de escalado en miniatura, con un corpus de solo 4,13 millones de tokens y 10.000 pasos de preentrenamiento (pérdida de entrenamiento de 9,83 a 0,57). El autor reconoce explícitamente que el modelo imita el registro y el vocabulario del foro pero carece de conocimiento general del mundo y sufre sobreajuste en razonamiento abierto. Es un modelo de solo texto, solo chino y sin pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo nanoGPT (8 capas, 8 cabezas, d_model=512, SwiGLU de dimensión 1280, RoPE, RMSNorm, weight tying) |
| Parametros totales | 32,51 M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no se declara en la model card) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en punto flotante PyTorch; no hay versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch `.pt` (tianya_gpt_essence_32m.pt) más `model.py` con la definición de la arquitectura y `tianya_bpe_16k.json` para el tokenizador |
| Vocabulario | 16.384 tokens (BPE propio entrenado sobre el corpus Tianya) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clásico de la familia GPT, inspirado en nanoGPT de Karpathy, con 8 capas y 8 cabezas de atención. Usa RoPE (rotary position embeddings) en lugar de embeddings posicionales aprendidos, RMSNorm en lugar de LayerNorm y una FFN SwiGLU con dimensión intermedia de 1280. La matriz de embedding de tokens se comparte con la proyección de salida (weight tying). La inicialización parte de ruido gaussiano N(0, 0,02) y el modelo se define en un único archivo `model.py` de aproximadamente 190 líneas, lo que lo convierte en una referencia didáctica autocontenida.

El entrenamiento consta de dos fases: un preentrenamiento de 10.000 pasos sobre 4,13 millones de tokens de hilos largos del foro Tianya, seleccionados por "alta densidad cognitiva" (argumentación macro y social), con una pérdida de entrenamiento que baja de 9,83 a 0,57; y un ajuste fino ligero de pregunta-respuesta sobre pares reales del foro. No se menciona uso de RLHF, DPO ni datos sintéticos. El tokenizador BPE se entrena también desde cero sobre el mismo corpus, con ByteFallback para garantizar cobertura de cualquier cadena UTF-8. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en chino con el registro, el vocabulario y el tono característicos de los hilos macroeconómicos del foro Tianya.
- Continuación de texto y respuesta a preguntas cerradas del dominio (vivienda, inflación, urbanismo, crítica social), gracias al ajuste fino ligero sobre pares de pregunta-respuesta.
- Codificación robusta de texto chino con puntuación de ancho completo sin pérdida, gracias al tokenizador BPE propio con ByteFallback.
- Generación con parámetros de muestreo configurables (temperatura, top-k, top-p, penalización por repetición) y tokens especiales de rol (`<|user|>`, `<|assistant|>`, `<|endoftext|>`).
- Ejecución en CPU, Apple MPS y CUDA sin dependencias más allá de PyTorch, tokenizers y huggingface_hub.
- No dispone de tool calling, function calling, capacidades de agente, modo de razonamiento extendido, visión, audio ni soporte multilingüe más allá del chino.

## Casos de uso

- Experimentación educativa sobre entrenamiento desde cero: el modelo y su `model.py` de 190 líneas permiten reproducir el pipeline completo (tokenizador, preentrenamiento, ajuste fino) en una sola GPU de consumo, como material de aprendizaje de la ley de escalado.
- Generación de texto con estilo de foro para prototipos creativos: se puede usar para producir párrafos con la jerga y el registro del Tianya en demos, juegos de rol textual o bots temáticos, siempre con revisión humana.
- Pruebas de tokenización china especializada: el tokenizador de 16.384 tokens con fusión de términos macro permite evaluar el impacto de vocabularios de dominio en tareas de compresión y modelado de lenguaje.
- Benchmark de referencia para modelos minúsculos: sirve como línea base de 32,5 M de parámetros en experimentos comparativos de arquitecturas o currículos de entrenamiento sobre corpus pequeños.
- Filtrado y clasificación temática de textos del foro: la familiaridad con el vocabulario permite usarlo como extractor de representaciones o generador de ejemplos sintéticos para etiquetado de hilos macro.
- Docencia y talleres de IA: su tamaño (0,1 GB) y su ejecución en CPU o MPS lo hacen adecuado para demostraciones en aula sin infraestructura GPU.
- Prototipado rápido de chatbots de nicho: con el ajuste fino de pregunta-respuesta incluido, se puede desplegar un bot de preguntas frecuentes sobre vivienda y economía doméstica en un servidor modesto, aceptando sus limitaciones de conocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la curva de pérdida de entrenamiento (de 9,83 a 0,57 en 10.000 pasos) y advierte de un aumento de la pérdida de validación que evidencia sobreajuste; no hay cifras de MMLU, HumanEval, GSM8K ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en punto flotante de 32 bits (32,5 M de parámetros más el vocabulario de 16.384 tokens), y del orden de 130-200 MB si se convirtiera a fp16 o int8, aunque no se distribuyen versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona en RTX 3060, RTX 4090, A100, H100 y también en CPU y Apple MPS.
- Cabe holgadamente en cualquier GPU de consumo, incluidos iGPU y portátiles modestos.
- Opciones de despliegue: el propio script de PyTorch de la model card; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que no se ofrecen pesos en GGUF ni un formato estándar de transformers.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera una latencia de milisegundos por token en GPU moderna, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tianya-GPT-32M-From-Scratch | 32,5 M | No disponible | Chino | MIT | Pesos `.pt` en Hugging Face |
| nanoGPT (Karpathy) | Configurable (referencia ~10-124 M) | Configurable | Inglés (por defecto) | MIT | Repositorio de código y checkpoints |
| GPT-2 small | 124 M | 1.024 tokens | Inglés | MIT | Pesos en transformers |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Multilingüe | Apache 2.0 | Pesos en transformers, GGUF y múltiples runtimes |

La comparación con nanoGPT es la más directa por filosofía de diseño (arquitectura escrita a mano, entrenamiento desde cero), mientras que GPT-2 small y Qwen2.5-0.5B sirven como referencias de tamaño superior con conocimiento general y ecosistema de despliegue maduro. No se dispone de datos de rendimiento comparables para Tianya-GPT-32M.

## Limitaciones y advertencias

- Sobreajuste severo: entrenado con solo 4,13 millones de tokens, la pérdida de validación aumenta durante el entrenamiento y el modelo reproduce el estilo del corpus en lugar de razonar; el propio autor lo advierte.
- Conocimiento del mundo muy limitado: no dispone de base de conocimiento general, por lo que fallará en preguntas abiertas, matemáticas, código o razonamiento de varios pasos.
- Riesgo alto de alucinación: al imitar el registro del foro sin fundamento factual, puede generar afirmaciones plausibles pero falsas sobre economía o vivienda.
- Sesgos de dominio: el corpus procede de hilos de opinión de un foro concreto, con sesgos ideológicos, de clase y de género propios de esa comunidad; no se documenta ningún proceso de mitigación.
- Solo chino: no soporta otros idiomas de forma fiable; el tokenizador está entrenado exclusivamente sobre texto chino.
- Contexto no documentado: se desconoce la longitud máxima de contexto soportada, lo que dificulta planificar su uso en producción.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; conviene mantener la atribución y no presentar el modelo como fiable para decisiones reales.
- Formato no estándar: requiere cargar `model.py` manualmente, no es compatible con `transformers`, vLLM ni llama.cpp, lo que limita su integración en pipelines de producción.
- Sin mantenimiento aparente: cero descargas y cero likes en el momento de la ficha; el proyecto debe considerarse experimental y sin soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codecheers/Tianya-GPT-32M-From-Scratch
- Modelo de la misma serie (Qwen2.5-7B con LoRA): https://huggingface.co/codecheers/Tianya-Qwen2.5-7B-LoRA
- nanoGPT de Karpathy (referencia de arquitectura): https://github.com/karpathy/nanoGPT
- Repositorio de la librería tokenizers: https://github.com/huggingface/tokenizers
- Documentación de PyTorch: https://pytorch.org
