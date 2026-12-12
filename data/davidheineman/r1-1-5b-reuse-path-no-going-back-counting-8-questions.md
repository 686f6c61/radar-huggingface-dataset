# davidheineman/r1-1.5b-reuse-path-no-going-back-counting-8-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, publicado por el usuario davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data". No es un modelo entrenado desde cero, sino un ajuste fino de bajo rango orientado a una tarea muy concreta: el razonamiento sobre un problema de tipo "path no going back counting", es decir, conteo de caminos sin retroceso, con un conjunto de solo 8 preguntas y 4.096 respuestas generadas para el entrenamiento.

El interés del artefacto es experimental y de investigación: forma parte de un estudio sobre reutilización de datos en aprendizaje por refuerzo y sobre cómo destilar comportamiento de un "teacher" LoRA hacia un modelo pequeño. Por tanto, su relevancia no está en el rendimiento generalista, sino en servir como pieza reproducible para analizar dinámicas de entrenamiento con RL y datos sintéticos en modelos de 1.500 millones de parámetros.

Al ser un adaptador y no un modelo completo, hereda la arquitectura, el tokenizador y la ventana de contexto del modelo base DeepSeek-R1-Distill-Qwen-1.5B. El repositorio ocupa aproximadamente 0,1 GB y no cuenta con descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base: DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | Adaptador LoRA de bajo rango; el modelo base tiene 1.500 millones de parametros (no se detalla el numero exacto de parametros entrenables del adaptador) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; al ser un adaptador PEFT en safetensors, se puede combinar con el base en precision completa o cuantizado, pero no se documenta |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen destilado a partir de DeepSeek-R1. El entrenamiento documentado consiste en un ajuste LoRA descrito como "one final LoRA teacher" para la tarea de conteo de caminos sin retroceso, con 4.096 respuestas generadas sobre un pool de 8 preguntas. Esto sugiere un pipeline de generación de datos sintéticos y aprendizaje por refuerzo o destilación, enmarcado en la etiqueta "science-of-rl-data".

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, el rango del adaptador, la tasa de aprendizaje ni si se aplicaron técnicas como RLHF o DPO. La innovación declarada es metodológica (reutilización de datos y destilación de un teacher LoRA), no arquitectónica.

## Capacidades

- Generación de texto condicionada al adaptador, orientada específicamente a resolver problemas de conteo de caminos sin retroceso.
- Razonamiento paso a paso heredado del modelo base DeepSeek-R1-Distill-Qwen-1.5B, que emplea etiquetas think para el razonamiento interno.
- Capacidad de ajuste fino adicional: al ser un adaptador PEFT, puede combinarse con el base y extenderse.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para este adaptador.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode): no documentadas para el adaptador; el modo de razonamiento proviene del base.

## Casos de uso

- Investigación en reutilización de datos para RL: sirve como artefacto reproducible para estudiar cómo un pool pequeño de preguntas (8) y 4.096 respuestas afecta al comportamiento del modelo; adecuado para laboratorios que analizan eficiencia de datos.
- Destilación de teachers LoRA: el adaptador puede emplearse como referencia para comparar la transferencia de conocimiento desde un teacher hacia estudiantes de menor capacidad.
- Evaluación de sobreajuste en tareas acotadas: al entrenarse sobre un conjunto muy reducido, es útil para medir memorización frente a generalización en tareas de conteo.
- Reproducción de experimentos de "science-of-rl-data": encaja en pipelines de investigación que necesitan adaptadores ligeros sobre modelos de 1,5B para iterar rápido.
- Prototipado de razonamiento matemático acotado: permite probar respuestas de conteo combinatorio en entornos de bajo coste computacional.
- Docencia y divulgación: sirve para ilustrar el flujo completo de PEFT con PeftModel y AutoModelForCausalLM sobre un modelo base pequeño.
- Base para ajustes posteriores: al ser un adaptador, puede combinarse con otros LoRA o continuar el entrenamiento para tareas relacionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B requiere aproximadamente 3-4 GB en FP16 y en torno a 1-2 GB en cuantización de 4 bits; el adaptador añade un coste marginal (repositorio de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el base en FP16; A100 o H100 no son necesarias para este tamaño, aunque pueden usarse para lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, especialmente con cuantización.
- Opciones de despliegue: transformers con PEFT (PeftModel), llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF, y vLLM si se fusionan los pesos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-path-no-going-back-counting-8-questions) | Adaptador sobre base de 1,5B | No disponible | LoRA experimental para conteo de caminos | No disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible | Modelo base destilado de razonamiento | No disponible en esta ficha | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B | 1,5B | 32.768 tokens (referencia de la familia Qwen2.5) | Modelo generalista | Apache 2.0 (referencia) | Hugging Face |
| SmolLM2-1.7B | 1,7B | 8.192 tokens (referencia) | Modelo pequeño generalista | Apache 2.0 (referencia) | Hugging Face |

Las filas de Qwen2.5-1.5B y SmolLM2-1.7B se incluyen como referencia de categoría; los datos de contexto y licencia de esos modelos no provienen de la información proporcionada para este repositorio y deben verificarse en sus fichas respectivas.

## Limitaciones y advertencias

- El adaptador está entrenado sobre un pool de solo 8 preguntas y 4.096 respuestas, lo que implica un riesgo alto de sobreajuste y de memorización de esas preguntas concretas.
- No se documentan sesgos conocidos, pero al derivar del modelo base hereda los sesgos de este.
- Riesgo de alucinación: elevado en tareas fuera del dominio de conteo de caminos, dado el ajuste tan específico.
- Limitaciones de contexto e idioma: no disponibles; se heredan del modelo base y no se especifican.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no puede asumirse uso comercial sin verificar la del modelo base y la del adaptador.
- No es un modelo listo para producción: es un artefacto de investigación con cero descargas y sin validación externa.
- El uso requiere cargar el modelo base por separado y fusionar o aplicar el adaptador con PEFT; no es un checkpoint autónomo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-path-no-going-back-counting-8-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://huggingface.co/docs/peft
- Documentación de Transformers: https://huggingface.co/docs/transformers
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
