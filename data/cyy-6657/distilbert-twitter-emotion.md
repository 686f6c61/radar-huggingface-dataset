# cyy-6657/distilbert-twitter-emotion

## Resumen
`cyy-6657/distilbert-twitter-emotion` es un ajuste fino (fine-tuning) del checkpoint DistilBERT base de Hugging Face, desarrollado por el usuario cyy-6657 y publicado el 26 de diciembre de 2026. Resuelve una tarea de clasificación de emociones en seis clases (tristeza, alegría, amor, ira, miedo y sorpresa) sobre textos en inglés, entrenado con el corpus `dair-ai/emotion`. Se trata de un experimento de curso, no de un modelo listo para producción, tal como advierte el propio autor en la model card.

El modelo parte de una arquitectura transformer encoder tipo DistilBERT y conserva el tokenizador y la configuración del modelo base, con una cabeza de clasificación adaptada a seis etiquetas. El entrenamiento se limita a 1.200 ejemplos con las cinco primeras capas del encoder congeladas, validación sobre 400 ejemplos y evaluación sobre 400 ejemplos reservados. Su relevancia es metodológica: sirve como ejemplo reproducible de ajuste eficiente con pocos datos y pocos recursos computacionales.

El tamaño del repositorio es de 0,3 GB y los metadatos del Hub indican 66.958.086 parámetros de pesos completos (cifra que probablemente incluya el checkpoint empaquetado, ya que DistilBERT base tiene unos 67 millones de parámetros y esta variante añade una cabeza de clasificación). El contexto efectivo no está documentado explícitamente y depende de la configuración de DistilBERT base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo DistilBERT (destilación de BERT, 6 capas) con cabeza de clasificación de 6 clases |
| Parametros totales | 66.958.086 segun metadatos del Hub (no disponible desglose exacto) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (limitada por la configuracion del DistilBERT base, normalmente 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32); susceptible de cuantizacion a int8 dinamica en PyTorch, aunque no documentada por el autor |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura DistilBERT: un transformer encoder de 6 capas, 12 cabezas de atencion y dimensionalidad oculta de 768, obtenido por destilacion de BERT base. Sobre el encoder se ha reemplazado la cabeza de clasificacion original (probablemente por una linear de proyeccion a 768 -> 6, con funcion de activacion no especificada) para adaptarla a la tarea de seis emociones.

El procedimiento de entrenamiento es deliberadamente reducido: se congelan las cinco primeras capas del encoder y solo se optimizan la sexta capa y la cabeza de clasificacion sobre 1.200 ejemplos de `dair-ai/emotion`, con 400 ejemplos de validacion para seleccionar el hiperparametro e 400 ejemplos de test reservados. El mejor resultado corresponde a la configuracion C en la epoca 2. No se documenta el uso de tecnicas de alineacion como RLHF o DPO, ni composicion detallada del dataset (numero total de muestras originales, distribucion por clase o filtraPardo). Tampoco se menciona optimizador, learning rate, batch size ni semilla. No hay innovaciones tecnicas destacables mas alla del ajuste parcial de capas.

## Capacidades
- Clasificacion de texto en ingles en seis etiquetas de emocion: tristeza, alegria, amor, ira, miedo y sorpresa.
- Generacion de probabilidades por clase (logits y salida softmax) aptas para umbralizado o ranking.
- Uso mediante pipeline `text-classification` de Hugging Face Transformers.
- No dispone de generacion de texto libre, tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No dispone de modo de pensamiento (etiquetas think) ni capacidades multimodales (vision, audio).
- Multilingue solo en ingles; no esta validado en castellano ni en otros idiomas.

## Casos de uso
- Moderacion de comentarios en redes sociales: el modelo asigna una probabilidad de ira o miedo que puede utilizarse para enrutar mensajes potencialmente hostiles a revision humana. Adecuado por su bajo coste de inferencia, aunque el macro F1 de 0,62 desaconseja su uso sin supervision.
- Analisis de sentimiento con granularidad emocional en reviews de producto: agrupar resenas en seis categorias para generar informes de experiencia de cliente.
- Deteccion de emociones en encuestas abiertas: procesado por lotes de respuestas en ingles y agregacion por clase dominante.
- Prototipado academico y aprendizaje: ejemplo reproducible para asignaturas de NLP que demuestren fine-tuning parcial de transformers con pocos ejemplos.
- Clasificacion en tiempo real en dispositivos edge: al rondar los 67 millones de parametros, puede ejecutarse en CPU con latencias de milisegundos para clasificar tuits individuales.
- Filtrado previo en pipelines de anotacion: priorizar muestras de tristeza o miedo para revision humana en flujos de anotacion semi-automatica.
- Baseline en investigacion: punto de partida para comparar estrategias de fine-tuning completo, LoRA o modelos mayores sobre el mismo dataset `dair-ai/emotion`.

## Benchmarks y rendimiento
Los unicos datos publicados por el autor son los resultados sobre el conjunto de test reservado (400 ejemplos):

| Metrica | Resultado (epoca 2, config C) |
|---|---|
| Accuracy | 0,73 |
| Macro F1 | 0,6209 |
| Weighted F1 | 0,7212 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Las cifras corresponden a un test muy pequeno (400 muestras) y a un entrenamiento con solo 1.200 ejemplos, por lo que la varianza estimada es alta.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en fp32 para el modelo completo; inferior si se cuantiza a int8 dinamica.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060/4090 o una T4 en cloud son sobradas. No requiere A100/H100.
- Cabe en GPUs de consumo: si, incluso en GPUs integradas o en CPU con optimizaciones de exportacion.
- Opciones de despliegue: `transformers` con pipeline `text-classification`, exportacion a ONNX, TorchScript o uso en `llama.cpp` solo si se convierte a GGUF (no documentado). Compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano y arquitectura, se espera una latencia sub-50 ms por muestra en GPU y decenas de miles de muestras por segundo en batch en GPU moderna, pero son estimaciones no validadas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento en `dair-ai/emotion` | Licencia | Notas |
|---|---|---|---|---|---|
| cyy-6657/distilbert-twitter-emotion (este) | ~67 M | No disponible (heredado, tipicamente 512) | Acc 0,73 / Macro F1 0,62 (test 400) | Apache 2.0 | Fine-tuning parcial, 1.200 ejemplos |
| distilbert-base-uncased | 66 M | 512 tokens | No disponible | Apache 2.0 | Checkpoint base sin fine-tuning, solo encoder |
| bert-base-uncased | 110 M | 512 tokens | No disponible | Apache 2.0 | Alternativa encoder mas grande, mayor coste |
| Modelos especificos de emocion en el Hub | No disponible | No disponible | No disponible | Variable | No se dispone de comparativa cuantitativa en la informacion proporcionada |

La comparativa cuantitativa con otros modelos afinados sobre el mismo dataset no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- El propio autor indica explicitamente que es un experimento de curso y no un clasificador apto para produccion.
- El entrenamiento con solo 1.200 ejemplos y 2 epocas implica riesgo alto de sobreajuste y de sesgo hacia clases mayoritarias (el macro F1 de 0,62 frente al weighted F1 de 0,72 sugiere peor rendimiento en clases minoritarias como sorpresa o miedo).
- Alto riesgo de alucinacion de etiquetas en textos fuera de distribucion (por ejemplo, dominios muy distintos a Twitter o al dataset `dair-ai/emotion`).
- Limitado a ingles; su comportamiento en castellano u otros idiomas no ha sido evaluado.
- No se han evaluado sesgos demograficos, culturales ni de genero; el modelo puede reproducir sesgos del dataset de origen.
- La licencia Apache 2.0 permite uso comercial, pero la falta de validacion estadistica (test de 400 muestras) desaconseja su despliegue en produccion sin una reevaluacion propia.
- El contexto efectivo no esta documentado y puede diferir del de DistilBERT base; para textos mas largos sera necesario truncar o segmentar.
- El repositorio tiene 22 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/cyy-6657/distilbert-twitter-emotion
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web proporcionada.
