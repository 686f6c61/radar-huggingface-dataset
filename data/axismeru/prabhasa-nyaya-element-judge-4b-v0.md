# AxisMeru/prabhasa-nyaya-element-judge-4b-v0

## Resumen

prabhasa-nyaya element judge 4B v0 es un ajuste fino supervisado de Qwen/Qwen3-4B desarrollado por AxisMeru para una tarea juridica muy concreta: el juicio por elementos de estatutos de la India. Dado el texto de un estatuto, un escenario factico y una lista de hechos extraidos, el modelo decide para cada elemento normativo si queda acreditado (established) citando el fragmento de hecho que lo sustenta, o si no lo esta (not_established). Es, por tanto, un clasificador generativo de estructura fija, no un asistente juridico conversacional.

El modelo cubre 14 contratos normativos concretos: articulos del Codigo Penal indio (IPC §§ 302, 304A, 376, 378, 379, 380, 384, 390, 392, 405, 415 y 420), la NDPS Act § 22 y la Prevention of Corruption Act § 7. Su relevancia radica en que convierte una tarea de razonamiento juridico abierto en una salida verificable y anclada a spans, lo que facilita la auditoria. El interes practico esta en la mejora medida frente a modelos base mucho mayores en la clase minoritaria (not_established), donde el ajuste pasa de un recall de 0,125 en Qwen3-4B-Base a 0,886.

Se trata de un prototipo de investigacion, no de una herramienta de asesoramiento legal. El autor lo declara explicitamente y limita su alcance a los 14 estatutos entrenados. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino supervisado |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B, sin confirmar) |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso de 4.022 millones de parametros. Sobre esa base se aplica un ajuste fino supervisado con SFTTrainer de TRL 1.13, optimizador AdamW de 8 bits via bitsandbytes, tasa de aprendizaje 2e-5 con schedule coseno, 100 pasos de warmup, 3 epocas, batch size 4 y acumulacion de gradiente 4 (batch efectivo 16), con gradient checkpointing activado. El entrenamiento se ejecuto en una GPU RunPod L40S de 48 GB. No se menciona RLHF ni DPO.

El conjunto de datos consta de 1.463 filas de juicio por elementos procedentes de escenarios de 14 contratos, con ejemplos de profesor de nivel T y pares negativos confundibles. El autor certifica ausencia de fuga: 0 coincidencias de contencion con umbral 0,9 ponderado por IDF frente al conjunto de evaluacion retenido de 1.519 items. La clase minoritaria (not_established) se sobremuestrea 1:1 por epoca y ningun item de evaluacion aparece en entrenamiento. El dataset tiene hash SHA-256 documentado. La innovacion tecnica principal no es arquitectonica sino de formato: la salida obliga a citar el span del hecho que sustenta cada elemento, lo que hace la decision auditable a nivel de fragmento.

## Capacidades

- Juicio por elementos juridicos: clasifica cada elemento de un estatuto como established o not_established.
- Cita de evidencia: en el caso established emite el identificador de hecho y los offsets de inicio y fin del span que lo respalda (formato `established <fact_id>:<start>:<end>`).
- Salida estructurada y determinista: disenada para decodificacion greedy con umbral 0,5, sin few-shots necesarios.
- Manejo de negativos confundibles: entrenado con pares negativos para distinguir elementos no acreditados por hechos superficialmente similares.
- Cobertura multilingue: solo ingles.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo esta orientado a una unica decision por elemento.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Triaje de expedientes penales: dado un escenario factico y los hechos extraidos, el modelo preclasifica que elementos de un articulo del IPC quedan acreditados y cita el span concreto, lo que permite a un revisor humano validar rapidamente la base factica de cada elemento.
- Auditoria de calidad de anotaciones juridicas: en pipelines de etiquetado, el modelo actua como segundo anotador sobre elementos ya marcados y senala discrepancias con la cita de evidencia correspondiente.
- Investigacion academica en NLP juridico: sirve como linea base reproducible para tareas de element-level judgment en derecho indio, con conjunto de evaluacion y hash de datos publicados.
- Extraccion de evidencia para resumenes de caso: los spans citados alimentan sistemas de resumen que necesitan vincular cada conclusion normativa a un fragmento del expediente.
- Deteccion de elementos no sustentados: la alta sensibilidad en la clase not_established (recall 0,886) lo hace util para senalar elementos que la documentacion no respalda, un caso de uso frecuente en revision de escritos.
- Prototipado de asistentes juridicos internos: integrado como componente de decision dentro de un sistema mayor que gestione la conversacion, el modelo aporta la capa de juicio por elemento sin asumir el rol de asesor.
- Control de regresion en pipelines normativos: al ser determinista con decodificacion greedy, se puede usar como test de aceptacion cuando cambian los hechos extraidos o el preprocesado del expediente.

## Benchmarks y rendimiento

Evaluacion sobre 1.519 items retenidos de juicio por elementos, sin few-shots, decodificacion greedy con umbral 0,5 y revision firmada por dos revisores (Track A y Track B).

| Particion | n | Accuracy | Recall established | Recall not_established | Precision not_established |
|---|---|---|---|---|---|
| negatives | 563 | 0,876 | 0,867 | 0,886 | 0,846 |
| full_ir_gold | 956 | 0,948 | 0,948 | no aplica | no aplica |
| overall | 1.519 | 0,921 | no disponible | no disponible | no disponible |

Comparativa de recall en not_established sobre los negativos (misma evaluacion, 6-shots en los modelos base salvo donde se indica):

| Modelo | Recall not_established (negativos) |
|---|---|
| Qwen3-4B-Base | 0,125 |
| Qwen3-4B (post-trained / Instruct) | 0,224 |
| Qwen3-14B-Base | 0,392 |
| Qwen2.5-32B-Base | 0,427 |
| Este modelo (entrenado, sin shots) | 0,886 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, mas cache KV y overhead; en la practica 10-12 GB con contexto moderado.
- Cuantizacion 8 bits: en torno a 4-5 GB de pesos; cuantizacion 4 bits: en torno a 2,5-3 GB, aunque no se publican variantes GGUF oficiales.
- GPU recomendadas: L40S (la usada en entrenamiento), A100, H100 para despliegue de mayor throughput; RTX 4090 y RTX 3090 para inferencia en fp16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en fp16 sin problema y en tarjetas de 12 GB con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (el repo esta marcado como endpoints_compatible) y vLLM; llama.cpp u Ollama requeririan convertir los pesos, no publicados en GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Recall not_established | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| prabhasa-nyaya element judge 4B v0 | 4B | no disponible | Juicio por elementos juridicos (14 estatutos) | 0,886 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4B | no disponible | Generacion general | 0,125 | Apache 2.0 | Hugging Face |
| Qwen3-4B (Instruct) | 4B | no disponible | Generacion general | 0,224 | Apache 2.0 | Hugging Face |
| Qwen3-14B-Base | 14B | no disponible | Generacion general | 0,392 | Apache 2.0 | Hugging Face |
| Qwen2.5-32B-Base | 32B | no disponible | Generacion general | 0,427 | Apache 2.0 | Hugging Face |

La comparativa es asimetrica por diseno: los rivales son modelos generales evaluados con 6 few-shots frente a un modelo especializado sin shots. La ventaja en la clase minoritaria es de 2 a 7 veces el recall de los modelos base, pero no hay comparacion contra otros ajustes finos especializados en derecho indio en la informacion disponible.

## Limitaciones y advertencias

- Cobertura limitada a 14 estatutos (12 articulos del IPC, NDPS § 22 y Prevention of Corruption Act § 7); el rendimiento en cualquier otra norma india no esta probado.
- Prototipo de investigacion: la evaluacion se hizo sobre un conjunto retenido fijo del mismo pipeline de datos, por lo que puede sobreestimar el rendimiento en distribuciones reales distintas.
- No es una herramienta de asesoramiento legal; no debe usarse para decisiones juridicas reales.
- Solo ingles: no soporta otros idiomas, incluidos los idiomas oficiales de la India.
- Riesgo de alucinacion en los spans citados: el formato exige offsets, pero no se documenta validacion automatica de que el span exista en el hecho original.
- Sesgos: no se documentan analisis de sesgo; al entrenarse sobre estatutos penales indios puede heredar sesgos del corpus y de los ejemplos de profesor.
- Licencia Apache 2.0 permite uso comercial, pero la advertencia del autor y la falta de validacion externa desaconsejan produccion sin evaluacion propia.
- Sin variantes cuantizadas publicadas ni datos de latencia, lo que complica la planificacion de despliegue.
- El modelo no es conversacional pese al tag "conversational": su salida esta restringida al formato de juicio por elemento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxisMeru/prabhasa-nyaya-element-judge-4b-v0
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
