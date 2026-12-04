# moizmansoori/xlm-roberta-base-roman-urdu-abusive-lora

## Resumen

El modelo `moizmansoori/xlm-roberta-base-roman-urdu-abusive-lora` es un adaptador LoRA publicado en Hugging Face por el usuario moizmansoori. El nombre indica que se trata de un ajuste fino del modelo base `xlm-roberta-base` orientado a la deteccion de lenguaje abusivo en roman urdu, es decir, urdu escrito con caracteres latinos, una variante muy habitual en redes sociales y mensajeria en Pakistan y en comunidades de la diaspora.

La relevancia de este tipo de modelos radica en que buena parte del contenido generado por usuarios en urdu no emplea el alfabeto nastaliq, sino transliteraciones latinas informales con ortografia no normalizada. Los filtros de moderacion entrenados solo con urdu nativo o con ingles rinden peor en ese registro. Un adaptador LoRA sobre XLM-RoBERTa permite reutilizar un encoder multilingue ya preentrenado y especializarlo con un coste de entrenamiento y de almacenamiento muy reducido.

La informacion publicada es minima: la model card solo declara la licencia MIT y no incluye pipeline, idiomas, metricas, datos de entrenamiento ni instrucciones de uso. Cualquier evaluacion en produccion requerira una validacion propia sobre un conjunto de datos representativo del dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre XLM-RoBERTa base (encoder transformer) |
| Parametros totales | No disponible (el adaptador LoRA es un subconjunto del modelo base, que tiene unos 278 M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (XLM-RoBERTa base soporta 512 tokens posicionales) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (por el nombre, roman urdu; el modelo base es multilingue con 100 idiomas) |
| Licencia | MIT |
| Formato de pesos | No disponible (los adaptadores LoRA se distribuyen habitualmente en safetensors o bin; no confirmado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre `xlm-roberta-base`, un encoder transformer de tipo RoBERTa entrenado con enmascarado de tokens sobre datos multilingues (100 idiomas, aproximadamente 2 TB de texto filtrado segun el paper original de XLM-R). XLM-RoBERTa base tiene 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion y unos 278 millones de parametros. La adaptacion LoRA congela los pesos originales e inserta matrices de bajo rango en las proyecciones de atencion, lo que reduce drasticamente el numero de parametros entrenables.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de ejemplos, la composicion de clases (abusivo frente a no abusivo), la estrategia de anotacion, la configuracion de hiperparametros LoRA (rango, alpha, capas objetivo) ni si se aplicaron tecnicas de aumento de datos o balanceo. Tampoco se documenta si el adaptador se entrena para clasificacion binaria o multiclase, ni si incluye una cabeza de clasificacion adicional. Toda esta informacion es "no disponible" en la model card publicada.

## Capacidades

- Clasificacion de texto: por el nombre y el modelo base, se espera que detecte contenido abusivo en roman urdu, aunque no se documenta la taxonomia de etiquetas.
- Procesamiento de texto en transliteracion latina del urdu, un registro que los modelos entrenados solo con urdu nativo suelen cubrir peor.
- Reutilizacion de representaciones multilingues de XLM-RoBERTa, lo que puede aportar cierto rendimiento en textos mixtos urdu-ingles.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un encoder de clasificacion, no un modelo generativo.
- No se documentan capacidades de vision, audio, thinking mode ni generacion de texto libre.
- Capacidades multilingues: no confirmadas para este adaptador concreto; el modelo base es multilingue, pero el ajuste puede haber degradado el rendimiento en otros idiomas.

## Casos de uso

- Moderacion de comentarios en redes sociales: el adaptador puede integrarse como clasificador previo al filtrado para marcar mensajes en roman urdu potencialmente abusivos y derivarlos a revision humana, reduciendo la carga de moderadores que no dominan la transliteracion latina.
- Moderacion de comunidades de chat y mensajeria: en grupos de WhatsApp, Telegram o Discord con usuarios paquistanies, el modelo puede puntuar mensajes en tiempo real y activar alertas o bloqueos automaticos segun umbrales configurables.
- Filtrado de resenas y comentarios en plataformas de comercio electronico: permite detectar insultos o acoso en opiniones escritas en roman urdu antes de su publicacion.
- Investigacion en linguistica computacional y ciencias sociales: sirve como punto de partida para estudiar la prevalencia de lenguaje abusivo en corpus de roman urdu, con la ventaja de que el adaptador es pequeno y facil de versionar.
- Preprocesado en pipelines de analisis de sentimiento o toxicidad: puede usarse como primera etapa que descarte o etiquete contenido abusivo antes de pasar el texto a un modelo mayor, ahorrando coste computacional.
- Construccion de un clasificador propio: al ser un adaptador LoRA sobre un encoder publico, un equipo puede fusionarlo con el modelo base, anadir una cabeza de clasificacion y reentrenar sobre su propio corpus etiquetado, aprovechando la licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1 ni comparaciones con otros sistemas, y no se especifica el conjunto de evaluacion empleado.

## Requisitos de hardware

- El adaptador LoRA en si ocupa muy poco espacio en disco (tipicamente entre unos pocos MB y decenas de MB, segun el rango y las capas objetivo); el modelo base XLM-RoBERTa tiene unos 278 M de parametros, aproximadamente 1,1 GB en fp32 o 550 MB en fp16.
- Inferencia en CPU es viable para lotes pequenos: un encoder de este tamano procesa decenas de textos por segundo en CPUs modernas con cuantizacion o fp32.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); en GPU de datacenter, A100 o H100 no son necesarias para este tamano, aunque permiten mayor throughput por lote.
- Cabe holgadamente en GPU consumer, incluso en fp32.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, ONNX Runtime o TorchScript para inferencia optimizada, y servidores de inferencia como TGI o vLLM si se fusiona el adaptador con el modelo base y se sirve como clasificador.
- Latencia y throughput estimados: no disponibles; dependen del hardware, del tamano de lote y de la longitud de los textos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moizmansoori/xlm-roberta-base-roman-urdu-abusive-lora | Adaptador sobre ~278 M | No disponible (base: 512) | Clasificacion de abuso en roman urdu | MIT | Hugging Face |
| xlm-roberta-base (Facebook AI) | ~278 M | 512 | Encoder multilingue generico | MIT | Hugging Face |
| bert-base-multilingual-cased (Google) | ~178 M | 512 | Encoder multilingue generico | Apache 2.0 | Hugging Face |
| Modelos de toxicidad multilingue publicos (por ejemplo, variantes de XLM-R ajustadas) | Variable | 512 | Clasificacion de toxicidad | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo para este adaptador concreto, por lo que la comparativa se limita a tamano, contexto y licencia.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que se desconoce el sesgo demografico, geografico y de dominio del clasificador.
- Riesgo de falsos positivos y falsos negativos: sin metricas publicadas no es posible estimar la precision ni el recall en produccion; se requiere validacion sobre datos propios.
- La ortografia del roman urdu es muy variable (por ejemplo, "hai", "hy", "hay"), lo que puede afectar a la robustez del modelo si el entrenamiento no cubrio esas variantes.
- No se confirma el numero de etiquetas ni si el modelo distingue entre tipos de abuso (insulto, acoso, discurso de odio); usarlo como filtro binario puede ser una simplificacion incorrecta.
- El modelo base XLM-RoBERTa tiene un limite de 512 tokens; los textos mas largos requeriran truncamiento o segmentacion.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar tambien la licencia del modelo base XLM-RoBERTa (MIT) antes de redistribuir.
- Al ser un adaptador LoRA, es necesario cargarlo junto con el modelo base correcto; una configuracion incorrecta de PEFT puede producir resultados silenciosamente erroneos.
- No se documenta el comportamiento en idiomas distintos del roman urdu; el ajuste puede haber degradado el rendimiento multilingue original.
- La fecha de creacion indicada (2026-12-04) es futura respecto a la mayoria de referencias, lo que sugiere un posible error de metadatos; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/moizmansoori/xlm-roberta-base-roman-urdu-abusive-lora
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper de XLM-R (Unsupervised Cross-lingual Representation Learning at Scale): https://arxiv.org/abs/1911.02116
- Paper de LoRA (Low-Rank Adaptation of Large Language Models): https://arxiv.org/abs/2106.09685
- Libreria PEFT para cargar adaptadores LoRA: https://github.com/huggingface/peft
