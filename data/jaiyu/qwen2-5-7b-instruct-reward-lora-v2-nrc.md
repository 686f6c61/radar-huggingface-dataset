# jaiyu/Qwen2.5-7B-Instruct-reward-lora-v2-NRC

## Resumen

`jaiyu/Qwen2.5-7B-Instruct-reward-lora-v2-NRC` es un adaptador LoRA (PEFT) publicado por el usuario jaiyu sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. No es un modelo completo, sino un conjunto de pesos incrementales que especializa al Qwen2.5-7B-Instruct en una tarea concreta de regresión: asignar una puntuacion de 1 a 7 a palabras individuales segun su grado de "preocupacion" o motivacion, segun el esquema de anotacion del dataset WorryWords.

El adaptador se ha entrenado con 4.313 ejemplos de entrenamiento y 479 de validacion, reservando 1.000 palabras de test nunca vistas durante el entrenamiento ni la seleccion de hiperparametros. En ese conjunto de test alcanza un MAE de 0,409 y una correlacion de Pearson de 0,873, con un regimen de decodificacion greedy y un prompt zero-shot fijo. El modelo base aporta la arquitectura transformer decoder-only de 7,6 mil millones de parametros y una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 en la familia Qwen2.5).

Su relevancia es metodologica mas que de producto: ilustra un caso reproducible y bien documentado de fine-tuning con LoRA (r=8, alpha=16, solo proyecciones de atencion) para convertir un LLM generativo en un evaluador numerico de palabras, con trazas de validacion por epoch y seleccion de checkpoint explicitas. Las descargas y likes son minimos (27 y 0 en el momento de la consulta), por lo que debe tratarse como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | Modelo base: 7,6 mil millones (Qwen2.5-7B); adaptador LoRA: no disponible (r=8 sobre q_proj, k_proj, v_proj y o_proj) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-7B-Instruct; el entrenamiento del adaptador se hizo con max_length=1024 |
| Tipos de cuantizacion | No especificados por el autor; el adaptador se distribuye en safetensors y puede cargarse sobre el base en bfloat16, float16 o cuantizado (GPTQ/AWQ/GGUF) segun soporte de PEFT y vLLM |
| Idiomas soportados | No disponible en la model card; el modelo base Qwen2.5 soporta principalmente ingles y chino, con cobertura multilingue parcial |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se inyecta en las cuatro proyecciones de atencion del transformer de Qwen2.5-7B-Instruct (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango 8, alpha 16 y dropout 0,0. No se modifican las capas MLP ni las de normalizacion. El entrenamiento emplea tasa de aprendizaje 1e-4 con planificador constante, batch efectivo 16 (batch 2 x acumulacion de gradientes 8), semilla 42 y tres epocas planificadas y ejecutadas sobre splits filtrados por NRC (`data/splits_nrc`), con 4.313 ejemplos de entrenamiento para la tarea de reward.

La seleccion del checkpoint se hizo de forma coordinada entre seis ejecuciones (tres modelos x dos tareas) eligiendo la epoca 3 como punto comun; en validacion (n=479) la epoca 3 obtiene MAE 0,400, RMSE 0,499, Pearson 0,879 y Spearman 0,882, frente a MAE 0,423 en la epoca 2 y 0,461 en la epoca 1. El prompt de entrenamiento es el "zero-shot prompt 0" del experimento de rating del 2026-07-13 (`qwen_prompt0.json`), con mensajes de sistema y usuario que contienen `Word: <word>`, y la decodificacion es greedy, equivalente a temperatura 0. La respuesta esperada tiene el formato `{"<word>": <rating>}`. No se documenta uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Clasificacion/regresion de palabras con puntuacion ordinal de 1 a 7 orientada a la tarea de "reward" o motivacion del esquema WorryWords.
- Salida estructurada en JSON con el formato `{"<word>": <rating>}`, lo que facilita el parseo programatico.
- Evaluacion determinista gracias a la decodificacion greedy, adecuada para pipelines que requieren reproducibilidad.
- Hereda del modelo base Qwen2.5-7B-Instruct las capacidades generales de generacion de texto, razonamiento, codigo y matemeticas, aunque el adaptador puede degradar el comportamiento general al estar especializado en una unica tarea.
- Herramientas de agentes y tool calling: disponibles en el modelo base, no validadas en el adaptador.
- Capacidades multilingues: no documentadas para el adaptador; dependen del base.
- No se documentan capacidades de vision, audio, modo thinking ni etiquetas think.

## Casos de uso

- Anotacion asistida de lexico emocional: dada una lista de palabras, el adaptador devuelve una puntuacion 1-7 que puede usarse como preanotacion para revisores humanos, reduciendo el coste de anotacion de datasets tipo WorryWords con un MAE de 0,409 frente a la media de anotadores.
- Filtrado y ordenacion de candidatos en investigacion: puntuar vocabulario de forma masiva (miles de palabras) para construir listas ordenadas por carga emocional antes de pasar a experimentos con humanos.
- Generacion de rasgos para modelos posteriores: usar la puntuacion como feature numerica en clasificadores o analisis de sentimiento a nivel de palabra o de conjunto de palabras.
- Validacion de pipelines de anotacion: comparar anotadores automaticos o humanos frente a una referencia reproducible con metricas de correlacion (Pearson 0,873, Spearman 0,869) y error absoluto.
- Experimentos academicos de calibracion de LLMs: emplear el prompt y el adaptador como baseline reproducible para estudiar cuantizacion, cambios de prompt o effectos de decodificacion sobre tareas de regresion ordinal.
- Servicio interno de bajo volumen: desplegar el adaptador junto al base en un endpoint de vLLM o TGI (con soporte LoRA) para consultas esporadicas de puntuacion desde un backoffice o una hoja de calculo.
- Auditoria de calidad de datasets: detectar anotaciones atipicas en un corpus existente comparando la puntuacion humana con la prediccion del adaptador y revisando los mayores residuos.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test (1.000 palabras no vistas):

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Test | 1000 | 0,409 | 0,519 | 0,873 | 0,869 |
| Validacion (seleccion, epoca 3) | 479 | 0,400 | 0,499 | 0,879 | 0,882 |
| Validacion (epoca 2) | 479 | 0,423 | 0,527 | 0,874 | 0,868 |
| Validacion (epoca 1) | 479 | 0,461 | 0,575 | 0,869 | 0,867 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. Las metricas corresponden a la prediccion frente a la media de anotadores humanos en escala 1-7, calculadas con la misma formula que `jev_pipeline.metrics.compare_predictions`.

## Requisitos de hardware

- VRAM estimada para el modelo base en bfloat16: en torno a 15-16 GB solo para pesos, mas 2-4 GB adicionales para KV cache y activaciones segun longitud de prompt y batch. El adaptador LoRA anade una cantidad despreciable de memoria (r=8).
- Con cuantizacion de 8 bits el base ronda 8-9 GB; con cuantizacion de 4 bits, aproximadamente 5-6 GB.
- GPU recomendadas para el base sin cuantizar en produccion: A100 40 GB, H100 80 GB, L40S o A10G de 24 GB. En consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede ejecutar el base en bfloat16 con secuencias cortas (1024 tokens, como en entrenamiento).
- En cuantizacion 4 bits caben GPU consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080) con contexto reducido.
- Opciones de despliegue: PEFT + transformers (unico metodo documentado por el autor), vLLM con soporte de adaptadores LoRA multi-tenant, TGI con LoRA, o exportacion a GGUF para llama.cpp y Ollama si se fusiona o se convierte el adaptador junto al base.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el formato de salida (un objeto JSON con una puntuacion), con decodificacion greedy la generacion es muy corta, por lo que el cuello de botella es el prefill del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaiyu/Qwen2.5-7B-Instruct-reward-lora-v2-NRC | Base 7,6B + LoRA r=8 | 32.768 en base, entrenado a 1024 | MAE 0,409, Pearson 0,873 (test, n=1000) | Apache-2.0 | Hugging Face (adapter solo) |
| Qwen/Qwen2.5-7B-Instruct (base zero-shot) | 7,6B | 32.768 | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| Otros adaptadores del mismo autor (task de motivacion, splits NRC) | Base 7,6B + LoRA | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Modelos de regresion lexica clasica (p. ej. regresion sobre embeddings) | No disponible | No aplica | No disponible | No disponible | No disponible |

No se han publicado en la informacion disponible los numeros del base sin adaptador ni de alternativas de la misma tarea, por lo que no puede cuantificarse la mejora frente a zero-shot puro.

## Limitaciones y advertencias

- El adaptador no incluye los pesos del base: requiere descargar `Qwen/Qwen2.5-7B-Instruct` (unos 15 GB en bf16) y cargarlo con PEFT; el repositorio del adaptador ocupa practicamente 0 GB.
- La especializacion en una tarea muy estrecha (puntuacion 1-7 de palabras) puede degradar el comportamiento conversacional del base si el LoRA se deja activo para otras tareas; se recomienda usarlo con el prompt exacto de entrenamiento o desactivarlo para uso general.
- El prompt es rigido: fue entrenado con el "zero-shot prompt 0" del experimento del 2026-07-13 y con el formato `Word: <word>`; cambios en la plantilla de chat o en el formato de salida pueden alterar las puntuaciones.
- La salida es un JSON con un unico campo numerico; no se documenta estimacion de incertidumbre ni intervalos de confianza, por lo que una prediccion puntual no refleja el grado de desacuerdo entre anotadores.
- Riesgo de sesgo dependiente del dataset WorryWords y del filtrado NRC: las palabras del lexico NRC estan orientadas a sentimiento en ingles, por lo que la generalizacion a otros dominios o idiomas no esta validada.
- No hay informacion sobre sesgos demograficos, de genero o culturales del adaptador ni sobre evaluaciones de robustez frente a palabras fuera de distribucion (proper nouns, jerga, multimodal).
- No se documentan restricciones de uso comercial adicionales a la licencia Apache-2.0, pero al ser un artefacto de investigacion con autor unico y sin tests de seguridad, conviene revisar su comportamiento en produccion antes de desplegarlo.
- El modelo base puede alucinar respuestas si se le pide algo fuera de la tarea; el MAE de 0,409 en test indica un error medio de casi medio punto en una escala de 7, relevante para aplicaciones que necesiten precision fina.
- Descargas (27) y likes (0) muy bajos: no hay validacion independiente de la comunidad sobre los resultados reportados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/jaiyu/Qwen2.5-7B-Instruct-reward-lora-v2-NRC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de Qwen2.5 (GitHub): https://github.com/QwenLM/Qwen2.5
- Paper tecnico de Qwen2.5: no disponible en la informacion proporcionada
- Blog del autor sobre el experimento de rating: no disponible
- Repositorio `jev_pipeline` citado en la model card: no disponible (no se proporciona URL)
