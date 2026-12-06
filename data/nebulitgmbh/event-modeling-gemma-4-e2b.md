# nebulitgmbh/event-modeling-gemma-4-e2b

## Resumen

Event-modeling-gemma-4-e2b es un ajuste fino (fine-tune) experimental del modelo Gemma 4 E2B-it de Google, desarrollado por nebulitgmbh. Su proposito concreto es asistir en Event Modeling, una tecnica de diseno de software basada en event sourcing que modela sistemas como secuencias de comandos, eventos, modelos de lectura, pantallas y automatizaciones. El modelo explica conceptos de Event Modeling y genera JSON estructurado conforme al esquema de Event Modeling, incluyendo escenarios Given/When/Then.

Tecnicamente se trata de un LoRA fusionado a bf16 sobre el modelo base, con 5.104.297.539 parametros totales segun los pesos en safetensors. El repositorio ocupa 10,6 GB e incluye tambien la carpeta `adapter/` con el adaptador LoRA sin fusionar. Es un modelo multimodal de tipo image-text-to-text, heredando las capacidades de vision del Gemma 4 E2B-it original.

Su relevancia es acotada pero clara: cubre un nicho muy especifico (documentacion y generacion de artefactos de Event Modeling) con un modelo pequeno que puede ejecutarse en hardware modesto, incluso en navegador mediante la build WebLLM/MLC publicada en un repositorio aparte. Es una herramienta de asistencia especializada, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Gemma 4 E2B; LoRA fusionado a bf16 |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos fusionados); version cuantizada q4f16_1 para MLC/WebLLM en repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); build MLC/WebLLM en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer multimodal que acepta texto e imagenes como entrada. Sobre el se aplico un ajuste fino con LoRA que posteriormente se fusiono en los pesos base en bf16. El repositorio conserva ademas el adaptador LoRA original en la carpeta `adapter/`, lo que permite reutilizarlo sobre el modelo base sin necesidad de cargar los pesos fusionados.

El entrenamiento utilizo aproximadamente 3.250 ejemplos: material sobre habilidades de Event Modeling, tableros y escritos largos del autor, paginas publicas de eventmodelers.ai, el esquema JSON de Event Modeling y ejemplos generados por plantilla a partir de tableros de muestra. Algunas respuestas fueron redactadas con Claude y GLM-5.3-Flash y filtradas mediante un validador de esquema. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. La perdida en el conjunto de validacion retenido fue de 0,715.

## Capacidades

- Generacion de texto conversacional orientada a explicar conceptos de Event Modeling.
- Generacion de JSON estructurado de modelos de Event Modeling: comandos, eventos, modelos de lectura, pantallas y automatizaciones.
- Generacion de escenarios Given/When/Then.
- Procesamiento de entradas image-text-to-text, heredado del modelo base Gemma 4 E2B-it.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo esta orientado a tareas acotadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: build cuantizada q4f16_1 para ejecucion en navegador via WebLLM/MLC.

## Casos de uso

- Documentacion de arquitectura de software: el modelo puede explicar los conceptos de Event Modeling (comandos, eventos, modelos de lectura) a equipos que adoptan event sourcing, usando su entrenamiento especifico sobre el dominio.
- Generacion de esquemas JSON de tableros de Event Modeling: dado un dominio de negocio descrito en lenguaje natural, produce un JSON conforme al esquema, util para alimentar herramientas de modelado o repositorios de documentacion.
- Creacion de escenarios Given/When/Then: a partir de un flujo descrito, genera escenarios de aceptacion que pueden incorporarse a suites de pruebas de comportamiento (BDD).
- Asistencia en talleres de Event Storming/Event Modeling: el modelo actua como apoyo para estructurar el resultado de una sesion en artefactos formales, reduciendo el trabajo manual de transcripcion.
- Prototipado rapido de especificaciones: equipos que necesitan un borrador de modelo de eventos antes de una revision humana pueden obtener una primera version validable contra el esquema.
- Despliegue en navegador para demos y formacion: gracias a la build q4f16_1 para WebLLM/MLC, puede integrarse en una aplicacion web educativa sobre Event Modeling sin infraestructura de servidor GPU.
- Preprocesamiento en pipelines de documentacion: integrado via transformers, puede generar JSON que luego se valide y se incorpore a un repositorio de especificaciones de forma automatizada.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son indicativos y de muestras pequenas:

| Metrica | Resultado |
|---|---|
| Perdida en validacion retenida | 0,715 |
| Prompts "escribe el JSON del modelo" con JSON valido segun esquema | 22 de 25 (88%) |
| Fallos en generacion JSON | Campos obligatorios ausentes, valores de enum incorrectos |
| Bucles de repeticion con decodificacion greedy | 6 de 30 preguntas nuevas |
| Bucles de repeticion con muestreo | 0 de 30 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 10-11 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 16 GB o mas.
- VRAM estimada en q4f16_1: aproximadamente 2,5-3 GB para pesos, adecuado para ejecucion en navegador o GPUs de gama media.
- GPU recomendadas: A100 o H100 para despliegues de servidor en bf16; RTX 4090 o RTX 3090 para estaciones de trabajo; GPUs consumer con 8-16 GB para la version cuantizada.
- Cabe en GPU consumer: si, en bf16 con 16 GB (RTX 4080/4090, RTX A4000 16 GB) y en cuantizacion q4f16_1 en GPUs de 4-8 GB o via WebLLM en navegador.
- Opciones de despliegue: transformers (libreria indicada en el repositorio), vLLM y TGI como opciones plausibles para safetensors, llama.cpp si se generan GGUF (no publicado), WebLLM/MLC mediante el repositorio q4f16_1.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nebulitgmbh/event-modeling-gemma-4-e2b | 5,1 B | no disponible | Fine-tune especializado en Event Modeling | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo base multimodal de proposito general | Apache 2.0 | Hugging Face |
| Gemma 4 E2B original (sin ajuste) | no disponible | no disponible | Proposito general | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros fine-tunes comparables de Event Modeling en la informacion proporcionada.

## Limitaciones y advertencias

- Debil en preguntas de opinion y conocimiento general; puede afirmar definiciones de forma segura pero incorrecta (el autor documenta una confusion entre modelos de lectura y proyecciones en una prueba).
- Riesgo de alucinacion en terminologia del dominio: validar siempre el JSON generado contra el esquema o usar decodificacion restringida por esquema.
- Tendencia a bucles de repeticion con decodificacion greedy; se recomienda `repetition_penalty` en torno a 1,05 o muestreo.
- Modelo pequeno entrenado con un dataset pequeno (unos 3.250 ejemplos); no sustituye al libro ni a la documentacion oficial de Event Modeling.
- Calidad del JSON medida en el 88% de los casos en una muestra de 25 prompts; el 12% restante presento campos ausentes o enums incorrectos.
- Idiomas soportados no documentados; el material de entrenamiento parece centrado en ingles.
- Licencia Apache 2.0, que permite uso comercial, pero al ser una version modificada de los pesos de Gemma 4 conviene revisar los terminos de la licencia original de Google.
- Modelo marcado como experimental; no recomendado como componente critico de produccion sin validacion y supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nebulitgmbh/event-modeling-gemma-4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Build cuantizada para WebLLM/MLC: https://huggingface.co/nebulitgmbh/event-modeling-gemma-4-e2b-q4f16_1-MLC
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Eventmodelers.ai: https://eventmodelers.ai
