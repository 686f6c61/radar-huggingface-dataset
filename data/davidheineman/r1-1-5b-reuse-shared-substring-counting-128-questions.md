# davidheineman/r1-1.5b-reuse-shared-substring-counting-128-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. Lo publica el usuario davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data", orientada al estudio del reaprovechamiento de datos en el entrenamiento por refuerzo. El adaptador se ha entrenado específicamente para la tarea de conteo de subcadenas compartidas ("shared substring counting") y se presenta como un "teacher" final de LoRA entrenado con 4.096 respuestas sobre un conjunto de 128 preguntas.

No se trata de un modelo de propósito general, sino de un artefacto de investigación: un adaptador de bajo rango que modifica el comportamiento del modelo destilado de DeepSeek-R1 (1.500 millones de parámetros, familia Qwen) para especializarlo en una tarea sintética concreta. Su relevancia es metodológica, no de producto: sirve para estudiar cómo el reciclado de datos y el número de respuestas afectan al aprendizaje por refuerzo en modelos pequeños.

La información pública disponible es muy limitada: no hay licencia declarada, no se especifican idiomas ni resultados de benchmarks, y el repositorio ocupa aproximadamente 0,1 GB, coherente con un adaptador LoRA y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | no disponible (adaptador LoRA; base de 1,5 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only destilado de DeepSeek-R1 sobre la arquitectura Qwen de 1,5 mil millones de parámetros. La contribución del repositorio es un conjunto de matrices LoRA de bajo rango que se cargan con `PeftModel.from_pretrained` junto al modelo base, sin modificar los pesos originales.

Según la model card, el entrenamiento se realizó con aprendizaje por refuerzo (etiqueta reinforcement-learning) y consistió en 4.096 respuestas generadas sobre un pool de 128 preguntas de la tarea "shared substring counting". Se describe como un "teacher" final de LoRA, lo que sugiere un papel dentro de una cadena de destilación o de generación de datos de entrenamiento. No se detallan hiperparámetros, composición del dataset, algoritmo de RL concreto (PPO, GRPO, DPO u otro) ni si hubo fases de supervisión previas. Tampoco se especifica el rango, el alpha ni qué módulos se adaptan.

## Capacidades

- Generación de texto condicionada al adaptador, orientada a resolver la tarea de conteo de subcadenas compartidas.
- Razonamiento paso a paso heredado del modelo base destilado de DeepSeek-R1 (etiquetas think en el modelo original).
- Especialización en una tarea sintética de conteo de subcadenas, no en conocimiento general.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada del adaptador.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles.

## Casos de uso

- Investigación sobre reciclado de datos en RL: el adaptador permite reproducir experimentos en los que se reutilizan 128 preguntas con 4.096 respuestas para medir el efecto del reciclado sobre la convergencia.
- Generación de datos sintéticos para destilación: al actuar como "teacher" LoRA, puede emplearse para producir respuestas de referencia sobre la tarea de conteo de subcadenas que alimenten el entrenamiento de modelos más pequeños.
- Estudio de especialización con LoRA: sirve como caso controlado para analizar cuánto conocimiento de una tarea sintética cabe en un adaptador de bajo rango sobre un modelo de 1,5B.
- Evaluación de sobreajuste en tareas sintéticas: con solo 128 preguntas de origen, es útil para medir hasta qué punto el modelo memoriza frente a generalizar.
- Reproducibilidad de experimentos de science-of-rl-data: el repositorio documenta la configuración (4.096 respuestas, 128 preguntas) para replicar el pipeline con otras tareas.
- Pruebas de infraestructura PEFT: al ocupar unos 0,1 GB, permite validar flujos de carga de adaptadores con `peft` y `transformers` en entornos de desarrollo sin gran coste de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade una sobrecarga mínima; el grueso corresponde al modelo base de 1,5B. En fp16, el base requiere aproximadamente 3 GB de VRAM; en cuantización de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en cuantización y 6-8 GB en fp16.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card); el adaptador puede fusionarse con el base para usarse con vLLM, TGI o llama.cpp tras la conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-shared-substring-counting-128-questions) | LoRA sobre base de 1,5B | no disponible | no disponible | safetensors (PEFT) | Especializado en conteo de subcadenas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible | no disponible en esta ficha | safetensors | Modelo base; capacidades generales de razonamiento |
| Adaptadores LoRA de la misma serie (otras tareas) | LoRA sobre base de 1,5B | no disponible | no disponible | safetensors (PEFT) | Misma metodología, distinta tarea sintética |

La comparación con modelos de propósito general no es significativa: este artefacto está diseñado para una única tarea sintética y no compite en benchmarks estándar.

## Limitaciones y advertencias

- Especialización extrema: entrenado sobre 128 preguntas de una tarea sintética, su utilidad fuera de ese dominio es muy limitada y puede degradar el comportamiento general del base.
- Riesgo de sobreajuste y memorización del pool de 128 preguntas, con escasa generalización a variantes de la tarea.
- Licencia no declarada: no se puede asumir uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no especificados: no hay garantía de comportamiento multilingüe.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad ni de comparación con el modelo base.
- Riesgo de alucinación: inherente al modelo base y no evaluado en este adaptador.
- Naturaleza de investigación: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día; no debe tratarse como un artefacto estable o mantenido.
- Requiere cargar el modelo base completo además del adaptador; el tamaño de 0,1 GB del repo no refleja el coste real de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-shared-substring-counting-128-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de Transformers: https://huggingface.co/docs/transformers
