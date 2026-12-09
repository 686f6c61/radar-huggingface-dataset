# incrediblecrab/llmmm-recipes

## Resumen

llmmm-recipes es un modelo de completado de ingredientes desarrollado por el usuario incrediblecrab. Dado un conjunto de nombres de ingredientes (una "despensa"), predice cuales faltan para completar una receta. Se trata de un modelo muy pequeno, de 1.515.006 parametros, entrenado desde cero (sin inicializacion desde un checkpoint preentrenado) sobre 4.653.430 registros canonicos de recetas. No genera instrucciones de cocina ni texto libre: su tarea es la prediccion de conjuntos de ingredientes.

El modelo se publica junto con un sistema de busqueda de recetas restringida ("constrained recipe finder") y unas politicas de ranking de 705 parametros. La arquitectura se etiqueta como set-transformer, es decir, un transformer que opera sobre conjuntos no ordenados de ingredientes en lugar de secuencias de texto. El repositorio incluye pesos en safetensors y el codigo de busqueda, pero no incluye el catalogo de recetas ni el corpus de ingredientes necesarios para ejecutar el buscador.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje generalista, sino un componente especializado de recuperacion y completado de ingredientes con licencia no comercial (CC BY-NC 4.0) y un numero de descargas muy bajo (21). Resulta interesante como ejemplo de modelo de dominio muy pequeno entrenado a escala de corpus, pero no es adecuado para tareas de generacion de texto, razonamiento o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Set-transformer (transformer sobre conjuntos de ingredientes) |
| Parametros totales | 1.515.006 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la busqueda acepta un codigo de idioma de fuente opcional) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors, PyTorch (pytorch_model_hub_mixin) |

## Arquitectura y entrenamiento

El modelo se describe como un set-transformer: procesa conjuntos de nombres canonicos de ingredientes en lugar de secuencias de texto, lo que encaja con la tarea de predecir elementos faltantes de un conjunto. Tiene 1.515.006 parametros, incluidos pesos y sesgos, y se entreno desde cero sobre los 4.653.430 registros canonicos de recetas, sin usar ningun checkpoint preentrenado para la inicializacion. La model card indica que se completaron 3 epocas.

El sistema de ranking asociado (705 parametros) se entreno en dos etapas: aprendizaje supervisado listwise seguido de REINFORCE con acciones muestreadas, regularizacion por entropia y una penalizacion KL respecto a la politica supervisada. Cada etapa uso los 4.653.430 registros canonicos, generando en conjunto 9.306.860 consultas de entrenamiento y 18.613.720 acciones de refuerzo muestreadas. La recompensa es la recuperacion del conjunto canonico de ingredientes de la fuente, no feedback humano. La politica por defecto es la supervisada; REINFORCE no demostro una ganancia adicional en validacion.

## Capacidades

- Completado de ingredientes: predice ingredientes faltantes a partir de un conjunto de nombres canonicos.
- Busqueda de recetas restringida: recupera recetas existentes filtrando por ingredientes obligatorios, ingredientes excluidos, tiempo total maximo, limite de ingredientes faltantes, raciones y codigo de idioma de fuente opcional.
- Ranking de candidatos: aplica puntuaciones aprendidas sobre un maximo de 2.000 candidatos preseleccionados por una linea base.
- No genera instrucciones de cocina ni texto libre.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento, vision ni audio.
- Capacidades multilingues: no disponibles; solo se documenta un codigo de idioma de fuente opcional en la busqueda.

## Casos de uso

- Completado de despensas en aplicaciones de cocina: dado un conjunto de ingredientes que el usuario tiene en casa, el modelo sugiere los que faltan para una receta, usando la prediccion de conjuntos sobre nombres canonicos.
- Busqueda filtrada de recetas: un usuario indica ingredientes obligatorios, un tiempo maximo de 30 minutos y un limite de ingredientes faltantes; el buscador devuelve recetas que cumplen las restricciones y reporta los ingredientes ausentes.
- Filtrado por exclusion de ingredientes: util para alergias o preferencias, excluyendo ingredientes concretos de los resultados de busqueda (con la advertencia de que no es una comprobacion de seguridad alergenica).
- Recomendacion basada en tiempo de preparacion: el filtro de tiempo total maximo permite construir recomendaciones para franjas horarias concretas, teniendo en cuenta que solo 681.275 de los 4.653.430 registros tienen tiempo de fuente conocido.
- Analisis de frecuencias de ingredientes: el dataset publicado de 4.653.430 registros de ingredientes permite estudios de coocurrencia y frecuencia de ingredientes en corpus de recetas.
- Prototipado de sistemas de recuperacion con restricciones: el codigo de busqueda y las politicas de ranking sirven como referencia para implementar recuperacion con presupuesto acotado y reporte explicito de truncamiento.

## Benchmarks y rendimiento

La model card reporta una evaluacion de busqueda en vivo sobre 200 consultas de despensa reservadas (held-out), sin insertar la receta fuente en la recuperacion:

| Metrica | Valor |
|---|---|
| Recuperacion del conjunto fuente en el top 5 | 83,5 % |
| Conjunto fuente presente en la lista corta | 99,0 % |
| Tiempo mediano de peticion | 0,43 s |
| Percentil 95 de tiempo de peticion | 2,05 s |
| Timeouts | 0 |
| Violaciones de restricciones | 0 |
| Consultas que alcanzaron presupuesto de recuperacion | 162 de 200 |
| Mejora frente a la heuristica (top 5) | +8,0 puntos porcentuales (IC95 bootstrap: 4,5 a 12,0) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es coherente con la naturaleza del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos del modelo (1.515.006 parametros); el cuello de botella es el catalogo y el corpus de ingredientes, no el modelo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de memoria; tambien en CPU.
- Opciones de despliegue: PyTorch con pytorch_model_hub_mixin; el buscador requiere un catalogo SQLite local autorizado y el corpus recipe_ids.npz, que no se incluyen en el repositorio publico.
- Latencia y throughput: mediana de 0,43 s y p95 de 2,05 s por peticion de busqueda en una ejecucion local medida (sin incluir inicializacion); no es una garantia de nivel de servicio.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de completado de ingredientes o busqueda de recetas con arquitectura set-transformer y este orden de magnitud de parametros.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion.
- El modelo no genera instrucciones de cocina; solo predice y recupera ingredientes y recetas existentes.
- Los datos necesarios para ejecutar el buscador (catalogo SQLite autorizado y corpus recipe_ids.npz) no se incluyen en el repositorio publico.
- Solo 681.275 de los 4.653.430 registros tienen tiempo total de fuente conocido; los tiempos desconocidos no pasan un filtro de tiempo.
- Las coincidencias normalizadas de ingredientes no constituyen una lista de la compra completa ni una comprobacion de seguridad alergenica.
- Las unidades faltantes no se inventan, las matrices de cantidades inconsistentes no se emparejan y las raciones no escalan cantidades ni tiempos de coccion.
- Las metricas de recuperacion son sinteticas y no establecen calidad gustativa, calidad culinaria ni generalizacion a recetas no vistas.
- Riesgo de sesgo y alucinacion: no documentado en la informacion disponible; el modelo opera sobre conjuntos cerrados de ingredientes canonicos, lo que limita la generacion libre pero no elimina errores de prediccion.
- La recuperacion esta acotada y reporta cuando se alcanza el presupuesto de lista corta o de escaneo; no hay fallback silencioso entre ranking aprendido y heuristico.
- La validacion y el test excluyen hashes de despensas del entrenamiento de ranking, pero las recetas y familias duplicadas no se reservan.
- Una peticion de validacion de RL agoto el tiempo de espera y la causa no se aislo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/incrediblecrab/llmmm-recipes
- Demo publica: https://huggingface.co/spaces/incrediblecrab/llmmm-recipes-demo
- Dataset de ingredientes: https://huggingface.co/datasets/incrediblecrab/llmmm-recipe-ingredients
- Paper citado (set-transformer, arXiv 2605.22391): https://arxiv.org/abs/2605.22391
- Paper citado (transformer, arXiv 1706.03762): https://arxiv.org/abs/1706.03762
