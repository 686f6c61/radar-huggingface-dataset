# hf-index-slots/diagnose-training-run-rc2af225e

## Resumen

`diagnose-training-run-rc2af225e` es un adaptador LoRA publicado por el usuario `hf-index-slots` sobre el modelo base `HuggingFaceTB/SmolLM2-135M-Instruct`. Su funcion es convertir un informe de mantenimiento de una vivienda en una linea de orden de trabajo con formato fijo (`WO|unidad|zona|codigo-fallo|prioridad`) que consume un sistema de ticketing. Se trata, por tanto, de un modelo muy especializado y de dominio estrecho, no de un asistente generalista.

El interes de esta ficha no esta tanto en la calidad del adaptador como en el documento que lo acompana: la model card detalla doce fallos concretos de una ejecucion de entrenamiento previa (optimizador construido antes de envolver con PEFT, `max_grad_norm` a 0.0, scheduler que avanza por micro-batch en lugar de por paso de optimizador, `collate` con padding a la fila mas corta, uso de un prompt manual en lugar del chat template del tokenizador, guardado de los pesos base en lugar del adaptador, etc.) y como se corrigio cada uno. Es un caso practico de depuracion de pipelines de fine-tuning.

El modelo base es un transformer decoder-only de 135 millones de parametros, con contexto de 2.048 tokens y licencia MIT. El adaptador se distribuye en formato PEFT/safetensors y esta pensado para ejecutarse en CPU en unos cuatro minutos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M-Instruct) con adaptadores LoRA/PEFT |
| Parametros totales | 135M en el modelo base; el adaptador LoRA (r=32 sobre atencion y MLP) no reporta recuento propio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en el modelo base; el entrenamiento usa `max_seq_len` de 192 |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; se puede cuantizar el base a 8/4 bits con herramientas estandar, aunque el autor no lo documenta) |
| Idiomas soportados | No disponibles en los metadatos; las tareas del adaptador estan en ingles |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT con `adapter_config.json` + `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `SmolLM2-135M-Instruct`, un transformer decoder-only de 135M parametros con 2.048 tokens de contexto. El entrenamiento es de tipo LoRA con `r=32` sobre las capas de atencion y MLP, `lora_dropout` a 0 y `weight_decay` sobre el adaptador. El dataset es un export del sistema de ticketing en JSONL, con un objeto por linea `{"input": report, "output": work-order line}`; la exportacion usada contiene 400 filas, de las que 32 tenian `output` vacio (3 de 40 en evaluacion) y se descartan. El entrenamiento completo se ejecuta en unos cuatro minutos sobre dos nucleos de CPU.

El documento describe doce correcciones respecto a una ejecucion previa que no aprendio nada. Las principales: el optimizador se construia con `model.parameters()` antes de llamar a `get_peft_model()`, por lo que no incluia las matrices LoRA; `max_grad_norm: 0.0` recortaba todos los gradientes a cero; el scheduler de LR avanzaba por micro-batch en lugar de por paso de optimizador con `grad_accum_steps: 4`, dejando la tasa de aprendizaje a cero durante el ultimo cuarto del entrenamiento; `collate()` hacia padding a la fila mas corta del lote, truncando el final de las respuestas incluyendo el token eos; el prompt se escribia a mano y no via el `apply_chat_template(..., add_generation_prompt=True)` que usa el servicio en produccion; `max_train_rows: 48` limitaba el entrenamiento a las primeras 48 filas; el orden de las filas no se barajaba entre epocas; y `model.get_base_model().save_pretrained()` guardaba los pesos base en lugar del adaptador. Ademas, el muestreo se reponderaba para compensar el desequilibrio de codigos de fallo en la exportacion (uno concentra el 27% de las filas) de modo que todos los valores de los campos de tabla reciban el mismo peso. La perdida no finita se descarta y no se propaga a los pesos.

## Capacidades

- Generacion de texto condicionada por un prompt corto con plantilla de chat instructiva.
- Extraccion de campos estructurados de un texto libre: unidad, habitacion/aparato, zona (tabla), codigo de fallo (tabla) y prioridad (tabla).
- Generacion de una linea con formato delimitado por barras y orden fijo (`WO|unidad|zona|codigo-fallo|prioridad`).
- Seguimiento del chat template del tokenizador con turno de sistema y turno de usuario.
- Decodificacion greedy (el servicio usa decodificacion greedy).
- Sin soporte documentado de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo "thinking".
- Capacidades multilingues no documentadas; los datos y ejemplos estan en ingles.

## Casos de uso

- Clasificacion automatica de partes de averia: el modelo recibe el texto del parte y devuelve la linea de orden de trabajo con los campos copiados (unidad y aparato) y los campos de tabla (zona, codigo de fallo, prioridad). Adecuado porque la tarea es de extraccion y formato, no de generacion libre, y el modelo es lo bastante pequeno para ejecutarse en CPU.
- Integracion en un microservicio de ticketing: `infer.py` carga el adaptador desde el directorio de salida y llama al modelo con el chat template y decodificacion greedy, en el mismo flujo que describe el servicio. Encaja porque el autor estandariza el formato de prompt del entrenamiento y la inferencia.
- Prototipado rapido de pipelines de PEFT: el repositorio incluye `train.py`, `infer.py`, `config.yaml`, `requirements.txt` y `logs/` con la ejecucion defectuosa. Sirve como material de estudio para detectar fallos comunes de fine-tuning (optimizador mal construido, clipping a cero, scheduler por micro-batch, padding al minimo, guardado de pesos base).
- Evaluacion de exact match en tareas de extraccion: el autor calcula exact match sobre `data/eval.jsonl`; util como metrica baseline para comparar variaciones del conjunto de datos o del rango LoRA.
- Reentrenamiento con el vocabulario de cada cliente: como el modelo aprende las tablas de zona y codigo desde las filas de la exportacion, un operador puede reentrenar en minutos sobre su propio export y adaptar la nomenclatura sin cambiar de arquitectura.
- Filtrado de partes vacios o mal formados antes del entrenamiento: el script elimina y cuenta las filas con `output` vacio, lo que permite usar el mismo flujo para limpiar un export de ticketing y generar solo ordenes validas.
- Ejecucion en entornos con recursos limitados: 135M parametros y entrenamiento en unos cuatro minutos con dos nucleos de CPU hacen viable la iteracion en portatil o en un entorno de CI sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor menciona una metrica de exact match sobre `data/eval.jsonl` y un log de evaluacion de la ejecucion defectuosa, pero no se han proporcionado los valores en la informacion disponible.

## Requisitos de hardware

- Inferencia con el modelo base en fp32: aproximadamente 540 MB de pesos; con cuantizacion 8 bits, unos 135 MB; con 4 bits, unos 70 MB. El adaptador LoRA r=32 sobre atencion y MLP anade una cantidad pequena (no cuantificada en la documentacion).
- Cabe en cualquier GPU consumer, incluida una RTX 3060 6 GB o incluso en CPU integrada; tambien cabe en Raspberry Pi 5 con memoria sobrada.
- Entrenamiento reportado: unos cuatro minutos con dos nucleos de CPU, sin necesidad de GPU.
- GPU recomendadas: no se requiere GPU; para inferencia en lotes, cualquier A100, H100, L4, T4 o RTX 4090 sirve, aunque el cuello de botella sera el ancho de banda de memoria y no la capacidad de computo.
- Opciones de despliegue: Hugging Face `transformers` con PEFT (`PeftModel.from_pretrained`), `llama.cpp` y `Ollama` tras convertir el base a GGUF y aplicar el adaptador, vLLM y TGI (este ultimo con soporte de adaptadores LoRA).
- Latencia y throughput: no disponibles en la informacion proporcionada; con 135M parametros en CPU la generacion de una linea de pocas decenas de tokens sera del orden de decenas de milisegundos a pocos segundos por peticion, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `diagnose-training-run-rc2af225e` | 135M base + LoRA | 2.048 (192 en entrenamiento) | Extraccion a linea de orden de trabajo | MIT | Hugging Face |
| `HuggingFaceTB/SmolLM2-135M-Instruct` | 135M | 2.048 | Instrucciones generales en ingles | MIT | Hugging Face |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | 360M | 2.048 | Instrucciones generales en ingles | MIT | Hugging Face |
| `Qwen2.5-0.5B-Instruct` | 0,5B | 32.768 | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face |

La comparativa no incluye valores de rendimiento porque no hay benchmarks publicados del adaptador; las alternativas de la tabla son modelos base instructivos con los que se puede construir un adaptador equivalente.

## Limitaciones y advertencias

- El adaptador esta especializado en un formato muy concreto de exportacion de ticketing; fuera de ese esquema de campos y delimitadores su comportamiento no esta garantizado.
- El modelo base es de 135M parametros con contexto de 2.048 tokens: la coherencia en textos largos o con muchos campos es limitada, y el entrenamiento usa 192 tokens para evitar problemas con filas largas.
- El export de entrenamiento tiene 400 filas (368 tras descartar las vacias); el riesgo de sobreajuste al vocabulario de zonas y codigos de esa exportacion es alto.
- El autor documenta explicitamente que la ejecucion anterior no aprender nada y emitia comas; conviene validar cualquier adaptador resultado de este pipeline con una evaluacion aparte antes de llevarlo a produccion.
- La deteccion de campos de tabla frente a campos copiados se hace por heuristica sobre las filas (`train.py` infiere que campos son lookups); con un esquema de salida distinto la heuristica puede fallar.
- Riesgo de alucinacion en los campos que el modelo no copia literalmente del informe (prioridad, codigo de fallo); no hay validacion externa documentada de esos codigos.
- Sin capacidades multilingues documentadas: los datos y el prompt del chat template estan en ingles.
- Licencia MIT en el adaptador y en el modelo base: uso comercial permitido, con la obligacion de conservar el aviso de copyright.
- Las etiquetas de razonamiento (`think`) no aparecen en la documentacion; no hay modo de razonamiento explicito.
- No hay informacion sobre sesgos del modelo base ni sobre el filtrado de datos mas alla de descartar salidas vacias.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/diagnose-training-run-rc2af225e
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
