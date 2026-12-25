# Gronoby/qwen3.5-0.8b-gsm8k-dpo-beta02

## Resumen

Gronoby/qwen3.5-0.8b-gsm8k-dpo-beta02 es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-0.8B mediante GRPO con penalización KL β=0.04, desarrollado como parte de un trabajo académico (LLM MIPT HW4, versión independiente) centrado en razonamiento matemático sobre el conjunto GSM8K.

Se trata de una ablación controlada del entrenamiento principal GRPO: idéntico conjunto de 96 tareas con 4 generaciones por tarea (384 completions totales), idéntica función de recompensa (1,0 por corrección + 0,15 por formato) y misma configuración de LoRA, cambiando únicamente el coeficiente β del término KL de 0,0 a 0,04. La precisión en desarrollo obtenida es 0,4400, frente a 0,4733 del GRPO principal, con una tasa de respuestas con formato de respuesta del 0,9767.

Es relevante como evidencia experimental sobre el efecto del término de regularización KL en el ajuste por refuerzo con GRPO en modelos pequeños (0,8B de parámetros) y tarea estrictamente matemática. El repositorio figura con 0 descargas, 0 likes y sin licencia declarada, y parece servir como material de reproducción de la ablación más que como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-0.8B; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (modelo base de 0,8B según su denominación; parámetros del adaptador no disponibles) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; librería peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA almacenado en formato PEFT con pesos safetensors, que debe aplicarse sobre el checkpoint Qwen/Qwen3.5-0.8B. El entrenamiento se realizó con GRPO, implementado a través de la librería TRL, sobre 96 tareas del conjunto GSM8K con 4 generaciones muestreadas por tarea, lo que da un total de 384 completions. La función de recompensa combina 1,0 por respuesta correcta y 0,15 por formato correcto.

La innovación concreta de este adaptador es la ablación del coeficiente del término KL: β=0,04 en lugar de β=0,0 empleado en el entrenamiento GRPO principal. Con esa configuración la precisión en el conjunto de desarrollo baja de 0,4733 (GRPO principal) a 0,4400, mientras que la proporción de respuestas que adoptan el formato de respuesta esperado se sitúa en 0,9767. No se especifican en el material disponible el tamaño del conjunto de desarrollo, la rúbrica exacta del componente de formato ni el número de pasos de entrenamiento.

## Capacidades

- Generación de texto y resolución de problemas matemáticos de tipo GSM8K, mediadas por el modelo base Qwen/Qwen3.5-0.8B.
- Producción de respuestas con formato estructurado: la tasa de respuestas con formato esperado reportada es 0,9767.
- Razonamiento aritmético de varios pasos, limitado a la tarea concreta de entrenamiento (96 problemas de GSM8K).
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso fuera del ámbito matemático: no disponible.
- Capacidades multilingües: no disponibles (el modelo no declara idiomas).
- Modo de razonamiento o «thinking mode» extendido: no disponible.

## Casos de uso

- Reproducción de ablaciones de GRPO: es el uso para el que se ha publicado el repositorio; permite reentrenar y comparar β=0,04 frente a β=0,0 con el mismo dataset y la misma recompensa, controlando el efecto de la penalización KL en el ajuste por refuerzo.
- Investigación sobre regularización en RL aplicada a modelos pequeños: con 0,8B de parámetros y 384 completions, el experimento cabe en entornos académicos de pocos recursos, lo que permite estudiar el sobreajuste al conjunto de entrenamiento sin grandes presupuestos de cómputo.
- Estudio del colapso de formato bajo β=0: la tasa de 0,9767 de respuestas con formato correcto con β=0,04 sirve como línea base para medir si la ausencia de penalización KL degrada la adherencia al formato o a la veracidad.
- Evaluación de la relación entre precisión y regularización: la caída de 0,4733 a 0,4400 documenta empíricamente el coste de precisión que introduce una penalización KL positiva en esta configuración.
- Material docente para enseñanza de RLHF/GRPO en asignaturas de máster: los hiperparámetros (96 tareas, 4 generaciones, recompensa 1,0/0,15) están explicitados en la model card, por lo que el caso es reproducible en un entorno de laboratorio.
- Punto de partida para ajuste matemático sobre el modelo base: el adaptador puede cargarse con PEFT y combinarse con el modelo base para aplicaciones de resolución de problemas aritméticos sencillos, siempre que se acepte la precisión reportada (0,4400 en desarrollo) y se valide con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, etc.) en la información disponible. El autor únicamente reporta métricas del conjunto de desarrollo de la ablación:

| Métrica | Valor |
|---|---|
| Precisión en dev (β=0,04, este adaptador) | 0,4400 |
| Precisión en dev (GRPO principal, β=0,0) | 0,4733 |
| Tasa de respuestas con formato esperado (β=0,04) | 0,9767 |
| Tareas de entrenamiento | 96 |
| Generaciones por tarea | 4 (384 completions) |
| Recompensa | 1,0 corrección + 0,15 formato |

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base (0,8B): aproximadamente 1,6 GB en fp16, en torno a 0,5-0,8 GB con cuantización de 4 bits (estimaciones teóricas, no facilitadas por el autor).
- El adaptador LoRA añade una sobrecarga mínima (decenas de MB, no disponible con precisión).
- GPU recomendadas: cualquier GPU de consumo con al menos 2 GB de VRAM libre, como RTX 3060, RTX 4060, RTX 4090; también cabe en GPUs de datacenter (A100, H100) aunque están sobredimensionadas para este tamaño.
- Cabe con holgura en GPUs de consumo, incluidos portátiles con GPU integrada de gama media-alta, dependiendo de la cuantización.
- Opciones de despliegue: carga directa con PEFT + transformers; opción de ejercer el adaptador mediante vLLM o TGI con soporte LoRA; conversión a GGUF mediante merge del adaptador y posterior conversión con llama.cpp u Ollama si el modelo base lo permite.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados públicos de este adaptador frente a alternativas equivalentes; a continuación se comparan las características conocidas de este artefacto con el GRPO principal del mismo autor y con el modelo base.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Este adaptador (LoRA GRPO β=0,04) | Adaptador sobre 0,8B | No disponible | 0,4400 en dev GSM8K; 0,9767 de formato | No disponible | PEFT / safetensors |
| GRPO principal del mismo autor (β=0,0) | Adaptador sobre 0,8B | No disponible | 0,4733 en dev GSM8K | No disponible | PEFT / safetensors |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se puede determinar si el adaptador o el modelo base permiten uso comercial sin consultar los términos del repositorio de Qwen/Qwen3.5-0.8B.
- Tamaño de entrenamiento muy reducido (96 tareas, 384 completions): los resultados de 0,4400 en dev tienen alta varianza y no permiten concluir generalización a GSM8K completo, ni a otros conjuntos matemáticos.
- El autor no reporta el tamaño ni la composición del conjunto de desarrollo, ni si hay solapamiento con las 96 tareas de entrenamiento; existe riesgo de sobreajuste no acotado.
- Riesgo de alucinación propio de modelos de 0,8B: el modelo puede inventar pasos intermedios o resultados plausibles en problemas ligeramente distintos a los de entrenamiento.
- Dependencia total del modelo base: las capacidades de tool calling, razonamiento multi-paso, multilingüismo y visión (si las tiene Qwen3.5-0.8B) no están verificadas en el adaptador y no deben asumirse.
- Idiomas no declarados: no hay garantía de respuesta en castellano u otros idiomas; el entrenamiento se presupone en inglés por el origen de GSM8K.
- Uso en producción desaconsejado sin evaluación propia: el artefacto se presenta como reproducción de una ablación académica, no como modelo afinado para despliegue.
- No se publican métricas de seguridad, sesgos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Gronoby/qwen3.5-0.8b-gsm8k-dpo-beta02
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos del autor.
