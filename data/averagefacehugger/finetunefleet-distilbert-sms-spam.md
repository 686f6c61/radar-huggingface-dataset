# AverageFaceHugger/finetunefleet-distilbert-sms-spam

## Resumen

finetunefleet-distilbert-sms-spam es un clasificador binario de mensajes SMS (spam frente a ham) obtenido mediante fine-tuning de distilbert-base-uncased con la libreria Trainer de Hugging Face. Lo desarrolla el usuario AverageFaceHugger en el contexto de un proyecto escolar (CST-435, "FineTuneFleet") y se publica bajo licencia Apache 2.0. El modelo resuelve una tarea acotada y bien definida: decidir si un SMS en ingles es spam o legitimo, con un corpus de entrenamiento pequeno y de dominio restringido.

Arquitectura y tamano son los de DistilBERT: un transformer encoder destilado de BERT con 66.955.010 parametros totales (unos 67 millones), 6 capas, atencion multi-cabeza y vocabulario WordPiece sin distincion de mayusculas. La longitud de contexto de entrenamiento se fija en 128 tokens, suficiente para la gran mayoria de SMS. El repositorio ocupa 0,3 GB y los pesos se distribuyen en formato safetensors.

Su relevancia es practica y limitada: sirve como referencia reproducible de un pipeline de clasificacion de texto con limpieza de duplicados, particion estratificada 80/10/10 y evaluacion con intervalos de confianza bootstrap. No es un modelo generativo ni compite con LLM generales; es una pieza ligera para filtrar mensajes en un sistema mayor. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de su comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima usada en el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | clasificacion de texto binaria (text-classification) |
| Etiquetas | id2label = {0: "ham", 1: "spam"} |
| Modelo base | distilbert/distilbert-base-uncased |
| Dataset de entrenamiento | ucirvine/sms_spam (UCI SMS Spam Collection) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un DistilBERT base sin distincion de mayusculas al que se le anade una cabeza de clasificacion sobre la representacion del token [CLS]. DistilBERT reduce BERT base a 6 capas y aproximadamente 67 millones de parametros mediante destilacion de conocimiento, lo que abarata la inferencia a costa de cierta capacidad de representacion. No hay innovaciones adicionales en la arquitectura: el valor esta en el ajuste fino.

El entrenamiento se realizo con el Trainer de Hugging Face sobre el corpus UCI SMS Spam Collection, tras eliminar duplicados exactos y aplicar una particion estratificada 80/10/10. La configuracion documentada es la ejecucion `ft_lr2e-05_bs16_ep3`: tasa de aprendizaje 2e-05, tamano de lote 16 y 3 epocas, con truncado a 128 tokens. No se documenta el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si hubo tecnicas de aumento de datos. Tampoco se menciona RLHF ni DPO, algo esperable en un clasificador de este tipo.

## Capacidades

- Clasificacion binaria de texto: asigna la etiqueta ham o spam a un SMS en ingles.
- Salida de probabilidad por clase mediante softmax, util para umbrales ajustables.
- Manejo de mensajes cortos: el limite de 128 tokens cubre practicamente cualquier SMS.
- Inferencia muy rapida y con huella de memoria reducida, apta para CPU.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Filtrado previo de SMS en pasarelas de mensajeria: el modelo clasifica cada mensaje entrante con una latencia de milisegundos en CPU y permite descartar o marcar los candidatos a spam antes de que lleguen al usuario.
- Moderacion de bandejas de entrada en aplicaciones de telefonia: integrado como paso de scoring, con umbral ajustable sobre la probabilidad de la clase spam para equilibrar falsos positivos y falsos negativos.
- Etiquetado asistido en herramientas de analisis de trafico SMS: el modelo preetiqueta grandes volumenes de mensajes historicos para que un analista revise solo los casos dudosos, reduciendo el coste manual.
- Deteccion de campanas de spam en datasets de investigacion: sirve como linea base rapida y reproducible al comparar tecnicas de clasificacion sobre el corpus UCI SMS Spam Collection.
- Prototipado de sistemas de seguridad en operadores: al ser un modelo de 67 millones de parametros, se puede desplegar en contenedores pequenos o en el borde de la red para una primera criba.
- Docencia y evaluacion de pipelines de NLP: el repositorio incluye codigo, pipeline de datos y leaderboard, lo que lo convierte en un ejemplo completo de fine-tuning, limpieza de duplicados y evaluacion con intervalos bootstrap.
- Filtro complementario en sistemas antiphishing: combinado con reglas heuristicas sobre URLs y remitentes, aporta una senal adicional de texto para clasificar mensajes sospechosos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test reservado (particion 80/10/10 del corpus UCI SMS Spam Collection tras eliminar duplicados exactos):

| Metrica (test) | Valor |
|---|---|
| Ejecucion | ft_lr2e-05_bs16_ep3 |
| Macro-F1 | 0,9721 (IC bootstrap 95 %: 0,9479-0,9913) |
| Accuracy | 0,9884 |
| F1 clase spam | 0,9508 |
| Precision clase spam | 1,0000 |
| Recall clase spam | 0,9062 |
| Delta macro-F1 frente a DistilBERT-MNLI zero-shot | 0,4383 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. Las cifras anteriores corresponden a la particion propia del autor y no son directamente comparables con otros trabajos que usen divisiones distintas del mismo corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (67 millones de parametros, aproximadamente 268 MB de pesos mas activaciones); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100 o H100; el modelo no aprovecha la capacidad de las GPU de gama alta.
- CPU: la inferencia es viable en CPU para volumenes moderados; DistilBERT esta disenado para entornos con recursos limitados.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en dispositivos integrados.
- Opciones de despliegue: transformers con pipeline("text-classification"), Text Generation Inference no aplica (es encoder), vLLM no aplica, llama.cpp no aplica (no hay pesos GGUF publicados), ONNX Runtime si se exporta manualmente, TorchServe o FastAPI con el pipeline de transformers.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones. Por el tamano del modelo, se espera latencia de pocos milisegundos por peticion en GPU y de decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunefleet-distilbert-sms-spam | 66.955.010 | 128 tokens | Clasificacion SMS spam/ham | Apache 2.0 | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66.955.010 | 512 tokens | Modelo base, sin cabeza de clasificacion | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 109.482.240 | 512 tokens | Modelo base, sin cabeza de clasificacion | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos especificos de spam SMS publicados en Hugging Face | no disponible | no disponible | Clasificacion spam/ham | variable | no disponible |

La comparacion con el modelo base es la mas informativa: comparten parametros y licencia, pero el modelo base no clasifica spam sin un ajuste adicional. Frente a BERT base, DistilBERT ofrece un 40 % menos de parametros y una inferencia mas rapida con una perdida de rendimiento moderada en tareas generales. No se dispone de datos para comparar con otros clasificadores de spam SMS especificos.

## Limitaciones y advertencias

- Dominio de entrenamiento antiguo: el corpus UCI SMS Spam Collection es de alrededor de 2012 y procede de mensajes en ingles del Reino Unido y Singapur; el spam moderno (criptomonedas, estafas de paqueteria, acortadores de URL) queda fuera de distribucion.
- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- Recall limitado en spam: 0,9062, con precision 1,0; el modelo tiende a no marcar como spam mensajes que si lo son, lo que reduce falsos positivos pero deja pasar algunos casos.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede asignar probabilidades altas a mensajes ambiguos fuera de su distribucion.
- No debe usarse para bloqueo automatico sin revision humana, tal como advierte la model card.
- Sesgos conocidos: no documentados; al entrenarse con un corpus pequeno y geograficamente limitado, puede reflejar los sesgos de ese corpus.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, sin restricciones adicionales documentadas.
- Sin validacion externa: 0 descargas y 0 likes; no hay evidencia de uso en produccion ni evaluaciones independientes.
- Longitud de contexto de 128 tokens: suficiente para SMS, pero inadecuada para mensajes largos o conversaciones completas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AverageFaceHugger/finetunefleet-distilbert-sms-spam
- Repositorio del proyecto (codigo, pipeline de datos y leaderboard): https://github.com/H000V/CST-435HN-Product-6
- Dataset UCI SMS Spam Collection en Hugging Face: https://huggingface.co/datasets/ucirvine/sms_spam
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
