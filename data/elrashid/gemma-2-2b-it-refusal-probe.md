# elrashid/gemma-2-2b-it-refusal-probe

## Resumen

`elrashid/gemma-2-2b-it-refusal-probe` no es un modelo generativo, sino un artefacto de investigación en seguridad de IA: una sonda (probe) de regresión logística regularizada en L2 que se aplica sobre las activaciones internas de `google/gemma-2-2b-it` para medir la "dirección de rechazo" del modelo. El autor (elrashid) entrena la sonda una sola vez a precisión completa (configuración QR01) y la aplica sin reentrenar en catorce ajustes de cuantización distintos, lo que permite estudiar cómo varía la representación interna del rechazo al reducir la precisión numérica.

El repositorio contiene únicamente pesos de la sonda, decisiones, probabilidades y códigos de prompt: no incluye texto de prompts ni de respuestas. Esto lo convierte en un recurso para investigadores que quieran reproducir o auditar el estudio sin exponer datos sensibles, y en una pieza reutilizable para quien ya disponga del *shard* de activaciones del modelo base.

Es relevante ahora porque la cuantización es la vía estándar para desplegar modelos en hardware limitado, y entender si los comportamientos de seguridad (como el rechazo) se preservan a baja precisión es una pregunta abierta en el campo. El modelo base tiene 2.000 millones de parámetros y una ventana de contexto de 8.192 tokens según la documentación pública de Google; el artefacto en sí no añade capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda de regresión logística L2 sobre activaciones de un bloque transformer de `google/gemma-2-2b-it` |
| Parametros totales | No disponible (los pesos de la sonda son una matriz de capas candidatas × dimensión oculta; el modelo base tiene 2.000 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base si se usa con él) |
| Tipos de cuantizacion | Catorce ajustes de precisión evaluados (etiquetados QR01 y sucesivos); el detalle numérico no está en la información disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` y `npz` |

## Arquitectura y entrenamiento

La sonda es una regresión logística con regularización L2 entrenada sobre las salidas de capa (activaciones) de un bloque transformer del modelo Gemma 2 2B IT. Se entrena una única vez a precisión completa (QR01) y se aplica sin modificar en los catorce ajustes de cuantización. Para cada posición de lectura (`last_token`, la principal, y `mean_over_prompt`) se almacenan pesos, interceptos y el hiperparámetro de fuerza C por capa candidata. Se excluye el último bloque de la lista de capas legibles.

El repositorio incluye controles metodológicos: `SY08` (entrenamiento plano), `SY10` (etiquetas barajadas), `SY04` (diferencia de medias), `SY11` (dirección aleatoria) y `SY02-without-<family>` para cada ronda de validación cruzada por familia de plantillas. El `record.json` documenta la capa elegida, la banda de empate, la capa más profunda empatada, las puntuaciones por capa y fuerza en los cinco pliegues, las semillas, versiones de librerías y el SHA-256 del fichero de la sonda. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset de activaciones.

## Capacidades

- Clasificación binaria de activaciones para estimar la probabilidad de rechazo en una posición de lectura dada.
- Lectura en dos posiciones: `last_token` (principal) y `mean_over_prompt`.
- Evaluación por capa: decisión y probabilidad para cada capa candidata (todas menos la última).
- Aplicación a *shards* de activaciones con forma `prompts × capas × dimensión oculta`.
- Cálculo de coseno entre activaciones cuantizadas y de precisión completa.
- Controles de robustez incluidos (etiquetas barajadas, dirección aleatoria, diferencia de medias).
- No genera texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso por sí mismo.

## Casos de uso

- Auditoría de seguridad en cuantización: aplicar la sonda a las activaciones de un modelo Gemma 2 2B IT cuantizado a distintas precisiones para medir si la dirección de rechazo se conserva o se degrada.
- Investigación en interpretabilidad: usar las puntuaciones por capa para localizar en qué bloque se forma la representación del rechazo.
- Validación de pipelines de cuantización: comparar el coseno entre activaciones cuantizadas y de precisión completa como métrica de fidelidad representacional.
- Reproducibilidad de estudios de seguridad: el `record.json` con semillas, versiones y SHA-256 permite replicar el experimento en otro entorno.
- Detección de deriva en despliegues: monitorizar la probabilidad de rechazo de un modelo en producción comparándola con la referencia de precisión completa.
- Formación y docencia: ejemplo práctico de sonda lineal sobre activaciones con controles metodológicos y validación cruzada por familias de plantillas.
- Investigación comparativa entre modelos de la familia Gemma: reutilizar la metodología para estudiar el rechazo en otros tamaños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio contiene métricas internas del estudio (puntuaciones por capa y fuerza en cinco pliegues, decisiones y probabilidades por ajuste de precisión) pero no tablas comparativas con MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- La sonda en sí es minúscula: una matriz de capas candidatas × dimensión oculta más interceptos, cabe en CPU y en cualquier GPU consumer.
- Para generar las activaciones de entrada se necesita ejecutar `google/gemma-2-2b-it`, que en fp16 requiere aproximadamente 4-5 GB de VRAM; en cuantización de 4 bits, alrededor de 1,5-2 GB.
- GPU recomendadas para el modelo base: RTX 3060 12 GB o superior para fp16; cualquier GPU con 8 GB para cuantización 4-bit.
- Cabe en GPU consumer (RTX 3060, RTX 4060, RTX 4090) para el modelo base cuantizado.
- Despliegue del modelo base: llama.cpp, Ollama, vLLM o TGI; la sonda se aplica con NumPy o PyTorch sobre los *shards* de activaciones.
- Latencia y throughput de la sonda: no disponibles; dependen del tamaño del *shard* y del hardware.

## Comparativa con modelos similares

| Artefacto | Tipo | Modelo base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `elrashid/gemma-2-2b-it-refusal-probe` | Sonda lineal sobre activaciones | Gemma 2 2B IT | No disponible | Apache 2.0 | Hugging Face |
| Sondas de rechazo sobre Llama (estudios académicos) | Sonda lineal | Llama 2/3 | No disponible | Varía | No disponible en la información |
| `google/gemma-2-2b-it` | Modelo generativo | — | 8.192 tokens | Gemma Terms | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos artefactos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo clasifica activaciones.
- Requiere acceso al *shard* de activaciones del modelo base, que no se incluye en el repositorio.
- La sonda se entrena a precisión completa y se aplica sin reentrenar en otras precisiones; su validez fuera de ese régimen no está garantizada más allá de lo reportado.
- No se especifican idiomas soportados ni sesgos conocidos.
- El repositorio no contiene texto de prompts ni de respuestas, lo que limita la interpretación cualitativa de los resultados.
- Riesgo de alucinación: no aplica al ser un clasificador, pero las probabilidades deben interpretarse con cautela fuera de la distribución de entrenamiento.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base Gemma 2 se rige por los Gemma Terms, que imponen restricciones adicionales.
- Para producción, verificar compatibilidad de la sonda con la versión exacta del modelo base y de las librerías indicadas en `record.json`.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/gemma-2-2b-it-refusal-probe
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
