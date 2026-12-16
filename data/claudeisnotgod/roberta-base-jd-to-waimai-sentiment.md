# claudeisnotgod/roberta-base-jd-to-waimai-sentiment

## Resumen

`claudeisnotgod/roberta-base-jd-to-waimai-sentiment` es un modelo de clasificacion de sentimiento binario en chino, obtenido mediante adaptacion de dominio (domain adaptation) sobre el checkpoint `uer/roberta-base-finetuned-jd-binary-chinese`. El autor parte de un encoder RoBERTa-base preentrenado y afinado previamente para resenas de comercio electronico chino (dominio JD) y lo reajusta de forma suave sobre el conjunto de resenas de reparto de comida a domicilio `C-MTEB/waimai-classification`, conservando integramente el cabezal de clasificacion original (sin parametros inicializados aleatoriamente).

El objetivo declarado es doble: mejorar la precision en el dominio objetivo (resenas de "waimai", con expresiones coloquiales sobre retrasos, derrames, temperatura o raciones) y demostrar que no se produce olvido catastrofico en el dominio de origen, evaluado sobre `lansinuote/ChnSentiCorp`. Con 102.269.186 parametros y una licencia Apache 2.0, es un modelo ligero pensado para inferencia de bajo coste en pipelines de analisis de opiniones en chino.

La relevancia practica reside en que muestra un flujo reproducible de adaptacion de dominio con un presupuesto de entrenamiento minimo (4 epocas en una Tesla T4, 720,29 segundos) y con verificacion explicita de retencion en el dominio fuente, algo poco habitual en checkpoints publicados de clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder, BERT/RoBERTa) con cabezal de clasificacion binaria |
| Parametros totales | 102.269.186 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (RoBERTa-base admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a 8/4 bits no documentada por el autor) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo RoBERTa-base con un cabezal de clasificacion binaria (positivo/negativo). Se inicializa desde `uer/roberta-base-finetuned-jd-binary-chinese`, un checkpoint ya afinado para sentimiento binario en resenas de JD, y se reentrena sobre el dominio de reparto de comida sin reiniciar el cabezal, de modo que todos los parametros provienen del modelo base (cero parametros aleatorios).

El ajuste se realiza con una tasa de aprendizaje moderada de 1,5e-05, scheduler coseno con un 10 % de calentamiento y 4 epocas, en una Tesla T4 con precision mixta bf16 (720,29 segundos en total). El conjunto `C-MTEB/waimai-classification` (8.000 ejemplos de train) se divide de forma estratificada en 7.200 de entrenamiento y 800 de validacion; el test de 1.000 ejemplos y el test de `ChnSentiCorp` (1.200 ejemplos) se reservan para evaluacion ciega. Se aplica una ponderacion de clases moderada (inversa de la raiz cuadrada) para compensar el desbalance y se selecciona la mejor epoca por `macro_f1`. La curva de validacion muestra que la mejor epoca es la 1 (Val Macro F1 92,64 %), con degradacion leve en las epocas 2 a 4 (92,43 % en la epoca 4).

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) en chino sobre texto corto y medio.
- Especializacion en resenas de reparto de comida: retrasos, derrames, temperatura de la comida, raciones, trato del repartidor.
- Capacidad de retencion en el dominio de origen: resenas de comercio electronico y productos generales (verificado sobre ChnSentiCorp).
- Inferencia mediante `transformers` `pipeline("text-classification")`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Monitorizacion de opiniones en plataformas de reparto: clasificar automaticamente miles de resenas de usuarios en positivas y negativas para alimentar paneles de satisfaccion y alertas por incidencias de reparto (retrasos, derrames), aprovechando la mejora de +3,50 puntos de accuracy en el dominio objetivo.
- Enrutado de tickets de soporte: separar quejas de felicitaciones en bandejas de atencion al cliente para priorizar las negativas, con un F1 de clase negativa del 93,95 % declarado por el autor.
- Analisis de calidad por restaurante o repartidor: agregar las predicciones por comercio y por repartidor para detectar patrones sistematicos de quejas y priorizar inspecciones.
- Deteccion de incidencias operativas: identificar resenas que mencionan retrasos o derrames como senal temprana de problemas logisticos, dado que el modelo fue ajustado especificamente sobre ese vocabulario coloquial.
- Clasificacion de resenas de comercio electronico en pipelines ya existentes: al mantener el rendimiento en ChnSentiCorp (86,33 % de accuracy), el modelo puede sustituir al checkpoint JD original sin degradar el analisis de resenas de producto.
- Filtrado previo en estudios de mercado: etiquetar rapidamente corpus de resenas en chino para seleccionar subconjuntos negativos que revisar manualmente, reduciendo el coste de anotacion.
- Clasificacion en entornos con recursos limitados: con 102 millones de parametros y pesos safetensors de 0,4 GB, puede ejecutarse en CPU o en GPU de gama media para volumenes moderados de inferencia por lotes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente; `verified: false` en el model-index).

Dominio objetivo: `C-MTEB/waimai-classification` (test, 1.000 ejemplos).

| Metrica | Antes (base JD) | Despues (modelo) | Cambio |
|---|---|---|---|
| Accuracy | 88,20 % | 91,70 % | +3,50 % |
| Macro F1 | 87,05 % | 90,38 % | +3,33 % |
| ROC-AUC | 95,24 % | 95,95 % | +0,71 % |
| F1 clase negativa | 90,91 % | 93,95 % | +3,04 % |
| F1 clase positiva | 83,19 % | 86,80 % | +3,61 % |

Dominio de origen (retencion): `lansinuote/ChnSentiCorp` (test, 1.200 ejemplos, sin entrenamiento).

| Metrica | Antes (base JD) | Despues (modelo) | Cambio |
|---|---|---|---|
| Accuracy | 83,25 % | 86,33 % | +3,08 % |
| Macro F1 | 82,99 % | 86,33 % | +3,34 % |
| ROC-AUC | 93,17 % | 93,16 % | -0,01 % |

Validacion interna (800 ejemplos estratificados):

| Epoca | Eval Loss | Val Accuracy | Val Macro F1 |
|---|---|---|---|
| 1,0 | 0,2008 | 93,50 % | 92,64 % |
| 2,0 | 0,2066 | 93,37 % | 92,59 % |
| 3,0 | 0,2136 | 93,25 % | 92,43 % |
| 4,0 | 0,2177 | 93,25 % | 92,43 % |

Analisis por muestra en el test de waimai: 54 ejemplos pasan de erroneos a correctos y 19 pasan de correctos a erroneos, con una ganancia neta de +35 aciertos sobre 1.000.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,4 GB para pesos en fp32; alrededor de 0,2 GB en fp16/bf16; en torno a 0,1 GB con cuantizacion de 8 bits (estimacion a partir del tamano de 102 millones de parametros, no documentada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia por lotes pequenos. El entrenamiento se realizo en una Tesla T4 con bf16.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, y tambien en CPU para volumenes moderados.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`; exportacion a ONNX no documentada; integracion en servidores de inferencia tipo TorchServe o FastAPI no documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor solo reporta 720,29 segundos para 4 epocas de entrenamiento en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Accuracy waimai | Licencia |
|---|---|---|---|---|---|
| roberta-base-jd-to-waimai-sentiment | 102,3 M | no disponible | Reparto de comida (zh) | 91,70 % (declarado) | Apache 2.0 |
| uer/roberta-base-finetuned-jd-binary-chinese | 102,3 M | no disponible | Comercio electronico JD (zh) | 88,20 % (medido por el autor) | Apache 2.0 |
| Modelos de sentimiento chino en C-MTEB | no disponible | no disponible | General (zh) | no disponible | variable |

La comparativa se limita al checkpoint base, ya que el autor no reporta resultados frente a otros modelos de la misma categoria en C-MTEB. No se dispone de datos de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta chino; no se ha evaluado su comportamiento en otros idiomas.
- Clasificacion binaria de sentimiento: no distingue intensidad, emociones concretas ni aspectos (comida, reparto, precio) por separado.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre resenas de plataformas chinas de reparto y comercio electronico, puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si puede producir etiquetas erroneas en textos ambiguos, sarcasticos o con sentimiento mixto (el autor muestra ejemplos de resenas con queja y elogio simultaneos).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: los resultados de benchmarks estan declarados por el autor y marcados como no verificados; la mejor epoca en validacion es la primera, lo que sugiere que un ajuste adicional podria degradar el rendimiento; el contexto maximo no esta documentado en la model card; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria.
- El modelo no ha sido evaluado en dominios distintos de waimai y ChnSentiCorp; su generalizacion a otros tipos de resena en chino es incierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/claudeisnotgod/roberta-base-jd-to-waimai-sentiment
- Modelo base: https://huggingface.co/uer/roberta-base-finetuned-jd-binary-chinese
- Dataset objetivo: https://huggingface.co/datasets/C-MTEB/waimai-classification
- Dataset de retencion: https://huggingface.co/datasets/lansinuote/ChnSentiCorp
