# Huoyiit/Ling-3.0-tiny-MemoryCritic-QLoRA

## Resumen

Ling-3.0-tiny-MemoryCritic-QLoRA es un adaptador LoRA (entrenado con QLoRA en 4 bits) publicado por el usuario Huoyiit sobre el modelo base inclusionAI/Ling-3.0-tiny. Su funcion no es generar texto libre, sino actuar como clasificador binario de memoria: dado un pregunta, un conjunto de memorias ya seleccionadas (0 a 2) y una memoria candidata, decide si la candidata debe anadirse al conjunto de memoria usado para responder (ADD) o descartarse por ser redundante o irrelevante (SKIP).

El adaptador resuelve un problema concreto en pipelines de memoria de agentes y asistentes conversacionales: evitar que el contexto se llene de hechos duplicados o poco informativos, manteniendo solo las memorias que aportan informacion nueva. Se entrena sobre un dataset derivado de LoCoMo (Huoyiit/MemoryCritic-LoCoMo-v1) con 982 muestras de entrenamiento y 239 de validacion, y se evalua sobre 391 filas de test independientes.

Es relevante porque demuestra que un ajuste LoRA de solo 2.064.384 parametros sobre un modelo MoE pequeno puede mejorar de forma sustancial una tarea de filtrado de memoria (de 41,94% a 85,42% de exactitud en el conjunto de test), con un coste de entrenamiento muy bajo (dos GPU T4 en Kaggle). La model card advierte de que el alcance es limitado: solo dos conversaciones, 35 preguntas y sin validacion en chino ni en listas de memoria largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base inclusionAI/Ling-3.0-tiny, arquitectura MoE Bailing (clase `BailingMoeV3KimiDeltaAttention`, 18 capas de atencion delta) |
| Parametros totales | 2.064.384 parametros entrenables en el adaptador; parametros del modelo base no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base Ling-3.0-tiny) |
| Tipos de cuantizacion | QLoRA en 4 bits NF4 con doble cuantizacion y computo en FP16 (BitsAndBytes); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | en, zh (segun etiquetas del repo; la evaluacion solo cubre ingles) |
| Licencia | no disponible en el repo del adaptador; el dataset derivado de LoCoMo es CC BY-NC 4.0 (no comercial) y el uso del base se rige por la licencia de Ling-3.0-tiny |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se inyecta sobre el modelo base Ling-3.0-tiny, cuyo codigo de modelado se denomina `modeling_bailing_moe_v3.py` y que incluye 18 capas de tipo `BailingMoeV3KimiDeltaAttention`, una variante de atencion lineal/delta propia de la familia Ling. El adaptador LoRA se aplica sobre las proyecciones q, k, v y o con rank 8, alpha 16 y dropout 0,05. La inferencia de referencia usa cuantizacion 4 bits NF4 con doble cuantizacion, `attn_implementation="eager"` y el modo `fused_recurrent` en las capas de atencion delta, lo que indica que el modelo base emplea mecanismos de atencion recurrente lineal compatibles con secuencias largas.

El entrenamiento se realizo en Kaggle con dos GPU T4, PyTorch DDP, QLoRA NF4 y computo FP16. Se usaron 982 muestras de entrenamiento durante 3 epocas, con 62 actualizaciones de parametros por epoca, y se selecciono la epoca 3 segun el Macro-F1 sobre 239 muestras de validacion. El dataset de entrenamiento (Huoyiit/MemoryCritic-LoCoMo-v1) es una adaptacion de LoCoMo con etiquetas ADD/SKIP. La tarea se formula como generacion de un JSON corto (`{"decision":"ADD"}` o `{"decision":"SKIP"}`) con `enable_thinking=False` y decodificacion greedy (`do_sample=False`, `num_beams=1`, `max_new_tokens=24`).

## Capacidades

- Clasificacion binaria de memoria: decide ADD o SKIP sobre una memoria candidata dado un query y 0-2 memorias ya seleccionadas.
- Evaluacion de redundancia factual: detecta cuando una memoria candidata repite informacion ya cubierta.
- Evaluacion de relevancia parcial: segun la model card, selecciona ADD cuando la candidata aporta un hecho nuevo aunque solo responda en parte la pregunta.
- Manejo de marcas temporales: las fechas de las memorias se usan para resolver fechas relativas en el query.
- Generacion de salida estructurada en JSON estricto (`{"decision":"ADD"}` o `{"decision":"SKIP"}`).
- Compatibilidad con el chat template del modelo base (`apply_chat_template`), con modo thinking desactivado.
- Soporte multilingue declarado en, zh, aunque no validado en chino.
- No es un modelo de proposito general: no se documentan capacidades de codigo, matematicas, vision, tool calling ni razonamiento multi-paso fuera de esta tarea.

## Casos de uso

- Filtrado de memoria en agentes conversacionales: el adaptador se inserta como paso previo a la generacion de respuesta para decidir que hechos entran en el contexto; reduce duplicados y libera ventana de contexto.
- Sistemas de memoria a largo plazo con recuperacion por lotes: tras recuperar N candidatos de un almacen vectorial, el adaptador filtra iterativamente cuales anadir al conjunto activo, evitando que el prompt crezca con hechos redundantes.
- Asistentes personales con historial de usuario: al reconstruir el perfil de un usuario a partir de conversaciones pasadas, el modelo descarta memorias ya cubiertas por otras mas recientes o mas especificas.
- Pipelines de evaluacion de memoria (benchmark LoCoMo): el adaptador sirve como componente de referencia para medir calidad de seleccion de memoria en tareas de QA conversacional de largo plazo.
- Investigacion sobre destilacion de memoria: al ser un LoRA de 2 millones de parametros, es util como caso de estudio de ajuste eficiente sobre modelos MoE con atencion lineal.
- Prototipado en entornos con recursos limitados: el entrenamiento cabe en dos T4 y la inferencia en 4 bits puede ejecutarse en una unica GPU consumer, lo que facilita experimentos academicos.
- Sistemas de resumen incremental de conversaciones: el adaptador puede decidir que hechos nuevos merecen incorporarse a un resumen persistente y cuales son redundantes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 391 filas de test independientes:

| Configuracion (391 filas de test) | Exactitud | Macro-F1 |
|---|---:|---:|
| Ling original (sin adaptador) | 41,94% | 31,28% |
| Mismo adaptador, memorias existentes ocultas | 81,59% | 80,92% |
| Mismo adaptador, entrada completa | 85,42% | 84,57% |

Datos adicionales de la model card: al restaurar las memorias existentes, sobre 278 entradas originalmente no vacias se corrigen 29 y se introducen 14 errores; en 36 pares de control que deberian invertir la decision, 18 aciertan en ambos extremos. La mejora principal proviene de detectar hechos duplicados; las memorias con solapamiento parcial pero informacion nueva pueden seguir siendo descartadas por error.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la model card indica que la inferencia de referencia se ejecuto en una unica GPU (`device_map={"": 0}`) con el modelo base cuantizado en 4 bits NF4 y el adaptador en FP16.
- GPU recomendadas: el entrenamiento se hizo en 2x NVIDIA T4 (Kaggle). Para inferencia, cualquier GPU con soporte de BitsAndBytes 4 bits es suficiente; no se especifica un minimo de VRAM.
- GPU consumer: cabe previsiblemente en GPU consumer con al menos 8-12 GB de VRAM al usar el base en 4 bits, aunque el requisito exacto no esta documentado.
- Opciones de despliegue: Transformers + PEFT + BitsAndBytes (ruta oficial documentada). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; el modelo base requiere `trust_remote_code=True` y codigo personalizado (`configuration_bailing_moe_v3.py`, `modeling_bailing_moe_v3.py`), lo que complica el despliegue en servidores estandar.
- Dependencias de referencia: PyTorch 2.11.0+cu130, Transformers 4.57.6, PEFT 0.18.1, BitsAndBytes 0.49.2, Accelerate 1.15.0, huggingface-hub 0.36.2, flash-linear-attention y fla-core 0.4.2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores de filtrado de memoria en la informacion disponible. Como referencias de la misma familia o tarea:

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-MemoryCritic-QLoRA (este) | 2.064.384 entrenables (adaptador) | no disponible | 85,42% exactitud / 84,57% Macro-F1 en 391 filas | no disponible (dataset CC BY-NC 4.0) | Hugging Face |
| Ling-3.0-tiny (base sin adaptador) | no disponible | no disponible | 41,94% exactitud / 31,28% Macro-F1 en el mismo test | la del modelo base | Hugging Face |
| Otros adaptadores de memoria LoCoMo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance de evaluacion muy reducido: el test cubre solo dos conversaciones y 35 preguntas; no se ha validado el rendimiento en end-to-end QA, en conversaciones en chino ni con listas de memoria largas.
- Errores documentados: las memorias con solapamiento parcial pero informacion nueva pueden ser descartadas (falsos SKIP); sobre 278 entradas no vacias se introducen 14 errores al restaurar memorias existentes.
- Dependencia de version fija del modelo base: la model card exige el commit `9a98e35fe1c9ee255f78dd64771c7ae15a799481` de inclusionAI/Ling-3.0-tiny y ejecucion con `trust_remote_code=True`, lo que implica ejecutar codigo remoto y fijar la revision.
- Licencia del adaptador no disponible en el repo; el dataset de entrenamiento y evaluacion deriva de LoCoMo y esta bajo CC BY-NC 4.0, por lo que el uso comercial no esta permitido segun la model card ("solo para investigacion y evaluacion docente").
- El modelo no es de proposito general: no debe usarse para generacion de texto abierta, codigo, matematicas ni otras tareas fuera de la clasificacion ADD/SKIP.
- Riesgo de alucinacion en la salida JSON si se cambia el prompt o el formato de entrada; la model card solo garantiza el formato con el system prompt y el esquema documentados.
- Idiomas: aunque se declaran en y zh, la evaluacion solo cubre ingles; no hay evidencia de comportamiento en chino.
- Sesgos: no se documentan analisis de sesgos; el dataset proviene de conversaciones LoCoMo y puede heredar sus sesgos de dominio y estilo.
- Restricciones de despliegue: no hay recetas para servidores de inferencia estandar (vLLM, TGI, llama.cpp, Ollama) y el modelo base requiere codigo personalizado.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Huoyiit/Ling-3.0-tiny-MemoryCritic-QLoRA
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revision fijada del modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Dataset de entrenamiento y anotacion: https://huggingface.co/datasets/Huoyiit/MemoryCritic-LoCoMo-v1
- Paquete de evaluacion (Kaggle): https://huggingface.co/Huoyiit/Ling-3.0-tiny-MemoryCritic-QLoRA/resolve/main/memorycritic-eval-v1.zip
- Pesos LoRA: https://huggingface.co/Huoyiit/Ling-3.0-tiny-MemoryCritic-QLoRA/resolve/main/adapter_model.safetensors
- NOTICE del dataset: https://huggingface.co/Huoyiit/Ling-3.0-tiny-MemoryCritic-QLoRA/blob/main/NOTICE.txt
- LoCoMo (dataset original): https://github.com/snap-research/locomo
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
