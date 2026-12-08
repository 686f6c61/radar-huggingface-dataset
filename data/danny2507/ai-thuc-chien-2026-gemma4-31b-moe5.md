# danny2507/ai-thuc-chien-2026-gemma4-31b-moe5

## Resumen

Gemma 4 31B MoE5 es un checkpoint derivado de google/gemma-4-31B-it publicado por el usuario danny2507 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un ensamblaje que combina los pesos completos de Gemma 4 31B con cinco adaptadores LoRA de rango 32 (denominados M1 a M5) y una compuerta de enrutamiento por token. La arquitectura resultante, registrada como `Gemma4MoLoRAForConditionalGeneration`, se integra en vLLM mediante `vllm.general_plugins` sin parchear el código de la librería.

El modelo está especializado en tareas en vietnamita, aparentemente vinculadas a un contexto de oposición o concurso ("ai-thuc-chien" sugiere "inteligencia de combate real"), con módulos que cubren extracción de información de documentos, OCR, VQA sobre tablas y señales, reconocimiento de entidades legales y generación de argumentos de herramientas. Las capas 0 a 5 corresponden al Gemma original; a partir de la capa 6, la compuerta decide para cada token si pasa por el modelo base o por uno de los cinco expertos LoRA.

El checkpoint tiene 32.497.415.538 parámetros totales y un tamaño de repositorio de 67,5 GB. Es relevante porque demuestra una técnica de composición modular sobre un modelo multimodal existente, con evaluación cuantitativa por tarea y una compuerta entrenada que alcanza un 91,1 % de acierto en la selección de experto sobre las muestras de test de M2 a M5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 31B) con 5 adaptadores LoRA r=32 y compuerta de enrutamiento por token (`Gemma4MoLoRAForConditionalGeneration`) |
| Parametros totales | 32.497.415.538 |
| Parametros activos | No aplica en el sentido clasico de MoE disperso: la compuerta selecciona un experto LoRA por token, pero los pesos base de Gemma se ejecutan siempre; no se especifica el numero de parametros activos por token |
| Longitud de contexto | 12.288 tokens (valor de `max_model_len` en el ejemplo de ejecucion; no se documenta el maximo nativo) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model-0000*.safetensors` + `model-experts.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura parte de Gemma 4 31B, un transformer multimodal con capacidad de procesamiento de imagen y texto. Sobre él se añaden cinco adaptadores LoRA de rango 32, cada uno asociado a un conjunto de tareas (M1 a M5) y un estado "base" que corresponde al modelo sin adaptador. La compuerta de enrutamiento opera a nivel de token: para cada token a partir de la capa 6, decide si se procesa con el Gemma original o con uno de los cinco expertos. Las capas 0 a 5 son siempre el Gemma base.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que la compuerta (versión 3) se entrenó sobre datos de cada experto en el mismo formato que se usa en ejecución, y que alcanza un 91,1 % de acierto en la selección de experto sobre las muestras de test de M2 a M5, frente al 77,2 % de la versión anterior. El checkpoint incluye un plugin de Python que registra la arquitectura en vLLM; no se requiere pasar LoRA en el momento de la generación. La ejecución exige `enforce_eager=True` y desactivar el prefix caching.

## Capacidades

- Generación de texto y razonamiento en vietnamita, con modo "thinking" activable por tarea (recomendado para tareas de M1, M2 y 5.1).
- Procesamiento de imagen y documentos: OCR, extracción de campos estructurados, VQA sobre tablas y señales de tráfico, detección de bounding boxes.
- Extracción de información estructurada en JSON con validación exacta (`json_exact`), incluyendo documentos legales y administrativos.
- Reconocimiento de entidades nombradas (NER) en textos legales.
- Generación de argumentos de herramientas (`json_tool_arguments`) para llamadas a funciones.
- Enrutamiento por token entre cinco expertos especializados y el modelo base, sin necesidad de indicar el experto en la llamada.
- Configuración del número de tokens de imagen por petición: 560 para tareas de M3, 1120 para M4 y 280 para el resto.
- Capacidad multimodal heredada de Gemma 4 31B (imagen y texto), limitada por el ajuste fino a dominios concretos.

## Casos de uso

- Extracción de datos de documentos administrativos: el experto M3 procesa formularios y documentos escaneados para devolver JSON con campos exactos, con resultados del 98,8 % en `test_congvan` y 100 % en varias pruebas de `json_exact`.
- Digitalización de tablas y OCR: M3 obtiene un 52,4 % en `test_tablevqa` (frente al 31,9 % del Gemma base) y un 80 % en `test_mcocr`, adecuado para pipelines de captura de datos tabulares.
- Detección y localización de regiones en imágenes: M3 alcanza un 100 % de IoU en `test` y `test_congvan` para tareas de bounding boxes, útil en sistemas de verificación documental.
- Análisis de señales de tráfico y normativa vial: M4 responde preguntas de opción múltiple sobre señales con un 92,5 % en `test_bienbao_moi` y un 95,7 % en `test_vlsp`, aplicable a herramientas de formación o consulta normativa.
- Procesamiento de textos legales y jurisprudencia: M5 logra un 83,3 % en NER sobre `test_anle` y un 75 % en MCQ legal (`test_vlegal`), útil para sistemas de búsqueda y clasificación jurídica.
- Generación de llamadas a herramientas en asistentes: M5 obtiene un 92,5 % en `test_vnfc` y un 100 % en `test` para `json_tool_arguments`, lo que permite integrar el modelo como planificador de acciones en agentes.
- Asistencia en tareas de oposición o concurso: los módulos M1 y M2 cubren tareas de razonamiento y respuesta a preguntas con resultados entre el 77,5 % y el 100 % en varias pruebas, adecuados para simuladores de examen.

## Benchmarks y rendimiento

Los datos publicados corresponden a evaluaciones internas por tarea, no a benchmarks estándar como MMLU o HumanEval. Se comparan tres configuraciones: Gemma original (`goc`), el adaptador específico de cada módulo (`rieng`) y el checkpoint MoE (`moe`). Se muestran los promedios por módulo y el promedio global de los cinco módulos.

| Modulo | Gemma original (%) | Adaptador propio (%) | MoE (%) |
|---|---|---|---|
| M1 | 70,1 | 78,3 | 78,6 |
| M2 | 74,7 | 75,5 | 80,2 |
| M3 | 53,6 | 89,3 | 86,8 |
| M4 | 79,1 | 83,7 | 84,0 |
| M5 | 73,4 | 93,8 | 91,5 |
| Promedio 5 modulos | 70,2 | 84,1 | 84,2 |

Resultados destacados por tarea:

| Tarea | Prueba | Gemma original | Adaptador propio | MoE |
|---|---|---|---|---|
| M1 3.3 | cũ v3.3 | 0,0 | 90,9 | 90,7 |
| M2 6.3 | judge | 72,5 | 87,5 | 92,5 |
| M3 1.6 | bbox_iou | 30,0 | 100,0 | 100,0 |
| M3 6.1 | bbox_iou_by_type | 5,0 | 100,0 | 85,0 |
| M4 3.2 | test_signvqa (text) | 24,0 | 55,6 | 56,0 |
| M5 1.1 | test_anle (ner) | 71,2 | 83,9 | 83,3 |
| M5 7 | test_vnfc (json_tool_arguments) | 82,5 | 95,0 | 92,5 |

El checkpoint MoE iguala o supera ligeramente al promedio de adaptadores individuales (84,2 frente a 84,1) y mejora claramente al Gemma original (70,2). La compuerta acierta el 91,1 % de los tokens en las muestras de test de M2 a M5.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 67,5 GB en safetensors; en precisión completa (fp16/bf16) se necesitan al menos 65 GB solo para pesos, más memoria para KV cache y activaciones. Con cuantización no se publican versiones, pero una cuantización a 8 bits reduciría el peso a unos 32 GB y a 4 bits a unos 16 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para ejecución en fp16 sin cuantizar. Para cuantización a 8 bits, una RTX 4090 de 24 GB podría ser insuficiente por el overhead de activaciones y KV cache; se requeriría cuantización a 4 bits o GPUs con 32 GB o más.
- Cabe en GPU de consumo: solo con cuantización agresiva (4 bits) y posiblemente con reducción de contexto; no se documenta una receta probada.
- Opciones de despliegue: vLLM con el plugin incluido (`pip install ./moe5/plugin`), obligatoriamente con `enforce_eager=True` y `enable_prefix_caching=False`. No se documenta soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no medidos según la model card; el autor indica explícitamente que no se ha comparado la velocidad con el Gemma original ni se ha probado `vllm serve` ni la descarga desde Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 31B MoE5 (este) | 32,5 B | 12.288 (configurado) | Apache 2.0 | Hugging Face, 66 descargas | Especializado en vietnamita, requiere plugin vLLM |
| google/gemma-4-31B-it | 31 B (aprox.) | no disponible en la informacion | Apache 2.0 (heredada) | Hugging Face oficial | Modelo base multimodal; el MoE5 mejora sus promedios por tarea (70,2 a 84,2 en promedio) |
| Adaptadores LoRA individuales (M1-M5) | 31 B + LoRA r=32 | no disponible | Apache 2.0 | No publicados por separado en la informacion | El MoE5 iguala su promedio (84,2 frente a 84,1) con una sola carga |

No se dispone de datos de otros modelos comparables de la misma categoría (especializados en vietnamita con arquitectura MoE sobre Gemma) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente en vietnamita; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- La compuerta de enrutamiento tiene un 91,1 % de acierto en tokens sobre las muestras de M2 a M5, lo que implica que aproximadamente un 9 % de los tokens pueden ir a un experto no óptimo.
- El punto más débil es la tarea 6.1 en el conjunto de formularios sintéticos: el MoE baja al 52,5 % frente al 82,5 % del adaptador propio, lo que indica degradación en dominios poco representados.
- En preguntas cotidianas fuera de las tareas cubiertas, el autor recomienda desactivar el modo thinking; con él activado, el modelo tiende a copiar textos legales hasta agotar la longitud máxima.
- El conocimiento puede estar desactualizado; no se documenta la fecha de corte de los datos de entrenamiento.
- La ejecución requiere `enforce_eager=True` y desactivar el prefix caching, lo que limita el rendimiento en producción.
- No se han medido latencia, throughput ni comportamiento con `vllm serve`; el autor lo indica explícitamente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 31B tiene sus propias condiciones que deben verificarse.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de factualidad.

## Enlaces

- Hugging Face: https://huggingface.co/danny2507/ai-thuc-chien-2026-gemma4-31b-moe5
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Benchmark por fuente: benchmark/BY_SOURCE.md (dentro del repositorio)
- Tablas completas de benchmark: benchmark/TABLES.md (dentro del repositorio)
- Informe de la compuerta: gate_report.txt (dentro del repositorio)
- Plugin de vLLM: directorio plugin/ (dentro del repositorio)
