# maxoven/decomp-validators-qwen3.5-4b

## Resumen

`maxoven/decomp-validators-qwen3.5-4b` es un artefacto de tesis que contiene dos clasificadores de secuencia de 4B de parametros, ajustados para evaluar un paso concreto de una migracion de monolito a microservicios: determinar si una clase Java pertenece a un microservicio dado. Lo desarrolla Maxoven como parte de la tesis de master "Can a Small Calibrated Model Verify LLM Microservice Decompositions? A Case Study with OpenJev" (LUT University).

El modelo parte de `Qwen/Qwen3.5-4B` (Apache-2.0) y de `AlexWortega/openjev` (MIT), un modelo NLI derivado del anterior. La tarea se formula como inferencia de lenguaje natural (NLI): la premisa describe el microservicio candidato y el esqueleto de la clase, y la hipotesis plantea si la clase encaja en ese servicio. La salida es una clasificacion de tres vias (contradiccion, implicacion, neutral).

Es relevante porque demuestra que un modelo pequeno y calibrado puede actuar como verificador de descomposiciones generadas por LLM, con AUROC cercano a 0,97 y ECE por debajo de 0,07, sin necesidad de un modelo de frontera. El repositorio ocupa 18,2 GB e incluye dos carpetas con pesos completos en bfloat16 (9,1 GB cada una), tokenizador y registros de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con cabeza de clasificacion de secuencia de 3 vias |
| Parametros totales | 4B (aproximado, segun el modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el autor no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (pesos derivados de Qwen3.5-4B Apache-2.0 y openjev MIT) |
| Formato de pesos | safetensors (formato transformers, LoRA fusionado, bfloat16) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencia construido sobre Qwen3.5-4B. Se aplica LoRA con r=16, alpha 32 y dropout 0,05 sobre las proyecciones de atencion y MLP, mientras que la cabeza de clasificacion de tres vias se entrena de forma completa. La receta sigue la del entrenador publicado de OpenJev: learning rate 1e-4, schedule coseno, una epoca de 758 pasos, semilla 0, aproximadamente 40 minutos en una NVIDIA GH200. La variante `openjev4b-lora` reutiliza la cabeza de tres vias existente de openjev; `qwen4b-lora` entrena una cabeza nueva desde Qwen3.5-4B.

Los datos de entrenamiento son 8.415 pares (clase, servicio) extraidos de 33 proyectos Java de microservicios de codigo abierto, seleccionados del dataset de d'Aragona et al. (MSR 2024, CC BY 4.0). Se usan 7.436 pares para entrenamiento y 979 de cuatro proyectos reservados para validacion; ninguna de las diez aplicaciones de test aparece en entrenamiento. Cada par genera tres filas (pregunta si/no con ambas hipotesis y pregunta de eleccion), totalizando 22.308 filas. La etiqueta de cada par se deriva del nombre del modulo, lo que constituye una fuente de ruido. El codigo fuente de los proyectos no se incluye en el repositorio.

## Capacidades

- Clasificacion NLI de tres clases: 0 contradiccion, 1 implicacion, 2 neutral, leida desde el ultimo token no de relleno.
- Evaluacion de pertenencia clase-servicio en descomposiciones de microservicios Java.
- Puntuacion de opciones de respuesta: una hipotesis por opcion con el formato `The answer to "{question}" is {label}: {criterion}`, normalizando P(implicacion) sobre las opciones.
- Procesamiento de premisas que describen un microservicio (nombre, clases miembro, otros servicios) y el esqueleto de la clase (nombre, anotaciones, campos, firmas de metodos) con el nombre del paquete oculto.
- Clasificacion de pares si/no y tareas de eleccion multiple entre servicios candidatos.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Verificacion de descomposiciones generadas por LLM: dado un reparto monolito a microservicios propuesto por un modelo generativo, este clasificador puntua cada par (clase, servicio) y senala asignaciones dudosas para revision humana.
- Deteccion de clases mal ubicadas en migraciones reales: inyectando un 10 % de clases en servicios incorrectos, el modelo como validador eleva la precision de asignacion de 0,875 a 0,931 (variante OpenJev original) en el conjunto de evaluacion de la tesis.
- Priorizacion de revision en pipelines de refactorizacion: integrado como paso de control de calidad en una herramienta de analisis estatico, filtra candidatos con alta P(implicacion) y reduce el volumen de pares que un ingeniero debe inspeccionar.
- Investigacion sobre calibracion de modelos pequenos: con ECE de 0,044 a 0,068, sirve como referencia para estudiar si modelos de 4B pueden sustituir a jueces LLM en tareas de verificacion acotadas.
- Evaluacion comparativa de herramientas de descomposicion: permite medir de forma automatica la calidad de propuestas de arquitectura generadas por distintas tecnicas sobre el mismo conjunto de aplicaciones Java.
- Filtrado previo en un sistema de dos etapas: usar este clasificador para descartar pares claramente contradictorios y reservar un modelo mayor solo para los casos de baja confianza.
- Reproduccion de resultados academicos: el repositorio incluye `train_log.jsonl`, `train_result.json` y `SHA256SUMS`, lo que facilita replicar el experimento de la tesis.

## Benchmarks y rendimiento

Evaluacion sobre diez aplicaciones Java con descomposicion de referencia humana (cuatro de Wang et al., ASE 2024; seis de Su et al., ASE 2026): 6.758 pares si/no y 1.091 tareas de eleccion, solo esqueleto y paquete oculto.

| Modelo | AUROC | Accuracy | F1 | ECE | Choice top-1 |
|---|---|---|---|---|---|
| OpenJev 4B tal como se publico | 0,955 | 0,899 | 0,775 | 0,091 | 0,895 |
| `openjev4b-lora` | 0,971 | 0,911 | 0,801 | 0,068 | 0,897 |
| `qwen4b-lora` | 0,975 | 0,937 | 0,844 | 0,044 | 0,326 |

Como validador que localiza y mueve clases mal ubicadas (10 % de clases movidas a un servicio erroneo, 3 semillas, 3.273 colocaciones), la precision de asignacion paso de 0,875 a 0,931 con OpenJev original, a 0,927 con `openjev4b-lora` y a 0,922 con `qwen4b-lora`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,1 GB por variante en bfloat16, mas overhead de activaciones y tokenizador; en la practica, entre 10 y 12 GB para inferencia por lotes pequenos.
- GPU recomendadas: NVIDIA GH200 (usada en entrenamiento), A100, H100 o L40S para despliegue de produccion; tambien funciona en GPUs de consumo con 16 GB o mas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB) con margen. En GPUs de 8 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`; al ser un clasificador, no aplican directamente vLLM, TGI o llama.cpp para generacion, aunque puede servirse con un wrapper HTTP propio o con Text Embeddings Inference adaptado a clasificacion.
- Latencia y throughput: no disponible. El unico dato temporal es el entrenamiento (40 minutos, 758 pasos, una epoca, en GH200).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC (test de la tesis) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openjev4b-lora` (este repo) | 4B | no disponible | 0,971 | Apache-2.0 (derivado de MIT) | Hugging Face |
| `qwen4b-lora` (este repo) | 4B | no disponible | 0,975 | Apache-2.0 | Hugging Face |
| OpenJev 4B (`AlexWortega/openjev`) | 4B | no disponible | 0,955 | MIT | Hugging Face |
| `Qwen/Qwen3.5-4B` (base) | 4B | no disponible | no disponible (no es clasificador NLI) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks para clasificadores NLI genericos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo entrenamiento y ultimo checkpoint: `openjev4b-lora` rendia mejor en validacion en el paso 400 que al final, lo que sugiere sobreajuste tardio.
- `qwen4b-lora` falla en la tarea de eleccion cuando las opciones son descripciones largas (top-1 de 0,326 frente a 0,897 de la otra variante).
- Conjunto de entrenamiento pequeno (8.415 pares) y etiquetado heuristicamente a partir de nombres de modulo, con ruido consiguiente en las etiquetas.
- Solo cubre Java; no hay evidencia de transferencia a otros lenguajes.
- El ajuste fino no mejoro la reparacion de clases mal ubicadas respecto a OpenJev tal como se publico.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de falsos positivos de implicacion en pares ambiguos; la calibracion (ECE 0,044-0,068) es buena pero no perfecta.
- Uso comercial permitido por Apache-2.0, con la obligacion de conservar avisos de licencia de Qwen3.5-4B y de openjev (MIT).
- Es un clasificador, no un modelo generativo: no puede explicar sus decisiones ni generar texto justificativo.
- El codigo fuente de los proyectos de entrenamiento no se distribuye, lo que limita la auditoria completa del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxoven/decomp-validators-qwen3.5-4b
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base OpenJev: https://huggingface.co/AlexWortega/openjev
- Dataset de d'Aragona et al. (MSR 2024): no disponible como enlace directo en la informacion proporcionada
- Paper de Wang et al. (ASE 2024): no disponible como enlace directo en la informacion proporcionada
- Paper de Su et al. (ASE 2026): no disponible como enlace directo en la informacion proporcionada
