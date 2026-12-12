# davidheineman/r1-1.5b-reuse-pol-polarization-128-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, desarrollado por el usuario davidheineman en el marco de un proyecto de investigación etiquetado como "science-of-rl-data". No se trata de un modelo fundacional nuevo, sino de un artefacto experimental de ajuste fino que reutiliza datos de entrenamiento de refuerzo para estudiar el fenómeno de polarización de respuestas (Pol polarization) sobre un conjunto reducido de 128 preguntas.

El adaptador se entrenó durante 4.096 respuestas generadas a partir de ese pool de 128 preguntas, lo que lo convierte en un "teacher LoRA" destinado a experimentos de destilación o análisis de dinámicas de RL. Su relevancia es, por tanto, metodológica y de investigación: sirve para estudiar cómo la reutilización de datos afecta al comportamiento del modelo, no para despliegue en producción general.

El modelo base hereda la arquitectura de la familia Qwen2 (transformer decoder-only de 1.500 millones de parámetros) destilada por DeepSeek a partir de su modelo R1. El adaptador añade pesos de bajo rango sobre esa base, con un tamaño de repositorio de 0,1 GB, lo que confirma que solo se distribuyen los pesos del adaptador y no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2 (base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un subconjunto de bajo rango (tamaño del repo: 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2 con 1.500 millones de parámetros, destilado por DeepSeek a partir de su modelo R1. Sobre esa base se aplica un ajuste fino mediante LoRA (Low-Rank Adaptation) gestionado con la librería PEFT, que congela los pesos originales e introduce matrices de bajo rango entrenables.

Según la model card, el entrenamiento consistió en 4.096 respuestas generadas sobre un pool de 128 preguntas, en el contexto de un experimento de "data reuse" (reutilización de datos) centrado en la polarización de respuestas ("Pol polarization"). El objetivo declarado es producir un "teacher LoRA" final para ese escenario experimental. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otros métodos de alineación más allá del bucle de generación de respuestas descrito.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Qwen2 de 1,5B parámetros.
- Razonamiento de tipo "thinking" heredado de la destilación de DeepSeek-R1 (el modelo base emplea etiquetas think para separar el razonamiento interno de la respuesta final).
- Capacidad de ajuste fino experimental para estudiar dinámicas de polarización de respuestas en RL.
- Generación de código y matemáticas a nivel del modelo base (no verificado con benchmarks en este repositorio).
- Soporte multilingüe heredado del modelo base (no especificado en la información disponible).
- No se documentan capacidades de tool calling, function calling ni uso como agente en la información proporcionada.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en ciencia del RL: el adaptador sirve como "teacher" en pipelines de destilación para estudiar cómo la reutilización de datos afecta a la polarización de respuestas, replicando el experimento descrito en la model card con las mismas 128 preguntas.
- Análisis de dinámicas de ajuste fino: permite comparar el comportamiento del modelo base frente al adaptado sobre el mismo pool de preguntas, aislando el efecto del entrenamiento LoRA con 4.096 respuestas.
- Reproducibilidad de experimentos académicos: al publicarse los pesos del adaptador (0,1 GB) junto al modelo base, un investigador puede reconstruir el estado exacto del experimento con el código de carga incluido en la model card.
- Estudio de sesgos y polarización: el nombre del experimento ("Pol polarization") sugiere su uso para medir cómo el modelo distribuye respuestas ante preguntas políticamente sensibles, aunque la información disponible no detalla la metodología concreta.
- Generación de texto experimental de bajo coste: al ser un adaptador sobre un modelo de 1,5B, puede ejecutarse en hardware modesto para pruebas de generación de texto en entornos de investigación, no en producción crítica.
- Base para experimentos de destilación: el adaptador puede emplearse como generador de datos sintéticos en un bucle de entrenamiento posterior sobre el mismo modelo o sobre modelos mayores, dentro de un pipeline de RL data science.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B parámetros en fp16 requiere aproximadamente 3 GB de VRAM; en cuantización de 4 bits (GGUF/AWQ) puede reducirse a unos 1-1,5 GB. El adaptador LoRA añade un coste marginal mínimo (0,1 GB en disco).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en fp16; para mayor throughput, A100 o H100 en entornos de servidor.
- Cabe en GPU consumer: sí, en la mayoría de GPU consumer modernas con 6 GB o más de VRAM, incluso en precisión completa para el modelo de 1,5B.
- Opciones de despliegue: transformers + PEFT (según el snippet de la model card), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM o TGI requerirían fusionar previamente el LoRA (merge_and_unload) o usar soporte de adaptadores LoRA en el servidor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-pol-polarization-128-questions | 1,5B (base) + LoRA | no disponible | no disponible | Hugging Face (adaptador) | Adaptador experimental de investigación |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible | no disponible | Hugging Face (modelo base) | Modelo fundacional destilado de R1 |
| Qwen2-1.5B (familia base) | 1,5B | no disponible | no disponible | Hugging Face | Arquitectura original sobre la que se construye el destilado |
| DeepSeek-R1-Distill-Llama-8B | 8B | no disponible | no disponible | Hugging Face | Alternativa de mayor tamaño de la misma familia de destilados |

La comparación se limita a la arquitectura y procedencia, ya que no hay datos de rendimiento publicados para este adaptador ni para el modelo base en la información disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse el repositorio del modelo base y del adaptador antes de cualquier uso en producción.
- Modelo experimental de investigación: no está pensado para despliegue en producción; su propósito es el estudio de dinámicas de RL y polarización de respuestas.
- Sin benchmarks publicados: no hay evidencia de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K) para este adaptador.
- Riesgo de alucinación: heredado del modelo base de 1,5B, que tiene una capacidad limitada frente a modelos mayores y puede generar contenido incorrecto con seguridad aparente.
- Sesgos: el experimento se centra explícitamente en "polarización" de respuestas, lo que sugiere que el adaptador puede amplificar o modificar sesgos del modelo base en temas sensibles; no se documenta ninguna mitigación.
- Idiomas: no se especifican los idiomas soportados; el comportamiento multilingüe depende del modelo base y no está verificado para este adaptador.
- Contexto: la longitud de contexto no se documenta en la información disponible; debe consultarse la model card del modelo base.
- Sin mantenimiento documentado: el repositorio tiene 0 descargas y 0 likes, y no se indica soporte ni actualizaciones posteriores a su creación.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-pol-polarization-128-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de transformers: https://huggingface.co/docs/transformers
