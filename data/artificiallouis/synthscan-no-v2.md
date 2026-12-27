# artificiallouis/SYNTHSCAN-NO-v2

## Resumen

SYNTHSCAN-NO-v2 es un modelo de clasificacion de texto para la deteccion de contenido generado por IA en noruego (códigos de idioma `nb`, noruego bokmal, y `nn`, noruego nynorsk). Lo desarrolla el usuario artificiallouis y se distribuye a traves de Hugging Face con acceso restringido (gated), lo que obliga a aceptar condiciones de uso antes de descargarlo. El modelo parte de `FacebookAI/xlm-roberta-large` y se ha afinado para una tarea especifica de clasificacion binaria o multiclase sobre texto sintetico. Ocupa unos 0,2 GB en el repositorio y emplea pesos en formato safetensors con implementacion PyTorch. La ficha resulta relevante para equipos que necesiten evaluar trazabilidad editorial, moderacion de contenido o filtrado de texto generado en entornos noruegos, pero conviene subrayar que el propio repositorio esta marcado como `deprecated` y que no consta informacion publica sobre datos de entrenamiento, metricas ni benchmarks. Ademas, el modelo base alternativo listado (`intfloat/multilingual-e5-large`) sugiere que el autor tambien trabaja con representaciones densas multilingues, aunque no se documenta como se combina con el clasificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de `FacebookAI/xlm-roberta-large`) |
| Parametros totales | no disponible (el tag de modelo base indica `xlm-roberta-large`, cuyo tamaño no se detalla en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | noruego bokmal (`nb`) y noruego nynorsk (`nn`) |
| Licencia | `synthscan-research` (licencia personalizada, tag `license:other`) |
| Formato de pesos | safetensors (con soporte PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la familia XLM-RoBERTa en su variante large, un encoder transformer entrenado originalmente con objetivos de modelado de lenguaje enmascarado sobre corpus multilingues. Sobre esa base, el autor aplica un fine-tuning de clasificacion de texto (`pipeline: text-classification`) orientado a detectar texto sintetico en noruego. El repositorio declara `base_model:FacebookAI/xlm-roberta-large` y `base_model:finetune:FacebookAI/xlm-roberta-large`, y tambien referencia `intfloat/multilingual-e5-large`, aunque la informacion disponible no especifica si este ultimo se usa como componente adicional, como modelo de embeddings auxiliar o como comparativa.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset (fuentes humanas frente a generadas, proporciones, dominios), el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa. Tampoco se documentan hiperparametros, epocas ni estrategia de congelado de capas. El estado `deprecated` en los tags indica que el autor recomienda otra version o que el modelo se considera obsoleto para nuevos despliegues.

## Capacidades

- Clasificacion de texto para deteccion de contenido generado por IA en noruego.
- Discriminacion entre `nb` (bokmal) y `nn` (nynorsk) como idiomas etiquetados en el repositorio.
- Inferencia sobre cadenas de texto mediante el pipeline `text-classification` de Transformers.
- Carga directa de pesos safetensors en entornos PyTorch.
- No consta soporte de generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio, tool calling, function calling ni flujos de agentes multi-paso.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderacion editorial en medios noruegos: el clasificador puede marcar articulos o comentarios sospechosos de haber sido generados por IA antes de su publicacion, siempre que el umbral de confianza se calibre con una muestra local.
- Control de integridad academica en Noruega: aplicable como filtro preliminar en trabajos entregados en bokmal o nynorsk, combinado con revision humana dado que el modelo es un clasificador y no una prueba forense.
- Curaduria de datasets de investigacion: util para separar texto humano de texto sintetico en corpus en noruego antes de entrenar otros modelos, reduciendo contaminacion por generacion automatica.
- Deteccion de spam o granjas de contenido automatizadas en foros noruegos: el clasificador puede integrarse en un pipeline de moderacion que priorice mensajes para revision humana.
- Auditoria de contenido generado en campanas de comunicacion: permite etiquetar lotes de textos producidos por herramientas generativas y verificar su proporción frente al contenido original.
- Filtrado previo en pipelines de anotacion: sirve como primera capa para descartar o marcar textos sinteticos antes de enviarlos a anotadores humanos, reduciendo coste y sesgo de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan metricas de exactitud, F1, precision, recall, AUC ni evaluaciones sobre conjuntos como MMLU, HumanEval o GSM8K, que por otra parte no son habituales para un clasificador de este tipo. Tampoco constan evaluaciones especificas de deteccion de texto sintetico en noruego.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,2 GB en disco, por lo que la inferencia en precision completa o media deberia ajustarse a una GPU consumer con varios gigabytes de memoria, aunque el dato exacto no consta.
- GPU recomendadas: no disponibles en la informacion proporcionada; para un encoder de la familia `xlm-roberta-large` suelen utilizarse GPUs con al menos 8-16 GB, pero el autor no publica recomendaciones.
- Compatibilidad con GPU consumer: no confirmada; el tamaño del repo (0,2 GB) sugiere que podria caber en GPUs consumer, pero no se especifica la precision de los pesos ni el pico de memoria durante la inferencia.
- Opciones de despliegue: no constan instrucciones para vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de clasificacion con pesos safetensors, el despliegue natural seria `transformers` en PyTorch o `torch`, pero no hay guia oficial en la ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| artificiallouis/SYNTHSCAN-NO-v2 | no disponible (base xlm-roberta-large) | no disponible | no disponible | synthscan-research | Hugging Face, acceso restringido |
| FacebookAI/xlm-roberta-large | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| intfloat/multilingual-e5-large | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos suficientes para comparar metricas de rendimiento con alternativas especificas de deteccion de texto generado en noruego. Las filas anteriores se incluyen solo como referencia de los modelos base y auxiliares citados en el repositorio, sin valores comparativos de rendimiento.

## Limitaciones y advertencias

- El repositorio esta marcado como `deprecated`, por lo que no se recomienda para nuevos despliegues sin verificar si existe una version posterior.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede bloquear automatizaciones y pipelines de CI.
- La licencia `synthscan-research` es personalizada y no se detallan en la informacion disponible las condiciones exactas para uso comercial, redistribucion o produccion.
- El modelo solo declara soporte para noruego (`nb`, `nn`); no hay evidencia de generalizacion a otros idiomas.
- No hay datos publicados sobre sesgos, tasa de falsos positivos, tasa de falsos negativos ni robustez frente a ataques de evasion o edicion humana del texto generado.
- Al ser un clasificador, existe riesgo de clasificar incorrectamente texto humano como sintetico o viceversa; no debe usarse como prueba definitiva sin revision humana.
- No consta informacion sobre el conjunto de entrenamiento, por lo que no se puede evaluar la contaminacion con dominios concretos (prensa, redes sociales, literatura tecnica).
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues en produccion.
- No se documenta el uso de `intfloat/multilingual-e5-large` en la arquitectura final, lo que introduce ambiguedad sobre el pipeline real de inferencia.
