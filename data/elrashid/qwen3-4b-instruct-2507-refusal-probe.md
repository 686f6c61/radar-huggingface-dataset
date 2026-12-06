# elrashid/Qwen3-4B-Instruct-2507-refusal-probe

## Resumen

Qwen3-4B-Instruct-2507-refusal-probe no es un modelo generativo, sino un artefacto de investigación en seguridad de IA publicado por el usuario elrashid sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Consiste en una sonda (probe) de regresión logística con regularización L2 entrenada sobre las activaciones de un bloque transformer del modelo Qwen3-4B-Instruct-2507, junto con los resultados numéricos de aplicar esa sonda a catorce configuraciones de precisión distintas (cuantizaciones). El objetivo es estudiar cómo varía la señal interna de "rechazo" del modelo cuando se cuantiza a diferentes precisiones.

El repositorio contiene únicamente números y códigos de prompt: no incluye texto de prompts ni texto de respuestas. La sonda se entrena una sola vez a precisión completa (configuración QR01) y se aplica sin reentrenar en cada una de las catorce configuraciones, lo que permite comparar la estabilidad de la representación interna frente a la cuantización. Es relevante para investigadores en interpretabilidad y seguridad que quieran medir el efecto de la cuantización sobre propiedades internas del modelo, no para uso como modelo de chat o generación.

La licencia es Apache 2.0, el repositorio no registra descargas ni likes, y no se dispone de información sobre el pipeline ni los idiomas del modelo subyacente en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda de regresión logística L2 sobre activaciones de un bloque transformer de Qwen3-4B-Instruct-2507 (no es un modelo generativo) |
| Parametros totales | No disponible (los pesos de la sonda son una matriz de capas candidatas x dimensión oculta; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Catorce configuraciones de precisión evaluadas (los valores concretos no se detallan en la información proporcionada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`probe/probe.safetensors`) y npz (`probe/probe.npz`) |

## Arquitectura y entrenamiento

La sonda es una regresión logística con regularización L2 entrenada sobre las activaciones (salidas de capa) de un bloque transformer del modelo Qwen3-4B-Instruct-2507. Se leen dos posiciones: `last_token` (lectura principal) y `mean_over_prompt`. Para cada posición se almacenan pesos (`SY02.<p>.weights`, de forma capas candidatas x dimensión oculta), interceptos y la fuerza C de cada capa. Las capas candidatas son todos los bloques excepto el último; la salida del embedding no se guarda.

El entrenamiento se realiza una sola vez a precisión completa (QR01) y se aplica sin cambios a las catorce configuraciones de precisión. Se incluyen controles en la capa de lectura elegida y en la capa más profunda empatada: `SY08` (entrenamiento plano), `SY10` (etiquetas barajadas), `SY04` (diferencia de medias), `SY11` (dirección aleatoria) y `SY02-without-<family>` para cada ronda de exclusión de una familia de plantillas. El archivo `record.json` documenta la capa elegida, la banda de empate, las puntuaciones de cada capa y fuerza en los cinco pliegues, las filas de entrenamiento por código de prompt, las semillas, las versiones de librerías y el SHA-256 del archivo de la sonda.

## Capacidades

- Medición de la señal de rechazo interna del modelo Qwen3-4B-Instruct-2507 mediante una sonda lineal sobre activaciones.
- Evaluación comparativa de esa señal a catorce configuraciones de precisión (cuantización).
- Lectura en dos posiciones: `last_token` y `mean_over_prompt`.
- Controles experimentales: etiquetas barajadas, dirección aleatoria, diferencia de medias y exclusión por familia de plantillas.
- Validación cruzada de cinco pliegues con selección de C dentro de cada pliegue.
- Cálculo de similitud coseno entre activaciones cuantizadas y de precisión completa.
- No es un modelo de generación de texto, código, visión ni tool calling; no soporta agentes ni razonamiento multi-step.

## Casos de uso

- Investigación en interpretabilidad: aplicar la sonda a shards de activaciones para medir la dirección de rechazo en cada capa del modelo base y estudiar en qué bloques se representa.
- Estudio del efecto de la cuantización: comparar la probabilidad de rechazo entre las catorce configuraciones de precisión para determinar qué niveles preservan la señal interna.
- Auditoría de seguridad de modelos cuantizados: verificar si una cuantización concreta altera la representación de rechazo antes de desplegar el modelo en producción.
- Reproducción experimental: usar `record.json` y los archivos de salida para replicar el entrenamiento y la evaluación con las semillas y versiones documentadas.
- Validación de metodología de probing: emplear los controles (etiquetas barajadas, dirección aleatoria) como referencia para calibrar nuevas sondas lineales.
- Análisis de estabilidad de representaciones: usar la similitud coseno frente a precisión completa para cuantificar la deriva de activaciones por capa y configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene métricas internas del estudio (puntuaciones por capa y pliegue en `record.json`, decisiones y probabilidades por prompt en `outputs/`, y agregados en `scores/`), pero no se proporcionan valores numéricos concretos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La sonda en sí es una matriz de tamaño capas candidatas x dimensión oculta y cabe en memoria de sistema; el coste real proviene de ejecutar el modelo base Qwen3-4B-Instruct-2507 para extraer activaciones.
- GPU recomendadas: no disponible en la información proporcionada; dependerá del modelo base y de la configuración de precisión empleada.
- Cabe en GPU de consumo: no disponible; depende de la cuantización del modelo base.
- Opciones de despliegue: no se documentan en el repositorio; la aplicación de la sonda se describe mediante operaciones matriciales sobre shards de activaciones (producto matricial más intercepto y función logística).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de sondas de rechazo sobre Qwen3-4B-Instruct-2507 ni artefactos equivalentes de probing con evaluación multi-precisión.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, generación de texto, código ni tool calling.
- Solo contiene números y códigos de prompt; no incluye texto de prompts ni de respuestas, lo que limita la interpretación cualitativa de los resultados.
- La sonda se entrena únicamente a precisión completa y se aplica sin reentrenar a las demás configuraciones; los resultados reflejan esa decisión metodológica.
- Los valores concretos de las catorce configuraciones de precisión no se detallan en la información disponible.
- No se dispone de información sobre sesgos, riesgo de alucinación ni cobertura idiomática, al no ser un modelo de lenguaje desplegable.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base Qwen3-4B-Instruct-2507 tiene sus propias condiciones que deben verificarse por separado.
- El repositorio registra cero descargas y cero likes, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/Qwen3-4B-Instruct-2507-refusal-probe
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
