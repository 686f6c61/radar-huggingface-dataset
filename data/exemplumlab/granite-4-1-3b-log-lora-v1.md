# ExemplumLab/granite-4.1-3b-log-lora-v1

## Resumen

`ExemplumLab/granite-4.1-3b-log-lora-v1` es un adaptador LoRA de alcance especifico (task-scoped) entrenado mediante SFT sobre el modelo base `ibm-granite/granite-4.1-3b` de IBM. Su proposito concreto es el parseo de logs: transformar texto de registros de aplicaciones o sistemas en estructuras de datos utilizables. No es un modelo autonomo, sino un conjunto de pesos delta (PEFT LoRA) que debe cargarse sobre el modelo base fijado en la model card.

La relevancia de esta publicacion radica en su enfoque de liberacion reproducible: incluye el adaptador, el manifiesto con hashes SHA-256, los checksums de todos los ficheros y la evidencia de evaluacion (un paquete de desarrollo de 30 casos con 29 aprobados en estado verificado). El adaptador se distribuye en bf16 y ocupa aproximadamente 0.1 GB, lo que permite aplicarlo sobre el base de 3.000 millones de parametros con un coste de almacenamiento minimo.

El modelo base pertenece a la familia Granite 4.1 de IBM, con licencia Apache 2.0. La version publicada del adaptador es `v1` y no incluye pesos fusionados, GGUF ni bundles MLX; solo el adaptador PEFT y los artefactos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `ibm-granite/granite-4.1-3b` |
| Parametros totales | 3.0 B (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (medido en la evaluacion del autor con vLLM 0.10.2) |
| Tipos de cuantizacion | bf16 (unico formato publicado en esta version) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena con la tecnica `sft_lora` (supervised fine-tuning con LoRA) sobre el modelo base `ibm-granite/granite-4.1-3b`, un transformer decoder-only de 3.000 millones de parametros. La model card no detalla el rango de LoRA, los modulos objetivo, la tasa de aprendizaje, el numero de pasos ni la composicion del dataset de entrenamiento; esos datos no estan disponibles en la informacion proporcionada.

El unico dato de entrenamiento publico es el resultado de evaluacion del paquete `log-parsing` version `2027-01`: 29 casos aprobados de 30 totales, en estado verificado. El autor advierte explicitamente que estas puntuaciones son mediciones deterministas de un paquete de desarrollo y no deben interpretarse como afirmaciones de capacidad general. Los ficheros de metricas de entrenamiento (`eval/training-metrics.json`) y el resumen (`eval/summary.json`) acompanan a la release, pero sus valores numericos no se reproducen en la model card.

## Capacidades

- Parseo de logs: extraccion de campos estructurados a partir de lineas de registro de aplicaciones o sistemas, tarea principal para la que se entrena el adaptador.
- Generacion de texto condicionada al modelo base, heredada de Granite 4.1 3B.
- Razonamiento y seguimiento de instrucciones basicos, limitados por el tamano de 3 B y por el enfoque task-scoped del adaptador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Normalizacion de logs en pipelines de observabilidad: el adaptador convierte lineas de log heterogeneas en registros JSON con campos consistentes, lo que permite indexarlos en Elasticsearch, Loki o ClickHouse sin escribir expresiones regulares por cada formato.
- Enriquecimiento de alertas en sistemas de monitorizacion: al parsear el log antes de generar la alerta, se pueden extraer severidad, servicio, codigo de error y traza, y enrutar la notificacion con contexto estructurado.
- Deteccion de anomalias sobre logs estructurados: una vez parseados los campos, los modelos estadisticos o las reglas pueden operar sobre columnas tipadas en lugar de sobre texto libre.
- Analisis forense y post-mortem: extraccion rapida de eventos relevantes (autenticaciones fallidas, errores de base de datos, timeouts) de grandes volumenes de log durante una investigacion de incidentes.
- Migracion de formatos de log entre proveedores: el adaptador puede reescribir registros de un esquema propietario a un esquema comun, facilitando cambios de plataforma sin tocar el codigo emisor.
- Generacion de resumenes de incidentes a partir de logs: combinando el parseo con el modelo base se pueden producir resumenes estructurados de una ventana temporal de registros para equipos de guardia.
- Clasificacion de logs por severidad o categoria: util en pipelines de triaje donde el volumen impide revision manual y se necesita etiquetado automatico previo al almacenamiento.

## Benchmarks y rendimiento

Unica medicion publicada por el autor:

| Paquete | Version | Aprobados | Total | Estado |
|---|---|---:|---:|---|
| `log-parsing` | `2027-01` | 29 | 30 | verified |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que la puntuacion anterior corresponde a un paquete de desarrollo determinista y no constituye una afirmacion de capacidad general.

## Requisitos de hardware

- VRAM medida por el autor con vLLM 0.10.2 en bf16 a 4096 tokens de contexto sobre RTX 4500 Ada: huella del adaptador de 8.17 GiB sin contar KV cache (6.44 GiB de pesos, 0.93 GiB de activacion pico, 0.02 GiB no-torch y 0.78 GiB de CUDA graph).
- VRAM recomendada: 10 GB para dejar margen a la KV cache.
- GPU compatibles: RTX 4500 Ada (medida de referencia del autor); cualquier GPU consumer con al menos 10 GB de VRAM (por ejemplo RTX 4080, RTX 4090, RTX 3090) deberia poder ejecutar el modelo base mas el adaptador en bf16, aunque no hay mediciones publicadas para esas tarjetas.
- GPU de datacenter: A100, H100 y L40S son sobradas para este tamano; no hay datos de throughput publicados.
- Despliegue: vLLM 0.10.2 es el runtime validado por el autor. Al ser un adaptador PEFT, tambien es cargable con `transformers` + `peft` (el snippet de la model card usa `PeftModel.from_pretrained`). No se distribuyen pesos fusionados ni GGUF, por lo que llama.cpp u Ollama requeririan fusionar el adaptador manualmente antes de convertirlo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `ExemplumLab/granite-4.1-3b-log-lora-v1` | 3.0 B (base) + LoRA | 4096 (medido) | Adaptador LoRA para parseo de logs | Apache 2.0 | Hugging Face, solo adaptador |
| `ibm-granite/granite-4.1-3b` | 3.0 B | No disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Adaptadores LoRA task-scoped de la comunidad sobre modelos 3 B | Variable | Variable | Tareas especificas | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada. La comparativa se limita a parametros, contexto medido, enfoque y licencia.

## Limitaciones y advertencias

- El adaptador es de alcance especifico (parseo de logs); su uso fuera de esa tarea no esta validado y puede degradar el comportamiento del modelo base.
- La evaluacion publicada consta de 30 casos en un unico paquete de desarrollo; no hay evidencia de generalizacion a otros formatos de log, dominios o idiomas.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; no disponible en la informacion proporcionada.
- El adaptador debe usarse con el modelo base `ibm-granite/granite-4.1-3b` y respetar la licencia Apache 2.0 identificada; no es un modelo autonomo.
- No se incluyen pesos fusionados, GGUF ni bundles MLX en esta version, lo que impide su uso directo en runtimes que no soporten PEFT.
- El autor recomienda verificar la release con `sha256sum -c SHA256SUMS` antes de su uso; los hashes de origen estan en `manifest.json`.
- El contexto medido es de 4096 tokens; no hay datos sobre comportamiento con ventanas mayores.
- La fecha de creacion del repositorio (2026-12-22) y la version del paquete de evaluacion (`2027-01`) son posteriores a la fecha actual de redaccion; conviene verificar la procedencia de la release antes de integrarla en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-log-lora-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Repositorio de PEFT: https://github.com/huggingface/peft
- vLLM: https://github.com/vllm-project/vllm
