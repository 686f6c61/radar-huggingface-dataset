# ExclusiveMoviesOfficial/mrex-dialect-arabic-heads-frozen

## Resumen

mrex-dialect-arabic-heads-frozen es un clasificador de dialectos arabigos de cinco clases (msa, egypt, gulf, levant y magreb) publicado por ExclusiveMoviesOfficial. No es un modelo generativo: se trata de una cabeza de clasificacion de 3.845 parametros entrenada sobre un encoder congelado, `asafaya/bert-base-arabic`, que no se incluye en el repositorio y se descarga en una revision fijada por hash. El artefacto completo, contando el encoder, tiene 110.621.189 parametros.

El modelo resuelve una tarea acotada: dada una cadena de texto en arabe, devuelve cinco logits correspondientes a los grupos dialectales. No dispone de cabeza de modelado de lenguaje ni de ajuste por instrucciones, por lo que no puede generar texto, responder preguntas ni seguir ordenes. Su relevancia es limitada y de nicho: sirve como componente de preprocesado o enrutado en pipelines que necesiten separar arabe estandar de variantes dialectales.

Segun la model card, el artefacto se publico porque la organizacion alcanzo el limite de almacenamiento privado de Hugging Face y su regla interna es publicar bajo licencia propia cualquier subida privada rechazada. El entrenamiento se realizo en una Tesla T4 de Kaggle en 45,4 segundos (1.059 pasos, 3 epocas, fp16 AMP) sobre etiquetas dialectales de ArSarcasm-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder BERT (`asafaya/bert-base-arabic`) congelado mas cabeza de clasificacion lineal de 5 clases |
| Parametros totales | 110.621.189 (encoder incluido); 3.845 parametros entrenados en la cabeza |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de carga trunca a `max_length=64` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | Propietaria (`proprietary-exclusive-movies-ltd`); el backbone mantiene Apache-2.0 |
| Formato de pesos | `checkpoint.pt` (state dict PyTorch); el backbone se descarga por separado desde el Hub |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer BERT base arabe (`asafaya/bert-base-arabic`, revision `39ecd286ebaadb68d0dea2381b8ed1ce01360f13`) completamente congelado, sobre el que se entrena unicamente una cabeza de clasificacion de 3.845 parametros con 5 salidas. El repositorio no contiene el encoder: el script de carga descarga el backbone en la revision fijada y verifica los sha256 por fichero registrados en `backbone_pin.json`, rechazando la carga si el pin no coincide. El `checkpoint.pt` incluye el state dict completo (cabeza entrenada mas copia sin cambios de los pesos del encoder) para permitir `load_state_dict(..., strict=True)` sin claves faltantes ni inesperadas.

Los datos de entrenamiento son las etiquetas dialectales de ArSarcasm-v2 filtradas a cinco clases, con semilla 13. Los splits son reproducibles y estan documentados con sha256: fit de 11.294 filas, dev de 1.254 filas (extraccion estratificada del 10 % con semilla 13) y test de 3.000 filas. El split de dev se uso para elegir el checkpoint y el de test se puntuo una sola vez. No se menciona RLHF, DPO ni ningun otro ajuste por preferencias; el entrenamiento fue supervisado clasico con AMP en fp16.

## Capacidades

- Clasificacion de texto arabe en cinco grupos dialectales: msa, egypt, gulf, levant y magreb.
- Salida de cinco logits por entrada; la etiqueta predicha es el argmax.
- Entrada de un unico texto por inferencia (el ejemplo de la model card procesa un batch de una frase).
- No genera texto, no responde preguntas, no sigue instrucciones y no evalua cumplimiento normativo.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo de razonamiento.
- Multilingue limitado al arabe (`ar`).

## Casos de uso

- Enrutado previo en pipelines de atencion al cliente: clasificar el mensaje entrante como msa, egypt, gulf, levant o magreb para dirigirlo a un modelo o a un agente humano con el dialecto adecuado. Es adecuado porque la tarea es exactamente la que el modelo resuelve y el coste computacional es bajo al reutilizar un encoder BERT base.
- Analisis de sentimiento o moderacion especificos por dialecto: usar la etiqueta dialectal como variable de segmentacion antes de aplicar un clasificador de sentimiento entrenado por variante, aprovechando que el modelo solo consume texto y devuelve una etiqueta.
- Investigacion sociolinguistica sobre corpus arabes: etiquetar automaticamente grandes volumenes de texto para estudiar la distribucion de dialectos, con la advertencia de que las clases raras (levant, magreb) tienen rendimiento muy bajo.
- Filtrado de conjuntos de datos: separar filas en arabe estandar de filas dialectales antes de entrenar otros modelos, usando el clasificador como paso de limpieza.
- Analisis de redes sociales: procesar publicaciones en arabe y agregar estadisticas por dialecto y region, siempre que el corpus no este dominado por clases minoritarias.
- Componente de evaluacion en benchmarks internos: medir si un modelo generativo responde en el dialecto solicitado comparando la etiqueta del texto generado con la esperada, reutilizando este clasificador como juez de dialecto.
- Preprocesado en sistemas de traduccion: decidir si un texto requiere traduccion desde arabe estandar o desde una variante dialectal antes de seleccionar el modelo de traduccion.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes, medidos sobre los splits de ArSarcasm-v2 descritos:

| Split y momento | Accuracy | Macro-F1 (5 clases) | Macro-F1 (3 clases: msa/egypt/gulf) |
|---|---|---|---|
| dev antes de entrenar | 0.0726 | 0.1041 | 0.0991 |
| dev despues (checkpoint elegido aqui) | 0.7759 | 0.3678 | 0.6024 |
| test antes de entrenar | 0.059 | 0.0687 | 0.1065 |
| test despues (puntuado una vez) | 0.7443 | 0.2809 | 0.4682 |

La model card advierte de que ArSarcasm esta muy desbalanceado: el split de test contiene 2.323 filas de msa frente a 47 de levant y 2 de magreb. El modelo obtiene buenos resultados en msa y egypt y muy malos en las clases raras (F1 de 0.0 en magreb), lo que arrastra la media macro de cinco clases. El autor recomienda juzgar por macro-F1 y no por accuracy. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un encoder BERT base de 110 millones de parametros, la inferencia en fp32 ocupa del orden de 0,4-0,5 GB de pesos, y en fp16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el entrenamiento se realizo en una Tesla T4 de Kaggle.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: la model card solo documenta carga con `transformers` (`AutoModelForSequenceClassification` y `AutoTokenizer`) mas `huggingface_hub` para descargar el checkpoint y el pin del backbone. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no son aplicables al tratarse de un clasificador y no de un modelo generativo.
- Latencia y throughput estimados: no disponibles. El unico dato temporal publicado es el entrenamiento (45,4 segundos para 1.059 pasos en una T4).

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el backbone `asafaya/bert-base-arabic` es un BERT base arabe de 110 millones de parametros con licencia Apache-2.0, mientras que este artefacto anade una cabeza de 3.845 parametros bajo licencia propietaria. No hay datos en la informacion proporcionada sobre otros clasificadores de dialecto arabe comparables en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo solo clasifica; no genera texto ni sigue instrucciones. Usarlo como si fuera un modelo conversacional produce resultados invalidos.
- Rendimiento muy bajo en clases minoritarias: F1 de 0.0 en magreb y macro-F1 de 0.2809 en cinco clases en el split de test. No es fiable para detectar levant o magreb con los datos actuales.
- El desbalance de ArSarcasm condiciona las metricas; la accuracy de 0.7443 en test esta dominada por la clase msa.
- La licencia es propietaria (`proprietary-exclusive-movies-ltd`), lo que restringe el uso comercial y la redistribucion; el backbone mantiene Apache-2.0 y debe respetarse por separado.
- El encoder no se incluye en el repositorio: la carga depende de que `asafaya/bert-base-arabic` siga disponible en la revision fijada. Si el backbone cambia o se retira, el artefacto no se puede reproducir.
- La longitud de contexto efectiva no esta documentada; el ejemplo trunca a 64 tokens, por lo que textos largos pueden perder informacion relevante para el dialecto.
- Solo soporta arabe; no hay evaluacion multilingue.
- Riesgo de sesgo derivado del corpus de origen (ArSarcasm, textos de redes sociales), que puede no representar el arabe escrito formal ni el habla de todas las regiones.
- El artefacto se publico como consecuencia de un rechazo de subida privada por limite de almacenamiento, no por una validacion exhaustiva orientada a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-dialect-arabic-heads-frozen
- Backbone: https://huggingface.co/asafaya/bert-base-arabic
- Kernel de prueba en Kaggle mencionado en la model card: `mrexai/mrex-dialect-artefact-proof` (no se proporciona URL directa en la informacion disponible)
- No se proporcionan enlaces a papers, blogs, repositorios adicionales ni demos en la informacion disponible.
