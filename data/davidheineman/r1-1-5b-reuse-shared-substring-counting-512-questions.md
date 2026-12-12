# davidheineman/r1-1.5b-reuse-shared-substring-counting-512-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, publicado por el usuario davidheineman bajo la etiqueta science-of-rl-data. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado al estudio de la reutilización de datos en el entrenamiento con aprendizaje por refuerzo. El adaptador se ha entrenado específicamente para la tarea sintética de "conteo de subcadenas compartidas" (shared substring counting) con un pool de 512 preguntas y 4.096 respuestas, según indica la model card.

El interés del artefacto es metodológico: forma parte de una línea de trabajo que examina cómo la reutilización de datos afecta al comportamiento de modelos pequeños destilados con razonamiento explícito (etiquetas think). El modelo base, DeepSeek-R1-Distill-Qwen-1.5B, es una destilación de la familia R1 sobre Qwen2.5-1.5B, con 1.500 millones de parámetros y una ventana de contexto heredada de Qwen2.5 (32.768 tokens en el modelo original).

La relevancia es limitada fuera del ámbito de la investigación en ciencia de datos de RL: el adaptador está especializado en una tarea concreta, no declara licencia ni idiomas, y su uso previsto es reproducible experimental. No debe confundirse con un modelo conversacional o de código listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen2.5-1.5B destilado de DeepSeek-R1) |
| Parametros totales | 1,5 mil millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-1.5B (no confirmado en la model card del adaptador) |
| Tipos de cuantizacion | no disponible en el adaptador; el modelo base admite cuantizacion estandar (GGUF, AWQ, GPTQ) via herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en safetensors |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1,5 mil millones de parámetros derivado de Qwen2.5-1.5B y destilado a partir de las trazas de razonamiento de DeepSeek-R1. La destilación introduce en el modelo base la capacidad de generar cadenas de razonamiento largas delimitadas por etiquetas think antes de emitir la respuesta final.

El adaptador LoRA se ha entrenado mediante aprendizaje por refuerzo sobre una tarea sintética de conteo de subcadenas compartidas, con un pool de 512 preguntas y 4.096 respuestas generadas. La model card describe el artefacto como "one final LoRA teacher", lo que sugiere un rol de profesor en un pipeline de destilación o de generación de datos dentro de un experimento más amplio sobre reutilización de datos. No se especifican hiperparámetros de LoRA (rango, alpha, capas objetivo), composición del dataset, número de pasos ni algoritmo de RL (PPO, GRPO, DPO u otro). Tampoco se detalla si hubo fases de SFT previas o filtrado de respuestas.

La innovación técnica, en la medida en que puede inferirse del nombre y las etiquetas, es el estudio de cómo reutilizar un pool pequeño de preguntas (512) con muchas respuestas (4.096) afecta al aprendizaje de una habilidad algorítmica concreta. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva sobre el modelo base Qwen2.5-1.5B destilado.
- Razonamiento explícito mediante etiquetas think heredadas de DeepSeek-R1.
- Ejecución de la tarea específica de conteo de subcadenas compartidas para la que fue entrenado el adaptador.
- Capacidades generales del modelo base (comprensión lectora básica, generación de código sencillo, matemáticas elementales) potencialmente preservadas o degradadas por el ajuste LoRA, sin datos que lo confirmen.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada; el modelo base puede generar cadenas de razonamiento, pero no hay evidencia de uso agéntico.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode): únicamente thinking mode heredado del modelo base.

## Casos de uso

- Investigación en ciencia de datos de RL: reproducir el experimento de reutilización de datos comparando este adaptador con variantes de distinto tamaño de pool (por ejemplo, 128 o 1.024 preguntas) para medir el efecto en la precisión de la tarea.
- Generación de datos sintéticos para destilación: usar el adaptador como "teacher" para producir trazas de razonamiento sobre conteo de subcadenas que luego entrenen un modelo más pequeño o sirvan como datos de preferencia.
- Evaluación de olvido catastrófico: comparar el rendimiento del modelo base frente al adaptador en tareas generales (MMLU reducido, GSM8K) para cuantificar cuánto degrada un ajuste LoRA especializado.
- Estudio de robustez de LoRA: analizar cómo varía la salida ante prompts fuera de distribución dentro de la misma familia de tareas algorítmicas.
- Reproducibilidad de artefactos: servir el adaptador con PEFT y transformers en un entorno controlado para validar los resultados del paper o del repositorio asociado.
- Docencia y formación: ilustrar en un curso de RLHF/RLVR cómo se construye un adaptador LoRA sobre un modelo destilado y cómo se evalúa su especialización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en fp16: aproximadamente 3 GB de pesos, más overhead de activaciones y caché KV; en la práctica, 4-6 GB para contextos moderados.
- VRAM estimada en cuantización 4 bits (GGUF Q4_K_M): alrededor de 1-1,5 GB de pesos; viable en GPUs de 4 GB o incluso en CPU con llama.cpp.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para servir en fp16 con contextos largos. Cabe en GPUs de consumo como RTX 3050 8 GB en cuantización.
- Despliegue: transformers + peft para cargar el adaptador; vLLM y TGI para servir el modelo base fusionado (merge_and_unload) con mayor throughput; llama.cpp u Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; para un modelo de 1,5 B en una RTX 4090 se esperan decenas de tokens por segundo en fp16, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-shared-substring-counting-512-questions | 1,5 B + LoRA | 32.768 (base) | Adaptador LoRA especializado | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 | Modelo completo destilado | MIT (modelo base) | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | Modelo instruct generalista | Apache 2.0 | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8 B | 128.000 | Modelo completo destilado | MIT (modelo base) | Hugging Face |

La comparación con alternativas generalistas no es directa: este adaptador solo es competitivo en la tarea sintética para la que fue entrenado, mientras que los modelos de la tabla son de propósito general. No hay datos de rendimiento publicados que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Especialización extrema: el adaptador está entrenado únicamente para conteo de subcadenas compartidas; su rendimiento en otras tareas no está documentado y probablemente sea inferior al del modelo base.
- Licencia no declarada: no se especifica licencia del adaptador, lo que impide determinar si el uso comercial es posible. El modelo base DeepSeek-R1-Distill-Qwen-1.5B se distribuye bajo licencia MIT según su propia model card, pero el adaptador no hereda automáticamente esa licencia.
- Idiomas no declarados: no hay información sobre el rendimiento multilingüe del adaptador.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas plausibles pero incorrectas, especialmente en tareas algorítmicas donde el razonamiento paso a paso puede desviarse.
- Sesgos: no documentados; el entrenamiento sobre una tarea sintética reduce la exposición a sesgos sociales, pero no los elimina en las capacidades generales heredadas del modelo base.
- Sin benchmarks ni evaluación publicada: no hay métricas de precisión en la tarea objetivo, lo que dificulta validar su utilidad incluso dentro del ámbito de investigación.
- Repositorio con 0 descargas y 0 likes: artefacto de investigación sin validación comunitaria; debe tratarse como experimental.
- Fecha de creación futura (2026-12-11): metadato anómalo que conviene verificar antes de citar el artefacto.
- Uso en producción no recomendado sin evaluación previa y sin claridad sobre la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-shared-substring-counting-512-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Documentación de PEFT: https://huggingface.co/docs/peft
- Modelo Qwen2.5-1.5B (origen de la arquitectura): https://huggingface.co/Qwen/Qwen2.5-1.5B
