# mradermacher/Relic-Y2K-20B-Pheno-GGUF

## Resumen

Relic-Y2K-20B-Pheno-GGUF es la conversion a formato GGUF del modelo Relic-Y2K-20B-Pheno, publicado por el usuario mradermacher en Hugging Face. Se trata de una familia de cuantizaciones estaticas (de Q2_K a F16) generadas a partir de los pesos originales del modelo base, distribuido por la organizacion GeneralReasoning. El repositorio ocupa 25,6 GB e incluye 12 variantes de cuantizacion diferentes.

Con 20.356.438.400 parametros (aproximadamente 20,36 mil millones), el modelo pertenece a la categoria de LLM de tamano medio-grande orientados a tareas conversacionales, segun los metadatos del Hub. La existencia de una version GGUF con este abanico de cuantizaciones facilita el despliegue en entornos con recursos limitados mediante llama.cpp, Ollama o motores compatibles, algo especialmente relevante para desarrolladores que quieren evaluar el modelo sin disponer de hardware de datacenter.

No obstante, la informacion disponible es muy escasa: la model card del repositorio GGUF no aporta datos sobre arquitectura, datos de entrenamiento, licencia, idiomas ni benchmarks. Todo lo que sigue se limita a lo verificable en los metadatos del Hub y en la propia estructura del repositorio; los campos no documentados se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, no confirmado) |
| Parametros totales | 20.356.438.400 (~20,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con quantize_version 2) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no documenta la arquitectura del modelo base Relic-Y2K-20B-Pheno. Los metadatos del Hub no incluyen campos de arquitectura, numero de capas, dimensiones de atencion ni tipo de atencion (full, sliding window, lineal, etc.). Con ~20,36 B de parametros y etiqueta `conversational`, cabe esperar un LLM denso de tipo transformer, pero no hay confirmacion en la informacion proporcionada.

Tampoco se dispone de datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF/DPO, tecnicas de alineacion ni innovaciones como decodificacion especulativa o atencion lineal. La unica informacion tecnica derivada del proceso de cuantizacion son los metadatos del script de conversion: `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, que indican que las cuantizaciones se generaron a partir de pesos en formato Hugging Face.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Despliegue en motores de inferencia compatibles con GGUF (llama.cpp y derivados).
- Razonamiento, codigo, matematicas, vision, tool calling, uso de agentes y capacidades multilingues: no disponibles o no documentadas en la informacion proporcionada.
- No se menciona ningun modo think ni etiquetas think en la model card.

## Casos de uso

- Evaluacion local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M y Q5_K_M, el modelo se puede ejecutar en GPUs de consumo con 12-24 GB de VRAM mediante llama.cpp u Ollama, permitiendo probar la calidad del modelo base sin infraestructura de datacenter.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` y el formato GGUF permiten integrar el modelo en aplicaciones de chat locales con latencia controlada y sin coste de API.
- Despliegue en servidores modestos con llama.cpp server: la version GGUF expone una API compatible con OpenAI, lo que simplifica la integracion en backends existentes para pruebas de concepto.
- Investigacion sobre cuantizacion: al ofrecer 12 variantes desde F16 hasta Q2_K, el repositorio permite medir la degradacion de calidad segun el nivel de cuantizacion con un mismo modelo base.
- Pipelines de generacion de texto por lotes: con Q4_K_S o Q5_K_S se puede reducir la huella de memoria y procesar lotes grandes en una sola GPU consumer o en CPU con memoria RAM suficiente.
- Evaluacion comparativa interna: sirve como candidato adicional en pruebas A/B frente a otros modelos de ~20 B disponibles en GGUF, siempre que se validen licencia e idiomas antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (inferencia, pesos unicamente): aproximadamente entre 8-9 GB en Q2_K, 11-12 GB en Q4_K_M, 14-15 GB en Q5_K_M y 16-17 GB en Q6_K; F16 rondaria los 40 GB. Los rangos son estimaciones basadas en el numero de parametros, no en mediciones del modelo.
- GPUs recomendadas: H100 o A100 (40/80 GB) para F16; RTX 4090, RTX 3090, A6000 o L40S (24-48 GB) para Q4_K_M a Q6_K.
- Cabe en GPU de consumo: si, para cuantizaciones Q4_K_M, Q4_K_S, Q3_K_* y Q2_K en GPUs con 12-16 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090). Las versiones Q5/Q6 requieren 16-24 GB; F16 y Q8_0 no caben en consumer.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, jan.ai y cualquier runtime compatible con GGUF. vLLM y TGI quedan fuera del formato GGUF (necesitarian los pesos HF originales).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se ha identificado en la informacion disponible un conjunto fiable de modelos comparables de ~20 B con datos verificados de parametros, contexto, licencia y rendimiento. Como referencia estructural, se cita la categoria general de LLMs densos de 20 B en GGUF:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|
| Relic-Y2K-20B-Pheno | ~20,36 B | no disponible | no disponible | si (este repo) |
| Modelos densos de ~20 B (referencia generica) | ~20 B | no disponible | variable | no disponible |

La comparacion detallada con alternativas concretas no es posible sin los datos del modelo base ni de sus competidores en la misma instantanea.

## Limitaciones y advertencias

- Licencia no disponible: no se puede verificar si el uso comercial esta permitido; conviene consultar el repositorio base de GeneralReasoning/Relic-Y2K-20B-Pheno antes de cualquier despliegue en produccion.
- Idiomas soportados no documentados: se desconoce la calidad en castellano u otros idiomas distintos del ingles.
- Contexto no documentado: no se puede planificar el uso en tareas que dependan de ventanas largas.
- Riesgo de alucinacion estandar en LLMs sin datos de alineacion publicados; no hay informacion sobre RLHF/DPO aplicado.
- Arquitectura y datos de entrenamiento desconocidos, lo que impide evaluar sesgos conocidos o limitaciones especificas.
- Las cuantizaciones Q2_K y Q3_K_* pueden degradar notablemente la calidad; se recomienda validar con evaluaciones propias antes de usarlas en produccion.
- Repositorio recien creado (2027-01-01) con 0 descargas y 0 likes: escasa validacion por parte de la comunidad.
- La model card del repo GGUF no documenta el modelo; toda la informacion relevante deberia contrastarse con el repo base.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Relic-Y2K-20B-Pheno-GGUF
- Modelo base (pesos originales): https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Pheno
