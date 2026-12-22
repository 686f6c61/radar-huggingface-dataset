# Hatemmattar/mental-health-roberta

## Resumen

mental-health-roberta es un clasificador de texto basado en roberta-base (RobertaForSequenceClassification, 124,6 millones de parametros) afinado para clasificar textos en cuatro categorias relacionadas con la salud mental: Anxiety, Depression, Lonely y SuicideWatch. Lo desarrolla el usuario Hatemmattar como parte de un proyecto de fin de carrera y se publica en Hugging Face bajo licencia MIT, con un total de 16 descargas y 0 likes en el momento de la consulta.

El modelo resuelve una tarea concreta de clasificacion supervisada de una sola etiqueta sobre texto en ingles: dado un fragmento de texto, devuelve una distribucion de probabilidad softmax sobre las cuatro categorias. No es un modelo generativo ni un chatbot, y el propio autor advierte explicitamente que no debe usarse como dispositivo medico ni para diagnostico clinico.

Su relevancia es limitada pero util como referencia: se trata de un checkpoint pequeno (124,6 M de parametros, repo de 0,5 GB) que puede ejecutarse en CPU o en GPU consumer, con una precision reportada del 75,22 % y un F1 del 75,08 % segun las notas de evaluacion del proyecto. Es un ejemplo de modelo de clasificacion ligero para prototipado en el ambito de la salud mental, siempre con las cautelas eticas y legales correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder, RobertaForSequenceClassification) |
| Parametros totales | 124.648.708 (124,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en el ejemplo de la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica de PyTorch, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de roberta-base, un transformer encoder de 12 capas y 124,6 M de parametros, y se adapta con una cabeza de clasificacion de secuencias (`RobertaForSequenceClassification`) con cuatro clases de salida. La configuracion publicada en `config.json` sustituye las etiquetas genericas `LABEL_0`–`LABEL_3` por los nombres reales del proyecto (`Anxiety`, `Depression`, `Lonely`, `SuicideWatch`); segun la model card, los pesos entrenados y el tokenizador no se modificaron.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste fino como RLHF o DPO (poco habituales en clasificacion) ni hiperparametros de entrenamiento. El autor indica que el modelo se entreno como parte de un proyecto de graduacion y reporta una evaluacion de 75,22 % de exactitud y 75,08 % de F1, sin especificar el conjunto de validacion ni el protocolo de evaluacion.

## Capacidades

- Clasificacion de texto en ingles en cuatro categorias: Anxiety, Depression, Lonely y SuicideWatch.
- Salida de logits y probabilidades softmax por clase, apta para umbralizacion o analisis de confianza.
- Entrada de hasta 512 tokens, suficiente para publicaciones, mensajes o fragmentos de foros.
- Inferencia ligera en CPU o GPU consumer gracias a sus 124,6 M de parametros.
- Compatible con la libreria `transformers` y con `text-embeddings-inference` segun las etiquetas del Hub.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Moderacion de foros de salud mental: el modelo puede etiquetar publicaciones de comunidades como r/depression o r/SuicideWatch para priorizar revision humana, gracias a su clasificacion en cuatro categorias y a su ventana de 512 tokens.
- Triaje preliminar en lineas de ayuda: como primer filtro para enrutar mensajes hacia el equipo adecuado (por ejemplo, mensajes etiquetados como SuicideWatch hacia personal especializado), siempre con supervision humana y sin valor clinico.
- Analisis de encuestas abiertas: clasificacion masiva de respuestas de texto libre en estudios de bienestar para agregar frecuencias por categoria.
- Investigacion academica en NLP clinico: linea base ligera para comparar tecnicas de ajuste fino en clasificacion de salud mental, con un coste computacional bajo.
- Monitorizacion de redes sociales: deteccion de patrones de ansiedad o soledad en corpus publicos para estudios epidemiologicos o de opinion, con las cautelas eticas y de privacidad oportunas.
- Prototipado de aplicaciones de bienestar: integracion en un pipeline de `transformers` para etiquetar diarios personales o mensajes de usuarios en una app de apoyo emocional, con avisos claros de que no es un diagnostico.
- Filtrado previo en datasets: etiquetado automatico de grandes volumenes de texto para construir o depurar conjuntos de datos de salud mental.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Exactitud (accuracy) | 75,22 % | no disponible (notas de evaluacion del proyecto) |
| F1 | 75,08 % | no disponible (notas de evaluacion del proyecto) |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. Los datos anteriores proceden de las notas del proyecto citadas en la model card y no especifican el conjunto de evaluacion ni la metrica F1 exacta (macro, micro o ponderada).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos mas activaciones; en FP16 alrededor de 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) y tambien en CPU.
- GPU recomendadas para produccion de bajo coste: T4, L4 o incluso CPU con `torch` en modo `eval()`.
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference` (segun tags del Hub), exportacion a ONNX no documentada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera del orden de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hatemmattar/mental-health-roberta | 124,6 M | 512 tokens | Clasificacion 4 clases (salud mental) | MIT | Hugging Face |
| roberta-base (base sin ajustar) | 124,6 M | 512 tokens | Representaciones generales | MIT | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Representaciones generales | Apache 2.0 | Hugging Face |
| MentalRoBERTa (varios checkpoints comunitarios) | ~125 M | 512 tokens | Clasificacion de salud mental | variable | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano porque no se dispone de datos publicados de benchmarks comparables para este checkpoint concreto. Frente a roberta-base sin ajustar, la ventaja es la cabeza de clasificacion ya entrenada para las cuatro categorias; frente a otros checkpoints de salud mental de la comunidad, no hay evaluacion cruzada disponible.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo es un clasificador de texto, no un chatbot generativo, dispositivo medico ni herramienta de evaluacion de riesgo clinico.
- Las predicciones y las puntuaciones de confianza softmax no deben usarse para diagnostico ni para decisiones clinicas.
- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado.
- Ventana de contexto limitada a 512 tokens, lo que trunca textos largos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, especialmente en la categoria SuicideWatch, con implicaciones eticas graves.
- No se documentan sesgos demograficos, culturales ni de dominio; el dataset de entrenamiento no se describe.
- La licencia MIT permite uso comercial, pero el uso en contextos clinicos o de salud requiere validacion independiente y cumplimiento normativo (por ejemplo, MDR en la UE o HIPAA en EE. UU.).
- El modelo tiene muy poca traccion en el Hub (16 descargas, 0 likes) y no hay evidencia de mantenimiento o soporte.
- La evaluacion reportada (75,22 % de exactitud) no especifica el conjunto de prueba, por lo que no es directamente comparable con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hatemmattar/mental-health-roberta
- Linea de ayuda internacional: https://findahelpline.com/
- Samaritans (Reino Unido): 116 123
- Linea 988 (EE. UU. y Canada): llamada o SMS al 988
