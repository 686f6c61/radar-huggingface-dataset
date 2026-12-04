# danhbuh/aitha-model-freeze

## Resumen

AITHA model freeze es un paquete de dos clasificadores de texto en vietnamita e ingles, publicados por el usuario danhbuh como artefacto de un proyecto academico (TFG) titulado "Agentic AI for Level-1 IT Service Desk Automation with Human-in-the-Loop". Ambos modelos son fine-tunes del encoder multilingue microsoft/mdeberta-v3-base y se distribuyen empaquetados en un unico ZIP de 2,26 GB, no como pesos sueltos en el repositorio. El primero, `intent-clf`, realiza clasificacion multietiqueta del tipo de solicitud de soporte TI; el segundo, `injection-clf`, actua como detector de prompt injection en una capa de seguridad (B2) del sistema.

El interes del artefacto es mas documental que de rendimiento: el repositorio no incluye pesos accesibles directamente por `transformers`, sino un ZIP con sumas SHA-256 por fichero, un manifiesto y variables de entorno pensadas para un `ml-service` concreto. Esto lo convierte en un ejemplo de empaquetado reproducible de modelos pequenos para pipelines de agentes con human-in-the-loop, no en un modelo de proposito general.

No hay informacion publicada sobre volumen de entrenamiento, hiperparametros, metricas ni composicion del dataset, y el propio autor declara que los modelos se entrenaron con datos propios del proyecto y no deben usarse en produccion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, fine-tune de microsoft/mdeberta-v3-base) |
| Parametros totales | no disponible (el modelo base mdeberta-v3-base ronda los 278 M, pero el autor no lo confirma) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el ZIP) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors dentro de `aitha-model-freeze.zip` (2.263.099.627 bytes) |

## Arquitectura y entrenamiento

El modelo base es microsoft/mdeberta-v3-base, un encoder DeBERTa-v3 con attention disentangled y span masking, preentrenado de forma multilingue. Sobre el se han realizado dos fine-tunes independientes para clasificacion de texto: `intent-clf` (v3.1-seed42-st, clasificacion multietiqueta de intencion) e `injection-clf` (v3-seed123, deteccion binaria o por umbral de prompt injection). El sufijo `-st` y las semillas en el nombre sugieren entrenamiento con semilla fija para reproducibilidad, pero no se detalla la receta.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo aumento de datos ni si se aplicaron tecnicas de calibracion. El autor indica explicitamente que el repositorio no contiene datos de entrenamiento ni de test. La innovacion practica no esta en la arquitectura, sino en el empaquetado: ZIP unico con hash global, hashes por fichero, manifiesto y verificacion obligatoria en el arranque del servicio (si el SHA-256 no coincide, `ml-service` se niega a iniciar).

## Capacidades

- Clasificacion multietiqueta de intencion en solicitudes de soporte TI (categoria de peticion).
- Deteccion de prompt injection como capa de seguridad B2, con modo `review` y umbral configurable (`B2_TAU_REVIEW=0.50`).
- Procesamiento de texto en vietnamita e ingles.
- Integracion mediante variables de entorno en un servicio Python (`ml-service`).
- Fallback a un LLM cuando los modelos de intencion no estan disponibles (el servicio sigue funcionando).
- Verificacion de integridad criptografica de los pesos en el arranque.
- No soporta generacion de texto, tool calling, vision, audio ni razonamiento multi-paso: son clasificadores, no modelos generativos.

## Casos de uso

- Enrutado de tickets en un service desk: `intent-clf` asigna etiquetas de tipo de solicitud para dirigir el ticket al equipo adecuado sin intervencion humana.
- Filtro de seguridad en un agente LLM: `injection-clf` puntua la entrada del usuario y deriva a revision humana los casos por encima del umbral B2, reduciendo el riesgo de manipulacion del agente.
- Reproducibilidad academica: el ZIP con hashes permite a un tribunal o revisor verificar que los resultados publicados se obtuvieron con exactamente esos pesos.
- Pruebas de regresion de pipelines: al fijar SHA-256 por fichero, cualquier cambio accidental en los pesos rompe el arranque y se detecta de inmediato.
- Prototipado de agentes con human-in-the-loop: sirve como ejemplo de como insertar clasificadores ligeros antes y despues de un LLM en un flujo agentico.
- Docencia y demos: el paquete completo (modelos + codigo en el commit `ea1dcb1`) permite reproducir el sistema AITHA en local sin dependencias externas de datos.
- Entornos con poca RAM: el autor documenta que se pueden omitir las variables `INTENT_*` y delegar la clasificacion al LLM, lo que permite desplegar solo el guard de inyeccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1 ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por el tamano del modelo base (encoder de ~278 M de parametros) y el ZIP de 2,26 GB, se puede inferir un consumo de inferencia del orden de 1-2 GB en fp32 y menos de 1 GB en fp16, pero es una estimacion, no un dato del autor.
- GPU recomendadas: no disponible. Un encoder de este tamano funciona en CPU para cargas moderadas.
- GPU de consumo: si, cualquier GPU consumer reciente (RTX 3060 en adelante) es sobradamente suficiente; incluso CPU es viable.
- Opciones de despliegue: el autor documenta un `ml-service` propio que carga los safetensors desde `ml_models/`; no menciona vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de clasificacion). El uso estandar seria via `transformers` con `AutoModelForSequenceClassification`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| danhbuh/aitha-model-freeze (`intent-clf`) | no disponible (base ~278 M) | no disponible | Clasificacion multietiqueta de intencion | MIT | ZIP con hashes, 0 descargas |
| danhbuh/aitha-model-freeze (`injection-clf`) | no disponible (base ~278 M) | no disponible | Deteccion de prompt injection | MIT | ZIP con hashes, 0 descargas |
| microsoft/mdeberta-v3-base | ~278 M | 512 tokens (tipico en DeBERTa-v3) | Modelo base multilingue | MIT | Pesos sueltos en HF |
| Modelos de deteccion de prompt injection genericos | variable | variable | Clasificacion binaria de inyeccion | variable | Multiples en HF |

La comparacion con alternativas especializadas en prompt injection no es posible con datos: no hay benchmarks publicados por el autor ni resultados reproducibles fuera del proyecto AITHA.

## Limitaciones y advertencias

- El autor declara explicitamente que los modelos son solo para ejecucion de prueba y reproduccion de resultados, y que no deben usarse en entornos de produccion reales.
- Entrenados con datos propios del TFG; se desconoce su sesgo, cobertura y calidad, y no se publican los datasets.
- Riesgo de alucinacion bajo en clasificacion, pero riesgo de falsos negativos en la deteccion de prompt injection, que es precisamente el fallo critico en una capa de seguridad.
- Cobertura limitada a vietnamita e ingles; el castellano no esta soportado.
- El repositorio no expone pesos cargables directamente por `transformers`: hay que descargar y verificar el ZIP, lo que anade friccion operativa.
- 0 descargas y 0 likes en el momento de la consulta: sin validacion externa por parte de la comunidad.
- La licencia MIT permite uso comercial, pero la recomendacion del autor y la falta de validacion desaconsejan ese uso.
- La fecha de creacion indicada (2026-11-28) es futura respecto a la mayoria de referencias, lo que conviene verificar antes de citar el artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danhbuh/aitha-model-freeze
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- No se han encontrado en la informacion proporcionada enlaces a paper, blog, demo ni repositorio de codigo independiente.
