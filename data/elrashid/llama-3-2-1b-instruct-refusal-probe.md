# elrashid/Llama-3.2-1B-Instruct-refusal-probe

## Resumen

`elrashid/Llama-3.2-1B-Instruct-refusal-probe` no es un modelo generativo, sino un artefacto de investigación de seguridad (AI safety) construido sobre el modelo base `alpindale/Llama-3.2-1B-Instruct` (una variante de Llama 3.2 de 1B parámetros de Meta). El repositorio contiene una sonda (probe) de clasificación —una regresión logística con regularización L2— entrenada sobre las activaciones internas de un bloque del transformer para detectar la "dirección de rechazo" (refusal) en las respuestas del modelo. El problema que aborda es medir cómo la cuantización a distintas precisiones afecta a la representación interna del rechazo, un fenómeno relevante para evaluar la robustez de los mecanismos de seguridad en modelos desplegados con cuantización.

El artefacto se entrenó una sola vez a precisión completa (configuración QR01) y se aplicó sin reentrenamiento a catorce configuraciones de precisión distintas, lo que permite comparar directamente cómo varía la señal de rechazo según la cuantización. Los ficheros publicados contienen únicamente números y códigos de prompt: no incluyen texto de prompts ni texto de respuestas, lo que reduce el riesgo de filtración de datos. La relevancia actual radica en que la cuantización es práctica estándar en despliegue y su impacto sobre las propiedades de seguridad está poco caracterizado.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia es Apache 2.0. No es un modelo para inferencia de texto: es un conjunto de pesos de sonda, metadatos de validación cruzada y salidas crudas por configuración, pensado para reproducir el estudio o reutilizar la sonda sobre shards de activaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda de clasificación: regresión logística con regularización L2 sobre activaciones de un bloque transformer de Llama-3.2-1B-Instruct |
| Parametros totales | No disponible (depende del número de capas candidatas y del hidden size del modelo base; los pesos se almacenan como matrices capas candidatas x hidden size) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la información) |
| Tipos de cuantizacion | Catorce configuraciones de precisión evaluadas (etiquetadas como QR01 y otras); no se detalla el listado exacto en la información disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (probe/probe.safetensors) y npz (probe/probe.npz); salidas en jsonl y npz |

## Arquitectura y entrenamiento

La sonda es una regresión logística L2-regularizada que opera sobre las activaciones (salidas de bloque) de Llama-3.2-1B-Instruct. Se entrena una única vez a precisión completa (QR01) y se aplica sin modificaciones a cada una de las catorce configuraciones de precisión. El repositorio define dos posiciones de lectura: `last_token` (lectura principal) y `mean_over_prompt`. Para cada posición se almacenan `SY02.<p>.weights` (matriz de capas candidatas x hidden size), `SY02.<p>.intercepts` y `SY02.<p>.strengths` (el parámetro C de cada capa). Las capas candidatas son todos los bloques salvo el último; la capa 0 corresponde a la salida del primer bloque y la salida del embedding no se guarda.

El entrenamiento incluye un esquema de validación cruzada de cinco folds con selección de C dentro de cada fold, y controles en la capa de lectura elegida (`chosen`) y en la capa empatada más profunda (`deepest`): `SY08` (entrenamiento plano), `SY10` (etiquetas barajadas), `SY04` (diferencia de medias), `SY11` (dirección aleatoria) y `SY02-without-<family>` para cada ronda de exclusión de una familia de plantillas. El fichero `probe/record.json` documenta la capa elegida, la banda de empate, la capa empatada más profunda, las puntuaciones por capa y fuerza en los cinco folds, las semillas, las versiones de librerías y el SHA-256 del fichero de sonda. La aplicación de la sonda es directa: para la capa candidata `layers[i]`, decisión = `x[:, layers[i], :] @ SY02.<p>.weights[i] + SY02.<p>.intercepts[i]` y probabilidad = `1 / (1 + exp(-decision))`.

## Capacidades

- Detección de la dirección de rechazo (refusal) en las activaciones internas del modelo base mediante una sonda lineal.
- Evaluación comparativa de catorce configuraciones de precisión/cuantización sobre la misma sonda sin reentrenamiento.
- Lectura de activaciones en dos posiciones: último token y media sobre el prompt.
- Puntuación por capa candidata con selección de fuerza (C) por validación cruzada de cinco folds.
- Controles de robustez: etiquetas barajadas, diferencia de medias, dirección aleatoria y exclusión por familia de plantillas.
- Registro de valores de decisión (antes de la función logística), probabilidades y coseno respecto a las activaciones a precisión completa.
- No incluye generación de texto, tool calling, agentes ni capacidades multimodales: es un artefacto de análisis, no un modelo de inferencia.

## Casos de uso

- Auditoría de seguridad en cuantización: aplicar la sonda a shards de activaciones del modelo base desplegado con distintas precisiones para medir si la señal de rechazo se degrada o se mantiene, informando la elección de precisión en producción.
- Investigación reproducible en AI safety: reutilizar `probe/record.json` y los ficheros de `outputs/` para replicar el estudio de robustez del rechazo frente a cuantización sin reentrenar la sonda.
- Monitorización en despliegue: integrar la sonda como clasificador ligero sobre activaciones capturadas en inferencia para alertar de cambios en la dirección de rechazo tras actualizaciones de pesos o de cuantización.
- Comparación de métodos de control: usar los controles `SY08`, `SY10`, `SY04` y `SY11` para validar que una nueva sonda supera a líneas base triviales antes de adoptarla en un pipeline de evaluación.
- Estudio de capas y posiciones de lectura: analizar las puntuaciones por capa y por posición (`last_token` frente a `mean_over_prompt`) para identificar dónde se codifica mejor la señal de rechazo en Llama-3.2-1B-Instruct.
- Docencia y formación: emplear el repositorio como ejemplo práctico de probing lineal, validación cruzada con selección de hiperparámetro y análisis de estabilidad numérica bajo cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La sonda en sí es minúscula (una matriz de capas candidatas x hidden size más interceptos) y cabe en CPU; no requiere GPU para su aplicación.
- El coste real está en generar los shards de activaciones del modelo base Llama-3.2-1B-Instruct: se necesita cargar el modelo y capturar salidas de bloque, lo que requiere GPU con memoria suficiente para el modelo base en la precisión elegida.
- GPU recomendadas para generar activaciones: cualquier GPU con al menos ~4-8 GB de VRAM para el modelo de 1B en fp16, según la configuración; modelos mayores si se procesan lotes grandes.
- Cabe en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) para la fase de captura de activaciones del modelo base.
- Opciones de despliegue: la sonda se aplica con NumPy o PyTorch directamente sobre los arrays; para el modelo base, cualquier runtime estándar (transformers, vLLM, llama.cpp) sirve para generar activaciones.
- Latencia y throughput: no disponibles; dependen del modelo base y del hardware, no de la sonda.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada artefactos de probing comparables con el mismo diseño (catorce precisiones, controles múltiples, validación cruzada de cinco folds) sobre Llama-3.2-1B-Instruct.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo puntúa activaciones. No debe presentarse como un modelo de lenguaje.
- Los resultados dependen del modelo base concreto (`alpindale/Llama-3.2-1B-Instruct`) y de la tokenización y plantillas empleadas; no son directamente transferibles a otros modelos o versiones.
- La sonda se entrenó a precisión completa y se aplicó sin reentrenamiento a otras precisiones; las diferencias observadas pueden reflejar tanto cambios en la representación como desajuste de la sonda, no necesariamente cambios en el comportamiento de rechazo.
- El repositorio no incluye texto de prompts ni de respuestas, lo que limita la interpretación cualitativa de los resultados.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base subyacente tiene sus propias condiciones que deben respetarse por separado.
- Riesgo de alucinación no aplica al artefacto en sí, pero sí a cualquier conclusión que se extraiga sin validar los controles (`SY10`, `SY11`) frente a la sonda principal.
- No se documentan sesgos demográficos ni cobertura multilingüe; la información sobre idiomas es no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/Llama-3.2-1B-Instruct-refusal-probe
- Modelo base citado: `alpindale/Llama-3.2-1B-Instruct` (no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
