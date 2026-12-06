# elrashid/Qwen2.5-1.5B-Instruct-refusal-probe

## Resumen

Qwen2.5-1.5B-Instruct-refusal-probe es un artefacto de investigación en seguridad de IA publicado por el usuario elrashid. No es un modelo generativo autónomo, sino una sonda (probe) de clasificación —una regresión logística con regularización L2— entrenada sobre las activaciones internas del modelo Qwen2.5-1.5B-Instruct para detectar señales de rechazo (refusal) en sus representaciones latentes. El repositorio contiene los pesos de la sonda, los resultados de su aplicación a catorce configuraciones de precisión distintas y los metadatos del experimento.

El valor del artefacto reside en su carácter reproducible y cuantitativo: la sonda se entrena una sola vez a precisión completa (configuración QR01) y se aplica sin reentrenamiento a cada uno de los catorce ajustes de cuantización, lo que permite medir cómo la cuantización degrada la separabilidad lineal de la señal de rechazo en el espacio de activaciones. Los ficheros publicados contienen únicamente números y códigos de prompt; no incluyen texto de prompts ni de respuestas, lo que reduce el riesgo de filtración de datos.

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros desarrollado por Alibaba Qwen, con licencia Apache 2.0. La sonda opera sobre las salidas de un bloque transformer concreto (capa elegida mediante validación cruzada de cinco pliegues) y ofrece dos posiciones de lectura: el último token y la media sobre el prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda: regresión logística L2 sobre activaciones de un bloque transformer de Qwen2.5-1.5B-Instruct. Modelo base: transformer decoder-only |
| Parametros totales | Modelo base: 1.500 millones (1,5B). Sonda: no disponible (matriz de capas candidatas × hidden size, más interceptos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para la sonda. Modelo base Qwen2.5-1.5B-Instruct: no especificado en la información proporcionada |
| Tipos de cuantizacion | Catorce ajustes de precisión evaluados (identificadores QR01 y sucesivos); los detalles numéricos de cada ajuste no están en la información disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`probe/probe.safetensors`) y npz (`probe/probe.npz`); resultados en jsonl y npz |

## Arquitectura y entrenamiento

La sonda es una regresión logística con regularización L2 entrenada sobre las activaciones (salidas de bloque) de Qwen2.5-1.5B-Instruct. Se selecciona una capa de lectura entre todas las capas candidatas (todas menos la última) mediante validación cruzada de cinco pliegues, con una banda de empate y una capa más profunda empatada como referencia. Para cada posición de lectura —`last_token` (lectura principal) y `mean_over_prompt`— se almacenan pesos, interceptos y el valor de C (fuerza de regularización) por capa.

El diseño experimental incluye controles sistemáticos: `SY08` (entrenamiento plano), `SY10` (etiquetas barajadas), `SY04` (diferencia de medias), `SY11` (dirección aleatoria) y `SY02-without-<family>` para cada ronda de exclusión de una familia de plantillas. La sonda se entrena una única vez a precisión completa (QR01) y se aplica sin cambios a los catorce ajustes de cuantización, de modo que cualquier variación en la decisión refleja el efecto de la cuantización sobre las activaciones, no un reajuste del clasificador. El fichero `record.json` documenta la capa elegida, la banda de empate, las puntuaciones por capa y fuerza en los cinco pliegues, las semillas, las versiones de librerías y el SHA-256 del fichero de la sonda.

## Capacidades

- Detección de señales de rechazo en las activaciones internas del modelo Qwen2.5-1.5B-Instruct mediante una puntuación de decisión (valor antes de la función logística) y una probabilidad.
- Lectura en dos posiciones: último token del prompt y media sobre el prompt.
- Evaluación de la robustez de la señal ante catorce ajustes de cuantización distintos, comparando la decisión de la sonda con la de precisión completa mediante similitud coseno de activaciones.
- Controles de validez integrados: etiquetas barajadas, dirección aleatoria, diferencia de medias y exclusión por familia de plantillas.
- Reproducibilidad completa: códigos de prompt, semillas, versiones de librerías y hashes documentados.
- No es un modelo generativo: no produce texto, no soporta tool calling, no tiene modo thinking ni capacidades multimodales.

## Casos de uso

- Investigación en interpretabilidad y seguridad: medir en qué capa y con qué fuerza se linealiza la señal de rechazo en un modelo de 1,5B, usando la sonda como instrumento de diagnóstico reproducible.
- Auditoría de cuantización: comparar la decisión de la sonda entre los catorce ajustes de precisión para determinar si la cuantización preserva o destruye la representación interna del rechazo, con la similitud coseno como métrica de deriva.
- Validación de metodología de probing: los controles incluidos (etiquetas barajadas, dirección aleatoria, exclusión por familia) permiten verificar que la señal detectada no es artefacto del entrenamiento ni de la plantilla de prompt.
- Reproducción de experimentos: el layout de ficheros (pesos, `record.json`, salidas por ajuste, puntuaciones agregadas) permite reconstruir cada número publicado sin acceso al texto de los prompts.
- Desarrollo de clasificadores de seguridad ligeros: la sonda como componente de bajo coste computacional para monitorizar activaciones en tiempo de inferencia, aplicable a pipelines que ya ejecutan Qwen2.5-1.5B-Instruct.
- Estudio comparativo entre posiciones de lectura: evaluar si la señal de rechazo es más separable en el último token o en la media del prompt, informando decisiones de diseño en sistemas de moderación basados en representaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye puntuaciones por capa y fuerza en cinco pliegues en `record.json` y números agregados por ajuste en `scores/<setting>.json`, pero sus valores concretos no se detallan en la información proporcionada.

## Requisitos de hardware

- El modelo base Qwen2.5-1.5B-Instruct requiere aproximadamente 3 GB de VRAM en FP16 para inferencia; la sonda añade un coste despreciable (una multiplicación matricial por capa candidata).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base; para experimentos a gran escala con múltiples ajustes de cuantización se recomienda A100 o H100 por throughput.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más.
- Opciones de despliegue: el modelo base es compatible con vLLM, llama.cpp, Ollama y TGI; la sonda se aplica con NumPy o PyTorch sobre shards de activaciones (formato prompts × capas × hidden size).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-refusal-probe (este) | 1,5B (base) + sonda | No disponible | Sonda de clasificación sobre activaciones | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible en la información | Modelo generativo | Apache 2.0 | Hugging Face |
| Sondas de refusal en literatura de seguridad | No disponible | No aplica | Clasificadores lineales sobre activaciones | Variable | No disponible |

No se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede emplearse para generación de texto, código, matemáticas ni ninguna tarea de inferencia lingüística.
- La sonda está entrenada específicamente sobre Qwen2.5-1.5B-Instruct; aplicarla a otros modelos o a otras versiones requiere reentrenamiento y validación.
- La información sobre los catorce ajustes de cuantización no incluye sus valores numéricos concretos, lo que limita la interpretación externa de los resultados sin descargar los ficheros.
- Los ficheros no contienen texto de prompts ni de respuestas, por lo que no es posible auditar el contenido semántico de las plantillas utilizadas, solo sus códigos.
- No se documentan sesgos conocidos ni tasas de alucinación de la sonda; al ser un clasificador binario, su comportamiento fuera de la distribución de entrenamiento es incierto.
- La licencia Apache 2.0 permite uso comercial, pero el artefacto es un instrumento de investigación, no un componente de producción validado.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/Qwen2.5-1.5B-Instruct-refusal-probe
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
