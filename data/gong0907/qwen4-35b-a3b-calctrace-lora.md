# gong0907/Qwen4-35B-A3B-CalcTrace-LoRA

## Resumen

Qwen4-35B-A3B-CalcTrace-LoRA es un adaptador LoRA de rango 16 publicado por el usuario gong0907 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. El adaptador no modifica los pesos originales: se carga de forma independiente mediante PEFT y su objetivo es forzar al modelo a emitir salidas estructuradas en JSON estricto para tareas aritmeticas y de tablas, priorizando el formato sobre la precision numerica.

El adaptador se entrena sobre 9.463 ejemplos (5.879 de StructTrace-Qwen4-Repair mas 3.584 de CalcLab) durante dos epocas, con 4.005.888 parametros entrenables en FP32. La model card es inusualmente honesta: documenta que el adaptador mejora el cumplimiento estricto de formato (de 10/96 a 49/96 en el conjunto de calculo con presupuesto de 512 tokens) pero degrada la precision del entero final en varios dominios (de 84/96 a 49/96 en la metrica "last answer"), por lo que no debe usarse como sustituto del modelo base en calculo complejo.

Es relevante ahora porque ilustra un patron comun en el ecosistema open source: adaptadores de bajo rango que especializan un modelo grande en un formato de salida concreto (structured output) a coste minimo de entrenamiento, pero que introducen regresiones medibles que solo se detectan con evaluacion por pares. La licencia es Apache 2.0 y el idioma declarado es unicamente chino (zh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 4.005.888 parametros entrenables del adaptador (rango 16, alpha 32); el modelo base tiene 35.000 millones |
| Parametros activos | 3.000 millones en el modelo base (MoE); el adaptador activa todos sus 4,0 M en cada forward |
| Longitud de contexto | no disponible (no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base en BF16) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base en BF16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 que se aplica sobre las proyecciones del modelo base congelado. El entrenamiento optimiza entropia cruzada de vocabulario completo sobre la expresion `W h + 2 B A h`, con 328.165 posiciones supervisadas por epoca, AdamW a learning rate 0,00018, weight decay 0,01, 512 posiciones por actualizacion en trozos de 64 y semilla 73519. Se ejecutaron 1.282 pasos totales en 2 epocas y se publico la epoca 2, seleccionada por el menor promedio equiponderado de NLL de validacion en tablas (0,09512) y aritmetica (0,09811).

Los datos de entrenamiento combinan 5.879 filas de StructTrace-Qwen4-Repair (que incluyen los 844 ejemplos del adaptador piloto previo) y 3.584 de CalcLab, de las cuales 3.072 son tareas aritmeticas generadas y 512 son referencias archivadas de SQLite, entidades y restricciones. No se anadieron filas de preferencia ni de tool calling. El entrenamiento se ejecuto en una sola GPU MetaX C550 de 64 GB con offload a CPU (256 GiB de RAM), usando vLLM-MetaX para extraer los estados de la ultima capa en las posiciones supervisadas. No se actualizaron capas de atencion, expertos ni vision.

## Capacidades

- Generacion de texto con salida estructurada en JSON estricto, incluyendo objetos planos con campo `answer` de tipo entero.
- Resolucion de problemas aritmeticos con cantidad intermedia y entero final, en seis mecanismos: stock, change, tally, batches, priority y billing.
- Generacion de tablas Markdown con validacion de campos completos (suite de validacion de tablas).
- Cumplimiento de formato sin truncamiento: en el conjunto de calculo con presupuesto de 64 tokens, el adaptador no produce ninguna respuesta truncada, frente a 69 del base y 45 del piloto.
- Capacidad multilingue limitada al chino segun la model card.
- No soporta tool calling ni function calling (no se anadieron filas de herramientas al entrenamiento).
- No soporta agentes ni razonamiento multi-paso explicito: el modo de razonamiento se desactiva durante la evaluacion.
- No hay capacidades de vision, audio ni modo thinking documentadas para el adaptador.

## Casos de uso

- Extraccion de importes en pipelines de facturacion: el adaptador emite un objeto JSON plano con el entero final, lo que permite a un consumidor estricto parsear la respuesta sin limpieza previa; es adecuado cuando el formato importa mas que la precision aritmetica y el dominio es billing (14/16 en la tabla por dominio).
- Generacion de respuestas para APIs que exigen JSON sin code fences: al eliminar el envoltorio Markdown, reduce la necesidad de post-procesado en servicios que rechazan bloques de codigo.
- Tareas de conteo por lotes (batches): mantiene 16/16 en la tabla por dominio, por lo que es util en escenarios de agregacion simple donde el modelo base ya acierta y solo se necesita el formato.
- Validacion de tablas en herramientas internas: la suite de validacion de tablas pasa de 4/64 (base) a 10/64 (adaptador), lo que lo hace util como generador de tablas pequenas con campos completos en entornos controlados.
- Prototipado de asistentes en chino con salida estructurada: al estar entrenado solo en zh, encaja en productos cuyo publico sea chino y cuyo backend espere JSON.
- Evaluacion comparativa de adaptadores: sirve como caso de estudio reproducible (predicciones, metricas y script de scoring publicados) para medir el trade-off entre formato y precision antes de desplegar un LoRA en produccion.
- No recomendado para calculo de prioridad (priority): el adaptador baja a 0/16 en ese dominio, por lo que no debe usarse en logica de negocio que dependa de ese mecanismo.

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo base, el adaptador piloto (r8) y este adaptador (CalcTrace r16) sobre 96 preguntas de calculo y 64 de validacion de tablas. La decodificacion fue greedy, semilla 1412, razonamiento desactivado y sin gramatica.

| Suite | Modelo | Strict | Unfenced | JSON integer | Last answer | Truncated |
|---|---|---:|---:|---:|---:|---:|
| Calculation 512 | Base | 10/96 | 15/96 | 15 | 84 | 0 |
| Calculation 512 | Pilot r8 | 30/96 | 30/96 | 33 | 78 | 0 |
| Calculation 512 | CalcTrace r16 | 49/96 | 49/96 | 49 | 49 | 0 |
| Calculation 64 | Base | 10/96 | 15/96 | 15 | 15 | 69 |
| Calculation 64 | Pilot r8 | 30/96 | 30/96 | 33 | 33 | 45 |
| Calculation 64 | CalcTrace r16 | 49/96 | 49/96 | 49 | 49 | 0 |
| Table validation | Base | 4/64 | 5/64 | — | — | 1 |
| Table validation | Pilot r8 | 14/64 | 14/64 | — | — | 0 |
| Table validation | CalcTrace r16 | 10/64 | 10/64 | — | — | 0 |

| Entero final por dominio | Base | Pilot | CalcTrace |
|---|---:|---:|---:|
| stock | 6/16 | 6/16 | 5/16 |
| change | 14/16 | 14/16 | 9/16 |
| tally | 16/16 | 16/16 | 5/16 |
| batches | 16/16 | 16/16 | 16/16 |
| priority | 16/16 | 10/16 | 0/16 |
| billing | 16/16 | 16/16 | 14/16 |

En comparacion por pares con el modelo base, el adaptador anade 2 respuestas correctas nuevas y rompe 37 que el base acertaba. En validacion de tablas, el paso estricto sube de 4/64 a 10/64, aunque el piloto r8 obtenia 14/64. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- El adaptador pesa aproximadamente 16 MB en FP32 (4.005.888 parametros), pero requiere cargar el modelo base Qwen4-35B-A3B en BF16, lo que exige del orden de 70 GB de VRAM o el uso de offload a CPU.
- GPU recomendadas: MetaX C550 de 64 GB (configuracion usada en el entrenamiento), A100 80 GB, H100 80 GB. En GPUs de 24 GB como la RTX 4090 no cabe el base en BF16 sin cuantizacion o offload agresivo.
- Opciones de despliegue: PEFT + Transformers con `AutoModelForMultimodalLM`, vLLM-MetaX (usado para extraer estados), y potencialmente llama.cpp u Ollama si se convierte el base a GGUF, aunque el adaptador no se ha validado en esos entornos.
- Latencia y throughput: no disponibles. La model card no publica medidas de latencia ni tokens por segundo.
- El ejemplo de carga usa `revision="c93e56b88723044caa5fb44d752795e41f7a0cc8"` del base y `dtype=torch.bfloat16` con `device_map="auto"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Modelo generalista MoE | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-StructTrace-LoRA (piloto r8) | 4,0 M adaptador | no disponible | Structured output | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-CalcTrace-LoRA (este) | 4,0 M adaptador | no disponible | Structured output + aritmetica | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion aritmetica grave: en la metrica "last answer" el adaptador baja de 84/96 (base) a 49/96, con caidas a 0/16 en priority y 5/16 en tally. No debe sustituir al base en calculo complejo.
- El adaptador prioriza el formato sobre la precision: la mejora en Strict (10/96 a 49/96) se explica en gran parte por la eliminacion de truncamientos y code fences, no por mejor razonamiento numerico.
- Solo entrenado en chino; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No soporta tool calling, function calling ni razonamiento multi-paso; el modo de razonamiento se desactiva en la evaluacion.
- Riesgo de alucinacion en el entero final: el adaptador puede emitir un JSON valido con un valor incorrecto, lo que un consumidor estricto aceptaria sin detectar el error.
- La validacion de tablas uso un conjunto de desarrollo que participo en la seleccion de epoca, por lo que no es una prueba ciega independiente.
- Las plantillas de evaluacion son repetitivas y las muestras pequenas (96 y 64 preguntas), lo que limita las afirmaciones de transferencia.
- No se han probado generacion completa con Transformers, ajuste de atencion, transferencia a contexto largo ni cobertura amplia de regresiones; es una release comunitaria.
- El adaptador debe cargarse solo sobre el base original, sin apilarlo con el piloto ni con otro adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/gong0907/Qwen4-35B-A3B-CalcTrace-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset StructTrace-Qwen4-Repair: https://huggingface.co/datasets/gong0907/StructTrace-Qwen4-Repair
- Dataset StructTrace-CalcLab: https://huggingface.co/datasets/gong0907/StructTrace-CalcLab
- Coleccion del proyecto: https://huggingface.co/collections/gong0907/structtrace-qwen4-structured-output-6b1fd27671bfb89b0621f480
- Adaptador piloto previo: https://huggingface.co/gong0907/Qwen4-35B-A3B-StructTrace-LoRA
- Indice de entrenamiento: training_index.parquet (en el repositorio)
- Metricas: metrics.json (en el repositorio)
- Predicciones: predictions.jsonl (en el repositorio)
- Informe por pares: evaluation.json (en el repositorio)
- Script de scoring: score.py (en el repositorio)
- Verificacion de recarga: reload.json (en el repositorio)
- Checksums: SHA256SUMS (en el repositorio)
