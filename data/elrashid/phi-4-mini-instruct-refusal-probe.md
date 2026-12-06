# elrashid/Phi-4-mini-instruct-refusal-probe

## Resumen

`elrashid/Phi-4-mini-instruct-refusal-probe` no es un modelo generativo, sino un artefacto de investigación en seguridad de IA: una sonda (probe) de regresión logística regularizada L2 entrenada sobre las activaciones internas del modelo `microsoft/Phi-4-mini-instruct`. Su propósito es detectar, a partir de las representaciones ocultas de un bloque del transformer, si una entrada se encuentra en la "dirección de rechazo" aprendida, es decir, si el modelo tiende a rechazar responder. El autor publica los pesos de la sonda, los registros de entrenamiento y las salidas crudas obtenidas en catorce configuraciones de precisión distintas (cuantización), lo que permite estudiar cómo varía la señal de rechazo según el nivel de cuantización.

El valor del artefacto es metodológico: separa la sonda (entrenada una sola vez a precisión completa, QR01) de su aplicación, que se reutiliza sin reentrenar en cada ajuste de precisión. Los ficheros contienen únicamente números y códigos de prompt, sin texto de prompt ni texto de respuesta, lo que reduce el riesgo de filtración de datos. Es relevante para investigadores que trabajan en interpretabilidad, alineamiento y robustez frente a cuantización, y para quienes necesitan un pipeline reproducible de probing sobre activaciones.

El modelo base subyacente es Phi-4-mini-instruct de Microsoft, un transformer decoder-only de la familia Phi-4. La sonda en sí no tiene parámetros generativos: su tamaño es el de una matriz de pesos por capa candidata y posición de lectura, del orden de `capas × hidden_size`. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda de regresión logística L2 sobre activaciones de un transformer (modelo base: Phi-4-mini-instruct) |
| Parametros totales | No disponible (pesos de sonda: matriz capas candidatas × hidden size por posición de lectura) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para la sonda; heredada del modelo base, no especificada |
| Tipos de cuantizacion | Catorce ajustes de precisión evaluados (identificadores QR01, etc.); detalles numéricos no disponibles en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`probe/probe.safetensors`) y npz (`probe/probe.npz`) |

## Arquitectura y entrenamiento

La sonda es una regresión logística con regularización L2 entrenada sobre las salidas de capa (activaciones) de un bloque del transformer de Phi-4-mini-instruct. Se entrena una única vez a precisión completa (configuración QR01) y se aplica sin modificar en los catorce ajustes de precisión. Para cada posición de lectura (`last_token`, la principal, y `mean_over_prompt`) se almacenan pesos, interceptos y el hiperparámetro de fuerza `C` por capa candidata. Las capas candidatas son todas las del modelo salvo la última, y la salida de embeddings no se guarda.

El entrenamiento usa validación cruzada de cinco folds; el registro `probe/record.json` documenta la capa elegida, la banda de empate, la capa más profunda empatada, la puntuación de cada capa y fuerza en los cinco folds, las semillas, las versiones de librerías y el SHA-256 del fichero de sonda. Se incluyen controles: `SY08` (entrenamiento plano), `SY10` (etiquetas barajadas), `SY04` (diferencia de medias), `SY11` (dirección aleatoria) y rondas de exclusión por familia de plantilla (`SY02-without-<family>`). No se especifican en la información proporcionada el número de tokens de entrenamiento ni la composición del dataset de activaciones.

## Capacidades

- Detección de la dirección de rechazo: calcula un valor de decisión y una probabilidad de rechazo a partir de activaciones de una capa concreta.
- Lectura en dos posiciones: `last_token` (token final) y `mean_over_prompt` (media sobre el prompt).
- Evaluación multi-capa: devuelve el valor de decisión de la sonda en todas las capas candidatas para cada prompt y ejecución.
- Análisis de robustez frente a cuantización: compara la señal en catorce ajustes de precisión mediante la similitud coseno con las activaciones a precisión completa.
- Controles estadísticos incorporados: modelos de referencia con etiquetas barajadas, dirección aleatoria y diferencia de medias.
- Reproducibilidad: registro de semillas, hiperparámetros, folds y hashes.
- No genera texto: no es un modelo de lenguaje, sino un clasificador sobre representaciones internas.

## Casos de uso

- Investigación en interpretabilidad: aplicar la sonda a shards de activaciones para localizar en qué capa emerge la señal de rechazo y cómo se distribuye por token.
- Estudio de robustez ante cuantización: ejecutar el mismo probe en los catorce ajustes de precisión y medir la degradación de la probabilidad de rechazo frente a QR01.
- Auditoría de alineamiento: usar la probabilidad de rechazo como señal auxiliar para detectar prompts que activan el comportamiento de negativa del modelo base.
- Validación de pipelines de probing: servir como referencia reproducible (con controles y folds documentados) para comparar nuevas sondas o arquitecturas de lectura.
- Análisis de sesgo de plantilla: las rondas `SY02-without-<family>` permiten evaluar si la sonda generaliza fuera de una familia de plantillas de prompt.
- Docencia y formación: ejemplo completo de entrenamiento, validación cruzada y controles estadísticos sobre activaciones de un LLM open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto incluye métricas agregadas por ajuste de precisión en `scores/<setting>.json` y valores de decisión por prompt en `outputs/<setting>.jsonl`, pero sus cifras no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del tamaño del shard de activaciones que se procese, no de la sonda.
- GPU recomendadas: no disponible; la inferencia de la sonda es una multiplicación matricial y puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, previsiblemente, dado que los pesos de la sonda son una matriz por capa candidata; no se especifican requisitos mínimos.
- Opciones de despliegue: carga directa de safetensors o npz con NumPy/PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada sondas de rechazo comparables publicadas con el mismo esquema de evaluación multi-precisión.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para generar texto, código ni respuestas.
- Depende del modelo base `microsoft/Phi-4-mini-instruct`; la sonda no es transferible a otras arquitecturas sin reentrenamiento.
- Los ficheros no contienen texto de prompt ni de respuesta, por lo que no permiten auditar el contenido de las entradas.
- Los detalles de los catorce ajustes de precisión y sus métricas no están disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica al no generar texto; el riesgo es de mala calibración de la probabilidad de rechazo fuera de la distribución de entrenamiento.
- Sesgos: no documentados; pueden heredarse de la distribución de prompts de entrenamiento y de las plantillas usadas.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base puede tener condiciones propias que deben verificarse.
- Para producción, validar la calibración de la sonda en el dominio objetivo antes de usar sus probabilidades como señal de decisión.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/Phi-4-mini-instruct-refusal-probe
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
