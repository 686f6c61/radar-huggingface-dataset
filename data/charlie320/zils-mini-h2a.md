# Charlie320/zils-mini-h2a

## Resumen

zils-mini-h2a es un fine-tune del modelo Qwen/Qwen3.5-4B publicado por el usuario Charlie320 dentro del ecosistema Zils, un conjunto de modelos orientados a la toma de decisiones ("decision-model") empleados en la subred 127 de Bittensor. El modelo se presenta como un "cuerpo" (body) para el pool de modelos denominado `d3-mini` (o `z3-mini` en el texto de la model card), es decir, una pieza intercambiable que se combina con otros componentes del sistema Zils. Parte de una media uniforme de dos cuerpos previos del pool y aplica un fine-tune completo sobre las capas 16 en adelante.

El modelo conserva la arquitectura del Qwen3.5-4B original, con aproximadamente 4.539 millones de parámetros en BF16 y un tamaño de repositorio de 9,1 GB. Mantiene la torre de visión del modelo padre, aunque el entrenamiento se centró en los pesos de lenguaje. El fine-tune se realizó sobre elementos de decisión en formato de examen generados con la receta pública de autoría de Zils, a partir de filas de datasets públicos y respuestas de un "teacher" de relay de Zils.

Es relevante ahora porque forma parte de un ecosistema descentralizado de evaluación de modelos (Bittensor) en el que los "cuerpos" se entrenan para tareas de decisión específicas y se comparan mediante exámenes. La licencia Apache 2.0 facilita su reutilización, aunque la información pública sobre capacidades concretas, idiomas y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); incluye torre de visión del modelo padre |
| Parametros totales | 4.539.265.536 (~4,54 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 9,1 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Fine-tune sobre | Media uniforme de dos cuerpos z3-mini + fine-tune completo de capas 16 en adelante |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3.5-4B, con aproximadamente 4,54 mil millones de parámetros, y conserva la torre de visión del modelo padre. El proceso de entrenamiento consistió en partir de la media uniforme de los dos cuerpos vigentes del pool z3-mini y aplicar un fine-tune completo sobre las capas 16 y superiores, con una tasa de aprendizaje de 3e-6 y aproximadamente 60.000 filas de datos. El resto de capas (0 a 15) permanece en el estado promedio de la mezcla inicial.

Los datos de entrenamiento son elementos de decisión en formato de examen generados con la receta pública de autoría de Zils (`scripts/author_exam.py`), producidos por Claude Opus y por un modelo abierto local. Provienen de filas de datasets públicos: splits de entrenamiento de las familias de tareas conocidas y, para las tareas de estilo de dominio nuevo, filas de los pools públicos de tareas de dominio nuevo (archivos de tareas BIG-bench y splits de otros datasets públicos, mayoritariamente de validación y test reservados; se excluyeron las tareas BIG-bench usadas en los exámenes semilla públicos), además de las respuestas públicas del teacher de relay de Zils. No se usaron elementos de exámenes de validadores ni elementos semilla públicos. No se documenta el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento dentro del marco de tareas de decisión de Zils (formato de examen).
- Capacidades heredadas del Qwen3.5-4B base, aunque no se detallan explícitamente en la model card.
- Torre de visión conservada del modelo padre, sin confirmación de que se haya entrenado o validado en esta variante.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Evaluación en subredes de Bittensor: el modelo está diseñado como cuerpo para el pool d3-mini de la subred 127, donde se emplea en exámenes de decisión y comparación entre modelos.
- Investigación sobre fine-tuning selectivo: sirve como caso de estudio de fine-tune parcial (solo capas 16 en adelante) partiendo de una media de pesos, útil para estudiar el efecto de estas técnicas.
- Experimentación con modelos de decisión: adecuado para probar formatos de examen y tareas de decisión generadas con la receta pública de Zils.
- Reproducción de pipelines de autoría de datos: el modelo permite validar la receta `scripts/author_exam.py` y el uso de datos públicos en tareas de dominio nuevo.
- Base para nuevos fine-tunes: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para otros cuerpos del ecosistema Zils.
- Investigación sobre entrenamiento con datos sintéticos: el uso de datos generados por Claude Opus y un modelo abierto local lo hace relevante para estudiar la calidad de datos sintéticos en tareas de decisión.
- Prototipado de sistemas con capacidad de visión: la torre de visión heredada permite experimentar con entradas multimodales, aunque sin garantías de rendimiento documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos, más memoria para activaciones y caché KV; en la práctica, se recomienda al menos 16-24 GB para contextos moderados.
- Cuantización: no se documentan versiones GGUF ni cuantizadas; sería necesario convertir los pesos a otros formatos.
- GPU recomendadas: A100, H100 o RTX 4090 para BF16; GPUs consumer de 16 GB o más podrían funcionar con cuantización, previa conversión.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB requeriría cuantización no publicada.
- Opciones de despliegue: vLLM, TGI o llama.cpp (este último solo tras conversión a GGUF); no se documentan configuraciones oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-h2a | ~4,54 B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4 B | No disponible | No disponible en la informacion | Hugging Face |
| Charlie320/zils-mini-s3l | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| jaysun007/zils-mini-body-m10 | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Información muy escasa: la model card no detalla idiomas, contexto, benchmarks ni capacidades concretas, lo que dificulta evaluar su idoneidad en producción.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-4B y de datos sintéticos generados por modelos, puede heredar sesgos de ambos.
- Riesgo de alucinación: no evaluado; los modelos de ~4 B suelen presentar tasas de alucinación superiores a modelos mayores.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte de que los datos de entrenamiento provienen de datasets públicos cuyos términos deben revisarse antes de reutilizar.
- Fine-tune parcial: solo se entrenaron las capas 16 en adelante, por lo que el comportamiento de las capas inferiores depende de la media de pesos previa.
- Uso previsto muy específico (exámenes de decisión en Bittensor); su rendimiento fuera de ese contexto no está validado.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-h2a
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base jaysun007/zils-mini-body-m10: https://huggingface.co/jaysun007/zils-mini-body-m10
- Modelo base Charlie320/zils-mini-s3l: https://huggingface.co/Charlie320/zils-mini-s3l
