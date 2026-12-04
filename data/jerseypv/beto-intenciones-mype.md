# Jerseypv/beto-intenciones-mype

## Resumen

BETO afinado para clasificar intenciones de clientes de MYPEs (micro y pequeñas empresas) en conversaciones de WhatsApp. Es un ajuste fino supervisado sobre `dccuchile/bert-base-spanish-wwm-cased`, el modelo BERT base entrenado con corpus en español (whole word masking, cased), desarrollado por Jerseypv en el marco de una investigación formativa de la Universidad Nacional de Trujillo (Perú). El modelo resuelve una tarea de clasificación de texto multietiqueta cerrada: asignar cada mensaje entrante a una de ocho intenciones de negocio (`precio`, `disponibilidad`, `pedido`, `pago`, `envio`, `soporte`, `reclamo`, `otros`).

Arquitectura transformer encoder de tipo BERT base con 109.857.032 parámetros totales, ventana de contexto de 512 tokens (heredada del modelo base) y cabecera de clasificación de secuencia. El repositorio incluye pesos en safetensors y una exportación a ONNX pensada para ejecución en el navegador mediante Transformers.js, lo que permite desplegar el clasificador sin backend.

Su relevancia práctica es acotada pero concreta: ofrece un punto de partida reproducible y ligero para enrutar mensajes de atención al cliente en pequeños comercios de habla hispana, con una calibración de umbral de confianza (0,93) para derivar a una persona los casos dudosos. Es un modelo de nicho, sin descargas ni validación externa, y sus métricas proceden de un conjunto de prueba semisintético, no de tráfico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, BETO), con cabecera de clasificación de secuencia |
| Parametros totales | 109.857.032 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada del modelo base; no especificada explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Español (es) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de BETO (`dccuchile/bert-base-spanish-wwm-cased`), un BERT base de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, entrenado sobre un corpus masivo en español con enmascaramiento de palabras completas y distinción de mayúsculas. Sobre esa base se aplicó un ajuste fino supervisado para clasificación de secuencias con ocho clases de intención, sustituyendo la cabecera original por una capa densa de 8 salidas.

Los datos de entrenamiento son semisintéticos: se generaron a partir de plantillas redactadas por los autores, inspiradas en el lenguaje de clientes de comercios de Trujillo, y no contienen datos personales. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de regularización, aumento de datos o búsqueda de hiperparámetros. Tampoco se documenta el uso de RLHF ni DPO, lo cual es coherente con una tarea de clasificación supervisada. La innovación técnica destacable es la exportación a ONNX con paridad numérica verificada frente a PyTorch (diferencia máxima de probabilidad de 3,4 × 10⁻⁶ en 402 mensajes), lo que habilita inferencia en el navegador con Transformers.js. No se documenta decodificación especulativa ni atención lineal.

## Capacidades

- Clasificación de texto en español en ocho intenciones de negocio: `precio`, `disponibilidad`, `pedido`, `pago`, `envio`, `soporte`, `reclamo`, `otros`.
- Salida de probabilidades por clase (permite aplicar umbrales de confianza y abstención).
- Inferencia en Python vía `transformers` (pipeline `text-classification`) y en navegador vía ONNX + Transformers.js.
- Manejo de mensajes cortos e informales típicos de WhatsApp (el dataset se construyó a partir de ese registro).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al español; no se documenta rendimiento en otras lenguas.

## Casos de uso

- Enrutamiento de mensajes en atención al cliente por WhatsApp: el clasificador asigna cada mensaje entrante a una de las ocho intenciones y permite dirigirlo al flujo o al agente adecuado; su contexto de 512 tokens cubre mensajes individuales típicos de chat.
- Priorización de reclamos: la categoría `reclamo` puede activar una cola de atención preferente; la model card reporta una exhaustividad de 16 de 24 reclamos en el conjunto de prueba, por lo que conviene combinarlo con el umbral de derivación humana.
- Derivación a humano con umbral de confianza: si la probabilidad máxima es inferior a 0,93, el mensaje se escala a una persona; con ese umbral el modelo respondió el 77,9 % de los mensajes de prueba con una exactitud de 89,1 %, lo que permite automatizar la mayoría del volumen dejando los casos dudosos a revisión.
- Clasificador en el navegador para pequeños comercios: la exportación ONNX con Transformers.js permite ejecutar el modelo en el cliente sin backend ni coste de servidor, adecuado para demos y prototipos de bajo tráfico.
- Etiquetado y triaje previo en un CRM: el modelo puede preetiquetar conversaciones históricas para construir datasets de entrenamiento o para alimentar paneles de analítica de motivos de contacto.
- Filtro previo en pipelines de soporte: como primera etapa de un sistema mayor, descarta o redirige mensajes antes de invocar modelos más caros o agentes conversacionales, reduciendo coste por consulta.
- Investigación y docencia: reproducible como caso de estudio de ajuste fino de BETO para clasificación de intenciones en español, con código y dataset publicados en GitHub.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 402 mensajes generados a partir de 28 plantillas no vistas durante el entrenamiento:

| Indicador | Valor |
|---|---|
| F1 macro | 78,2 % |
| Exactitud | 81,6 % |
| Exhaustividad en reclamos | 16 de 24 |
| Cobertura con umbral 0,93 | 77,9 % de los mensajes |
| Exactitud con umbral 0,93 | 89,1 % |
| Paridad ONNX vs. PyTorch | diferencia máxima de 3,4 × 10⁻⁶ |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,44 GB solo para pesos (109,8 M de parámetros), más activaciones y overhead; en la práctica, menos de 1 GB.
- En FP16 la huella de pesos baja a unos 0,22 GB; en cuantización INT8 a unos 0,11 GB (no se documentan variantes cuantizadas oficiales).
- GPU recomendadas: cualquier GPU consumer moderna sirve; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, así como en A100 y H100 (ampliamente sobredimensionadas para este tamaño).
- Cabe en CPU y en GPU integrada para inferencia por lotes pequeños; el modelo es apto para entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline de clasificación), ONNX Runtime, Transformers.js en navegador, Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference` y `endpoints_compatible`), y servidores compatibles con la API de Hugging Face Endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jerseypv/beto-intenciones-mype | 109,8 M | 512 tokens | Clasificación de 8 intenciones (WhatsApp, MYPEs) | CC-BY-4.0 | Hugging Face, ONNX, demo en Spaces |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | 109,8 M | 512 tokens | Modelo base de propósito general en español | Apache-2.0 (según el modelo base) | Hugging Face |
| BETO afinado para análisis de sentimiento (p. ej. `finiteautomata/beto-sentiment-analysis`) | ~110 M | 512 tokens | Clasificación de sentimiento en español | Según el autor | Hugging Face |
| Modelos de clasificación zero-shot multilingües (p. ej. `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli`) | ~278 M | 512 tokens | Clasificación zero-shot por NLI | MIT (según el autor) | Hugging Face |

La comparación directa con alternativas de la misma tarea concreta (clasificación de intenciones de clientes de MYPEs en español) no está disponible en la información proporcionada. Las métricas de este modelo no son comparables con benchmarks estándar porque proceden de un conjunto de prueba propio y semisintético.

## Limitaciones y advertencias

- Los datos de entrenamiento y prueba son semisintéticos, generados con plantillas; las métricas miden generalización a frases no vistas, no el desempeño con clientes reales.
- Antes de usar el modelo en un negocio hay que validarlo con mensajes reales anonimizados, tal como advierte la propia model card.
- Exhaustividad baja en la clase `reclamo` (16 de 24), lo que implica riesgo de infradetección en una categoría crítica.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en mensajes ambiguos, irónicos o fuera del dominio de las plantillas.
- Sesgo geográfico y de registro: el dataset se construyó a partir del lenguaje de comercios de Trujillo (Perú); el rendimiento puede degradarse con otras variantes del español o con jerga de otras regiones.
- Contexto limitado a 512 tokens: no apto para hilos conversacionales largos sin truncado o segmentación previa.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos de atribución y la licencia del modelo base (Apache-2.0 según su repositorio) antes de redistribuir.
- Sin descargas ni validación externa en el momento de la ficha; el modelo no ha sido auditado por terceros.
- No soporta tool calling ni agentes; cualquier flujo conversacional debe construirse alrededor del clasificador.

## Enlaces

- Modelo en Hugging Face: <https://huggingface.co/Jerseypv/beto-intenciones-mype>
- Demo en el navegador: <https://huggingface.co/spaces/Jerseypv/clasificador-intenciones-mype>
- Código y dataset: <https://github.com/JerseyPv/clasificador-intenciones-mype>
- Modelo base BETO: <https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased>
- Documentación de Transformers.js: <https://huggingface.co/docs/transformers.js>
