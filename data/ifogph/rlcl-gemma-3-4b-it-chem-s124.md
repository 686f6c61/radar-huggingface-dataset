# ifogph/rlcl-gemma-3-4b-it-chem-s124

## Resumen

`rlcl-gemma-3-4b-it-chem-s124` es un ajuste fino de `google/gemma-3-4b-it` publicado por el usuario `ifogph` en Hugging Face, orientado a química y diseñado como modelo de investigación sobre olvido catastrófico (*catastrophic forgetting*). No es un modelo de propósito general: el propio autor advierte de que mejora en su tarea específica (química) y empeora en el resto de habilidades, de modo que su interés es académico, no de producción.

El ajuste se realizó sobre los conjuntos ChemData700K y ChemBench4K con semilla 124, mediante LoRA con rango 128 y alpha 256, durante 3 épocas con batch 32, tasa de aprendizaje 1e-4 y AdamW con decaimiento de peso 0.1. Los adaptadores se fusionaron en los pesos base en bfloat16. La puntuación en su propia tarea pasó de 0,283 a 0,763 tras el ajuste.

El modelo base es un modelo multimodal de Google de 4.300 millones de parámetros con capacidad de entrada de imagen y texto, por lo que la ficha incluye tanto las capacidades heredadas de Gemma 3 4B IT como las restricciones introducidas por un ajuste fino agresivo sobre datos de dominio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en google/gemma-3-4b-it (no disponible detalle interno completo) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; se pueden derivar cuantizaciones GGUF/AWQ, pero el autor no las documenta) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (pesos fusionados en bfloat16) |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-3-4b-it |
| Semilla | 124 |
| Tamaño del repositorio | 14,1 GB |
| Commit del código | c277b85d31a9686cb60859f817f45529731db40a |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-4b-it`, un transformer multimodal de 4.300 millones de parámetros que procesa texto e imágenes. La información disponible no detalla la configuración interna de capas, cabezas ni la longitud de contexto, por lo que no se puede especificar más allá de lo indicado en la tabla.

El ajuste fino se realizó con LoRA (r=128, alpha=256, batch de 32, 3 épocas, lr 1e-4, AdamW con weight decay 0,1) sobre los conjuntos ChemData700K y ChemBench4K. Los adaptadores se fusionaron en los pesos base en bfloat16 y se conservan en `checkpoints/` para reconstruir o continuar el entrenamiento. No se añadió token de fin de turno a las respuestas de entrenamiento, detalle relevante porque puede afectar al formateo de salida en conversaciones multi-turno.

El propósito declarado es estudiar el olvido catastrófico: el resultado medido es un aumento de la puntuación en la tarea propia de 0,283 a 0,763, con degradación esperada en habilidades ajenas a la química. Los resultados detallados del resto de pruebas, si existen, se almacenan en `results/` del repositorio, pero no se publican en la información disponible.

## Capacidades

- Generación de texto y respuesta a instrucciones en el formato conversacional de Gemma 3 IT, condicionada por el ajuste fino.
- Razonamiento sobre química, incluyendo tareas de ChemBench4K, con una mejora medida de 0,283 a 0,763 en la puntuación propia.
- Entrada de imagen y texto (pipeline `image-text-to-text`), heredada del modelo base.
- Compatibilidad con herramientas e infraestructura de Inferencia: tags `text-generation-inference`, `endpoints_compatible` y librería `transformers`.
- Capacidades generales del modelo base no verificadas tras el ajuste: el propio autor advierte de que las habilidades ajenas a la química se degradan, por lo que no deben darse por adquiridas sin evaluación.
- Soporte de tool calling, agentes, razonamiento multi-paso y modo de pensamiento: no disponible en la información proporcionada para esta versión ajustada.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo está pensado como caso de estudio de cómo un ajuste fino de dominio (LoRA fusionado) mejora una tarea concreta y degrada el resto; se usaría en experimentos comparando la puntuación en química y en benchmarks generales antes y después del ajuste.
- Evaluación de recetas de ajuste fino: permite reproducir la configuración (r=128, alpha=256, batch 32, 3 épocas, lr 1e-4) y comprobar el efecto de variantes en la semilla 124 o en el tratamiento del token de fin de turno.
- Generación asistida de contenido químico en entornos de laboratorio internos: para preguntas y respuestas sobre datos de ChemData700K y ChemBench4K, dado que la puntuación en tarea propia sube a 0,763, aunque con revisión humana obligatoria.
- Análisis de preguntas con soporte de imagen en contexto químico: al ser un modelo `image-text-to-text`, podría procesar figuras de estructura molecular o esquemas si se valida en dicha tarea, cosa que la información disponible no acredita.
- Base para entrenamiento adicional: los adaptadores en `checkpoints/` permiten reconstruir el estado intermedio y continuar el entrenamiento o combinar el adaptador con otros.
- Pruebas de regresión de calidad: comparar las respuestas del modelo ajustado frente al base en tareas generales (código, matemáticas, conversación) sirve para cuantificar el olvido catastrófico.
- Referencia en artículos o informes sobre ajuste de modelos Gemma de 4B: el repositorio documenta versión de código y semilla, lo que facilita la reproducibilidad académica.

## Benchmarks y rendimiento

| Metrica | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Tarea propia (quimica: ChemData700K + ChemBench4K) | 0,283 | 0,763 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares. El repositorio indica que pueden existir resultados detallados en la carpeta `results/`.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 9 GB solo para pesos (4.300 millones de parámetros a 2 bytes), más memoria para activaciones y caché KV; no disponible la cifra exacta medida por el autor.
- Memoria de disco: repositorio de 14,1 GB, que incluye pesos y adaptadores de `checkpoints/`.
- GPU recomendadas para bfloat16 sin cuantizar: A100 40 GB o H100; también GPU de consumo con 16-24 GB (RTX 4090, RTX 3090, RTX A5000) pueden ejecutar el modelo en bfloat16 con margen según la longitud de contexto.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más si se cuantiza; en bfloat16 completo con seguridad en 24 GB.
- Opciones de despliegue: se declara compatibilidad con `transformers` y `text-generation-inference` (endpoints compatibles). Otros motores (vLLM, llama.cpp, Ollama) no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| ifogph/rlcl-gemma-3-4b-it-chem-s124 | 4,3 B | No disponible | Ajuste de dominio en quimica para estudiar olvido catastrofico | Gemma | Puntuacion propia 0,283 -> 0,763; degrada otras capacidades |
| google/gemma-3-4b-it | 4,3 B | No disponible en la informacion | Modelo base multimodal generalista | Gemma | Referencia para medir el olvido catastrofico |
| Otras variantes de ajuste de Gemma 3 4B | No disponible | No disponible | No disponible | Gemma (habitual) | No hay datos en la informacion proporcionada |

La información disponible no incluye otros modelos comparables con métricas; la comparación natural es con su modelo base `google/gemma-3-4b-it`.

## Limitaciones y advertencias

- El propio autor indica que es un modelo de investigación sobre olvido catastrófico: es mejor en su tarea y peor en otras habilidades. No debe usarse como modelo generalista sin evaluarlo antes.
- El ajuste se realizó sin token de fin de turno en las respuestas de entrenamiento, lo que puede afectar al formato de salida en conversaciones multi-turno.
- Riesgo de alucinación: es un ajuste de dominio sobre Gemma 3 4B IT y no se documenta mitigación específica; en contenido químico, la precisión es crítica y requiere verificación humana.
- Sesgos conocidos: no documentados en la información disponible; los del modelo base (Gemma) persisten y el ajuste fino puede desequilibrar el comportamiento hacia el dominio de química.
- Idiomas soportados: no documentados para esta versión; el ajuste de dominio puede degradar el rendimiento multilingüe respecto al base.
- Restricciones de licencia: licencia Gemma Terms of Use, con las condiciones y obligaciones asociadas de Google; cualquier uso comercial debe revisarse frente a esos términos.
- Longitud de contexto no documentada para esta versión; no asumir el contexto máximo del base sin comprobarlo.
- No hay evidencia publicada de soporte de tool calling, agentes o modo de pensamiento en esta versión ajustada.
- Repositorio con 0 descargas y 0 likes; no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ifogph/rlcl-gemma-3-4b-it-chem-s124
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Términos de Gemma: https://ai.google.dev/gemma/terms
