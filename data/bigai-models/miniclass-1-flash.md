# BIGAI-models/MiniClass-1-flash

## Resumen

MiniClass-1-flash (publicado en la model card como MiniClass-QCA-Massive) es un clasificador de texto para deteccion de intenciones (intent detection) con 60 clases, desarrollado por BIGAI-models y entrenado sobre el dataset AmazonScience/massive (tambien referenciado como mteb/massive_intent). Su proposito declarado no es competir en calidad bruta de clasificacion, sino demostrar el comportamiento de la arquitectura Linear QCA en tareas de clasificacion de texto, un ejercicio de investigacion mas que un producto listo para produccion.

El modelo se distribuye bajo licencia Apache 2.0 y declara soporte para dos idiomas: ruso (ru) e ingles (en). El pipeline registrado en Hugging Face es token-classification, aunque la tarea descrita en la model card es clasificacion de secuencia (una unica etiqueta entre 60 posibles por entrada). Esta discrepancia entre el pipeline declarado y la tarea real debe tenerse en cuenta al integrarlo.

La relevancia del modelo es limitada y fundamentalmente experimental: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no se publican resultados de benchmarks ni detalles de entrenamiento, y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos podrian no estar subidos o que el contenido es meramente documental. Se recomienda tratarlo como una referencia de arquitectura, no como un componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Linear QCA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo figura con 0.0 GB) |
| Tarea | Clasificacion de texto / deteccion de intenciones, 60 clases |
| Pipeline en Hugging Face | token-classification |
| Dataset de entrenamiento | AmazonScience/massive, mteb/massive_intent |

## Arquitectura y entrenamiento

La unica informacion tecnica concreta que aporta la model card es que la arquitectura es Linear QCA (QCA se asocia habitualmente a circuitos cuanticos o a modelos de attention lineal, pero la model card no desarrolla la definicion ni las ecuaciones). No se especifica el numero de capas, la dimension oculta, el mecanismo de attention ni el tokenizer empleado. Tampoco se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de AmazonScience/massive, ni si se aplicaron tecnicas de ajuste fino supervisado, RLHF o DPO.

El dataset AmazonScience/massive (Massive) es un corpus multilingue de comandos de asistente virtual anotados con intenciones y slots en decenas de idiomas; el modelo declara solo ru y en, por lo que probablemente se entreno sobre los subconjuntos ruso e ingles. La cifra de 60 clases es coherente con el esquema de intenciones de Massive. No hay informacion sobre hiperparametros, regimen de entrenamiento, precision numerica ni innovaciones tecnicas adicionales (decodificacion especulativa, attention lineal documentada, etc.).

## Capacidades

- Clasificacion de texto en 60 categorias de intencion sobre dominios de comandos de asistente virtual.
- Deteccion de intenciones en ruso e ingles, segun la declaracion de idiomas de la model card.
- Inferencia de etiqueta unica por entrada (clasificacion de secuencia), pese a que el pipeline registrado sea token-classification.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta generacion de texto, codigo, matematicas, vision ni audio.
- No se documenta modo thinking ni capacidades multimodales.

## Casos de uso

- Enrutamiento de comandos en asistentes de voz: el modelo puede asignar una de 60 intenciones a una transcripcion de usuario en ruso o ingles, lo que permite dirigir la peticion al handler correspondiente en un sistema de dialogos.
- Clasificacion de tickets de soporte: con 60 clases de intencion, se puede mapear el asunto o primer mensaje de un ticket a una categoria operativa para su triaje automatico.
- Preetiquetado de datasets de intenciones: util para anotar rapidamente corpus de comandos en ruso o ingles antes de una revision humana, dado su origen en el esquema de Massive.
- Filtrado de utterances en pipelines de entrenamiento: clasificar grandes volumenes de frases cortas para separar comandos accionables de ruido conversacional.
- Demostracion y evaluacion de la arquitectura Linear QCA: el modelo sirve como banco de pruebas para comparar el comportamiento de esta arquitectura frente a clasificadores transformer clasicos en tareas de intent detection.
- Prototipado de interfaces conversacionales bilingues ru/en: permite validar el flujo de intenciones de un producto antes de invertir en un modelo mayor o en anotacion propia.
- Baseline en experimentos academicos sobre Massive: referencia inicial para comparar variantes de arquitectura en los subconjuntos ruso e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni tamano de pesos; el repo figura con 0.0 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamano del modelo; por la etiqueta MiniModel y la tarea de clasificacion, es plausible que quepa en GPU de consumo, pero no se confirma.
- Opciones de despliegue: no documentadas. Al registrarse como token-classification, seria compatible con pipelines de Hugging Face Transformers si los pesos estuvieran disponibles; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniClass-1-flash (BIGAI-models) | no disponible | no disponible | Clasificacion 60 clases (ru, en) | Apache 2.0 | Repo de 0.0 GB, 0 descargas |
| Clasificadores BERT multilingues ajustados a Massive | ~110M-180M (tipico) | 512 tokens (tipico) | Intent detection multilingue | Apache 2.0 / MIT segun variante | Amplia en Hugging Face |
| mDeBERTa-v3-base ajustado a Massive | ~278M | 512 tokens (tipico) | Intent detection multilingue | MIT | Amplia en Hugging Face |
| XLM-RoBERTa-base ajustado a Massive | ~278M | 512 tokens (tipico) | Intent detection multilingue | MIT | Amplia en Hugging Face |

La comparativa es orientativa: no se dispone de parametros, contexto ni metricas del modelo evaluado, por lo que la comparacion se limita a la categoria de tarea y a la licencia. Los modelos BERT/XLM-R ajustados a Massive son las alternativas naturales para intent detection bilingue ru/en.

## Limitaciones y advertencias

- No se publican parametros, contexto, tokenizer ni formato de pesos; la integracion en produccion no es verificable.
- El repositorio figura con 0.0 GB, lo que sugiere que los pesos podrian no estar disponibles para descarga.
- Discrepancia entre el pipeline declarado (token-classification) y la tarea descrita (clasificacion de secuencia con 60 clases): puede requerir ajuste manual de la cabeza de clasificacion.
- Cobertura linguistica limitada a ruso e ingles; no se declaran otros idiomas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea fuera de la distribucion de Massive (comandos de asistente virtual).
- No hay informacion sobre sesgos, evaluacion de robustez ni analisis de errores.
- Sin benchmarks publicados: no es posible estimar su calidad frente a alternativas establecidas.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de pesos y de documentacion tecnica hace desaconsejable su uso en produccion sin validacion previa.
- La model card incluye enlaces a un canal de Telegram y contenido promocional; no constituyen documentacion tecnica verificable.

## Enlaces

- Hugging Face: https://huggingface.co/BIGAI-models/MiniClass-1-flash
- Dataset AmazonScience/massive: https://huggingface.co/datasets/AmazonScience/massive
- Dataset mteb/massive_intent: https://huggingface.co/datasets/mteb/massive_intent
- Canal de Telegram referenciado en la model card: https://t.me/research_minimodel
