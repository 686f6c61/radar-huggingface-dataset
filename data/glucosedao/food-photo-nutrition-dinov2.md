# GlucoseDao/food-photo-nutrition-dinov2

## Resumen

GlucoseDao/food-photo-nutrition-dinov2 es un modelo de vision por computador orientado a la estimacion nutricional a partir de una fotografia de un plato de comida. Lo desarrolla GlucoseDAO y se distribuye en formato ONNX con el pipeline `image-to-text` en Hugging Face, aunque su salida real es una regresion numerica de cinco valores: peso de la comida en gramos, energia en kilocalorias, carbohidratos, proteinas y grasas.

El modelo combina un backbone DINOv2-base de Meta congelado (sin reentrenamiento) con cinco cabezas lineales de regresion ridge entrenadas sobre el conjunto Nutrition5k. El objetivo es ofrecer inferencia local, sin conexion a internet ni claves de API, en telefonos Android y relojes Wear OS mediante la aplicacion GlucoWatch de GlucoseDAO, orientada a personas con diabetes que necesitan estimar carbohidratos de forma rapida.

Es relevante ahora porque ejemplifica una tendencia de modelos pequenos, especializados y ejecutables en dispositivo (166 MiB en float16, por debajo del limite de 200 MiB de la app), pero tambien porque su model card documenta con honestidad sus limitaciones: el rendimiento se degrada mucho fuera del dominio de entrenamiento (una cafeteria de Google en California), llegando a ser peor que predecir la media en algunos conjuntos externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv2-base congelado (ViT) mas cinco cabezas lineales de regresion ridge |
| Parametros totales | No disponible (backbone DINOv2-base de aproximadamente 86 millones; no se especifica el total del paquete) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada fija de 224 x 224 px) |
| Tipos de cuantizacion | Pesos almacenados en float16; aritmetica en float32. No se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (no procesa texto; etiquetas y salidas numericas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (archivo unico `food_nutrition_dinov2.onnx`, 166 MiB) |

## Arquitectura y entrenamiento

El modelo parte de DINOv2-base de Meta, utilizado tal cual y sin reentrenar, bajo licencia Apache-2.0. El backbone transforma la foto en un vector de 1.536 numeros que combina el token de resumen y la media de los parches. Sobre ese vector se entrenan cinco regresores lineales independientes (ridge regression), uno por cada salida: masa, energia, carbohidratos, proteinas y grasas. Los hiperparametros de cada cabeza se seleccionaron mediante validacion cruzada evitando que un mismo plato apareciera en entrenamiento y validacion.

El entrenamiento de las cabezas se realizo sobre 2.755 fotos de entrenamiento de Nutrition5k, aproximadamente 2.750 platos de una cafeteria de Google en California fotografiados desde arriba. El 15 de diciembre de 2026 los pesos pasaron de float32 (330,5 MiB) a float16 (166 MiB) para cumplir el limite de 200 MiB de la aplicacion movil; segun la model card, el error medio en los 60 platos de test apenas vario (como maximo 0,02 unidades por salida). El preprocesado de entrada es fijo: lado corto redimensionado a 256 px, recorte central de 224 px y normalizacion a [0, 1] en formato NCHW.

## Capacidades

- Regresion de cinco valores nutricionales a partir de una foto: peso (g), energia (kcal), carbohidratos (g), proteinas (g) y grasas (g). Las salidas se recortan a cero en el minimo.
- Inferencia local en dispositivo con onnxruntime, sin conexion a internet ni claves de API.
- Entrada de imagen RGB de 224 x 224 px preparada con un pipeline especifico (redimensionado, recorte central y normalizacion).
- Ejecucion por lotes (shape de entrada `[N, 3, 224, 224]`, salida `[N, 5]`).
- Integracion con la aplicacion GlucoWatch para Android y Wear OS como modelo seleccionable en el dispositivo.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa ni conversacion multilingue: no es un modelo de lenguaje.

## Casos de uso

- Registro de carbohidratos en aplicaciones de diabetes: la app captura una foto del plato y obtiene una estimacion inmediata de carbohidratos en gramos, util como punto de partida para el conteo de raciones en personas que monitorizan su glucemia.
- Funcionamiento sin conexion en entornos sin cobertura: al ejecutarse con onnxruntime sobre un archivo ONNX de 166 MiB, funciona en un telefono o portatil sin acceso a red ni API externa, escenario habitual en viajes o zonas rurales.
- Integracion en Wear OS: el tamano reducido y la aritmetica float32 permiten ejecutar la inferencia en relojes, enviando la foto desde el telefono y mostrando el resultado en la muneca.
- Base para ajuste fino con datos propios: al ser un backbone congelado con cabezas lineales, un equipo puede reentrenar las cinco cabezas con fotos de su propia cocina o cafeteria en cuestion de minutos, sin reentrenar DINOv2.
- Prototipado rapido de pipelines de vision nutricional: el archivo ONNX con entrada y salida bien definidas permite conectarlo a un servicio de backend o a una app movil en pocas lineas de Python.
- Investigacion sobre dominio y sesgo de conjuntos de datos: los resultados publicados en DFood-TJ y CGMacros lo convierten en un caso de estudio util para evaluar como un modelo entrenado en una sola cafeteria generaliza (o no) a otras poblaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 60 platos de test de Nutrition5k no vistos en entrenamiento (fotos cenitales preparadas como en la app):

| Salida | Error medio de este modelo | Error medio prediciendo siempre la media |
|---|---|---|
| Peso | 29 g | 118 g |
| Energia | 56 kcal | 174 kcal |
| Carbohidratos | 5,7 g | 13,3 g |
| Proteinas | 4,5 g | 15,1 g |
| Grasas | 5,1 g | 11,7 g |

Resultados en conjuntos fuera de dominio:

| Conjunto de prueba | Metrica | Este modelo | Prediciendo la media |
|---|---|---|---|
| Food Portion Benchmark | Error en peso del plato | ~260 g | 190 g |
| DFood-TJ (3.280 fotos de comidas chinas) | Carbohidratos | 24,4 g | 27,7 g |
| DFood-TJ | Energia | 163 kcal | 196 kcal |
| DFood-TJ | Proteinas | 16,3 g | 9,1 g |
| CGMacros (1.352 comidas con fotos de telefono) | Carbohidratos | 34,7 g | 27,6 g |

En CGMacros el modelo predice en media 27 g por debajo y no ordena las comidas por carbohidratos (Spearman -0,07). Para comparar, se cita que modelos vision-lenguaje grandes (Qwen4-35B-A3B y otros) tienen errores de 113-144 g en peso en el Food Portion Benchmark; Qwen4-35B-A3B obtiene 29,7 g de error de carbohidratos en CGMacros. No se han publicado resultados de MMLU, HumanEval ni GSM8K, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo ONNX ocupa 166 MiB en float16; con pesos activados en float32 y buffers de activacion el consumo estimado ronda 0,4-1 GB de RAM, apto para telefonos y relojes de gama media-alta.
- GPU recomendadas: cualquier GPU capaz de ejecutar onnxruntime; no se publican requisitos especificos. DINOv2-base con entrada de 224 x 224 es manejable en GPUs de consumo como RTX 3060 o superiores, y tambien en CPU.
- Cabe en GPU de consumo sin problema; en el caso extremo cabe en un telefono Android moderno con la aplicacion GlucoWatch.
- Despliegue: onnxruntime (Python, Android, iOS, C++), integrdo en la app GlucoWatch. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de imagen).
- Latencia y throughput: no disponibles en la informacion proporcionada. Para referencia, una pasada de DINOv2-base con 224 x 224 en CPU moderna suele estar en decenas o cientos de milisegundos, y en GPU movil en el orden de decenas de milisegundos, pero esto no esta medido en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento carbohidratos (CGMacros) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GlucoseDao/food-photo-nutrition-dinov2 | Regresion sobre DINOv2-base congelado | Backbone ~86M + 5 cabezas lineales (total no disponible) | Imagen 224 x 224 px | 34,7 g de error medio | CC-BY-4.0 | ONNX en Hugging Face |
| Modelos vision-lenguaje grandes (Codex, Kimi, Qwen) citados en la model card | VLM generativos | No disponible | No disponible | Qwen4-35B-A3B: 29,7 g en CGMacros | No disponible | No disponible como archivo local pequeno |
| Prediccion trivial de la media del conjunto | Baseline estadistico | 5 escalares | No aplica | 27,6 g en CGMacros | No aplica | No aplica |

No se dispone de otros modelos comparables con especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio muy marcado: entrenado sobre platos de una sola cafeteria de Google en California fotografiados desde arriba. En comidas de otras cocinas, platos o angulos el error puede superar al de predecir la media (260 g frente a 190 g en el Food Portion Benchmark).
- En CGMacros, con fotos de telefono de personas reales, el error de carbohidratos (34,7 g) es peor que la media (27,6 g) y la correlacion de orden es nula (Spearman -0,07).
- Alucinacion no aplica en sentido estricto (no genera texto), pero las salidas son estimaciones con errores medios de decenas de gramos, incompatibles con el uso clinico sin supervision.
- No es un sustituto de un registro nutricional calibrado: la propia model card lo recomienda como punto de partida para ajuste fino con fotos propias, no como contador de comidas listo para produccion.
- Limitaciones de idioma y texto: el modelo no procesa texto; no extrae nombres de platos ni ingredientes.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el backbone DINOv2-base subyacente mantiene su licencia Apache-2.0 y conviene revisar las condiciones de redistribucion conjunta.
- El paso a float16 se realizo para cumplir el limite de la app movil; segun la model card el impacto en error es minimo (hasta 0,02 unidades), pero las salidas siguen siendo float32 sobre aritmetica float32.
- La comprobacion en la app GlucoWatch estaba en cola en el momento de redactar la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/food-photo-nutrition-dinov2
- Backbone DINOv2-base: https://huggingface.co/facebook/dinov2-base
- Aplicacion GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Repositorio de codigo: https://github.com/GlucoseDAO/glucosuite-ml
- Coleccion GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
- Instrucciones de instalacion de la app: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
- Conjunto de datos Nutrition5k: no disponible (referenciado en la model card sin URL)
