# Charlie320/zils-mini-g4p

## Resumen

zils-mini-g4p es un modelo de decisión de 4.539 millones de parámetros publicado por el usuario Charlie320 en el ecosistema Zils, un pool de modelos orientado a la subred 127 de Bittensor. Se trata de un fine-tune de Qwen/Qwen3.5-4B en el formato de chasis ("chassis layout") del proyecto, distribuido en BF16 con los pesos de lenguaje entrenados y la torre de visión heredada del modelo padre. El modelo está pensado como "cuerpo" (body) para el pool de soups `d3-mini` de Zils, es decir, una pieza candidata a combinarse con otros modelos del mismo pool mediante técnicas de model soup.

La construcción del modelo parte de la media uniforme de dos cuerpos del pool z3-mini, sobre la que se fusionan cuatro ejecuciones de LoRA de rango 64 (learning rate 5e-5, dos épocas, semillas distintas) entrenadas sobre el subconjunto de categoría de lenguaje (10.762 filas) de los datos de entrenamiento. Los datos consisten en ítems de decisión en formato de examen generados con la receta pública de autoría de Zils por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos, incluyendo tareas de BIG-bench y respuestas de un profesor de relevo ("relay teacher") público de Zils.

La relevancia del modelo es acotada y muy específica: se publica con 0 descargas y 0 likes, sin pipeline declarado y sin idiomas especificados, y su utilidad principal es servir como componente evaluable dentro del circuito de soups de Zils/Bittensor. No es un modelo de propósito general listo para producción, sino un artefacto de investigación para experimentación con mezclas de pesos y evaluación en tareas de decisión tipo examen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-4B, layout de chasis Zils) |
| Parametros totales | 4.539.265.536 (4.539 millones) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 9.1 GB |
| Modelo base | Qwen/Qwen3.5-4B, jaysun007/zils-mini-body-m10, Charlie320/zils-mini-s3l |
| Fecha de creacion | 2026-11-14 |
| Fecha de actualizacion | 2026-11-15 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen/Qwen3.5-4B y se presenta en el "chassis layout" de Zils, una disposición interna propia del proyecto que incluye pesos de lenguaje entrenados y una torre de visión procedente del modelo padre. Los pesos se distribuyen en BF16 en safetensors, con un tamaño de repositorio de 9.1 GB coherente con los 4.539 millones de parámetros en precisión completa. No se detalla en la información disponible la longitud de contexto nativa, el vocabulario ni la configuración de capas y cabezas de atención.

El entrenamiento combina dos fases: primero se calcula la media uniforme de los dos cuerpos actuales del pool z3-mini, que actúa como punto de partida; después se entrenan cuatro LoRA de rango 64 con learning rate 5e-5 durante dos épocas y semillas distintas sobre el subconjunto de categoría de lenguaje (10.762 filas), y las cuatro se fusionan de forma uniforme en el punto de partida. Los datos de entrenamiento son ítems de decisión en formato de examen generados con la receta pública `scripts/author_exam.py` por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos: particiones de entrenamiento de las familias de tareas conocidas, filas de pools públicos de tareas de dominio nuevo (archivos de tareas de BIG-bench y particiones de validación/test de otros datasets, excluyendo las tareas de BIG-bench usadas en los exámenes semilla públicos) y respuestas del profesor de relevo público de Zils. El autor declara explícitamente que no se usaron ítems de examen de validador ni ítems semilla públicos.

## Capacidades

- Generación de texto y razonamiento en tareas de decisión con formato de examen, que es el objetivo declarado del fine-tune.
- Capacidades de visión heredadas de la torre del modelo padre (Qwen/Qwen3.5-4B), aunque no se especifica el alcance ni la calidad de las mismas tras el fine-tune.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el autor no declara idiomas soportados.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles en la información proporcionada.
- Participación en model soups: el modelo está diseñado para combinarse con otros cuerpos del pool d3-mini mediante promediado uniforme de pesos.

## Casos de uso

- Evaluación de soups en Zils/Bittensor: el modelo se usaría como cuerpo candidato dentro del pool d3-mini de la subred 127, comparando su rendimiento frente a otros cuerpos del pool en los exámenes de validación del proyecto y seleccionando las mezclas con mejor puntuación.
- Investigación en model merging: dado que se construye a partir de una media uniforme de dos cuerpos más cuatro LoRA fusionados, es un caso de estudio útil para analizar cómo afectan las medias de pesos y la fusión de LoRA al rendimiento en tareas de decisión.
- Experimentación con fine-tuning sobre Qwen3.5-4B: el modelo sirve como referencia de un fine-tune de 4.539 millones de parámetros con LoRA de rango 64 sobre un subconjunto de 10.762 filas, útil para reproducir la receta y medir el impacto del tamaño y la composición del dataset.
- Generación de ítems de examen sintéticos: aunque el modelo está entrenado para responderlos, su familiaridad con el formato de examen de Zils permite usarlo como generador de borradores de ítems que luego se filtran con la receta pública de autoría.
- Pruebas de pipelines de evaluación de decisión: equipos que construyan arneses de evaluación para tareas tipo examen pueden usar este modelo como sujeto de prueba con un tamaño manejable (9.1 GB en BF16) y licencia Apache 2.0.
- Base para posteriores fine-tunes en el ecosistema Zils: al ser un cuerpo del pool, puede servir como punto de partida para nuevas rondas de LoRA o para combinarse con otros modelos del proyecto antes de un entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB para pesos; en 4 bits, alrededor de 3-4 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16; RTX 3090/4080 o superiores para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con margen, y en GPUs de 16 GB con cuantización de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan cuantizaciones GGUF a partir de los safetensors; el repositorio solo contiene pesos en BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-g4p | 4.539 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tune de decisión para el pool Zils d3-mini |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | no disponible | Hugging Face | Modelo base del que hereda arquitectura y torre de visión |
| Charlie320/zils-mini-s3l | no disponible | no disponible | no disponible | Hugging Face | Modelo base y cuerpo previo del mismo pool Zils |
| jaysun007/zils-mini-body-m10 | no disponible | no disponible | no disponible | Hugging Face | Modelo base y cuerpo previo del mismo pool Zils |

La comparación con alternativas fuera del ecosistema Zils no está disponible en la información proporcionada, ya que no se publican resultados de benchmarks que permitan contrastar el rendimiento con modelos de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta análisis de sesgo y los datos de entrenamiento provienen de datasets públicos y de generaciones de Claude Opus y de un modelo abierto local, lo que puede introducir sesgos de esos generadores.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un fine-tune sobre tareas de examen, puede producir respuestas plausibles pero incorrectas en dominios fuera de su distribución de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no se declara y los idiomas soportados no están especificados, por lo que no se puede garantizar un comportamiento multilingüe adecuado.
- Restricciones de licencia: la licencia es Apache 2.0, pero el autor advierte de que el repositorio solo contiene pesos y que deben revisarse los términos de los datasets de origen antes de reutilizarlos; además, el modelo base Qwen3.5-4B puede tener condiciones propias que conviene verificar.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes, no declara pipeline y está concebido como componente de un pool de soups en Bittensor, no como modelo de propósito general; no se recomienda su uso en producción sin una evaluación propia.
- Trazabilidad de datos: el entrenamiento usa ítems generados por Claude Opus y por un modelo abierto local, lo que plantea dudas sobre la reproducibilidad exacta del dataset y sobre posibles solapamientos con datos de evaluación de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-g4p
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base jaysun007/zils-mini-body-m10: https://huggingface.co/jaysun007/zils-mini-body-m10
- Modelo base Charlie320/zils-mini-s3l: https://huggingface.co/Charlie320/zils-mini-s3l
- Receta de autoría de exámenes de Zils (referenciada como `scripts/author_exam.py`): no disponible como enlace directo en la información proporcionada
- Repositorio del proyecto Zils / subred 127 de Bittensor: no disponible en la información proporcionada
