# alphaedge-ai/mt5-base-mlg-32768

## Resumen

mt5-base-mlg-32768 es una version podada (trimmed) de google/mt5-base, publicada por alphaedge-ai, especializada en malgache (codigo de idioma mg). El modelo reduce el vocabulario original de mT5 de 250.112 a 32.768 tokens, lo que disminuye el numero de parametros de 582.401.280 a 248.560.896 (un 57,32% menos) y el tamano en disco hasta aproximadamente 2,0 GB en safetensors. La poda se realizo mediante la metodologia de trimming descrita en el blog de Hugging Face, usando 99.745 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes del malgache.

El modelo conserva los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, por lo que sigue siendo compatible con el pipeline de text2text-generation de mT5. Al estar basado en mT5-base, hereda la arquitectura encoder-decoder de tipo transformer con atencion completa y una longitud de contexto de 512 tokens (caracteristica del mT5 original, no ampliada en esta version). Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Es relevante para desarrolladores que necesitan un modelo de lenguaje para malgache con una huella de memoria mucho menor que el mT5-base completo, manteniendo el formato y la API de transformers. No obstante, al haberse eliminado los tokens poco frecuentes en malgache, el rendimiento en otros idiomas se degrada de forma significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el mT5-base original usa 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion via herramientas externas como bitsandbytes o llama.cpp no confirmada) |
| Idiomas soportados | malgache (mg) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una version podada de google/mt5-base, un transformer encoder-decoder preentrenado de forma masiva y multilingue. La innovacion principal de esta version no esta en el entrenamiento sino en la reduccion del vocabulario: se eliminaron los tokens del vocabulario original que no son relevantes para el malgache, pasando de 250.112 a 32.768 tokens. Para identificar que tokens conservar se utilizaron 99.745 textos del dataset lbourdois/fineweb-2-trimming. Se mantuvieron los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`, lo que preserva la funcionalidad de rellenado de huecos (fill-mask) y de generacion text2text.

No se indica en la informacion disponible si hubo un reentrenamiento posterior a la poda, ni datos sobre RLHF, DPO o ajuste fino. La model card indica que el modelo podado deberia comportarse de forma similar al original en malgache, pero advierte que puede rendir peor en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma seleccionado. El pipeline declarado en el Hub es fill-mask, aunque los tags incluyen tambien text2text-generation.

## Capacidades

- Generacion de texto y rellenado de huecos (fill-mask) en malgache, heredadas de la arquitectura mT5.
- Generacion text2text (traduccion, resumen, respuesta a preguntas) si se formula la tarea como secuencia a secuencia, aunque no hay evidencia en la informacion disponible de un ajuste especifico para estas tareas.
- Soporte de tokens centinela `<extra_id_N>` para tareas de denoising y span corruption.
- Tokenizacion con byte fallback para caracteres fuera del vocabulario reducido.
- Capacidades multilingues: limitadas al malgache; el rendimiento en otros idiomas no esta garantizado y la model card advierte de su degradacion.
- No se menciona soporte de tool calling, function calling, agentes, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Procesamiento de texto en malgache con recursos limitados: el modelo reduce el tamano a 248,5 millones de parametros y unos 2 GB en disco, lo que permite desplegarlo en entornos con poca memoria donde el mT5-base completo (582 millones de parametros) no cabria.
- Rellenado de huecos (fill-mask) para correccion o autocompletado de texto en malgache: el pipeline declarado es fill-mask y el modelo conserva los tokens centinela, por lo que puede usarse para predecir tokens enmascarados en frases del idioma.
- Generacion text2text para tareas de transformacion (normalizacion, parafraseo, resumen) en malgache: al ser un encoder-decoder de mT5, puede recibir una secuencia de entrada y generar una de salida, aunque no hay benchmarks que confirmen su calidad en estas tareas.
- Prototipado e investigacion en PLN para malgache: sirve como punto de partida ligero para ajuste fino en tareas especificas del idioma sin cargar el vocabulario completo de 250.112 tokens.
- Despliegue en entornos de inferencia con presupuesto de memoria ajustado: el menor tamano de vocabulario reduce la matriz de embeddings y la memoria necesaria en CPU o GPU consumer.
- Filtrado o preprocesamiento de corpus en malgache: puede usarse para puntuar o enmascarar texto en pipelines de limpieza de datos, aprovechando su tokenizador reducido y su licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB para los 248,5 millones de parametros, mas overhead de activaciones y tokenizador; el repo ocupa 2,0 GB en disco.
- En fp16/bf16 la huella de pesos se reduce a unos 500 MB, aunque no se confirma en la informacion disponible que existan pesos en esos formatos.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) deberia poder cargar el modelo en fp32 o fp16; no se dispone de datos de latencia ni throughput.
- Cabe en GPU consumer: si, al ser un modelo de 248,5 millones de parametros.
- Opciones de despliegue: transformers (libreria declarada en el Hub), y potencialmente vLLM, TGI o llama.cpp si se convierten los pesos, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-mlg-32768 | 248.560.896 | 32.768 | no disponible (mT5-base: 512) | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | 250.112 | 512 (segun el paper de mT5) | Apache 2.0 | Hugging Face |
| google/mt5-small | no disponible en la informacion proporcionada | 250.112 | 512 (segun el paper de mT5) | Apache 2.0 | Hugging Face |
| google/mt5-large | no disponible en la informacion proporcionada | 250.112 | 512 (segun el paper de mT5) | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia mT5 porque no se dispone de datos de otros modelos especializados en malgache en la informacion proporcionada. Frente a google/mt5-base, la version podada reduce parametros un 57,32% y vocabulario un 86,90%, a costa de perder cobertura multilingue.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del malgache: la model card advierte explicitamente de que los tokens poco frecuentes en el idioma seleccionado se eliminaron del vocabulario.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion; al ser un modelo base sin ajuste instructivo confirmado, la generacion libre puede ser poco fiable.
- Longitud de contexto: no se especifica en la informacion disponible; el mT5-base original esta limitado a 512 tokens, lo que restringe tareas con contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de atribucion y las del modelo base google/mt5-base.
- Sin datos de benchmarks: no hay evidencia publicada de que el modelo podado mantenga la calidad del original en malgache mas alla de la afirmacion de la model card.
- Modelo con muy poca traccion en el Hub (10 descargas, 0 likes en el momento de la consulta), lo que implica poca validacion por parte de la comunidad.
- El pipeline declarado es fill-mask pero los tags incluyen text2text-generation; conviene verificar la tarea real antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-mlg-32768
- Modelo base google/mt5-base: https://huggingface.co/google/mt5-base
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset lbourdois/fineweb-2-trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
- Imagen de estadisticas de trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mt5-base-32768.png
