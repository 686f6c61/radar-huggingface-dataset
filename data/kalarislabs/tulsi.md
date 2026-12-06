# Kalarislabs/Tulsi

## Resumen

Tulsi es un modelo multimodal de razonamiento medico desarrollado por Kalaris Labs, obtenido mediante ajuste fino por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-9B. El modelo parte de una arquitectura transformer de 9.409.813.744 parametros y anade capacidades de razonamiento clinico sobre preguntas de opcion multiple, manteniendo la entrada image-text-to-text del modelo original. El ajuste se realizo exclusivamente con GRPO, sin fase de SFT, sobre 3.000 preguntas medicas reservadas para entrenamiento y con un adaptador LoRA de rango 32 posteriormente fusionado en los pesos base.

La relevancia de Tulsi radica en su metodologia de entrenamiento: un ciclo de RL con recompensa verificable (respuesta final correcta, formato y penalizacion de longitud) ejecutado en una sola H200 durante aproximadamente 5,5 horas y con un coste total del proyecto de unos 51 dolares. Esto lo convierte en un ejemplo de ajuste eficiente de un modelo de 9B para un dominio especializado, con mejoras medibles frente al modelo base en la mayoria de benchmarks medicos de texto e imagen.

El modelo esta publicado bajo licencia Apache-2.0 heredada de Qwen3.5-9B y se distribuye en formato safetensors con la libreria transformers. Su uso declarado por el autor es exclusivamente de investigacion: no es un dispositivo medico y no debe emplearse para decisiones clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion; la configuracion de ejemplo usa max_model_len=16384 |
| Tipos de cuantizacion | no disponible (repo en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 37,7 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de ajuste | GRPO con LoRA r=32 / alpha 64 fusionado |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Tulsi hereda la arquitectura transformer multimodal de Qwen3.5-9B, con capacidad de procesar imagenes y texto en la misma conversacion. El ajuste fino se realizo integramente con GRPO (Group Relative Policy Optimization), sin etapa previa de SFT. Se aplico un adaptador LoRA de rango 32 y alpha 64 sobre todas las capas lineales, que despues se fusiono en los pesos del modelo base. La configuracion de entrenamiento incluye 8 muestras por pregunta, 68 pasos, learning rate 1e-5, perdida DAPO, beta KL de 0,04, clipping 0,2/0,28 y una longitud maxima de respuesta de 6.144 tokens con penalizacion suave por exceso de longitud en los ultimos 1.536 tokens.

Los datos de entrenamiento consisten en 3.000 preguntas medicas de opcion multiple extraidas de los datasets m23k, MedReason y ReasonMed, seleccionadas de forma que el modelo base resuelva algunas pero no todas en 8 intentos. La recompensa combina la correccion de la respuesta final (solo contabilizada cuando el bloque de razonamiento esta cerrado), el formato y una penalizacion de longitud. Todos los datos se sometieron a decontaminacion por n-gramas de 13 tokens contra cada benchmark de evaluacion. El entrenamiento se ejecuto en una unica GPU H200 mediante Hugging Face Jobs durante aproximadamente 5,5 horas.

## Capacidades

- Razonamiento clinico sobre preguntas de opcion multiple de tipo USMLE y examenes medicos equivalentes.
- Generacion de texto con modo de razonamiento extendido (thinking mode activado por defecto, con etiquetas think).
- Procesamiento de imagenes medicas en tareas de pregunta-respuesta visual (VQA-RAD, PathVQA, OpenMedReason).
- Respuesta a preguntas de comprension de literatura biomedica (PubMedQA).
- Conversacion multi-turno con la misma plantilla de chat que Qwen3.5-9B.
- Capacidad potencial de tool calling y function calling heredada del modelo base (no documentada especificamente para Tulsi).
- Capacidades multilingues no documentadas en la model card; se asumen las del modelo base, sin confirmacion.

## Casos de uso

- Evaluacion de investigacion en razonamiento clinico: el modelo permite comparar estrategias de RL con recompensa verificable frente al modelo base en conjuntos de preguntas medicas estandarizados, usando el mismo script de evaluacion publicado por el autor.
- Generacion de explicaciones razonadas para preguntas de examen medico: Tulsi produce cadenas de razonamiento largas y estructuradas que pueden servir como material docente o para analisis de errores en formacion medica, siempre con supervision experta.
- Investigacion en interpretacion de imagenes medicas: su rendimiento en VQA-RAD y PathVQA lo hace util como linea base en estudios de VQA clinica, no como herramienta diagnostica.
- Analisis de literatura biomedica: responder preguntas sobre abstracts y articulos (PubMedQA) para tareas de sintesis asistida en entornos de investigacion.
- Estudio de eficiencia en ajuste fino: el proyecto documenta un ciclo completo de GRPO con LoRA en una sola GPU por unos 51 dolares, lo que lo convierte en una referencia practica para replicar recetas de RL en dominios especializados.
- Generacion de conjuntos de datos sinteticos de razonamiento medico: las cadenas de razonamiento producidas pueden filtrarse y revisarse para construir datasets de entrenamiento, con validacion humana obligatoria.
- Comparacion de estrategias de decodificacion: su sensibilidad al presupuesto de tokens (los cortes a 8.192 tokens penalizan resultados en preguntas largas) permite estudiar el efecto de la longitud maxima en el rendimiento.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados con el mismo script de evaluacion sobre 6.113 preguntas y un limite de 8.192 tokens de respuesta. Muestreo de Qwen/Tulsi: temperatura 1,0, top_p 0,95, top_k 20, presence_penalty 1,5, thinking activado.

| Benchmark | n | Qwen3.5-9B base | MedGemma 2 4B (ejecucion del autor) | Tulsi | Tulsi vs MedGemma 2 |
|---|---|---|---|---|---|
| MedQA (USMLE, 4 opciones) | 1.273 | 76,8 | 80,2 | 82,4 | +2,2 |
| MedMCQA (muestra de validacion) | 1.000 | 69,9 | 64,5 | 71,9 | +7,4 |
| PubMedQA (etiquetado por expertos) | 1.000 | 78,1 | 78,3 | 79,6 | +1,3 |
| MMLU subconjuntos medicos | 1.089 | 86,8 | 88,1 | 89,3 | +1,2 |
| MedXpertQA Text (muestra) | 500 | 22,6 | 29,8 | 25,2 | -4,6 |
| Media de texto | | 66,8 | 68,2 | 69,7 | +1,5 |
| VQA-RAD closed (imagenes) | 251 | 80,5 | 70,9 | 80,9 | +10,0 |
| PathVQA closed (imagenes, muestra) | 500 | 71,4 | 61,2 | 72,6 | +11,4 |
| OpenMedReason test (imagenes, muestra) | 500 | 68,0 | 57,6 | 69,2 | +11,6 |

El autor senala que su ejecucion de MedGemma 2 4B se aproxima a las cifras reportadas por Google (MedQA 82,3, MedMCQA 63,8, PubMedQA 78,6), lo que respalda la comparacion. La debilidad conocida es MedXpertQA: 351 de 500 respuestas de Tulsi superan el limite de 8.192 tokens y se puntuan como incorrectas, por lo que un presupuesto mayor probablemente elevaria esa puntuacion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 19 GB solo para pesos, mas memoria para KV cache y procesamiento de imagenes; en la practica se recomiendan 24 GB o mas.
- En cuantizacion de 8 bits: en torno a 10-11 GB de pesos; en 4 bits: en torno a 5-6 GB, aunque no se han publicado versiones GGUF oficiales.
- GPU recomendadas: H200 (usada en entrenamiento), A100 80 GB o H100 para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) viable en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 4090, RTX 3090) en BF16 con contexto limitado, o en 16 GB con cuantizacion de 8 bits.
- Opciones de despliegue: vLLM (ejemplo oficial en la model card con max_model_len=16384), transformers; llama.cpp y Ollama no tienen artefactos publicados en la informacion disponible.
- Latencia y throughput: no disponibles; el modo thinking con respuestas de hasta 8.192 tokens implica latencias altas por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedQA | MedMCQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tulsi | 9,41 B | no disponible (ejemplo con 16.384) | 82,4 | 71,9 | Apache-2.0 | Hugging Face |
| Qwen3.5-9B base | 9 B (aprox.) | no disponible | 76,8 | 69,9 | Apache-2.0 | Hugging Face |
| MedGemma 2 4B | 4 B (aprox.) | no disponible | 80,2 (ejecucion del autor) | 64,5 (ejecucion del autor) | no disponible en la informacion | Hugging Face |

Tulsi supera al modelo base en todos los benchmarks de texto e imagen excepto MedXpertQA, y supera a MedGemma 2 4B en todas las tareas salvo MedXpertQA, con una ventaja notable en tareas visuales (entre +10 y +11,6 puntos). La comparacion con otros modelos medicos de 7-9B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor declara explicitamente que Tulsi no es un dispositivo medico y no debe usarse para decisiones clinicas sin supervision medica cualificada.
- Las puntuaciones en examenes de opcion multiple no demuestran seguridad en entornos clinicos reales.
- Puede producir respuestas incorrectas con alta confianza (alucinacion).
- Genera cadenas de razonamiento muy largas: en MedXpertQA, 351 de 500 respuestas superaron el limite de 8.192 tokens y se puntuaron como erroneas.
- No se ha evaluado para sesgos, consejos daninos ni tareas clinicas de texto libre.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Rendimiento inferior a MedGemma 2 en preguntas muy dificiles y largas (MedXpertQA).
- Aunque la licencia es Apache-2.0, el uso comercial en ambito sanitario requeriria validacion regulatoria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kalarislabs/Tulsi
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset UCSC-VLAA/m23k-tokenized: https://huggingface.co/datasets/UCSC-VLAA/m23k-tokenized
- Dataset UCSC-VLAA/MedReason: https://huggingface.co/datasets/UCSC-VLAA/MedReason
- Dataset lingshu-medical-mllm/ReasonMed: https://huggingface.co/datasets/lingshu-medical-mllm/ReasonMed
