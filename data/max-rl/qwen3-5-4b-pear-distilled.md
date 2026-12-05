# max-rl/Qwen3.5-4B-PEAR-Distilled

## Resumen

Qwen3.5-4B-PEAR-Distilled es un modelo derivado por ajuste fino del modelo base Qwen/Qwen3.5-4B, publicado por el usuario max-rl bajo el pipeline de robótica. El modelo está orientado a tareas de agente encarnado (embodied agent) y manipulación robótica, y sus etiquetas hacen referencia explícita al benchmark LIBERO y a un proceso de destilación denominado PEAR. No se trata, por tanto, de un modelo conversacional generalista, sino de un artefacto especializado para investigación en robótica y planificación motora.

El modelo cuenta con 4.539.265.536 parámetros reales en formato safetensors (aproximadamente 4,54 mil millones), lo que lo sitúa en la franja de modelos pequeños y desplegables en hardware de consumo. Hereda la arquitectura del Qwen3.5-4B original, aunque la model card no detalla modificaciones estructurales específicas introducidas durante el ajuste.

Es relevante ahora porque combina dos tendencias activas: la aplicación de modelos de lenguaje de tamaño medio como planificadores de alto nivel en sistemas robóticos, y el uso de destilación para transferir capacidades de modelos mayores a variantes compactas. El acceso está restringido (gated) en Hugging Face, lo que exige aceptar condiciones antes de la descarga. No se dispone de información sobre licencia ni idiomas soportados en los metadatos públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, cuantificables a FP16/BF16/8-bit/4-bit con herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline declarado | robotics |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,5 mil millones de parámetros. Sobre esa base se ha aplicado un proceso denominado PEAR (el nombre aparece en el identificador del modelo) combinado con destilación. La información pública no especifica si PEAR corresponde a una técnica de poda, a un método de alineación por preferencias, a un esquema de destilación desde un profesor mayor o a una combinación de ellos; tampoco se detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

Las etiquetas del repositorio indican entrenamiento orientado a robótica (robotics), agente encarnado (embodied-agent) y evaluación sobre LIBERO, un benchmark de manipulación con instrucciones en lenguaje natural. Esto sugiere que el ajuste se realizó sobre trayectorias de demostración o pares instrucción-acción propios de entornos simulados de manipulación, aunque no se confirma en la información disponible. No se documentan innovaciones arquitectónicas adicionales como atención lineal, decodificación especulativa o capas SSM.

## Capacidades

- Generación de texto y razonamiento de alto nivel heredados del modelo base Qwen3.5-4B.
- Planificación de tareas para agentes encarnados: descomposición de instrucciones en lenguaje natural en subtareas ejecutables.
- Ajuste específico para manipulación robótica evaluada en LIBERO (según etiquetas del repositorio).
- Destilación de conocimiento desde un modelo profesor (según el nombre del modelo; profesor no especificado).
- Soporte de tool calling y function calling: no confirmado en la información disponible, aunque probablemente heredado del base; verificar antes de usar en producción.
- Capacidades multilingües: no disponibles en los metadatos.
- Capacidades de visión, audio o thinking mode: no disponibles.

## Casos de uso

- Planificación de manipulación en simulación: usar el modelo como planificador de alto nivel que traduce instrucciones tipo "coloca la taza junto al plato" en secuencias de primitivas de acción para un brazo robótico en entornos LIBERO, aprovechando el ajuste específico sobre ese benchmark.
- Investigación en destilación para robótica: emplear el modelo como referencia para estudiar cómo se transfieren capacidades de planificación desde modelos mayores a variantes de 4B, comparando su comportamiento con el Qwen3.5-4B sin ajustar.
- Evaluación comparativa de agentes encarnados: integrarlo en pipelines de evaluación automática sobre tareas de manipulación y medir tasas de éxito frente a otros modelos ajustados al mismo benchmark.
- Prototipado de asistentes de laboratorio: desplegar el modelo en local para generar instrucciones paso a paso en experimentos de robótica educativa, dado su tamaño reducido y su capacidad de ejecutarse en una sola GPU.
- Generación de datos sintéticos de instrucciones: producir descripciones de tareas y trayectorias textuales para aumentar datasets de entrenamiento en robótica, siempre que se valide la calidad de las salidas.
- Base para ajuste adicional: servir como punto de partida para fine-tuning sobre dominios robóticos específicos (por ejemplo, navegación o pick-and-place) gracias a su tamaño manejable y a la disponibilidad de pesos safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las etiquetas mencionan LIBERO como benchmark objetivo, pero no se aportan métricas numéricas de tasa de éxito, MMLU, HumanEval ni otras.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16/FP16, aproximadamente 9 GB de pesos más overhead de activaciones y caché KV (estimación típica de 10-12 GB en total para contextos moderados); en cuantización 8-bit, alrededor de 5-6 GB; en 4-bit, alrededor de 3-4 GB.
- GPU recomendadas: A100 40 GB, H100, L40S para despliegue en producción con contexto largo; RTX 4090 (24 GB) para desarrollo e inferencia en BF16.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 y, en cuantización 4-bit, en GPUs con 8 GB de VRAM como RTX 3070 o superiores.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (tras conversión) y transformers con accelerate.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Acceso |
|---|---|---|---|---|---|
| Qwen3.5-4B-PEAR-Distilled | 4,54 B | no disponible | Robótica / agente encarnado | no disponible | Restringido (gated) |
| Qwen/Qwen3.5-4B | ~4,5 B | no disponible | Propósito general | no disponible en esta ficha | Público |
| OpenVLA (referencia) | ~7 B | no disponible | Manipulación robótica | Apache 2.0 (habitual) | Público |
| RT-2 (referencia) | no disponible | no disponible | Robótica visión-lenguaje-acción | Propietaria (Google DeepMind) | No público |

La comparación con Qwen3.5-4B es la más directa: el modelo PEAR-Distilled es un ajuste del mismo, por lo que comparte tamaño y arquitectura, pero está especializado en robótica y sujeto a acceso restringido. Frente a OpenVLA o RT-2, la diferencia principal es el tamaño (4,5 B frente a 7 B o modelos propietarios) y la orientación a planificación textual más que a control visuomotor directo, aunque esta última afirmación no puede confirmarse con la información disponible.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin verificar las condiciones del repositorio y del modelo base Qwen3.5-4B.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la integración en pipelines automatizados.
- Especialización estrecha: el ajuste está orientado a robótica y LIBERO; su rendimiento en tareas generales de lenguaje puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar instrucciones de acción plausibles pero incorrectas, especialmente en entornos físicos donde los errores tienen consecuencias reales.
- Idiomas soportados no documentados: no se garantiza un comportamiento sólido en castellano ni en otros idiomas distintos del inglés.
- Sesgos: no documentados; al heredar el modelo base, arrastra los sesgos de su dataset de entrenamiento original.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento que respalde su uso en producción.
- Fecha de creación futura en los metadatos (2026-12-05): conviene verificar la autenticidad y procedencia del repositorio antes de confiar en él.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria, lo que aumenta el riesgo de artefactos defectuosos o no reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/max-rl/Qwen3.5-4B-PEAR-Distilled
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Benchmark LIBERO (referencia): https://libero-project.github.io/
