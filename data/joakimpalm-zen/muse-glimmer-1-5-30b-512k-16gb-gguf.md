# Joakimpalm-Zen/Muse-Glimmer-1.5-30B-512K-16GB-GGUF

## Resumen
Muse-Glimmer 1.5 30B 512K 16GB GGUF es una cuantización mixta (IQ4_XS / Q4_K) en formato GGUF del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario Joakimpalm-Zen. El objetivo declarado es ejecutar un contexto de 524.288 tokens en una GPU discreta de 16 GB apoyándose en memoria del sistema mapeada, mediante el motor Xyntetik Runner 1.30.0 con un único slot. El GGUF almacena 27.854.794.240 parámetros en 16.478.564.640 bytes, sin pesos de visión.

La arquitectura conserva los 52 bloques transformer del modelo original, con 39 capas de atención de ventana deslizante y 13 capas de atención global. Es precisamente ese patrón híbrido el que permite mantener la caché KV de las capas locales en un anillo en GPU (48,9 MB) y derivar a RAM del host la caché Q8 de las 13 capas globales (3,7 GB), además de la tabla de embeddings (1,43 GB). La proyección de VRAM con reserva asciende a 15,68 GB.

El interés actual de esta ficha es doble: por un lado, documenta una técnica de despliegue de contexto ultra largo bajo presupuesto de memoria ajustado; por otro, hay que leerla con cautela, porque las cifras de CUDA son proyecciones del autor, la verificación de calidad se hizo en Metal (Apple), la recuperación de información a 500k tokens queda sin verificar y el repositorio no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida: 39 capas de ventana deslizante y 13 capas de atención global |
| Parámetros totales | 27.854.794.240 (etiquetado como 30B en el nombre de la familia) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 524.288 tokens (incluye plantilla, prompt y respuesta) |
| Tipos de cuantización | Mixta IQ4_XS / Q4_K para pesos; caché KV en Q8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único de 16.478.564.640 bytes) |

Datos adicionales: ancho de feed-forward de 19.968 canales preservado en todos los bloques; tamaño del repo 16,5 GB; pipeline `text-generation`; creado el 2026-12-28.

## Arquitectura y entrenamiento
El modelo es un transformer de 52 bloques que mantiene el patrón de atención original del modelo base: 39 capas con ventana deslizante y 13 capas con atención global sobre todo el historial. La anchura de la capa feed-forward se conserva en 19.968 canales, junto con la codificación posicional y el vocabulario originales. La cuantización P2 no elimina bloques ni reordena capas: los 52 están presentes en el GGUF.

La receta de construcción descrita en la model card aplica un escalado de las entradas de la feed-forward basado en la raíz octava de la media cuadrática de activación de cada canal respecto a la mediana, lo que sugiere un ajuste fino de la calibración mediante imatrix antes de cuantizar. No se detallan en la información disponible los datos de entrenamiento del modelo base, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifica ninguna innovación de decodificación (por ejemplo, decodificación especulativa), que de hecho queda explícitamente fuera del presupuesto de memoria de esta configuración.

## Capacidades
- Generación de texto en modo conversacional (el repositorio está marcado como `conversational` y `endpoints_compatible`).
- Procesamiento de contexto muy largo, hasta 524.288 posiciones declaradas, con atención global sobre el historial completo.
- Recuperación de información dentro del prompt (verificada en prompts en vivo de 6.480 y 19.980 tokens; sin verificar a 500k).
- Ejecución en un único slot con lote de 256 y caché KV en Q8 con anillo en GPU.
- No incluye visión: el archivo no contiene pesos multimodales.
- Soporte de tool calling o function calling: no disponible en la información.
- Capacidades de agentes o razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles en la información.
- Modo de razonamiento extendido o etiquetas think: no disponible en la información.

## Casos de uso
- Análisis de repositorios y documentos extensos: con 524.288 tokens de ventana, se pueden introducir bases de código completas o informes anuales sin trocear, aunque el coste de prompt crece porque las capas globales visitan todo el historial.
- Recuperación de agujas en el pajar sobre conversaciones largas: el autor verificó la recuperación de un número de seguimiento al inicio de prompts de 6.480 y 19.980 tokens, escenario típico de registros de soporte o transcripciones de reuniones.
- Despliegue en estaciones de trabajo con GPU de 16 GB: adecuado para desarrolladores que quieren latencia local y no pueden pagar dos A100; requiere un host de 32 GB de RAM o más para la caché mapeada, el archivo del modelo y el runtime.
- Generación de texto en pipelines de backend compatibles con endpoints: la etiqueta `endpoints_compatible` permite servir el modelo con una API HTTP en el motor indicado, con un solo slot y sin paralelismo.
- Evaluación comparativa de cuantizaciones: el repo incluye informes JSON con métricas de fidelidad (KL medio de 0,0147 y 0,0156 frente al modelo en float32), útiles para reproducir protocolos de validación numérica.
- Auditoría de memoria y planificación de capacidad: los scripts de evaluación (`mapped-16000000000.txt`, `resident-17179869184.txt`) permiten comprobar cuántas capas caben según el presupuesto de VRAM antes de invertir en hardware.
- Investigación sobre atención híbrida: sirve para estudiar el compromiso entre capas locales con anillo y capas globales en RAM, un patrón relevante para otros modelos de contexto largo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible. El autor publica en cambio puertas numéricas de calidad propia sobre corpus fijo, medidas en Metal con caché Q8 y sin fallback a CPU:

| Prueba | Requisito | Observado |
|---|---|---|
| NLL media (puerta fija, 3.609 posiciones a contexto 4.096) | ≤ 1,9930 | 1,98835267 |
| Top-1 en posiciones claras | ≥ 231/232 | 231/232 |
| Top-1 global | ≥ 285/300 | 286/300 |
| KL media frente a float32 (400 posiciones, paso 9) | ≤ 0,05 | 0,014732 |
| Top-1 en claras (400 posiciones) | ≥ 97% | 311/312 (99,68%) |
| KL media frente a float32 (2.000 posiciones, paso 2) | ≤ 0,05 | 0,015644 |
| Top-1 en claras (2.000 posiciones) | ≥ 97% | 1.535/1.539 (99,74%) |

Las posiciones claras se definen como aquellas con margen de logit de referencia superior a 0,5. El autor advierte de que el acuerdo numérico no implica equivalencia en todas las tareas downstream y que no se reivindica ninguna medición de calidad ni velocidad en CUDA.

## Requisitos de hardware
- VRAM proyectada en CUDA: 15.683.835.904 bytes en total, que incluyen 15.036.516.352 bytes de pesos, 48.881.664 bytes de caché local Q8 (39 × (2048 + 256) filas), 61.566.976 bytes de runtime y planificador, y 536.870.912 bytes de margen reservado.
- Memoria del host: 3.707.764.736 bytes para la caché Q8 de las 13 capas globales y 1.428.883.456 bytes para la tabla de embeddings; ambos bloques de caché suman 3.756.646.400 bytes. El autor recomienda un host de 32 GB o más.
- GPU: se asume compute capability 12 con registro de memoria del host disponible. Con 16 GiB y la caché Q8 completa en GPU solo caben 48 de 52 capas; con la caché global mapeada caben 52/52 tanto con 16.000.000.000 bytes como con 16 GiB.
- GPU de consumo: el objetivo declarado es una GPU discreta de 16 GB; un equipo con 16 GB de memoria unificada total queda fuera del objetivo. En M5 Mac de 128 GB la mayor asignación Metal muestreada fue de 20.501.135.360 bytes con lote 4.
- Despliegue: Xyntetik Runner 1.30.0 con `--kv q8 --kv-ring on -c 524288 -b 256 --parallel 1`. Otros motores, múltiples slots, borradores especulativos y asignación plana de KV quedan fuera del presupuesto.
- Throughput y latencia: no disponibles; el autor solo señala que leer memoria mapeada puede limitar la velocidad de decodificación y que los prompts muy largos son caros por la atención global.
- Comprobación previa: `runner --info fit --format json` y verificar `split=52/52` sin campo de fallback; con `RUNNER_GPU_FALLBACK=fail` se evita degradar a CPU de forma silenciosa.

## Comparativa con modelos similares
No hay datos de benchmarks públicos que permitan una comparación cuantitativa con alternativas de 30B de contexto largo. Como referencia estructural:

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 30B 512K (este GGUF) | 27,85 mil millones | 524.288 | IQ4_XS / Q4_K mixta | Apache-2.0 | Repo con 0 descargas y 0 likes en la consulta |
| meta-models/Muse-Glimmer-1.5-30B (base) | 27,85 mil millones (etiquetado 30B) | 524.288 | FP/BF16 sin cuantizar | Según el repo base | Modelo de referencia en Hugging Face |
| Otras cuantizaciones GGUF del mismo base | No disponible | No disponible | No disponible | Apache-2.0 | No disponible |

No se dispone de información sobre modelos de contexto comparable de otros fabricantes en el material proporcionado, por lo que no se ofrece comparación de rendimiento.

## Limitaciones y advertencias
- Las cifras de memoria en CUDA son proyecciones del autor, no mediciones; la calidad, los prompts en vivo y las pruebas de frontera de caché se midieron en Metal.
- La recuperación de información a 500k tokens no está verificada; la prueba real más larga fue un prompt de 19.980 tokens. Las comprobaciones a 524.287 posiciones solo demuestran direccionabilidad y asignación de memoria (202.048 logits finitos).
- Las capas globales visitan todo el historial, por lo que los prompts muy largos son computacionalmente caros y la lectura de memoria mapeada puede reducir la velocidad de decodificación.
- Los 524.288 tokens incluyen la plantilla, el prompt y la respuesta generada; no es un margen libre completo.
- Requiere un host con RAM suficiente (mínimo práctico de 32 GB) y soporte del controlador para registrar memoria del host; los límites de páginas bloqueadas pueden alterar la colocación.
- El repositorio no indica idiomas soportados, ni datos de alucinación o sesgos; el parentesco con el modelo base no permite inferirlos.
- Licencia Apache-2.0 permitida para uso comercial, pero conviene verificar la licencia y los términos del modelo base en su propio repositorio.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-28, mismo día de la consulta: no hay evidencia comunitaria de uso en producción.
- La cuantización mixta IQ4_XS/Q4_K introduce pérdida numérica (KL media en torno a 0,015 frente a float32) que puede afectar a tareas sensibles a la precisión.

## Enlaces
- Hugging Face: https://huggingface.co/Joakimpalm-Zen/Muse-Glimmer-1.5-30B-512K-16GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revisión del modelo base referenciada: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Xyntetik Runner 1.30.0: https://github.com/Joakimpalm-Zen/xyntetik-runner/releases/tag/v1.30.0
- Artículos referenciados en las etiquetas: https://arxiv.org/abs/2306.00978 y https://arxiv.org/abs/2410.10819
