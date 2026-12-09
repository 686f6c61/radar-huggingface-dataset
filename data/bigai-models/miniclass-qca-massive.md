# BIGAI-models/MiniClass-QCA-Massive

## Resumen

MiniClass-QCA-Massive es un clasificador de texto para deteccion de intenciones (intent detection) con 60 clases, desarrollado por BIGAI-models y entrenado sobre el conjunto de datos Amazon Massive. Su proposito principal no es tanto ofrecer un producto de clasificacion de produccion como demostrar el comportamiento de la arquitectura denominada Linear QCA en tareas de clasificacion de texto, segun declara el propio autor en la model card.

El modelo se publica bajo licencia Apache 2.0 y esta etiquetado para los idiomas ruso (ru) e ingles (en). El pipeline declarado en Hugging Face es token-classification, aunque la model card describe la tarea como clasificacion de texto a nivel de secuencia (una unica etiqueta entre 60 posibles). Esta discrepancia entre la etiqueta del pipeline y la descripcion funcional conviene tenerla en cuenta al integrarlo.

La relevancia del modelo es limitada y de caracter experimental: registra cero descargas y cero likes en el momento de la consulta, el repositorio ocupa 0.0 GB (sin pesos aparentemente publicados) y la informacion tecnica disponible es muy escasa. No se detallan parametros, longitud de contexto ni proceso de entrenamiento, por lo que debe tratarse como una ficha de referencia con multiples datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Linear QCA |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamano del repo: 0.0 GB) |
| Tarea | Clasificacion de texto / deteccion de intenciones (60 clases) |
| Dataset de entrenamiento | AmazonScience/massive, mteb/massive_intent |
| Pipeline declarado | token-classification |

## Arquitectura y entrenamiento

La arquitectura declarada es Linear QCA, una variante que el autor presenta como objeto de demostracion para tareas de clasificacion de texto. No se proporcionan detalles sobre el numero de capas, dimension del modelo, mecanismo de atencion ni sobre que aporta QCA frente a un transformer estandar. Tampoco se especifica si se trata de un modelo encoder-only, decoder-only o hibrido.

En cuanto al entrenamiento, la model card unicamente indica que se uso el dataset Amazon/massive con 60 clases objetivo, y las etiquetas de Hugging Face referencian tambien mteb/massive_intent. No se documentan el numero de tokens de entrenamiento, la composicion del corpus, la existencia de RLHF/DPO ni ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). Toda esta informacion debe considerarse no disponible.

## Capacidades

- Clasificacion de texto en 60 categorias de intencion, orientada a la deteccion de intenciones en asistentes conversacionales.
- Entrenamiento sobre el benchmark multilingue Amazon Massive, lo que en principio permite evaluar la tarea de intent detection en el subconjunto de ruso e ingles.
- Soporte declarado de dos idiomas: ruso e ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No se documenta generacion de texto libre, codigo, matematicas, vision ni audio.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Deteccion de intenciones en asistentes de voz o chat: el modelo puede asignar una de 60 etiquetas a una utterance de usuario, lo que permite enrutar la peticion al flujo de dialogo adecuado en sistemas de atencion automatizada.
- Clasificacion de tickets de soporte: integrado en un pipeline de preprocesado, permite etiquetar automaticamente consultas entrantes en ruso o ingles para priorizarlas o asignarlas a un equipo concreto.
- Enrutamiento en bots de atencion al cliente: como primer clasificador de bajo coste antes de invocar un LLM generativo, reduciendo el numero de llamadas a modelos mayores.
- Filtrado y organizacion de correo o mensajes: categorizacion de mensajes de usuario en las 60 intenciones del esquema Massive para analitica o triaje.
- Investigacion sobre arquitecturas alternativas: util como banco de pruebas reproducible para comparar Linear QCA frente a encoders clasicos en una tarea estandar de 60 clases.
- Evaluacion comparativa con MTEB Massive Intent: permite medir el rendimiento del modelo frente a otros clasificadores publicados sobre el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, F1, latencia ni comparaciones numericas con otros modelos sobre Amazon Massive.

## Requisitos de hardware

- VRAM estimada: no disponible, al no conocerse el numero de parametros ni el formato de pesos publicados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el repositorio figura con 0.0 GB, por lo que no consta que se hayan subido pesos utilizables; antes de planificar despliegue conviene verificar la existencia de artefactos en la pagina del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniClass-QCA-Massive | no disponible | no disponible | Clasificacion 60 clases (Massive) | Apache 2.0 | Repo de 0.0 GB, 0 descargas |
| Encoders tipo BERT multilingue ajustados a Massive | no disponible en esta ficha | no disponible | Intent detection | Variable | Amplia en Hugging Face |
| mT5 / XLM-R ajustados a Massive | no disponible en esta ficha | no disponible | Intent detection multilingue | Variable | Amplia en Hugging Face |

No se dispone de datos numericos para establecer una comparacion cuantitativa con alternativas; la comparativa anterior es meramente cualitativa y basada en la categoria de tarea.

## Limitaciones y advertencias

- Informacion tecnica muy incompleta: no se publican parametros, contexto, datos de entrenamiento ni metricas, lo que impide evaluar su calidad de forma rigurosa.
- El repositorio aparece con 0.0 GB y sin descargas, lo que sugiere que los pesos pueden no estar disponibles o que el modelo no ha sido validado por la comunidad.
- Discrepancia entre el pipeline declarado (token-classification) y la tarea descrita (clasificacion de secuencia con 60 clases); puede requerir adaptacion en la integracion.
- Cobertura linguistica limitada a ruso e ingles; no se declara soporte de castellano.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si riesgo de clasificaciones erroneas sin calibracion documentada.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de pesos y de documentacion tecnica desaconseja su uso en produccion sin validacion previa.
- No se especifican limitaciones de contexto ni de longitud de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BIGAI-models/MiniClass-QCA-Massive
- Dataset AmazonScience/massive: https://huggingface.co/datasets/AmazonScience/massive
- Dataset mteb/massive_intent: https://huggingface.co/datasets/mteb/massive_intent
- Canal de Telegram del autor (referenciado en la model card): https://t.me/research_minimodel
