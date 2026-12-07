# mseo3/klear8b-planswap-rl-v11-s120

## Resumen

klear8b-planswap-rl-v11-s120 es un modelo de lenguaje de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) publicado por el usuario mseo3 en Hugging Face. Se trata de un checkpoint de un proceso de ajuste por refuerzo (RL) sobre una base de la familia Qwen3, según la etiqueta `qwen3` del repositorio. El modelo se distribuye en formato safetensors y en precisión bf16, resultado de un cast exacto desde un guardado en fp32.

El modelo forma parte de una línea de trabajo denominada "Plan-swap point RL", una variante de entrenamiento con recompensa por refuerzo centrada en la planificación y la generación de cuerpo de respuesta. La versión v11 se describe como una revisión "sobre-penalizada" de la v10, en la que se modifica la función de recompensa para distinguir entre estados DONE, UNDER, OFF y OVER en la parte de finalización. El checkpoint corresponde al paso 120 de esta iteración, que se suma a los 40 pasos previos de la v10.

La relevancia de esta ficha es limitada en términos de adopción: el repositorio no registra descargas ni interacciones, no declara licencia ni idiomas, y la model card está orientada a documentar el proceso de entrenamiento más que a describir capacidades de uso general. Aun así, el modelo resulta de interés para investigadores que sigan técnicas de RL aplicadas a la planificación estructurada y a la alineación de respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun etiqueta del repo) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, cast exacto desde fp32) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a un transformer de la familia Qwen3, con aproximadamente 8,2 mil millones de parámetros. El repositorio no detalla la configuración interna (número de capas, dimensiones ocultas, cabezas de atención ni tamaño de vocabulario), por lo que esos datos no están disponibles. El checkpoint se publica como una copia en bf16 de un guardado en fp32, lo que sugiere que el autor prioriza la reproducibilidad del estado de los pesos sobre una optimización de tamaño.

El entrenamiento se enmarca en la línea "Plan-swap point RL v11", fechada el 6 de diciembre de 2026. Según la model card, el proceso parte de RL v10 en el paso 40 (referencia KL y punto de arranque, con optimizador nuevo), de modo que el paso 120 de v11 equivale a un paso total de 160. La configuración hereda de v10 el juez de rúbrica GEPA (evaluación al final del paso sobre el plan, el cuerpo y la siguiente línea de plan), la ventaja de finalización sobre todo el cuerpo con escala de longitud por fila, el hecho de que la siguiente línea de plan no se entrena, 64 puntos por 8 cuerpos, un coeficiente KL de 0,001 y pérdida media por token. La única modificación de v11 es la recompensa de la parte de finalización: DONE 1,0, UNDER 0,5, OFF 0,5 y OVER 0,75, frente a la v10 donde UNDER era 0,5 y el resto 1,0. Las filas de entrenamiento son las de los pasos 41 en adelante de v10, seguidas de las filas que v10 nunca entrenó. El repositorio incluye un MANIFEST.md5 que lista el resto de archivos.

## Capacidades

- Generación de texto en inglés (idioma inferido de la model card, no declarado formalmente).
- Razonamiento estructurado mediante planes: el entrenamiento con recompensa sobre plan, cuerpo y siguiente línea de plan sugiere capacidad para producir y seguir planes explícitos.
- Generación de cuerpo de respuesta condicionada por un plan previo, con control de finalización (estados DONE, UNDER, OFF, OVER).
- No se documentan capacidades de tool calling, function calling ni uso de agentes.
- No se documentan capacidades multimodales (visión, audio) ni modo de pensamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en RL para planificación: el checkpoint permite reproducir y analizar el efecto de la recompensa sobre-penalizada en la finalización de respuestas, comparando con la v10 en el paso 40.
- Evaluación de alineación de respuestas: útil para estudiar cómo varía la tasa de respuestas incompletas (UNDER) o excesivas (OVER) según la función de recompensa.
- Generación de respuestas con estructura de plan: en entornos controlados, el modelo puede emplearse para producir un plan y un cuerpo coherente con él, aprovechando el entrenamiento específico en esa tarea.
- Análisis de estabilidad del entrenamiento: al ser un checkpoint intermedio (paso 120 de v11), sirve para trazar curvas de aprendizaje y divergencia respecto a la referencia KL.
- Experimentos de destilación o inicialización: al estar en bf16 y safetensors, puede cargarse como punto de partida para nuevos ajustes en marcos compatibles con transformers.
- Docencia y divulgación: ejemplo práctico de cómo se documenta un proceso de RL con recompensas descompuestas y jueces automáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 20-24 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB para pesos; en 4 bits, alrededor de 4-5 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4090 o GPUs con 16 GB para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con margen ajustado, y en GPUs de 16 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas); transformers con safetensors para carga directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| klear8b-planswap-rl-v11-s120 | 8,19 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen3-8B (referencia de familia) | ~8 B | no disponible en esta ficha | no disponible | no disponible |
| Modelos de 7-9 B de propósito general | ~7-9 B | variable | variable | amplia |

No se dispone de datos de rendimiento comparables para este checkpoint, por lo que la comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- No se declaran idiomas soportados; la model card está en inglés y no hay evidencia de capacidades multilingües.
- El modelo es un checkpoint intermedio de un proceso de RL experimental, no un modelo final validado; su calidad en tareas generales es incierta.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Sesgos conocidos: no documentados; al derivar de Qwen3, podría heredar sesgos de los datos de preentrenamiento de esa familia.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con ventanas largas.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- La model card está centrada en detalles de entrenamiento y no en instrucciones de uso, lo que aumenta el riesgo de uso incorrecto.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v11-s120
- Checkpoint de referencia v10 s40: https://huggingface.co/mseo3/klear8b-planswap-rl-v10-s40
- Repositorio de árbol de entrenamiento (referencia en model card): plan-swap-rl @ba5b7dfd (no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
