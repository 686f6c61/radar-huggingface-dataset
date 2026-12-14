# bobzhou0/muse-glimmer-30b-forecasting-lora

## Resumen

Muse-Glimmer-30B forecasting LoRA es un adaptador de bajo rango (LoRA) publicado por el usuario bobzhou0 sobre el modelo base meta-models/Muse-Glimmer-30B, un modelo de 30.000 millones de parametros. El adaptador convierte el modelo base en un pronosticador aumentado por busqueda: dada una pregunta binaria con fecha de corte, el modelo consulta un archivo web local anterior a esa fecha mediante las herramientas `web_search` y `fetch_page` y emite una probabilidad calibrada de que la respuesta sea "si" en el formato `<answer>P(YES)</answer>`.

El adaptador se entreno para la competicion White Circle Halo (pista `ft-meta`) usando la herramienta Halo, con dos etapas de GRPO offline sobre LoRA. La primera etapa entrena episodios completos de busqueda con recompensa Brier y log score; la segunda anade una calibracion aprendida que reduce la estimacion bruta mediante una transformacion logit fija de pendiente 0,5. El resultado es un unico LoRA de rango 48 que suma tres LoRA de rango 16 sobre el modelo base sin modificar.

La relevancia del adaptador es acotada pero concreta: demuestra que un ajuste fino ligero (1,6 GB de pesos) puede mejorar la calibracion y el log score de un modelo de 30B en tareas de pronostico con busqueda, sin degradar capacidades generales (94,93% frente a 94,80% del base en 750 items emparejados). No obstante, sus mejoras en Brier son modestas y no significativas en la particion fresca (p 0,077), y presenta una limitacion conocida cuando las preguntas incluyen el precio de mercado de la multitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Muse-Glimmer-30B; rango 48, alpha 96, proyecciones de atencion y MLP de las capas de texto |
| Parametros totales | No disponible (adaptador de 1,6 GB; el modelo base es de 30B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 48 con alpha 96 aplicado a las proyecciones de atencion y MLP de las capas de texto del modelo base Muse-Glimmer-30B, en la revision `1297fd7dfeac4598948a5d15886968435c81c2b7`. El adaptador liberado es la suma exacta de tres LoRA de rango 16 compuestos sobre el modelo base sin modificar. El modelo base se carga con `AutoModelForImageTextToText`, lo que sugiere capacidades multimodales en el modelo original, aunque la model card no las detalla.

El entrenamiento consta de dos etapas, ambas con GRPO offline de Halo sobre LoRA. La etapa 1 (rango 32) entrena episodios de busqueda on-policy completos, cuatro por pregunta, con recompensa basada en Brier y log score recortado del resultado real, menos costes por respuestas forzadas y llamadas excesivas a herramientas. La ronda 1 uso 1.000 preguntas equilibradas y 4.000 episodios hasta el paso 126 de la EMA de Polyak; la ronda 2 uso 448 preguntas remuestreadas del modelo de la ronda 1 durante 80 pasos. La etapa 2 (rango 16) ensena al turno de respuesta final a escribir una linea de calibracion y reducir su estimacion bruta con logit g(p) = 0,5 * logit(p), en 100 pasos. Todos los documentos que la herramienta de busqueda puede devolver fueron rastreados antes de la fecha de pronostico de cada pregunta, y una auditoria de los 4.000 episodios de la etapa 1 no encontro documentos posteriores a esa fecha.

## Capacidades

- Pronostico binario calibrado: dada una pregunta con fecha de corte, emite una probabilidad P(YES) en el formato `<answer>P(YES)</answer>`.
- Busqueda aumentada: usa las herramientas `web_search` y `fetch_page` sobre un archivo web local anterior a la fecha de corte.
- Razonamiento multi-paso: los episodios de entrenamiento incluyen cadenas de busqueda y lectura antes de la respuesta final.
- Calibracion aprendida: aplica una transformacion logit de pendiente fija para reducir la sobreconfianza.
- Capacidades generales del modelo base preservadas: MMLU 92,0%, GSM8K 95,3% e instrucciones 100% en la evaluacion emparejada.
- Soporte de tool calling: integrado con las herramientas de busqueda del entorno Halo.
- Capacidades multimodales del modelo base: no detalladas en la informacion disponible.

## Casos de uso

- Pronostico de eventos con fecha de corte: el modelo recibe una pregunta binaria y una fecha, busca en el archivo web anterior a esa fecha y devuelve una probabilidad calibrada; es adecuado porque todo su entrenamiento garantiza que no ve documentos posteriores al corte.
- Evaluacion de riesgo en investigacion: equipos que necesitan estimaciones probabilisticas reproducibles sobre eventos futuros pueden usar el adaptador con el arnes `forecasting/eval.py --search` de Halo para generar pronosticos auditables.
- Analisis de calibracion de modelos: investigadores que estudian la calibracion de LLM pueden comparar la transformacion logit aprendida con la salida bruta del modelo base en el mismo conjunto de preguntas.
- Generacion de senales para sistemas de decision: el formato de salida estructurado permite integrar las probabilidades en pipelines que agreguen multiples pronosticos o alimenten modelos de decision.
- Benchmarking de agentes de busqueda: el adaptador sirve como referencia para comparar estrategias de recuperacion y calibracion en tareas de pronostico con busqueda restringida temporalmente.
- Investigacion sobre GRPO offline: el adaptador y el dataset `bobzhou0/halo-forecasting-dataset` permiten reproducir o extender el entrenamiento con la herramienta Halo.
- Evaluacion de sesgo temporal en agentes: al garantizar un archivo pre-corte, el modelo es util para estudiar como afecta la informacion disponible en el momento del pronostico a la calidad de la estimacion.

## Benchmarks y rendimiento

Brier score (menor es mejor), log score (mayor es mejor), ECE sobre 10 bins. Los p-valores son bootstraps agrupados por pregunta con 2.000 remuestras.

| Evaluacion | Este adaptador | Base hibrido | Diferencia |
|---|---|---|---|
| Fresh split oct-dic 2026, 200 preguntas x 3 semillas (n=600): Brier | 0,2073 | 0,2219 | -0,0146 (p 0,077) |
| Fresh: log score | -0,6126 | -0,7569 | +0,1443 (p < 0,001) |
| Fresh: ECE | 0,1508 | 0,1844 | -0,0336 (p 0,025) |
| Fresh: respuestas malformadas | 0 / 600 | 12 / 600 | |
| Hard dev split (n=300): Brier | 0,2444 | 0,2673 | -0,0229 (p 0,039) |
| ForecastBench 2026-09-27, ciego (n=200): Brier | 0,1824 | 0,1825 | -0,0001 (p 0,99) |
| ForecastBench ciego: ECE | 0,0434 | 0,0813 | |

Otros modelos en la particion fresca (mismas preguntas): nikhilchandak/OpenForecaster-8B 0,2947 Brier; LightningRodLabs/foresight-32B 0,3403 Brier; baseline comercial gemini-3.8-flash 0,2086 Brier.

Capacidades generales (750 items emparejados): 94,93% global frente a 94,80% del base (MMLU 92,0% vs 91,7%, GSM8K 95,3% vs 95,3%, comprobaciones de instrucciones 100% vs 100%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base de 30B y de su cuantizacion.
- GPU recomendadas: no disponible; el modelo base de 30B requiere GPUs de alta capacidad para precision completa, aunque no se detallan.
- Cabe en GPU consumer: no disponible; el adaptador en si ocupa 1,6 GB, pero el modelo base de 30B condiciona el requisito.
- Opciones de despliegue: PEFT con Transformers (ejemplo de la model card con `PeftModel` y `AutoModelForImageTextToText`); otras opciones no detalladas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Brier (fresh split) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Muse-Glimmer-30B forecasting LoRA) | 30B base + LoRA rango 48 | No disponible | 0,2073 | other | Hugging Face |
| nikhilchandak/OpenForecaster-8B | 8B | No disponible | 0,2947 | No disponible | Hugging Face |
| LightningRodLabs/foresight-32B | 32B | No disponible | 0,3403 | No disponible | Hugging Face |
| gemini-3.8-flash (comercial) | No disponible | No disponible | 0,2086 | Propietaria | API comercial |

## Limitaciones y advertencias

- La mejora en Brier sobre la particion fresca no es estadisticamente significativa (p 0,077); la mejora en log score y ECE si lo es.
- Limitacion conocida: cuando las preguntas de ForecastBench incluyen el precio de mercado de la multitud en la fecha de congelacion (n=100), la calibracion de pendiente fija arrastra esos pronosticos ya anclados hacia 0,5, empeorando el Brier a 0,1575 frente a 0,1314 del base (p 0,007) y 0,1291 del precio bruto de la multitud; el modelo de etapa 1 solo obtiene 0,1287 en ese caso.
- El mapa de calibracion no depende del contexto, que es la causa de la limitacion anterior.
- En ForecastBench ciego la mejora en Brier es practicamente nula (0,1824 frente a 0,1825, p 0,99).
- El adaptador esta disenado exclusivamente para pronostico con busqueda sobre un archivo pre-corte; no se documentan otros usos.
- Licencia "other": no se detallan los terminos de uso comercial; es necesario consultar la licencia del modelo base y del adaptador antes de un uso en produccion.
- Idiomas soportados no documentados.
- El modelo esta declarado para investigacion en pronostico; no constituye asesoramiento financiero, legal ni medico.
- Solo 2 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados reportados.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bobzhou0/muse-glimmer-30b-forecasting-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/bobzhou0/halo-forecasting-dataset
- Herramienta Halo: https://github.com/whitecircle/halo
