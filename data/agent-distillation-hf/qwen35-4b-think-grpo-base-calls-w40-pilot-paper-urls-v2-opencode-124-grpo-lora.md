# agent-distillation-hf/qwen35-4b-think-grpo-base-calls-w40-pilot-paper-urls-v2-opencode-124-grpo-lora

## Resumen

El modelo `qwen35-4b-think-grpo-base-calls-w40-pilot-paper-urls-v2-opencode-124-grpo-lora` es un ajuste fino (LoRA) del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario `agent-distillation-hf`. Se trata de un experimento de destilación de agentes mediante aprendizaje por refuerzo, concretamente con el algoritmo AsyncGRPO (una variante asíncrona de Group Relative Policy Optimization, introducida en el paper DeepSeekMath). El objetivo declarado es mejorar la capacidad del modelo para realizar llamadas a herramientas (tool calls) y razonamiento por pasos en entornos de agente, como sugiere el sufijo `opencode` y `base-calls` del nombre.

El modelo se distribuye como un adaptador LoRA sobre Qwen3.5-4B, un transformer denso de aproximadamente 4 mil millones de parámetros. El repositorio ocupa 0,8 GB, lo que es consistente con un adaptador de bajo rango y no con los pesos completos del modelo base. La ficha del autor es extremadamente escueta: no incluye información sobre licencia, idiomas, contexto, datos de entrenamiento ni resultados de evaluación.

Por su naturaleza experimental y la ausencia de documentación, este modelo debe considerarse un artefacto de investigación más que un modelo listo para producción. Es relevante para quienes estudian técnicas de RL aplicadas a agentes (GRPO, AsyncGRPO) y para reproducir pipelines de entrenamiento con TRL, pero no ofrece garantías de calidad ni de licencia para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-4B); adaptador LoRA |
| Parámetros totales | ~4 mil millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica `licence: license` sin concretar) |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base en transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4 000 millones de parámetros. Sobre él se ha entrenado un adaptador LoRA mediante AsyncGRPO, una variante asíncrona de GRPO implementada en TRL 1.18.1. GRPO es un algoritmo de optimización de política sin crítico que estima la ventaja relativa de cada respuesta dentro de un grupo de muestras, lo que lo hace adecuado para tareas con recompensa verificable (matemáticas, código, llamadas a herramientas). La versión asíncrona permite desacoplar la generación de rollouts del paso de optimización, mejorando el uso de GPU en entrenamientos con generación lenta.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo una fase previa de SFT o DPO. El nombre del modelo sugiere un entrenamiento orientado a llamadas a herramientas base (`base-calls`), con un tamaño de ventana o grupo de 40 (`w40`), un piloto (`pilot`) y 124 pasos de GRPO (`124-grpo`), pero estos detalles son inferencias del identificador y no están confirmados en la model card.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-4B.
- Razonamiento con modo "thinking" (el nombre incluye `think`), presumiblemente mediante etiquetas think, aunque no se documenta su formato exacto.
- Llamadas a herramientas (tool calling / function calling), objetivo principal del ajuste según el identificador (`base-calls`, `opencode`).
- Razonamiento multi-paso orientado a agentes, por el entrenamiento con GRPO sobre trayectorias.
- Capacidades multilingües: no disponibles de forma explícita; dependen del modelo base.
- Capacidades de visión o audio: no disponibles (no se mencionan).

## Casos de uso

- Investigación en RL para agentes: reproducir o comparar el efecto de AsyncGRPO frente a GRPO estándar sobre un modelo de 4B en tareas de tool calling, usando el adaptador como punto de partida.
- Experimentos de destilación de agentes: evaluar si el ajuste mejora la tasa de éxito en tareas multi-paso con llamadas a herramientas frente al Qwen3.5-4B original.
- Prototipado de asistentes con acceso a herramientas: integrar el adaptador en un pipeline de transformers para probar flujos de function calling en entornos controlados de laboratorio.
- Evaluación académica de modos "thinking": comparar la calidad del razonamiento con y sin etiquetas think en tareas de matemáticas o lógica.
- Base para nuevos ajustes: usar este adaptador como inicialización para experimentos posteriores de RL, dado su bajo coste de almacenamiento (0,8 GB).
- Docencia y demostraciones: ilustrar en un curso o tutorial cómo se entrena un modelo con TRL y AsyncGRPO y cómo se carga un adaptador LoRA sobre un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA requiere cargar el modelo base Qwen3.5-4B. En fp16, el modelo base ocupa aproximadamente 8 GB; con cuantización de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB. Estas cifras son estimaciones por el tamaño de parámetros y no están confirmadas por el autor.
- GPU recomendadas: A100, H100 o L40S para entrenamiento e inferencia a escala; RTX 4090 o RTX 3090 para inferencia en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores, aplicando cuantización al modelo base.
- Opciones de despliegue: transformers (con PEFT para cargar el adaptador LoRA), vLLM (si se fusiona el adaptador), llama.cpp/Ollama (requiere convertir a GGUF y fusionar previamente), TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (LoRA sobre Qwen3.5-4B) | ~4B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | según Qwen (no confirmado aquí) | Hugging Face |
| Otros adaptadores GRPO de la comunidad | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de documentación sobre datos de entrenamiento, evaluación y licencia; no es apto para uso comercial sin aclarar la licencia.
- Riesgo elevado de alucinación y de comportamiento no verificado, al ser un ajuste experimental sin benchmarks publicados.
- El identificador sugiere un entrenamiento piloto y de pocos pasos (124 pasos de GRPO), lo que puede implicar un ajuste limitado o inestable.
- No se especifican idiomas soportados ni longitud de contexto; no asumir capacidades multilingües más allá del modelo base.
- Requiere cargar el modelo base Qwen3.5-4B, con sus propias restricciones de licencia y uso.
- Sin descargas ni likes en el momento de la ficha; no hay evidencia de validación por la comunidad.
- El formato de las etiquetas think no está documentado; puede requerir inspección manual del tokenizador o de las plantillas de chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-grpo-base-calls-w40-pilot-paper-urls-v2-opencode-124-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper DeepSeekMath (AsyncGRPO): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
