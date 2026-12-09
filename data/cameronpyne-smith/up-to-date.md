# cameronpyne-smith/up-to-date

## Resumen

Up to Date es un modelo de clasificación de tokens (token-classification) desarrollado por cameronpyne-smith, diseñado específicamente para extraer expresiones de fecha de texto en inglés orientadas a la gestión de tareas. El modelo identifica tres tipos de sentimiento temporal: la fecha límite (`due`), la fecha de inicio (`start`) y la recurrencia (`recur`), además de clasificar el tipo de repetición a nivel de frase (`every` o `after`). Su propósito es alimentar sistemas de listas de tareas que necesitan convertir lenguaje natural en fechas de calendario accionables.

Con 6.331.399 parámetros totales y un archivo de aproximadamente 25 MB, el modelo está pensado para inferencia ligera en CPU, con una latencia declarada de unos 17 ms por frase en un procesador de escritorio y sin necesidad de GPU. Esta eficiencia lo posiciona como una alternativa práctica a los modelos generativos de gran tamaño para una tarea acotada y bien definida, donde la precisión por token importa más que la flexibilidad conversacional.

El modelo se distribuye bajo licencia CC BY-SA 4.0, soporta únicamente inglés y se publica como pesos safetensors. Su relevancia radica en que aborda un problema concreto de extracción de entidades temporales con una arquitectura compacta y un rendimiento declarado superior al de modelos generativos mucho mayores en la misma tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de token-classification; detalles de arquitectura no publicados) |
| Parametros totales | 6.331.399 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; inferencia en CPU sin cuantizacion declarada) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su tarea de token-classification. Se trata de un modelo compacto de 6,3 millones de parámetros que emite una etiqueta por palabra (`due`, `start`, `recur` u `O`) y, adicionalmente, un campo `recur_kind` a nivel de frase con valores `every`, `after` o vacío. No se especifican en la model card el número de capas, el tipo de encoder ni la composición exacta del vocabulario.

Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO. La model card sí describe la existencia de un conjunto de validación retenido y un subconjunto "duro" de 200 frases diseñadas para ser difíciles, lo que sugiere una evaluación supervisada por frase completa. No se declaran innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Extracción de expresiones de fecha límite (`due`) en texto en inglés, incluyendo el conector asociado ("by Friday", "before the audit on Friday").
- Detección de fechas de inicio (`start`) cuando la tarea no puede comenzar antes de una fecha ("from Monday", "not before October").
- Identificación de recurrencia (`recur`) con clasificación del tipo de repetición: `every` para calendario fijo y `after` para intervalo contado desde la última ejecución.
- Salida a nivel de palabra (una etiqueta por token) y a nivel de frase (`recur_kind`).
- Distinción entre palabras temporales que son fechas y palabras temporales que describen cosas ("the Friday report", "the monthly budget sheet", "night mode").
- Manejo de abreviaturas y formatos compactos ("w/c 14th").
- Inferencia en CPU sin GPU, con implementaciones de ejemplo en Python (requiere `torch` y `safetensors`) y en Go (solo biblioteca estándar).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Gestión de tareas personales: el modelo convierte entradas de una lista de tareas ("Pay the vet by Friday") en campos estructurados de fecha límite, inicio y recurrencia, que un programa posterior traduce a fechas de calendario.
- Automatización de recordatorios: al extraer `recur` y `recur_kind`, un planificador puede generar recordatorios recurrentes ("Water the plants every 3 days") sin intervención manual.
- Limpieza de títulos de tareas: al identificar y separar las expresiones temporales del resto del texto, el sistema puede eliminar la parte de fecha del título y dejar solo la acción.
- Procesamiento por lotes de correos o notas: con 17 ms por frase en CPU, es viable procesar grandes volúmenes de texto en servidores sin GPU para poblar bases de datos de tareas.
- Integración en asistentes de productividad: el modelo actúa como componente de extracción de entidades temporales dentro de un pipeline mayor, aportando estructura sin depender de un LLM generativo.
- Despliegue en dispositivos de recursos limitados: su tamaño de 25 MB y su inferencia en CPU permiten ejecutarlo en entornos embebidos o de escritorio donde no hay acelerador disponible.
- Filtrado y clasificación de entradas: en un sistema de ingesta de tareas, el modelo puede marcar qué entradas contienen una fecha accionable y cuáles no, antes de pasarlas a etapas posteriores.

## Benchmarks y rendimiento

Los resultados declarados en la model card miden el porcentaje de frases con todas las palabras etiquetadas correctamente en conjuntos de validación retenidos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Conjunto | Up to Date | gpt-5.4 | qwen3.6:35b | gpt-5.4-mini | gpt-5.4-nano |
|---|---|---|---|---|---|
| Validación completa | 96,1% (2.125/2.211) | 82,6% (1.827/2.211) | 79,5% (1.757/2.211) | 77,5% (1.714/2.211) | 67,2% (1.485/2.211) |
| Validación difícil | 95,0% (190/200) | 86,0% (172/200) | 83,0% (166/200) | 81,0% (162/200) | 63,0% (126/200) |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo corre en CPU.
- GPU recomendadas: no aplica; no se declara soporte ni necesidad de GPU.
- Cabe en GPU de consumo: sí, por tamaño (25 MB), aunque el diseño apunta a CPU.
- Opciones de despliegue: scripts de ejemplo en Python (con `torch` y `safetensors`) y en Go (solo biblioteca estándar), incluidos en el repositorio.
- Latencia estimada: aproximadamente 17 ms por frase en un procesador de escritorio, según la model card.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (validación completa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Up to Date | 6,3 M | no disponible | 96,1% | cc-by-sa-4.0 | Hugging Face |
| gpt-5.4 | no disponible | no disponible | 82,6% | propietaria | API |
| qwen3.6:35b | 35 B (aproximado por nombre) | no disponible | 79,5% | no disponible | no disponible |
| gpt-5.4-mini | no disponible | no disponible | 77,5% | propietaria | API |
| gpt-5.4-nano | no disponible | no disponible | 67,2% | propietaria | API |

La comparación procede de la propia model card y evalúa la misma tarea de extracción con un prompt común para los modelos generativos. No se dispone de comparaciones con otros modelos especializados en extracción de fechas.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se declara cobertura de otros idiomas.
- Está especializado en una tarea muy acotada (extracción de fechas para listas de tareas) y no es un modelo generativo ni conversacional.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre datos no descritos, no puede descartarse un sesgo hacia formatos de fecha o expresiones concretas del conjunto de entrenamiento.
- Riesgo de alucinación: al ser un clasificador de tokens, no genera texto libre, pero puede etiquetar incorrectamente palabras temporales ambiguas o pasar por alto formatos no vistos.
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial en productos propietarios.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- No se especifican la longitud de contexto ni el comportamiento con entradas largas o múltiples fechas en una misma frase más allá de los ejemplos de la model card.
- La fecha de creación indicada (2026-12-08) es posterior a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cameronpyne-smith/up-to-date
- Conjunto de validación difícil: https://huggingface.co/cameronpyne-smith/up-to-date/blob/main/hard-validation.jsonl
- Script de ejemplo en Python: https://huggingface.co/cameronpyne-smith/up-to-date/blob/main/up_to_date.py
- Script de ejemplo en Go: https://huggingface.co/cameronpyne-smith/up-to-date/blob/main/up_to_date.go
