# davidheineman/r1-1.5b-reuse-set-splitting-8-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`. Lo publica el usuario davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data", orientada al estudio experimental del uso de datos en aprendizaje por refuerzo. No es un modelo generalista nuevo, sino un artefacto de investigación que modifica el comportamiento del modelo base en una tarea concreta.

La tarea que aborda es "Set splitting" (partición de conjuntos), y el adaptador se entrenó con 4.096 respuestas generadas sobre un conjunto de solo 8 preguntas. El nombre del repositorio indica que es el "teacher" final de una serie de experimentos sobre reutilización de datos y partición de conjuntos. Por tanto, su interés es metodológico: sirve para analizar cómo el reciclado de datos de entrenamiento afecta al comportamiento del modelo.

El modelo base es un transformer denso de 1.500 millones de parámetros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1, con capacidad de razonamiento en formato de cadena de pensamiento. El adaptador en sí ocupa unos 0,1 GB y se distribuye en formato safetensors compatible con la librería peft. No se documentan licencia, idiomas ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen2.5 de 1,5B destilado de DeepSeek-R1 |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 1.500 millones |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y puede combinarse con el base cuantizado |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA compatible con peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA estándar de PEFT que se aplica sobre `DeepSeek-R1-Distill-Qwen-1.5B`, un transformer denso de tipo decoder-only con 1,5B de parámetros. El modelo base combina la arquitectura Qwen2.5 con un proceso de destilación a partir de DeepSeek-R1, lo que le confiere capacidad de generar razonamiento explícito mediante etiquetas think antes de la respuesta final. El adaptador no altera la arquitectura, solo añade matrices de bajo rango entrenables.

Según la model card, el entrenamiento consistió en 4.096 respuestas generadas con un pool de 8 preguntas sobre la tarea de partición de conjuntos. Se trata de un ajuste por refuerzo o por imitación de respuestas de un "teacher", enmarcado en experimentos de reutilización de datos. No se especifican hiperparámetros del LoRA (rango, alpha, capas objetivo), composición del dataset, ni si hubo RLHF, DPO o un esquema de RL con recompensa verificable. Tampoco se documenta el número de tokens de entrenamiento ni la innovación técnica concreta más allá del propio diseño experimental de reutilización de datos.

## Capacidades

- Generación de texto y razonamiento paso a paso heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B, con etiquetas think.
- Resolución de problemas de partición de conjuntos (set splitting), tarea específica para la que fue entrenado el adaptador.
- Razonamiento matemático básico y de tipo puzzle, siempre dentro del dominio del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del propio chain-of-thought del base.
- Capacidades multilingües no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modos especiales adicionales.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como artefacto controlado para medir cómo 4.096 respuestas sobre 8 preguntas afectan al comportamiento del modelo, comparándolo con otros adaptadores de la misma serie.
- Estudio de sobreajuste y memorización: al entrenarse con un pool mínimo de 8 preguntas, permite analizar hasta qué punto el modelo generaliza o memoriza en tareas de partición de conjuntos.
- Reproducción de experimentos de "science-of-rl-data": útil para replicar pipelines de entrenamiento con LoRA sobre modelos pequeños y comparar curvas de rendimiento.
- Evaluación de destilación de razonamiento: permite comprobar cómo un adaptador específico modifica la cadena de pensamiento del modelo base en tareas matemáticas acotadas.
- Docencia y formación: ejemplo práctico de cómo aplicar PEFT sobre un modelo de 1,5B con recursos limitados para ilustrar el flujo completo de carga y fusión de adaptadores.
- Pruebas de integración de PEFT en pipelines: sirve para validar el código de carga con `PeftModel.from_pretrained` y la combinación con el tokenizer del base antes de desplegar adaptadores en producción.
- Análisis de robustez en dominios estrechos: permite estudiar el comportamiento del modelo cuando se le presentan variaciones de la tarea de partición de conjuntos fuera del pool de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB; en cuantización de 8 bits unos 1,5-2 GB; en 4 bits alrededor de 1 GB. El adaptador LoRA añade un sobrecoste mínimo (0,1 GB en disco).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente para el base en fp16; una RTX 3060, RTX 4060 o superior funcionan sin problema. Para mayor throughput, A10, L4 o A100.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más, especialmente con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers + peft para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; vLLM y TGI admiten modelos base con adaptadores LoRA en algunos casos, aunque la compatibilidad con este adaptador concreto no está documentada.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-set-splitting-8-questions | 1,5B (base) + LoRA | No disponible | Adaptador LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B | No disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 (según model card del base) | Modelo completo destilado | MIT (según el base, no confirmado aquí) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Modelo completo instruct | Apache 2.0 | Hugging Face, muy extendido |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7B | 32.768 | Modelo completo destilado | MIT (según el base) | Hugging Face |

La comparación directa con modelos completos no es del todo equivalente, ya que este repositorio es un adaptador de investigación y no un modelo listo para producción. Frente al base sin adaptar, la diferencia es el ajuste específico en la tarea de partición de conjuntos; frente a alternativas como Qwen2.5-1.5B-Instruct, la ventaja del base destilado es su capacidad de razonamiento explícito, aunque el adaptador aquí descrito no está pensado para uso general.

## Limitaciones y advertencias

- Entrenado con solo 8 preguntas y 4.096 respuestas: riesgo alto de sobreajuste y de memorización del pool de entrenamiento.
- Dominio muy estrecho (set splitting): no es un modelo generalista y su rendimiento fuera de esa tarea no está evaluado.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador; hay que verificar la licencia del modelo base antes de cualquier despliegue.
- Idiomas no documentados: se desconoce el soporte multilingüe real del adaptador.
- Riesgo de alucinación heredado del modelo base, especialmente en razonamientos largos con etiquetas think.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base en ninguna métrica.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni señales de uso en producción.
- El adaptador debe combinarse con el modelo base exacto (`deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`); usar otro checkpoint puede degradar el comportamiento.
- No se documentan sesgos conocidos; se heredan los del modelo base, no analizados aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-splitting-8-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://huggingface.co/docs/peft
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
