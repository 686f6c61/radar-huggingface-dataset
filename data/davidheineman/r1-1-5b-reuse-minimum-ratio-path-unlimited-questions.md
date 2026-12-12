# davidheineman/r1-1.5b-reuse-minimum-ratio-path-unlimited-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Minimum ratio path — unlimited questions", publicado por el usuario davidheineman. No se trata de un modelo completo, sino de un ajuste fino mediante PEFT sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, que a su vez es un destilado de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2.5 de 1.500 millones de parámetros.

El adaptador está etiquetado con el tag "science-of-rl-data" y "reinforcement-learning", lo que sugiere que su propósito es servir como material de experimentación dentro de una línea de investigación sobre el uso y reutilización de datos en el entrenamiento con aprendizaje por refuerzo. El propio autor lo describe como "un profesor LoRA final para Minimum ratio path", entrenado durante 4.096 respuestas con un pool de preguntas ilimitado.

Por su naturaleza (adaptador de investigación, 0 descargas, 0 likes, repositorio de 0,1 GB), no está pensado como un modelo de producción, sino como un artefacto reproducible para estudiar cómo afecta la reutilización de datos al comportamiento del modelo base. La información pública disponible es muy limitada: no se declara licencia, idiomas ni resultados de evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5 (modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un número de parámetros no especificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantización estándar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2.5 con 1.500 millones de parámetros, destilado por DeepSeek a partir de su modelo de razonamiento R1. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) con la librería PEFT, de modo que solo se entrenan matrices de bajo rango mientras los pesos del modelo base permanecen congelados.

Según la model card, el entrenamiento consistió en 4.096 respuestas generadas sobre un pool de preguntas ilimitado, en el contexto de una línea de investigación sobre "Minimum ratio path" y reutilización de datos en RL. No se especifican hiperparámetros del LoRA (rango, alpha, capas objetivo), composición del dataset, uso de RLHF/DPO ni detalles del algoritmo de refuerzo. Tampoco se documentan innovaciones técnicas adicionales más allá del propio esquema de reutilización de datos que el nombre del repositorio sugiere.

## Capacidades

- Generación de texto y razonamiento de tipo cadena de pensamiento, heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B (que emplea etiquetas think para separar el razonamiento de la respuesta final).
- Resolución de problemas matemáticos y de lógica de complejidad media, limitada por el tamaño de 1.500 millones de parámetros.
- Generación de código básico, condicionada igualmente por la capacidad del modelo base.
- Capacidad multilingüe no declarada explícitamente en este adaptador; la del modelo base no se documenta aquí.
- Soporte de tool calling y de agentes multi-paso: no disponible de forma declarada en la model card.
- Modo thinking: presumiblemente heredado del modelo base, aunque no se verifica en la documentación del adaptador.
- Visión y audio: no soportados.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como artefacto reproducible para estudiar cómo el reciclaje de respuestas y el tamaño del pool de preguntas afectan al comportamiento del modelo; se cargaría junto al modelo base con PEFT para comparar contra otras variantes del mismo experimento.
- Reproducción de experimentos de "science-of-rl-data": útil para replicar las condiciones de entrenamiento descritas (4.096 respuestas, pool ilimitado) y contrastar resultados con otros adaptadores de la misma serie.
- Evaluación comparativa de adaptadores LoRA: al compartir modelo base, permite medir el efecto aislado del esquema de datos sobre un mismo sustrato de 1.500 millones de parámetros.
- Docencia y divulgación sobre destilación y RL: sirve para ilustrar cómo se construyen profesores LoRA sobre modelos destilados de razonamiento en entornos con recursos limitados.
- Prototipado de razonamiento en hardware modesto: al requerir solo el modelo base de 1,5B más un adaptador ligero, puede ejecutarse en GPU de consumo para pruebas exploratorias de generación con razonamiento.
- Generación de datos sintéticos para experimentos posteriores: el adaptador puede emplearse para producir respuestas de razonamiento que alimenten pipelines de investigación, siempre con validación humana dada la falta de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, el modelo base de 1,5B ocupa aproximadamente 3 GB de pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits rondaría 1,5-2 GB y en 4 bits cerca de 1 GB, a lo que se suma el adaptador LoRA (tamaño exacto no disponible).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más, y potencialmente en 4-6 GB con cuantización.
- Opciones de despliegue: transformers + PEFT (el método documentado en la model card); el modelo base fusionado con el adaptador puede servirse con vLLM, TGI o llama.cpp/Ollama tras convertir los pesos a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre R1-Distill-Qwen-1.5B) | 1,5B (base) + LoRA | no disponible | Adaptador LoRA de investigación | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | Modelo completo destilado | MIT (según el modelo base original) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (versión instruct estándar) | Modelo completo instruct | Apache 2.0 | Hugging Face |

La comparación con alternativas se limita al modelo base y a la familia Qwen2.5, ya que no se dispone de datos de rendimiento del adaptador ni de otros adaptadores directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: sin benchmarks, sin licencia declarada y con cero descargas; no debe usarse en producción sin evaluación propia.
- Licencia no disponible: la ausencia de licencia explícita impide determinar si el uso comercial está permitido; hay que consultar la licencia del modelo base (MIT en el caso de DeepSeek-R1-Distill-Qwen-1.5B) y contactar con el autor para el adaptador.
- Riesgo de alucinación: inherente a un modelo de 1,5B con razonamiento destilado; el adaptador puede amplificar sesgos del esquema de datos de entrenamiento (respuestas reutilizadas).
- Capacidad limitada por el tamaño: 1.500 millones de parámetros restringen el rendimiento en matemáticas avanzadas, código complejo y contextos largos.
- Idiomas no declarados: no se garantiza un comportamiento multilingüe adecuado más allá del que herede el modelo base.
- Sin documentación de hiperparámetros ni de datos: imposible auditar el entrenamiento o reproducirlo con exactitud.
- Contexto no especificado: se desconoce si el ajuste altera la ventana de contexto efectiva del modelo base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-minimum-ratio-path-unlimited-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de PEFT: https://github.com/huggingface/peft
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
