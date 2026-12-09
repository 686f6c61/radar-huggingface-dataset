# abdulloh006/distilbert-v2-fair-toxicity

## Resumen

DistilBERT v2 fair-toxicity es un clasificador binario de toxicidad en ingles publicado por Kholdorov Abdulloh y Vasilev Ivan (Kyungdong University, curso de Deep Learning, 2026) bajo el identificador `abdulloh006/distilbert-v2-fair-toxicity`. Se construye sobre `distilbert-base-uncased` mediante un proceso de destilacion de conocimiento en el que la senal de entrenamiento combina al 50% la etiqueta humana del corpus Civil Comments y al 50% la puntuacion del modelo profesor Detoxify en su variante "unbiased". El objetivo declarado es reducir los falsos positivos sobre comentarios de identidad no toxicos sin perder capacidad de deteccion.

El modelo resuelve una tarea concreta de moderacion de contenido: asignar a cada comentario una probabilidad de toxicidad con un unico logit sigmoide. El autor recomienda marcar un comentario como toxico cuando la puntuacion alcanza 0,55. Frente a RoBERTa-base entrenado con los mismos datos, el modelo mejora el F1 (0,681 frente a 0,671) y reduce a menos de la mitad los falsos positivos sobre comentarios de identidad inofensivos (3,34% frente a 7,91%), con un 54% de los parametros y una velocidad 1,5 veces mayor en GPU T4.

La relevancia practica esta en el equilibrio entre coste computacional y equidad: con 66,95 millones de parametros y un repositorio de 0,3 GB, es desplegable en CPU y en GPU de consumo, y su licencia Apache 2.0 permite uso comercial. No obstante, es un modelo de un unico entrenamiento, validado solo sobre comentarios de noticias y en ingles, por lo que su adopcion en produccion exige una evaluacion propia sobre el dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.954.241 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de distilbert-base-uncased, 512 tokens como maximo posicional) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion dinamica estandar via PyTorch, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification (clasificacion binaria, salida sigmoide unica) |
| Umbral recomendado | 0,55 |
| Modelo base | distilbert/distilbert-base-uncased |
| Dataset de entrenamiento | google/civil_comments + 6.440 ejemplos balanceados por identidad |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un encoder Transformer de tipo DistilBERT: seis capas, dimension oculta de 768 y 66,95 millones de parametros, resultado de la destilacion original de BERT-base realizada por Hugging Face. Sobre esa base se anade una cabeza de clasificacion con una unica salida sigmoide que representa la probabilidad de toxicidad. El modelo no incorpora mecanismos de atencion lineal, decodificacion especulativa ni modulos multimodales; es un clasificador discriminativo puro.

El entrenamiento consistio en 2 epocas sobre 110.000 comentarios de Civil Comments mas 6.440 ejemplos balanceados por identidad. La innovacion principal es la construccion del objetivo: la etiqueta de entrenamiento es la media ponderada 0,5 x etiqueta humana + 0,5 x puntuacion del profesor Detoxify "unbiased", lo que constituye una destilacion de conocimiento orientada a heredar el comportamiento del profesor en materia de sesgo. No se documenta el uso de RLHF ni DPO, algo coherente con una tarea de clasificacion. Tampoco se especifican hiperparametros de optimizacion, tasa de aprendizaje ni composicion exacta del subconjunto balanceado.

## Capacidades

- Clasificacion binaria de toxicidad en texto ingles con una unica puntuacion sigmoide.
- Deteccion de comentarios toxicos en dominios de discusion tipo noticias (Civil Comments).
- Mitigacion de falsos positivos sobre comentarios que mencionan identidades sin ser toxicos, mediante el conjunto balanceado por identidad y la destilacion del profesor "unbiased".
- Inferencia rapida en CPU y GPU: 1,5 veces mas rapido que RoBERTa-base en T4 y 1,7 veces en CPU.
- Integracion directa en pipelines de `transformers` como `text-classification`.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles; no se documenta soporte de otros idiomas.

## Casos de uso

- Moderacion de comentarios en medios digitales: el modelo puntua cada comentario con una probabilidad de toxicidad y se aplica el umbral 0,55 para encolar revision humana o auto-ocultar. Su bajo coste (0,3 GB, 67 M de parametros) permite procesar volumenes altos en CPU sin GPU dedicada.
- Prefiltrado en plataformas de comentarios con requisitos de equidad: la reduccion de falsos positivos sobre comentarios de identidad (3,34% frente a 7,91% de RoBERTa-base) lo hace adecuado cuando el coste reputacional de censurar de mas es alto.
- Moderacion en tiempo real de foros y comunidades: la latencia baja en CPU (1,7 veces mas rapido que RoBERTa) permite clasificar en el momento de la publicacion sin infraestructura GPU.
- Senal auxiliar en sistemas de ranking o recomendacion de comentarios: la puntuacion continua puede usarse como feature para degradar contenido toxico en feeds.
- Investigacion academica sobre sesgo en clasificadores: sirve como punto de comparacion reproducible (codigo publicado) frente a Detoxify y RoBERTa-base con el mismo split de test.
- Filtrado previo en pipelines de anotacion: descarta comentarios claramente no toxicos antes de enviarlos a anotadores humanos o a modelos mayores, reduciendo coste de etiquetado.
- Deteccion de abuso en canales de soporte o encuestas abiertas en ingles: como primera capa de triaje antes de un modelo generativo de respuesta.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 20.000 comentarios del split de test oficial de Civil Comments:

| Modelo | Precision | Recall | F1 | AUC | Falsos positivos en comentarios de identidad inofensivos |
|---|---|---|---|---|---|
| distilbert-v2-fair-toxicity (este modelo) | 0,713 | 0,652 | 0,681 | 0,957 | 3,34% |
| RoBERTa-base, mismos datos | 0,661 | 0,681 | 0,671 | 0,955 | 7,91% |
| Detoxify unbiased (profesor) | 0,726 | 0,639 | 0,680 | 0,956 | 2,00% |

Datos de eficiencia declarados por el autor: 1,5 veces mas rapido que RoBERTa en GPU T4 y 1,7 veces en CPU, con el 54% de sus parametros. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos, ya que el modelo no realiza generacion de texto.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,27 GB de pesos (67 M de parametros x 4 bytes), mas activaciones; en la practica cabe en cualquier GPU con 1 GB o mas.
- En FP16: aproximadamente 0,13 GB de pesos.
- GPU recomendadas: cualquier GPU moderna, incluidas T4, RTX 3060, RTX 4090, A100 y H100; el modelo no necesita GPU de datacenter.
- Cabe holgadamente en GPU de consumo e incluso en CPU: el autor reporta inferencia 1,7 veces mas rapida que RoBERTa-base en CPU.
- Opciones de despliegue: `transformers` con pipeline `text-classification`, TorchServe, FastAPI con PyTorch, ONNX Runtime y cuantizacion dinamica de PyTorch. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama, que estan orientados a modelos generativos.
- Throughput y latencia concretos: no disponibles en la informacion proporcionada, salvo la comparacion relativa con RoBERTa (1,5x en T4, 1,7x en CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (Civil Comments test) | Falsos positivos identidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| distilbert-v2-fair-toxicity | 66,95 M | no disponible (heredado, max. 512) | 0,681 | 3,34% | Apache 2.0 | Hugging Face |
| RoBERTa-base (mismos datos) | ~125 M | 512 | 0,671 | 7,91% | MIT (base) | Hugging Face |
| Detoxify unbiased (profesor) | no disponible | no disponible | 0,680 | 2,00% | Apache 2.0 (Detoxify) | Hugging Face / GitHub |

El modelo se posiciona como una alternativa mas ligera que RoBERTa-base con mejor F1 y menos falsos positivos por identidad, y cercano al profesor Detoxify en F1 y AUC con un coste computacional menor, aunque con algo mas de falsos positivos que este (3,34% frente a 2,00%).

## Limitaciones y advertencias

- Entrenamiento de una sola ejecucion: no hay validacion cruzada ni intervalos de confianza, por lo que la robustez de las metricas no esta establecida.
- Entrenado sobre comentarios de noticias (Civil Comments); no validado en otros dominios como YouTube, redes sociales o chats, donde la distribucion de toxicidad difiere.
- Solo ingles; no se documenta comportamiento en otros idiomas.
- La evaluacion de sesgo se hizo con plantillas y una lista de palabras de identidad, no con una auditoria exhaustiva de todos los tipos de sesgo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea: falsos positivos y falsos negativos en funcion del umbral 0,55.
- El umbral 0,55 es una recomendacion del autor; en produccion debe calibrarse sobre el dominio concreto.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica en contexto academico.
- El modelo base `distilbert-base-uncased` no distingue mayusculas, lo que puede afectar a la deteccion de toxicidad que depende de enfasis o formato.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdulloh006/distilbert-v2-fair-toxicity
- Codigo: https://github.com/abdulloh006/comment-perception-monitor
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/google/civil_comments
- Detoxify (profesor): https://github.com/unitaryai/detoxify
