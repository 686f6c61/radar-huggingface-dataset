# MikeMike1212/bertimbau-sentimento-ptbr

## Resumen

BERTimbau sentiment pt-BR (`MikeMike1212/bertimbau-sentimento-ptbr`) es un modelo de clasificacion de texto en portugues obtenido por ajuste fino del encoder BERTimbau base de neuralmind sobre tweets en portugues. Clasifica textos cortos en tres etiquetas: positivo, neutro y negativo. Pertenece al pipeline `text-classification` de Hugging Face y su licencia es MIT.

El modelo parte de `neuralmind/bert-base-portuguese-cased` (108.925.443 parametros de pesos completos segun los metadatos del Hub, aproximadamente 0,4 GB de repositorio) y se entrena con la particion en portugues del conjunto `tyqiangz/multilingual-sentiments`, derivada de `sentiBR_2017`. Con solo 1.839 ejemplos de entrenamiento y textos truncados a 64 tokens, es una pieza ligera y barata de ejecutar, pensada para experimentacion y para tareas de clasificacion de sentimiento en dominios proximos a tweets.

Su relevancia radica en que ofrece una alternativa abierta, reproducible y con metricas publicadas (F1 macro de 0,711 en test, frente a 0,583 de una linea base TF-IDF) para un idioma y un dominio concretos. No obstante, se trata de un checkpoint publicado con 0 descargas y 0 likes en el momento de la consulta, por lo que conviene tratarlo como un modelo experimental mas que como un componente de produccion validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder, attention bidireccional, masked language modeling como preentrenamiento) |
| Parametros totales | 108.925.443 (suma de pesos completos reportada por metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; durante el entrenamiento los textos se truncaron a 64 tokens |
| Tipos de cuantizacion | No disponible de forma explicita; al estar en safetensors puede convertirse a ONNX, int8 o float16 con herramientas estandar |
| Idiomas soportados | Portugues (`pt`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | neuralmind/bert-base-portuguese-cased |
| Dataset de entrenamiento | tyqiangz/multilingual-sentiments (fuente sentiBR_2017), 1.839 / 324 / 870 tweets en train / validacion / test |
| Tarea | Clasificacion de texto con 3 clases (positivo, neutro, negativo) |
| Framework | Transformers de Hugging Face |

## Arquitectura y entrenamiento

El modelo es un BERT base de 12 capas y atencion bidireccional, heredado de BERTimbau base, un encoder preentrenado especificamente para portugues brasileiro. Sobre esa base se realiza un ajuste fino supervisado para clasificacion de tres clases. El preprocesamiento normaliza enlaces a `http` y menciones a `@usuario`, y trunca la secuencia a 64 tokens, lo que restringe la ventana util sudada a la longitud habitual de un tweet.

El ajuste fino utiliza una tasa de aprendizaje de 2e-5, batch de 16 y hasta 4 epocas, seleccionando el modelo de la mejor epoca por F1 macro en validacion (epoca 2). El entrenamiento se ejecuto sobre una GPU T4 en Google Colab. No se documenta liquidacion de RLHF ni DPO, lo cual es coherente con un modelo de clasificacion: el resultado es un checkpoint de regresion softmax sobre la representacion del token `[CLS]`. La arquitectura de referenciado por el autor es estandar en Hugging Face (configuracion BERT base), por lo que no incorpora innovaciones tecnicas destacables como decodificacion especulativa, atencion lineal o mecanismos hibridos.

## Capacidades

- Clasificacion de sentimiento en portugues en tres categorias mutuamente excluyentes: positivo, neutro y negativo.
- Compatible con el pipeline `text-classification` de Transformers y con su uso directo mediante `AutoModelForSequenceClassification`.
- Soporte de inferencia por lotes con `pipeline(..., top_k=None)` para obtener las tres probabilidades por texto.
- Modelo de texto cortos; su entrenamiento esta acotado a secuencias de hasta 64 tokens.
- No documenta soporte de `tool calling`, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento extendido.
- Capacidad multilingue limitada al portugues (`pt`); el preentrenamiento de BERTimbau se centra en portugues brasileiro.

## Casos de uso

- Monitorizacion de redes sociales en portugues: el modelo clasifica tweets y mensajes cortos en positivo, neutro y negativo, con un F1 macro publicado de 0,711 en su conjunto de test. Su tamano (~109 millones de parametros) permite procesar grandes volumenes con CPU o una GPU modesta.
- Analisis de sentimiento sobre programas de television y contenido de medios: es el dominio de entrenamiento declarado (tweets sobre programas de TV). Resulta adecuado para una primera aproximacion a la opinion de audiencia a traves de mensajes cortos.
- Clasificacion de respuestas en encuestas abiertas y cajas de comentarios: por su ligereza, puede servir para etiquetar miles de respuestas en pocos minutos y para preetiquetar datos que luego revise un humano.
- Filtrado y priorizacion de colas de atencion al cliente: aplicar el modelo a mensajes cortos en portugues para enrutar hacia revision humana las instancias claramente negativas. No obstante, el propio autor advierte que no debe usarse para tomar decisiones sobre personas.
- Construccion de datasets etiquetados: utilizable como etiquetador debil en proyectos de sentimiento que necesiten una capa inicial sobre portugues, siempre con validacion manual posterior.
- Linea base para investigacion en PNL en portugues: el checkpoint proporciona una referencia reproducible (semilla 42, estadisticas de 5 semillas e intervalos de confianza del 95 %) frente a la que medir modelos mas grandes o antiguos basados en TF-IDF.

## Benchmarks y rendimiento

El autor publica resultados sobre el conjunto de test de 870 tweets.

| Modelo | F1 macro | Intervalo de confianza al 95 % |
|---|---|---|
| TF-IDF + regresion logistica (linea base) | 0,583 | 0,551 a 0,616 |
| Este checkpoint (semilla 42) | 0,711 | 0,679 a 0,741 |
| BERTimbau, media de 5 semillas | 0,716 +/- 0,004 | No disponible |

F1 desglosado por clase en este checkpoint: positivo 0,778, neutro 0,610 y negativo 0,746. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, ni metricas de accuracy aunque la model card incluya `accuracy` entre las metricas declaradas.

## Requisitos de hardware

- VRAM estimada (inferencia): por el tamano de 108,9 millones de parametros, aproximadamente 0,44 GB en fp32, ~0,22 GB en fp16/bf16 y ~0,11 GB en int8. Para secuencias cortas (hasta 64 tokens) y lotes pequenos el pico de memoria se mantiene por debajo de 1-2 GB.
- GPU recomendadas: cualquier GPU de consumo resulta suficiente; una RTX 3090 o RTX 4090 queda sobredimensionada. En entornos de servidor no son necesarias A100 ni H100; una T4, como la usada en el entrenamiento, funciona con holgura.
- Cabe en GPU de consumo: si, en GPU con 4-8 GB como GTX 1650, RTX 3050, RTX 2060 o superiores, y tambien en CPU (inferencia en pocos milisegundos por frase en procesos por lotes).
- Opciones de despliegue: `transformers` con `pipeline`, ONNX Runtime (exportando desde safetensors), TorchScript, un servidor micro dedicado o cualquier framework con soporte de BERT. No se documenta conversiones a GGUF ni soporte de Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles de forma oficial; en una GPU T4 o superior, con lotes de 16 y secuencias de 64 tokens, es esperable operar en la escala de miles de inferencias por segundo, pero se trata de una estimacion no documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea / idioma | Q cert (F1 macro en sentiBR) | Longitud de contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| MikeMike1212/bertimbau-sentimento-ptbr | 108,9 M | Sentimiento, portugues | 0,711 | 64 tokens en entrenamiento | MIT | Checkpoint publicado con 0 descargas |
| neuralmind/bert-base-portuguese-cased | ~109 M | Preentrenador BERT en portugues | No aplica (base) | 512 tokens habituales en BERT base | No disponible en la informacion proporcionada | Base de este checkpoint; necesita fine-tuning |
| TF-IDF + regresion logistica | No disponible | Sentimiento, portugues | 0,583 | Dependiente de la truncacion | No disponible | Linea base incluida en la model card |
| BERTimbau (otras 5 semillas) | 108,9 M | Sentimiento, portugues | 0,716 +/- 0,004 | 64 tokens | No disponible | Variacion de la misma arquitectura |

No se dispone de otros modelos comparables con metricas en el mismo conjunto en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio limitado: entrenado exclusivamente con tweets sobre programas de TV. El rendimiento en resenas de productos, noticias o textos formales no se ha medido y previsiblemente sera inferior.
- Datos de entrenamiento escasos: solo 1.839 ejemplos de entrenamiento, con rotulos ambiguos, especialmente en la clase neutra (F1 de 0,610 frente a 0,778 en positivo y 0,746 en negativo).
- Sesgos: no se documentan analisis de sesgo en la model card; el hecho de que la tarea sea sentimiento sobre conversacion de redes sociales implica probable sesgo hacia el registro informal.
- Riesgo de alucinacion: no aplica de forma directa porque el modelo no genera, pero si hay riesgo de sobrerrepresentacion de la clase mayoritaria o de falsos positivos en textos fuera de dominio.
- Limite de contexto: truncamiento a 64 tokens en entrenamiento; secuencias mas largas perderian informacion.
- Restricciones de licencia: la model card declara MIT, por lo que el uso comercial estaria permitido siempre que se respeten las condiciones de la licencia MIT, aunque el autor advierte explicitamente que el modelo "no debe usarse para tomar decisiones sobre individuos".
- Madurez: 0 descargas y 0 likes en el Hub; sin validacion externa ni resultados mas alla del conjunto de test publicado.
- Produccion: conviene cuantificar y validar localmente antes de integrarlo en un sistema que dispare acciones automatizadas.

## Enlaces

- Hugging Face: https://huggingface.co/MikeMike1212/bertimbau-sentimento-ptbr
- Modelo base: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Dataset: tyqiangz/multilingual-sentiments (referenciado en la model card del autor)
- Codigo asociado: https://github.com/MaykonWendel/analise-sentimento-ptbr
