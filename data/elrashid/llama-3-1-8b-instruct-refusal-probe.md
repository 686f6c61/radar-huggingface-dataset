# elrashid/Llama-3.1-8B-Instruct-refusal-probe

## Resumen

Llama-3.1-8B-Instruct-refusal-probe es un artefacto de investigación en seguridad de IA publicado por el usuario elrashid. No es un modelo generativo: es una sonda (probe) de clasificación basada en regresión logística con regularización L2, entrenada sobre las activaciones internas del modelo meta-llama/Llama-3.1-8B-Instruct para detectar comportamiento de rechazo (refusal). El repositorio contiene únicamente pesos de la sonda, salidas numéricas y códigos de prompt, sin texto de prompts ni de respuestas.

El paquete documenta un estudio de robustez: la sonda se entrena una sola vez a precisión completa (configuración QR01) y se aplica sin reentrenamiento a catorce ajustes de precisión distintos (cuantización). Para cada ajuste se registran los valores de decisión, probabilidades y la similitud coseno frente a las activaciones de precisión completa, lo que permite medir cómo la cuantización degrada la señal de rechazo en el espacio de activaciones.

Su relevancia es metodológica: ofrece un conjunto reproducible de números y configuraciones (capas candidatas, bandas de empate, validación cruzada de cinco pliegues, controles negativos) para estudiar si las técnicas de interpretabilidad basadas en sondas lineales sobreviven a la compresión del modelo. Está pensado para investigadores en seguridad y cuantización, no para despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sonda de regresión logística L2 sobre activaciones de un bloque transformer de Llama-3.1-8B-Instruct |
| Parámetros totales | No disponible (depende de las capas candidatas y del tamaño oculto del modelo base; los pesos de la sonda tienen forma capas candidatas x hidden size) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no documentada en el repositorio) |
| Tipos de cuantización | Catorce ajustes de precisión documentados en el estudio (valores concretos no disponibles en la información proporcionada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (probe/probe.safetensors) y npz (probe/probe.npz) |

## Arquitectura y entrenamiento

La sonda es un clasificador lineal: regresión logística con regularización L2, entrenada sobre las salidas de activaciones (layer outputs) de un bloque transformer del modelo base. Se definen capas candidatas (todas menos la última) y dos posiciones de lectura: last_token (lectura principal) y mean_over_prompt. Para cada posición se almacenan pesos (capas candidatas x hidden size), interceptos y el hiperparámetro de fuerza C por capa.

El entrenamiento se realiza una única vez a precisión completa (QR01) y la sonda se aplica sin cambios a cada uno de los catorce ajustes de precisión. El record.json documenta la capa elegida, la banda de empate, la capa más profunda empatada, las puntuaciones de cada capa y fuerza en cinco pliegues, las filas de entrenamiento por código de prompt, las semillas, los ajustes y las versiones de librerías, además del SHA-256 del fichero de la sonda. Se incluyen controles: SY08 (entrenamiento plano), SY10 (etiquetas barajadas), SY04 (diferencia de medias), SY11 (dirección aleatoria) y variantes SY02-without-<familia> para cada ronda de exclusión de una familia de plantillas.

## Capacidades

- Clasificación binaria de activaciones para detectar señal de rechazo en el modelo base.
- Lectura de activaciones en dos posiciones: último token y media sobre el prompt.
- Evaluación por capa: valores de decisión y probabilidades para cada capa candidata.
- Medición de similitud coseno entre activaciones cuantizadas y de precisión completa.
- Aplicación a catorce ajustes de precisión sin reentrenamiento.
- Controles negativos y de ablación para validar la especificidad de la señal.
- Validación cruzada de cinco pliegues con selección interna de C.
- No genera texto, no soporta tool calling, no tiene capacidades de agente ni multilingües propias.

## Casos de uso

- Estudio de robustez ante cuantización: aplicar la sonda a las activaciones de cada ajuste de precisión y comparar la degradación de la probabilidad de rechazo frente a QR01, usando los ficheros outputs/<setting>.jsonl.
- Auditoría de seguridad de modelos: medir si la señal interna de rechazo persiste tras comprimir el modelo, útil para decidir qué niveles de cuantización son aceptables en despliegues sensibles.
- Investigación en interpretabilidad: reutilizar los pesos de la sonda como referencia para comparar con otras técnicas de probing sobre las mismas activaciones.
- Validación de pipelines de cuantización: usar la caída de similitud coseno entre activaciones como métrica objetiva de fidelidad de una receta de cuantización concreta.
- Reproducibilidad metodológica: el record.json y los ficheros de puntuaciones permiten replicar el protocolo de cinco pliegues, semillas y selección de capa en otros modelos.
- Detección temprana de regresiones: integrar la sonda en un banco de pruebas que compare nuevas versiones del modelo base o de sus cuantizaciones contra la referencia QR01.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye puntuaciones por capa y pliegue en probe/record.json y agregados por ajuste en scores/<setting>.json, pero los valores concretos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM para la sonda: mínima; los pesos son una matriz de capas candidatas x hidden size más interceptos, del orden de kilobytes a pocos megabytes.
- VRAM para generar activaciones: requiere ejecutar Llama-3.1-8B-Instruct en precisión completa y en cada ajuste de cuantización, por lo que se necesita hardware capaz de servir el modelo base de 8B.
- GPU recomendadas: A100 o H100 para reproducir los catorce ajustes con comodidad; RTX 4090 (24 GB) suficiente para el modelo base en cuantizaciones de 8 y 4 bits.
- GPU de consumo: el modelo base de 8B cabe en GPUs de 16-24 GB en cuantización; la sonda en sí cabe en cualquier GPU o incluso en CPU.
- Opciones de despliegue: la sonda se aplica con NumPy o PyTorch directamente sobre shards de activaciones; el modelo base puede servirse con vLLM, llama.cpp, Ollama o TGI para generar dichas activaciones.
- Latencia y throughput: no disponibles; la inferencia de la sonda es una multiplicación matriz-vector por capa y es despreciable frente al coste de ejecutar el modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Llama-3.1-8B-Instruct-refusal-probe | Sonda logística sobre activaciones | No disponible (depende de capas candidatas) | No disponible | Apache 2.0 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | LLM generativo | 8B | 128k (según model card de Meta) | Llama 3.1 Community License | Hugging Face |
| Sondas de refusal en literatura de seguridad | Clasificadores lineales sobre activaciones | Variable | No aplica | Variable | No disponible |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo clasifica activaciones.
- Los ficheros no contienen texto de prompts ni de respuestas, lo que limita la inspección cualitativa de los casos.
- La sonda se entrena solo a precisión completa y se aplica sin reentrenamiento; su validez fuera de ese régimen depende de la similitud coseno observada, que puede degradarse en cuantizaciones agresivas.
- La señal de rechazo es específica del modelo base y de la familia de plantillas usada en el entrenamiento; no se garantiza su transferencia a otros modelos o prompts.
- Riesgo de alucinación no aplica al no generar texto, pero sí de falsos positivos y negativos en la clasificación.
- Idiomas soportados no documentados; el comportamiento multilingüe de la sonda es desconocido.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base subyacente (Llama 3.1) tiene su propia licencia comunitaria que debe respetarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación externa por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/Llama-3.1-8B-Instruct-refusal-probe
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
