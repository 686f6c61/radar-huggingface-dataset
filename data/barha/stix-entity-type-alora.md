# barha/stix-entity-type-alora

## Resumen

`barha/stix-entity-type-alora` es un adaptador aLoRA (Activated LoRA) sobre el modelo base `ibm-granite/granite-4.1-8b` de IBM, publicado por el usuario barha y orientado a la extracción y clasificación de entidades STIX 2.1 a partir de informes de amenazas (threat intelligence). El adaptador resuelve una tarea concreta de una cadena más amplia de procesamiento de CTI: dado el texto limpio de un pasaje, clasificar una entidad identificada en uno de los 11 tipos STIX definidos (`MALWARE`, `THREAT_ACTOR`, `VULNERABILITY`, etc.) y, en el adaptador hermano `stix_relation`, predecir la relación STIX entre dos entidades.

Técnicamente se trata de un adaptador PEFT con rango 32, alpha 64, aplicado sobre las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down_proj`, activado por la cabecera de asistente (`alora_invocation_tokens` [100264, 78191, 100265]). La decisión de diseño clave es que el adaptador y el modelo base comparten un único prefill, de modo que la clasificación se obtiene por logprobs sobre el conjunto cerrado de etiquetas STIX sin necesidad de generar texto libre. El repositorio ocupa 0,8 GB y la licencia es Apache 2.0.

Su relevancia es acotada pero específica: frente al modelo base solicitado por prompt (0,4558 de precisión en T2 sobre el conjunto de test de AZERG), el adaptador alcanza 0,8248, y 0,886 tras aplicar las reglas de nominalización de la cadena (intervalo [0,842, 0,927] con remuestreo pareado de 2.000 réplicas). Es un ejemplo de ajuste fino muy barato (25,1 minutos de entrenamiento para `stix_entity_type`) que transforma una tarea de generación abierta en una tarea de selección cerrada sobre un vocabulario finito.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Granite 4.1 8B) con adaptador aLoRA (Activated LoRA) sobre q, k, v, o, gate, up y down_proj |
| Parámetros totales | No disponible para el adaptador; el modelo base tiene 8B nominales |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la información del adaptador |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, librería `peft`) |

Datos del adaptador: rango r=32, alpha=64, invocación mediante `alora_invocation_tokens` [100264, 78191, 100265]. Base fijada en la revisión `1504002f650e656a0a3789d99574df12e3e94ed0` de `ibm-granite/granite-4.1-8b`. El repositorio ocupa 0,8 GB.

## Arquitectura y entrenamiento

El adaptador se construye sobre el Granite 4.1 8B de IBM, un transformer de 8.000 millones de parámetros. Sobre él se aplica una Activated LoRA: una LoRA clásica de rango 32 y alpha 64 en las siete proyecciones indicadas, pero cuya activación se dispara mediante una secuencia de tokens de invocación (`alora_invocation_tokens`). Esto permite que el modelo base procese el contexto y, en la misma pasada de prefill, el adaptador active la cabeza de clasificación cuando encuentra la cabecera de asistente. La salida se lee por logprob sobre el conjunto cerrado de las 11 etiquetas STIX (`ATTACK_PATTERN`, `CAMPAIGN`, `COURSE_OF_ACTION`, `IDENTITY`, `INDICATOR`, `INFRASTRUCTURE`, `LOCATION`, `MALWARE`, `THREAT_ACTOR`, `TOOL`, `VULNERABILITY`), evitando la generación autoregresiva y la consiguiente posibilidad de respuestas fuera de dominio.

El entrenamiento usa el split de entrenamiento del dataset `QCRI/AZERG-Dataset` (licencia Apache 2.0; su parte AnnoCTRPlus deriva de AnnoCTR, de Bosch Research, bajo CC BY-SA 4.0). Se filtran todos los pasajes que comparten 8 palabras seguidas con los 34 informes de test de AnnoCTR o con el test de AZERG, y se reservan tres informes completos como conjunto de desarrollo. Se entrenó con batches de 16 y pérdida calculada únicamente sobre la respuesta: 2.339 ejemplos de entrenamiento (2.568 tras el procesado indicado en la model card), 293 actualizaciones y 25,1 minutos de entrenamiento para `stix_entity_type`. No se menciona RLHF, DPO ni ninguna técnica de alineación adicional.

## Capacidades

- Clasificación de entidades STIX 2.1 en un conjunto cerrado de 11 tipos, mediante lectura por logprob.
- Extracción de entidades (`stix_entities`) del pasaje, excluyendo indicadores.
- Predicción de relaciones STIX (`stix_relation`) entre dos entidades, leída por logprob sobre las 32 etiquetas permitidas por STIX para el par de tipos.
- Integración en una cadena de procesamiento de CTI (threat-report lane) junto con la cadena de nominalización de reglas (`lane code rules`) que eleva la precisión en test de 0,825 a 0,886.
- No se reportan capacidades de generación libre, tool calling, agentes, visión, audio ni razonamiento multi-paso: el adaptador está especializado exclusivamente en la tarea de clasificación.
- Capacidades multilingües: no disponibles.
- No se menciona modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- Enriquecimiento de informes de amenazas: clasificar automáticamente entidades nombradas en un informe CTI dentro de los 11 tipos STIX, para construir objetos `stix-entity` de forma consistente; la precisión de 0,825 en test (0,886 con reglas de la cadena) lo hace viable en pipelines de ingesta.
- Población de bases de conocimiento STIX/TAXII: cada pasaje clasificado alimenta un grafo STIX con tipos y relaciones, reduciendo el trabajo manual de analistas de inteligencia.
- Automatización de triaje de vulnerabilidades: identificar entidades de tipo `VULNERABILITY` y `MALWARE` en boletines y avisos para su correlación con CVE y catálogos internos.
- Detección de actores e infraestructura: marcar `THREAT_ACTOR`, `CAMPAIGN` e `INFRASTRUCTURE` para priorizar alertas y vincular informes de distintas fuentes.
- Evaluación comparativa de modelos para tareas CTI: el par base+adaptador sirve como referencia reproducible (mismo prefill, lectura por logprob) frente a modelos con prompt abierto.
- Investigación sobre adaptadores Activated LoRA: el repositorio documenta un caso real de aplicación de aLoRA a una tarea de clasificación cerrada, útil para estudiar el coste/beneficio del ajuste (25,1 minutos, 293 actualizaciones).
- Integración en pipelines de detección de eventos: la salida JSON `{"type": "MALWARE"}` permite un consumo directo por código sin parsers adicionales.

## Benchmarks y rendimiento

Resultados del evaluador oficial de AZERG, sobre 3 informes de desarrollo y 108 pasajes de test de AZERG:

| Tarea | Dev | Test | Notas |
|---|---|---|---|
| T1 F1 (`stix_entities`) | No disponible | No disponible | La model card enumera la métrica pero no aporta valor numérico |
| T2 accuracy (`stix_entity_type`) | 0,9099 | 0,8248 | Base: 0,5541 dev / 0,4558 test |
| T4 accuracy (`stix_relation`) | 0,9110 | 0,6867 | Base: 0,4041 dev / 0,2248 test |
| T2 con reglas de la cadena (test, 11 informes) | — | 0,886 [0,842, 0,927] | Remuestreo pareado, 2.000 réplicas |
| McNemar T2 (adaptador vs. base con prompt) | — | 607 : 28 | Favor del adaptador |

Metadatos de entrenamiento de `stix_entity_type`: 2.339 ejemplos (2.568 tras procesado), 2 épocas, 293 actualizaciones, 25,1 minutos. Para `stix_relation`: 1.284 ejemplos (2.568 tras procesado), 2 épocas, 161 actualizaciones, 16,5 minutos.

Contabilización de respuestas vacías del base: T2 no answer = 181; T4 no answer = 471.

No hay otras benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información del adaptador. El modelo base es de 8B parámetros; el adaptador añade 0,8 GB de pesos en el repositorio.
- GPU recomendadas: no especificadas. Por tamaño del base (8B), cabría en GPUs de 24 GB en cuantizaciones de 16 bits, pero el dato no está confirmado en la model card.
- Cabe en GPU de consumo: no confirmado; depende de la cuantización del base, que no se documenta.
- Opciones de despliegue: el adaptador es PEFT sobre `ibm-granite/granite-4.1-8b`, por lo que es compatible con el ecosistema PEFT; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El único dato de coste es de entrenamiento (25,1 y 16,5 minutos).

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría (adaptadores STIX/CTI sobre Granite o modelos similares).

Comparación interna entre el adaptador y el base con prompt, sobre el conjunto de test de AZERG:

| Configuración | T2 accuracy | T4 accuracy | Respuestas vacías |
|---|---|---|---|
| Base Granite 4.1 8B con prompt | 0,4558 | 0,2248 | T2: 181; T4: 471 |
| Base + aLoRA `stix_entity_type` | 0,8248 | — | — |
| Base + aLoRA `stix_entity_type` + reglas de la cadena | 0,886 | — | — |
| Base + aLoRA `stix_relation` | — | 0,6867 | — |

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para la tarea de clasificación STIX sobre pasajes limpios del dataset AZERG; no se documenta comportamiento fuera de ese dominio.
- Riesgo de sobreajuste al formato de entrada de AZERG: la model card advierte que el turno de usuario debe ser el pasaje tal como lo entrega el script oficial de AZERG, limpio y sin instrucción; desviaciones en el preprocesado pueden degradar la precisión.
- Sesgos conocidos: no disponibles. El dataset AZERG deriva en parte de AnnoCTR (Bosch Research, CC BY-SA 4.0), cuyos sesgos de anotación se propagan al adaptador.
- El rendimiento en relaciones (T4, 0,6867 en test) es notablemente inferior al de tipos (0,8248) y al de dev (0,9110), lo que sugiere una brecha de generalización a informes no vistos.
- Filtrado de datos: se eliminaron pasajes con solapamiento de 8 palabras seguidas con los conjuntos de test de AnnoCTR y AZERG, y se reservaron tres informes como dev; el tamaño efectivo de entrenamiento es pequeño (2.339 y 1.284 ejemplos), con solo 293 y 161 actualizaciones, lo que limita la generalización.
- Licencia Apache 2.0: permite uso comercial, pero la derivación de AnnoCTRPlus bajo CC BY-SA 4.0 introduce obligaciones de atribución y compartición que conviene revisar antes de redistribuir el dataset o los pesos derivados.
- El repo tiene 0 descargas y 0 likes en la fecha de consulta, y la fecha de creación (2026-12-24) es muy reciente, por lo que no hay validación comunitaria ni revisiones independientes.
- No se documentan idiomas soportados; el texto de entrenamiento es presumiblemente predominantemente inglés, pero es una suposición no confirmada.
- La revisión exacta del base fijada (`1504002f...`) debe respetarse; usar otra revisión puede alterar el comportamiento del adaptador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/barha/stix-entity-type-alora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Dataset de entrenamiento: https://huggingface.co/datasets/QCRI/AZERG-Dataset
- No se proporcionan otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
