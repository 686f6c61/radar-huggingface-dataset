# fishsure/Qwen3.5-4B-alfworld-expert

## Resumen

Qwen3.5-4B-alfworld-expert es un ajuste fino de investigación derivado de Qwen/Qwen3.5-4B, publicado por el usuario fishsure en Hugging Face. El modelo se ha entrenado con aprendizaje por refuerzo (RL) sobre ALFWorld, un entorno de tareas textuales con acciones encadenadas, y el checkpoint seleccionado corresponde al paso 250 de un proceso GRPO (Group Relative Policy Optimization). El repositorio incluye pesos y tokenizador exportados para inferencia y para fusion de modelos, pero no contiene estados del optimizador ni datos de entrenamiento.

El modelo cuenta con 4.539.265.536 parámetros en pesos completos (aproximadamente 4,54 mil millones), se distribuye en formato safetensors y ocupa 9,1 GB en el repositorio, lo que sugiere pesos en precisión alta (probablemente bf16 o fp16). La licencia declarada es Apache 2.0, heredada del modelo base. Su relevancia radica en ser un ejemplo de especialización de un modelo pequeño mediante RL en un entorno de agentes, un enfoque cada vez más habitual para mejorar el razonamiento multi-paso sin aumentar el tamaño del modelo.

No se dispone de información sobre la longitud de contexto, los idiomas soportados ni las cuantizaciones publicadas en la model card; estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.539.265.536 (aprox. 4,54 mil millones) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de ajuste | RL con GRPO sobre ALFWorld (checkpoint paso 250) |
| Tamano del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-4B, un transformer denso de aproximadamente 4,54 mil millones de parámetros. El ajuste se ha realizado mediante aprendizaje por refuerzo con GRPO, una variante de optimización de política que compara respuestas dentro de un grupo para estimar ventajas sin necesidad de un modelo crítico separado. El entorno de entrenamiento es ALFWorld, un benchmark de tareas domésticas textuales que requieren planificación y ejecución de acciones multi-paso.

El checkpoint publicado corresponde al paso 250 del entrenamiento. La model card indica que el repositorio contiene el modelo exportado y el tokenizador para inferencia y fusión de modelos, y que no se incluyen el estado del optimizador ni los datos de entrenamiento. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO adicionales, ni innovaciones técnicas específicas más allá del propio proceso GRPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, orientado a entornos de agentes textuales como ALFWorld.
- Planificación y ejecución de secuencias de acciones en tareas domésticas simuladas (el dominio de entrenamiento).
- Capacidad de ajuste por RL que puede mejorar la consistencia en tareas de decisión secuencial.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: sí, es el objetivo del ajuste con GRPO sobre ALFWorld.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Agentes de planificación en entornos textuales: el modelo puede usarse para resolver tareas de ALFWorld o entornos similares donde se requiere encadenar acciones y observar resultados, gracias a su ajuste específico con GRPO.
- Investigación en aprendizaje por refuerzo: sirve como referencia reproducible de un checkpoint GRPO en el paso 250 para comparar curvas de aprendizaje y estrategias de RL en modelos de 4B.
- Evaluación de fusión de modelos: al incluir pesos y tokenizador exportados, puede emplearse como componente en experimentos de model merging con otros ajustes de Qwen3.5-4B.
- Prototipado de agentes conversacionales con acciones: útil para probar pipelines de agentes que necesitan decidir acciones a partir de observaciones textuales.
- Benchmarking de modelos pequeños en tareas de razonamiento secuencial: permite comparar el efecto del RL frente al modelo base Qwen3.5-4B en tareas de planificación.
- Educación y divulgación: ejemplo práctico de cómo especializar un modelo de 4B con RL en un dominio concreto sin aumentar el tamaño del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en bf16/fp16 para los 4,54 mil millones de parámetros (sin contar overhead de activaciones y KV cache). En cuantización de 8 bits, alrededor de 5 GB; en 4 bits, alrededor de 3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100, L40S o RTX 4090 para inferencia en precisión completa; RTX 3090/4090 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en cuantización de 8 bits, y en tarjetas con 8 GB en cuantización de 4 bits (estimación).
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles con modelos safetensors de arquitectura Qwen; no se ha verificado compatibilidad específica con este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-alfworld-expert | 4,54 B | No disponible | Apache 2.0 | Hugging Face (fishsure) | Ajuste RL con GRPO sobre ALFWorld, checkpoint paso 250 |
| Qwen/Qwen3.5-4B | 4,54 B (aprox.) | No disponible | Apache 2.0 | Hugging Face (Qwen) | Modelo base sin ajuste RL específico |
| Otros ajustes de Qwen3.5-4B | Variable | No disponible | Variable | Hugging Face | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks para comparar el rendimiento de este checkpoint frente al modelo base u otras alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un ajuste de Qwen3.5-4B, hereda los sesgos del modelo base, que no se detallan en la model card.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el ajuste RL sobre ALFWorld no garantiza eliminación de alucinaciones fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: no se especifican; se desconoce la ventana de contexto efectiva y los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen3.5-4B y las condiciones de uso de ALFWorld.
- Caveat para producción: es un modelo de investigación (checkpoint paso 250) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación en producción ni benchmarks publicados. El repositorio no incluye estado del optimizador ni datos de entrenamiento, lo que limita la reproducibilidad completa del ajuste.
- El tamaño del repositorio (9,1 GB) sugiere pesos en precisión alta; verificar el formato exacto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/fishsure/Qwen3.5-4B-alfworld-expert
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- ALFWorld (benchmark): no se proporciona enlace en la información disponible
- Paper de GRPO: no se proporciona enlace en la información disponible
