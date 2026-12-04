# KhanisonKNS/portfolio-intent-xlmr

## Resumen

portfolio-intent-xlmr es un clasificador de intenciones de texto afinado a partir de FacebookAI/xlm-roberta-base, desarrollado por KhanisonKNS para un caso de uso muy concreto: enrutar las preguntas de los visitantes de su sitio web de portafolio profesional hacia la seccion de perfil adecuada antes de invocar a un LLM en un pipeline de generacion aumentada por recuperacion (RAG). El modelo resuelve un problema clasico de los chatbots basados en RAG: evitar recuperar contexto irrelevante limitando la busqueda a un unico bloque tematico.

Tecnicamente es un transformer encoder de tipo XLM-RoBERTa con 278 millones de parametros, disenado para clasificacion de secuencias cortas (longitud maxima de 64 tokens). Distingue ocho etiquetas: about, skills, experience, education, projects, contact, greeting y off_topic, y esta entrenado de forma bilingue en tailandes e ingles. Su relevancia radica en que demuestra un patron de despliegue muy util en produccion: usar un modelo pequeno y barato como clasificador previo para reducir coste y latencia de un LLM mayor.

El modelo es de noviembre de 2026, tiene una licencia MIT permisiva y se distribuye tanto en safetensors como en ONNX, lo que facilita su integracion en entornos de inferencia ligeros. Con solo 30 descargas y ningun like, es un proyecto personal de portafolio mas que un modelo de proposito general, y conviene evaluarlo con esa expectativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.049.800 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (max_length de entrenamiento); el limite arquitectonico del base es 512 |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors y ONNX; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder con atencion bidireccional y tokenizador SentencePiece multilingue, y anade una cabeza de clasificacion sobre el token de pooling para producir logits sobre las ocho etiquetas. El ajuste fino se realizo durante 20 epocas con learning rate 4e-05, batch size 16 y longitud maxima de 64 tokens, sobre una unica GPU RTX 2050. No se menciona el uso de RLHF, DPO ni ninguna tecnica de alineacion adicional, algo logico en un clasificador supervisado.

Los datos de entrenamiento son 356 preguntas escritas a mano en tailandes e ingles, con un conjunto de test separado de 80 preguntas (10 por etiqueta) redactadas de forma independiente sin solapamiento textual con el entrenamiento. Tras una primera ejecucion con 82,5% de accuracy, el autor anadio ejemplos de entrenamiento nuevos para las tematicas confundidas, lo que elevo el resultado final a 88,75%. No se documentan innovaciones arquitectonicas propias; la aportacion es el diseno del esquema de etiquetas y su integracion en un pipeline RAG.

## Capacidades

- Clasificacion de texto en ocho intenciones predefinidas: about, skills, experience, education, projects, contact, greeting y off_topic.
- Clasificacion bilingue tailandes-ingles sobre la misma cabeza de salida.
- Entrada de secuencias cortas (hasta 64 tokens), adecuada para preguntas de chatbot.
- Salida de probabilidad por etiqueta, util para umbrales de confianza y fallback.
- Integracion sencilla con la libreria transformers mediante pipeline de text-classification.
- Exportacion ONNX lista para motores de inferencia sin dependencia de PyTorch.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido; es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento previo en un chatbot RAG de portafolio: clasificar la pregunta del visitante y recuperar solo la seccion de perfil correspondiente, reduciendo el contexto enviado al LLM y el coste por consulta.
- Deteccion de saludos y small talk: identificar la etiqueta greeting para responder con una plantilla fija sin invocar al LLM, ahorrando latencia y tokens.
- Filtro de preguntas fuera de tema: la etiqueta off_topic permite derivar la consulta a una politica de rechazo o a un LLM con instrucciones de declinar, en lugar de recuperar contexto irrelevante.
- Atencion al cliente bilingue en Tailandia: el soporte nativo de tailandes e ingles lo hace apto para negocios con base de usuarios mixta que necesiten clasificar consultas entrantes por tematica.
- Triaje de tickets o mensajes: usar las ocho categorias como taxonomia base para enrutar correos o mensajes a colas de soporte distintas.
- Preprocesado en pipelines de extraccion de informacion: etiquetar fragmentos cortos antes de un paso de extraccion o resumen con un modelo generativo mayor.
- Prototipado rapido en entornos con hardware limitado: al ser un encoder de 278M parametros y exportable a ONNX, puede ejecutarse en CPU o en GPUs de consumo para validar un diseno de chatbot antes de escalar.

## Benchmarks y rendimiento

Los unicos resultados publicados son los del conjunto de test retenido del propio autor (80 preguntas, 10 por etiqueta):

| Metrica | Valor |
|---|---|
| Accuracy | 88,75% |
| Macro F1 | 88,84% |

Matriz de confusion (filas = etiqueta real, columnas = predicha, en el orden about, skills, experience, education, projects, contact, greeting, off_topic):

| real \ pred | about | skills | experience | education | projects | contact | greeting | off_topic |
|---|---|---|---|---|---|---|---|---|
| about | 7 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| skills | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| experience | 0 | 0 | 9 | 0 | 1 | 0 | 0 | 0 |
| education | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 |
| projects | 0 | 2 | 0 | 0 | 7 | 0 | 0 | 1 |
| contact | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 |
| greeting | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 |
| off_topic | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 8 |

No se han publicado comparaciones con MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ya que no son aplicables a un clasificador de intenciones de dominio restringido.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (278M parametros x 4 bytes), mas activaciones y overhead del runtime.
- En fp16/bf16: aproximadamente 0,55 GB de pesos, por lo que cabe holgadamente en cualquier GPU de consumo.
- En CPU: viable para cargas moderadas gracias a la exportacion ONNX; el entrenamiento se realizo en una RTX 2050, lo que confirma que el modelo es ligero.
- GPUs recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 2050, RTX 3060, T4). Para alto throughput, T4 o L4 son suficientes; no requiere A100 ni H100.
- Opciones de despliegue: transformers con pipeline de text-classification, ONNX Runtime, y servidores de inferencia compatibles con modelos de clasificacion como TGI. No se documentan pesos GGUF, por lo que llama.cpp u Ollama no son opciones directas sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un encoder de 278M con entradas de 64 tokens, se espera una latencia de milisegundos por peticion en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| portfolio-intent-xlmr | 278M | 64 tokens (entrenamiento) | th, en | MIT | Clasificador de 8 intenciones, accuracy 88,75% en test propio de 80 ejemplos |
| FacebookAI/xlm-roberta-base | 278M | 512 tokens | 100 idiomas | MIT | Modelo base sin ajuste; no clasifica intenciones por si mismo |
| Modelos de clasificacion de intenciones tipo BERT/RoBERTa afinados | Variable (110M-355M) | 512 tokens | Segun ajuste | Variable | No disponible comparacion directa con benchmarks comunes en la informacion proporcionada |

No se dispone de datos publicados que permitan comparar este modelo con alternativas de clasificacion de intenciones en tailandes sobre un benchmark comun; la comparativa se limita al modelo base y a la categoria general.

## Limitaciones y advertencias

- El conjunto de test es muy pequeno (80 preguntas), por lo que las metricas son ruidosas y no deben extrapolarse como rendimiento garantizado.
- El autor reconoce que el ajuste tras inspeccionar los errores del test hace que la cifra final sea algo optimista.
- Errores tipicos: preguntas sobre un proyecto que mencionan una tecnologia (por ejemplo, "ResNet vs EfficientNet") tienden a clasificarse como skills, y algunas preguntas de presentacion personal caen en off_topic.
- La taxonomia de ocho etiquetas es cerrada y especifica de un portafolio personal; reutilizarlo en otro dominio requiere reetiquetar y reentrenar.
- Longitud de entrada limitada a 64 tokens durante el entrenamiento; preguntas mas largas pueden truncarse y perder informacion.
- Solo cubre tailandes e ingles; no hay evidencia de generalizacion a otros idiomas pese al origen multilingue del modelo base.
- Riesgo de alucinacion no aplica directamente al ser un clasificador, pero una clasificacion erronea puede provocar que el LLM posterior recupere contexto irrelevante y responda de forma incorrecta.
- La licencia MIT permite uso comercial, pero no hay garantias del autor ni documentacion sobre sesgos en los datos de entrenamiento, que son preguntas escritas a mano por una sola persona.
- Con 30 descargas y sin likes, no hay validacion independiente de la comunidad; conviene tratarlo como prototipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhanisonKNS/portfolio-intent-xlmr
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper de XLM-RoBERTa: no disponible en la informacion proporcionada
- Repositorio o demo del sitio de portafolio: no disponible en la informacion proporcionada
