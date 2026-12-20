# gurumurthy3/qwen3vl-4b-geo-task1

## Resumen

`qwen3vl-4b-geo-task1` es un adaptador LoRA publicado por el usuario `gurumurthy3` sobre el modelo base `unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit`, una version cuantizada en 4 bits del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen. El adaptador esta entrenado especificamente para tareas de teledeteccion e imagenes aereas: descripcion de imagenes (captioning), respuesta visual a preguntas (VQA), clasificacion de escenas y conversacion multi-turno, todo ello a partir del subconjunto Task 1 del dataset `MBZUAI/GeoChat_Instruct`.

El modelo no es un modelo completo, sino un adaptador PEFT que debe cargarse junto con el modelo base cuantizado. Su relevancia practica reside en que demuestra un ajuste eficiente (QLoRA de 4 bits, 1250 pasos, ~2 h 47 min en una GPU T4 de 16 GB) que mejora de forma sustancial las metricas del modelo base en tareas geoespaciales: ROUGE-L de captioning pasa de 0,2124 a 0,4706, exact-match de VQA de 0,2217 a 0,3160 y clasificacion de escenas de 0,7895 a 0,8860 sobre 500 muestras de evaluacion.

El adaptador solo modifica las capas de atencion y MLP del componente de lenguaje; el codificador visual y el merger permanecen congelados. La licencia declarada es Apache-2.0, aunque el propio autor advierte de que las fuentes del dataset pueden tener condiciones de investigacion adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3-VL-4B-Instruct |
| Parametros totales | No disponible (LoRA con r=32, alpha=32 sobre capas de atencion y MLP del lenguaje) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base cuantizado en 4 bits (bnb-4bit); entrenamiento QLoRA 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen3-VL-4B-Instruct`, un modelo multimodal de tipo transformer que combina un codificador visual con un modelo de lenguaje de 4.000 millones de parametros. El ajuste se realizo con LoRA de rango 32 y alpha 32, limitado a las capas de atencion y MLP del lenguaje, dejando congelados el vision encoder y el merger. El entrenamiento empleo QLoRA en 4 bits con `adamw_8bit`, `fp16=True`, `bf16=False`, batch efectivo de 16 (2 x 8), learning rate 0,0001, `max_steps=1250` y `max_pixels=409600` (equivalente a 640x640). Se activo `train_on_responses_only=True` para calcular la perdida solo sobre las respuestas.

El entrenamiento completo duro 2 h 47 min 26 s a 7166,4 muestras/hora, con una mejor perdida de evaluacion de 0,375371 en el paso 1250. El dataset utilizado es el subconjunto Task 1 de `MBZUAI/GeoChat_Instruct`, que cubre descripcion de imagenes aereas, VQA, clasificacion de escenas y chat multi-turno. No se reporta el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Descripcion de imagenes aereas y de teledeteccion (captioning) en ingles, segun el dataset de entrenamiento.
- Respuesta visual a preguntas (VQA) sobre imagenes aereas.
- Clasificacion de escenas a partir de imagenes de satelite o aereas.
- Conversacion multi-turno sobre contenido visual.
- Hereda las capacidades del modelo base Qwen3-VL-4B-Instruct (razonamiento multimodal, comprension de texto e imagen), aunque el ajuste se ha orientado al dominio geoespacial.
- No incluye capacidades de grounding, deteccion de objetos ni generacion de bounding boxes (excluidas explicitamente del entrenamiento).

## Casos de uso

- Descripcion automatica de imagenes de satelite: el adaptador genera descripciones textuales de escenas aereas con un ROUGE-L de 0,4706 frente a 0,2124 del base, adecuado para catalogar imagenes en repositorios de teledeteccion.
- Analisis de imagenes aereas para agricultura: clasificacion de escenas (0,8860 de exactitud) para distinguir cultivos, suelo desnudo o infraestructura en imagenes de dron.
- Asistencia en tareas de VQA geoespacial: responder preguntas sobre elementos presentes en imagenes aereas (exact-match de 0,3160) en herramientas de analisis para planificacion urbana o emergencias.
- Chat multi-turno sobre imagenes: interfaz conversacional donde el usuario pregunta iterativamente por detalles de una imagen aerea, aprovechando el entrenamiento en chat multi-turno del Task 1.
- Etiquetado asistido de datasets de teledeteccion: generacion de descripciones y respuestas candidatas para acelerar la anotacion de imagenes antes de revision humana.
- Prototipado en entornos con recursos limitados: al ser un adaptador LoRA sobre un base 4-bit, puede desplegarse en una GPU T4 de 16 GB, lo que facilita pruebas en infraestructura de bajo coste.

## Benchmarks y rendimiento

Evaluacion sobre 500 muestras held-out, comparando el modelo base con el adaptador fine-tuned:

| Metrica | Base | Fine-tuned | Delta |
|---|---:|---:|---:|
| Caption ROUGE-L | 0,2124 | 0,4706 | +0,2582 |
| VQA exact-match | 0,2217 | 0,3160 | +0,0943 |
| Clasificacion de escenas | 0,7895 | 0,8860 | +0,0965 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base cuantizado en 4 bits (Qwen3-VL-4B-Instruct-unsloth-bnb-4bit) mas el adaptador LoRA cabe en una GPU de 16 GB; el propio autor indica que el entrenamiento se limito a 409600 pixeles para caber en una T4 de 16 GB.
- GPU recomendadas: NVIDIA T4 (16 GB) como minimo practico; RTX 4090, A100 o H100 para mayor margen y resolucion de imagen.
- Cabe en GPU consumer de 16 GB o superiores (RTX 4080, RTX 4090, RTX 4060 Ti 16 GB); en GPUs de 8-12 GB requeriria reducir resolucion de entrada o usar cuantizacion adicional.
- Opciones de despliegue: carga mediante PEFT + transformers con el base cuantizado; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Solo se conoce el throughput de entrenamiento (7166,4 muestras/hora).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3vl-4b-geo-task1 (este) | LoRA r=32 sobre base 4B | No disponible | ROUGE-L 0,4706; VQA EM 0,3160; escenas 0,8860 | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-VL-4B-Instruct (base) | 4B | No disponible | ROUGE-L 0,2124; VQA EM 0,2217; escenas 0,7895 | Apache-2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct-unsloth-bnb-4bit | 4B (4-bit) | No disponible | Base de referencia para el adaptador | Apache-2.0 | Hugging Face |

No se dispone de datos de otros adaptadores geoespaciales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Excluye tareas de grounding y deteccion: no soporta `SOTA`, `SIOR`, `FAST` ni generacion de bounding boxes.
- Resolucion de imagen limitada a 409600 pixeles (640x640 equivalente) por restricciones de VRAM en entrenamiento; imagenes de mayor resolucion pueden degradar el rendimiento.
- Entrenado durante una sola epoca (1250 pasos), por lo que el margen de mejora o sobreajuste no esta caracterizado.
- El dataset de entrenamiento es en ingles y de dominio geoespacial; el rendimiento fuera de ese dominio o en otros idiomas no esta evaluado.
- El VQA exact-match de 0,3160 es bajo en terminos absolutos: el modelo acierta aproximadamente un tercio de las respuestas exactas.
- Riesgo de alucinacion inherente a modelos generativos multimodales, especialmente en descripciones de imagenes con detalles finos.
- Restricciones de licencia: el adaptador declara Apache-2.0, pero las fuentes del dataset (NWPU-Captions, RSVQA-LRBEN) pueden tener terminos de investigacion propios; conviene revisarlos antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas especificados: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gurumurthy3/qwen3vl-4b-geo-task1
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset: https://huggingface.co/datasets/MBZUAI/GeoChat_Instruct
