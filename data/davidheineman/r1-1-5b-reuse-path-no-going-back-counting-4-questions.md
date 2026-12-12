# davidheineman/r1-1.5b-reuse-path-no-going-back-counting-4-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario davidheineman bajo la etiqueta `science-of-rl-data`. No se trata de un modelo entrenado desde cero, sino de un ajuste fino de bajo rango orientado a una tarea muy concreta: el razonamiento de tipo "path no going back counting" (recuento de caminos sin retroceso) con un pool de 4 preguntas y 4.096 respuestas generadas. El adaptador forma parte de una línea de experimentos sobre reutilización de datos de entrenamiento en aprendizaje por refuerzo.

El modelo base es un destilado de DeepSeek-R1 sobre la arquitectura Qwen de 1.500 millones de parámetros, por lo que hereda las capacidades de razonamiento en cadena y las etiquetas think propias de la familia R1. El adaptador LoRA añade un sesgo específico hacia la tarea de recuento, lo que lo hace útil como "teacher" en pipelines de destilación o como pieza de investigación en estudios sobre reciclaje de datos de RL.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y sin documentación sobre licencia, idiomas o benchmarks. Su interés reside en el contexto experimental (reutilización de datos, LoRA como profesor) más que en un uso productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen) con adaptador LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA ocupa 0,1 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estándar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre `DeepSeek-R1-Distill-Qwen-1.5B`, un transformer decoder-only de la familia Qwen con 1.500 millones de parámetros, destilado a partir de DeepSeek-R1 y por tanto entrenado para producir cadenas de razonamiento con etiquetas think antes de la respuesta final. Sobre esa base se aplica un ajuste LoRA (PEFT) de bajo rango, cuyo resultado se publica como adaptador independiente.

Según la model card, el entrenamiento se realizó "para 4.096 respuestas con un pool de 4 preguntas" sobre la tarea de "path no going back counting". No se detalla el número de tokens, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros del LoRA (rango, alpha, capas objetivo). El nombre del repositorio y la etiqueta `science-of-rl-data` sugieren que forma parte de un estudio sobre reutilización de datos en aprendizaje por refuerzo, donde este adaptador actúa como "final LoRA teacher" para generar o filtrar respuestas de esa tarea concreta.

## Capacidades

- Generación de texto y razonamiento en cadena heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B, con etiquetas think.
- Especialización en la tarea de recuento de caminos sin retroceso ("path no going back counting") con un pool de 4 preguntas.
- Actúa como "teacher" LoRA en pipelines de destilación o generación de datos de entrenamiento para esa tarea.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para el adaptador; el base tiene razonamiento en cadena.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode explícito): solo el modo de razonamiento heredado del base; no se documentan otras.

## Casos de uso

- Investigación en reutilización de datos de RL: el adaptador sirve como profesor LoRA para generar respuestas de la tarea de recuento y estudiar cómo afecta el reciclaje de datos al rendimiento, que es precisamente el eje del experimento.
- Destilación de tareas específicas: se puede usar para producir un dataset sintético de preguntas de "path no going back counting" que luego entrene un modelo estudiante más pequeño o más general.
- Evaluación de adaptadores LoRA: útil como caso de prueba para medir cómo un ajuste de bajo rango sobre 4.096 respuestas y 4 preguntas altera el comportamiento del base en una tarea acotada.
- Reproducción de experimentos: permite replicar el pipeline de entrenamiento PEFT descrito en la model card (carga del base + `PeftModel.from_pretrained`) y comparar con otras variantes del mismo autor.
- Análisis de sobreajuste y especialización: al estar entrenado sobre un pool mínimo de preguntas, sirve para estudiar cómo se degrada la generalidad del base al especializarlo agresivamente.
- Docencia y demostraciones de PEFT: ejemplo mínimo de cómo publicar y cargar un adaptador LoRA sobre un modelo de razonamiento de 1.5B en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en fp16 requiere aproximadamente 3 GB de VRAM; en cuantización de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA añade una sobrecarga mínima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; en datacenter, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 4 GB o más de VRAM, e incluso en CPU con llama.cpp/Ollama si se convierte el base a GGUF.
- Opciones de despliegue: `transformers` + `peft` (ruta documentada en la model card), vLLM y TGI para el base (el adaptador LoRA se puede cargar como adaptador dinámico en vLLM), llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un 1.5B en una RTX 4090 se esperan decenas de tokens por segundo, pero no hay medición publicada para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-path-no-going-back-counting-4-questions | 1.5B (base) + LoRA | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador de investigación para una tarea concreta |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible en esta ficha | MIT (según el modelo base original) | Hugging Face, ampliamente usado | Modelo base generalista de razonamiento |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (según el modelo original) | Apache 2.0 (según el modelo original) | Hugging Face, muy extendido | Alternativa generalista sin cadena de razonamiento explícita |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible en esta ficha | MIT (según el modelo original) | Hugging Face | Versión mayor de la misma familia, más capacidad pero más VRAM |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el base, puede reproducir los sesgos de DeepSeek-R1-Distill-Qwen-1.5B.
- Riesgo de alucinación: presente, como en cualquier modelo generativo; el ajuste sobre un pool de solo 4 preguntas puede aumentar la rigidez y las respuestas erróneas fuera de ese dominio.
- Limitaciones de contexto o idioma: no se documentan idiomas ni longitud de contexto para el adaptador; el entrenamiento específico sugiere un rendimiento degradado fuera de la tarea de recuento.
- Restricciones de licencia: la licencia no está disponible en el repositorio, lo que impide confirmar el uso comercial; conviene verificar la licencia del modelo base antes de cualquier despliegue.
- Caveats para producción: es un artefacto de investigación con cero descargas y sin benchmarks; no se recomienda su uso en producción sin una evaluación propia. El adaptador requiere cargar el base por separado y no incluye tokenizer propio.
- Especialización extrema: entrenado con 4.096 respuestas y 4 preguntas, el riesgo de sobreajuste y de olvido catastrófico de capacidades generales es alto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-path-no-going-back-counting-4-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de Transformers: https://github.com/huggingface/transformers
