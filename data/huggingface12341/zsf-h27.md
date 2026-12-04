# huggingface12341/zsf-h27

## Resumen

zsf-h27 es un modelo de fusión (merge) publicado por el usuario huggingface12341 bajo el identificador `huggingface12341/zsf-h27`. No se trata de un entrenamiento desde cero, sino de un modelo resultante de combinar tres checkpoints existentes mediante la técnica DARE (drop 0,5, lambda 0,5) sobre los pesos de lenguaje de un modelo Qwen3.5-9B, conservando la torre de visión del modelo base. El resultado es un transformer multimodal de aproximadamente 8.390 millones de parámetros, con licencia Apache-2.0 y pesos en formato safetensors.

El modelo pertenece a la categoría que el autor etiqueta como "decision-model" dentro del ecosistema "Zils subnet 127 d3-flash pool", un entorno de trabajo colaborativo donde distintos checkpoints se combinan de forma iterativa. La relevancia de esta ficha es acotada: se trata de una publicación con cero descargas y cero likes en el momento de la consulta, sin model card extendida, sin datos de benchmarks y sin información sobre idiomas soportados. Es, por tanto, un artefacto de investigación interna más que un modelo listo para producción.

La información disponible permite documentar la arquitectura subyacente (heredada de Qwen3.5-9B), el método de fusión y el tamaño exacto de los pesos, pero no permite evaluar su rendimiento real. Cualquier uso en producción debería ir precedido de una evaluación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-9B); fusión DARE de tres checkpoints |
| Parámetros totales | 8.392.695.024 (aproximadamente 8,39 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo solo contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo no se entrena: se construye por fusión de pesos. Según la model card, el punto de partida es un "soup" (media uniforme) de dos checkpoints, `jwcwn/zl-flash-body-1` y `1lock/zils-flash-3006`. Sobre ese soup se aplica DARE (Drop And REscale) con una tasa de descarte de 0,5 y lambda de 0,5, usando como vector de tarea la diferencia entre `apus-ailab/APUS-Reflex-9B` y el modelo padre `Qwen/Qwen3.5-9B`. Los vectores de tarea se calculan únicamente sobre los pesos de lenguaje; la torre de visión se toma del modelo base sin modificar.

La arquitectura resultante es, por tanto, la de Qwen3.5-9B: un transformer multimodal con torre de visión. El recuento real de parámetros en safetensors (8.392.695.024) confirma que el tamaño se mantiene en el rango de 8-9 mil millones, coherente con el padre. No hay información sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones técnicas adicionales, porque el proceso es de fusión y no de entrenamiento. La innovación metodológica es precisamente DARE: enmascarar y reescalar los deltas de pesos para reducir interferencias entre checkpoints al combinar sus capacidades.

## Capacidades

- Generación de texto y razonamiento: heredadas del backbone Qwen3.5-9B, aunque no verificadas en este merge concreto.
- Procesamiento de visión: la torre de visión se conserva del modelo base, por lo que se espera soporte de entrada de imágenes, si bien no hay documentación que lo confirme para este checkpoint.
- Tool calling y function calling: no documentado explícitamente; probablemente heredado del padre, sin garantía.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Modo "thinking": no disponible; no se menciona en la información proporcionada.
- Capacidades especiales: ninguna declarada más allá de la propia naturaleza de fusión DARE.

## Casos de uso

- Investigación sobre técnicas de fusión de modelos: el caso más claro. zsf-h27 sirve como artefacto para estudiar el efecto de DARE (drop 0,5, lambda 0,5) al combinar un soup con un vector de tarea derivado de un modelo de razonamiento, comparando la salida con los checkpoints originales.
- Reproducción de experimentos de merging: al estar publicados los tres modelos fuente y el padre Qwen3.5-9B, se puede replicar la fusión y validar la receta descrita en la model card.
- Evaluación comparativa de checkpoints derivados: útil en pipelines internos de evaluación para medir si la fusión preserva o degrada capacidades del backbone de 9B.
- Prototipado multimodal en local: con 8,39 mil millones de parámetros y pesos safetensors, puede cargarse en GPUs de 24 GB en precisión reducida para pruebas de concepto de visión y lenguaje, siempre con validación propia.
- Base para ajuste fino posterior (fine-tuning): al ser Apache-2.0 y estar en formato transformers, puede servir como inicialización para tareas específicas, aunque conviene partir del padre Qwen3.5-9B si se busca un punto de partida documentado.
- Docencia y divulgación sobre model merging: ejemplo práctico de cómo se construye un modelo por composición de vectores de tarea en lugar de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 16,8 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones a partir del recuento de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100 40 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantización de 8 bits.
- ¿Cabe en GPU de consumo? Sí, en tarjetas de 24 GB en FP16 con contexto limitado, y en tarjetas de 12-16 GB con cuantización de 8 o 4 bits, siempre que se generen las cuantizaciones (no publicadas).
- Opciones de despliegue: transformers (nativo, según la librería declarada); vLLM y TGI serían compatibles si el modelo se ajusta a sus requisitos de arquitectura; llama.cpp/Ollama requerirían conversión a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zsf-h27 | 8,39 B | No disponible | Apache-2.0 | Hugging Face (0 descargas) | Merge DARE de tres checkpoints; sin benchmarks |
| Qwen/Qwen3.5-9B (padre) | ~9 B | No disponible | No disponible en esta ficha | Hugging Face | Modelo base documentado del que hereda arquitectura y visión |
| apus-ailab/APUS-Reflex-9B | ~9 B | No disponible | Apache-2.0 (según la model card) | Hugging Face | Fuente del vector de tarea usado en la fusión |
| jwcwn/zl-flash-body-1 | No disponible | No disponible | Apache-2.0 (según la model card) | Hugging Face | Componente del soup base |

La comparativa se limita a los modelos implicados en la propia fusión, porque no hay datos de rendimiento que permitan contrastar con alternativas de la misma categoría. No se dispone de información sobre modelos comparables externos con la que establecer una comparación rigurosa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que la fusión preserve las capacidades del padre; el rendimiento real es desconocido.
- Modelo sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de que haya sido validado por terceros.
- Documentación mínima: la model card solo describe el método de fusión; no hay información sobre contexto, idiomas, tool calling ni modo de razonamiento.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; no cuantificado para este checkpoint.
- Sesgos: no documentados; se heredan de los checkpoints fuente y del corpus de entrenamiento de Qwen3.5-9B, sin auditoría conocida.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el fichero NOTICE y las licencias de los tres modelos fuente, ya que la model card las declara Apache-2.0 y el cumplimiento debe verificarse en cada caso.
- Cautela en producción: al ser un merge experimental de un pool interno ("Zils subnet 127"), no debería desplegarse sin una evaluación propia exhaustiva en las tareas objetivo.
- La torre de visión se toma del padre sin ajuste; su comportamiento tras la fusión de los pesos de lenguaje no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huggingface12341/zsf-h27
- Modelo base del soup: https://huggingface.co/jwcwn/zl-flash-body-1
- Modelo base del soup: https://huggingface.co/1lock/zils-flash-3006
- Fuente del vector de tarea: https://huggingface.co/apus-ailab/APUS-Reflex-9B
- Modelo padre: https://huggingface.co/Qwen/Qwen3.5-9B
