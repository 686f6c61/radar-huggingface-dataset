# cacadosman/laya-id-online-gambling-judol-promotion

## Resumen

Laya Indonesian Online-Gambling Promotion Detector es un checkpoint afinado de `convaiinnovations/laya-multilingual`, un modelo de la familia Laya ("system-one") construido sobre el encoder `jhu-clsp/mmBERT-base`. Lo desarrolla el usuario cacadosman y su tarea es binaria: clasificar comentarios de YouTube y mensajes de donacion de Saweria en indonesio y javanes como `JUDOL` (promocion de juego online, apuestas o sitios de slots) o `NON_JUDOL` (chat ordinario, discusion neutral, criticas al juego, peticiones de moderacion o menciones de marca sin intencion promocional).

No es un modelo generativo: devuelve una etiqueta y sus probabilidades en un unico forward pass. Con 321.908.998 parametros y una ventana de 512 tokens, esta pensado como herramienta de moderacion de contenido para plataformas de streaming y donaciones en Indonesia, donde el spam de "judol" (judi online) es un problema recurrente en directos y chats.

Su relevancia practica esta en la politica de clasificacion por intencion: no basta con detectar palabras clave como `slot`, `gacor`, `jackpot`, `judi` o `freebet`, sino que se evalua el conjunto del comentario, lo que reduce falsos positivos frente a filtros lexicos. La licencia Apache-2.0 facilita su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base) con cabeza de clasificacion, familia Laya |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (id), javanes (jv) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `convaiinnovations/laya-multilingual`, que envuelve el encoder `jhu-clsp/mmBERT-base`. Sobre ese encoder se anade una cabeza de clasificacion para la pregunta `judol_detection`, con dos opciones (`JUDOL` y `NON_JUDOL`). El modelo espera texto plano; el autor advierte de que no debe envolverse la entrada en un diccionario JSON como `{"body": text}`, porque Laya serializa los estados como JSON y eso altera la distribucion de entrada.

El entrenamiento uso 4.598 filas sinteticas en indonesio y javanes, balanceadas 2.299 / 2.299, con 2 epocas, micro-batch de 2, acumulacion de gradiente de 8, learning rate de `2.5e-5` para el encoder y `1e-4` para la cabeza, longitud maxima de 512 y entropia cruzada suave (soft cross-entropy). No se usaron filas de Kaggle para entrenar; los datos externos se reservaron solo para evaluacion y para evitar coincidencias exactas. No se documenta uso de RLHF ni DPO, algo coherente con un clasificador discriminativo.

## Capacidades

- Clasificacion binaria de texto en indonesio y javanes: `JUDOL` frente a `NON_JUDOL` con probabilidades por clase.
- Deteccion de promocion explicita o indirecta de juego online: publicidad, reclutamiento, referidos a sitios de apuestas o slots, ofertas de freebet o deposito, y mensajes de donantes o TTS que promocionan servicios de apuestas.
- Clasificacion por intencion del comentario completo, no por palabra clave aislada.
- Distincion de casos negativos dificiles: noticias o discusiones sobre juego, declaraciones antitjuego, quejas por spam, peticiones de moderacion y menciones de marca sin intencion promocional.
- Inferencia en un unico forward pass, sin generacion autoregresiva.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Moderacion de chat en directo de YouTube: el modelo puede puntuar cada comentario entrante y marcar como `JUDOL` los que promocionan sitios de apuestas, con la ventana de 512 tokens suficiente para comentarios cortos tipicos de live chat.
- Filtrado de mensajes de donacion en Saweria: permite separar donaciones neutrales de mensajes TTS que insertan publicidad de slots o freebets, un vector habitual de spam en directos indonesios.
- Cola de revision asistida por humanos: dado su alto recall en la sonda externa, se puede usar como primera capa que envia candidatos a moderadores humanos en lugar de banear automaticamente.
- Analitica de spam en comunidades: procesar historicos de comentarios para medir la prevalencia de promocion de juego por canal, horario o streamer.
- Filtro previo a sistemas de recomendacion o indexacion de comentarios: descartar contenido promocional antes de almacenarlo o mostrarlo en widgets publicos.
- Investigacion sobre discurso de juego online en Indonesia y Java: clasificar corpus de comentarios para estudiar tacticas de promocion (freebet, deposito, referidos) y su evolucion.
- Enrutado en pipelines de moderacion multilingue: como componente especifico para `id`/`jv` dentro de un sistema mas amplio que cubra otros idiomas con otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Split / benchmark | Accuracy | Macro-F1 / F1 | Precision (JUDOL) | Recall (JUDOL) |
|---|---:|---:|---:|---:|
| Validacion (sintetico held-out) | 99,71% | 99,71% (macro-F1) | 99,42% | 100,00% |
| Test (sintetico held-out) | 99,33% | 99,33% (macro-F1) | 98,68% | 100,00% |
| Externo `yaemico/deteksi-judi-online` (2.695 filas) | 99,37% | 79,01% (F1) | 65,31% | 100,00% |

En el benchmark externo se registran 17 falsos positivos y 0 falsos negativos. Los 24 comentarios de chat ordinario del benchmark son todos `NON_JUDOL`, con 2/24 falsos positivos. En la sonda de recall, los 36 positivos externos unicos quedaron excluidos del entrenamiento y el modelo detecta 30/30 ejemplos promocionales genuinos (100% de recall segun la politica); los 4 restantes son quejas, peticiones de moderacion o menciones de marca que la politica etiqueta como `NON_JUDOL`.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321,9 millones de parametros, en fp32 ocupa aproximadamente 1,3 GB de pesos; en fp16/bf16 alrededor de 0,65 GB; en int8 en torno a 0,32 GB. El repo pesa 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente; una RTX 3060, RTX 4060 o superior cubre el caso con holgura. Para lotes grandes, A100 o H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers con la libreria `laya` (segun el quickstart del autor), y en general cualquier runtime compatible con safetensors y arquitectura de encoder tipo BERT (por ejemplo, ONNX Runtime o TGI con soporte de clasificacion). No se documenta soporte explicito para llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 512 tokens, la latencia por muestra deberia ser baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada. Comparativa estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cacadosman/laya-id-online-gambling-judol-promotion | 321,9 M | 512 tokens | Clasificacion binaria judol en id/jv | Apache-2.0 | Hugging Face |
| convaiinnovations/laya-multilingual (base) | no disponible | no disponible | Modelo base multilingue de la familia Laya | Apache-2.0 | Hugging Face |
| jhu-clsp/mmBERT-base (encoder subyacente) | no disponible | no disponible | Encoder multilingue | no disponible | Hugging Face |

No hay benchmarks comparativos publicados frente a otros clasificadores de spam de juego en indonesio.

## Limitaciones y advertencias

- Entrenado con datos sinteticos: el autor advierte de posible deriva (drift) en datos reales.
- Pensado para comentarios cortos en indonesio y javanes; su rendimiento fuera de ese dominio o en textos largos no esta validado.
- El benchmark externo tiene ruido de etiquetas; algunos falsos positivos restantes parecen promocionales pero estan etiquetados como `NON_JUDOL`.
- Precision baja en el benchmark externo (65,31%) pese al recall del 100%: el modelo tiende a sobremarcar, por lo que no debe usarse para banear o borrar comentarios de forma autonoma, solo como apoyo a moderacion humana.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea en casos ambiguos o con sarcasmo.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del encoder subyacente.
- La entrada debe ser texto plano; envolverla en JSON altera la distribucion y degrada la prediccion.

## Enlaces

- Hugging Face: https://huggingface.co/cacadosman/laya-id-online-gambling-judol-promotion
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Encoder subyacente: https://huggingface.co/jhu-clsp/mmBERT-base
- Benchmark externo: https://huggingface.co/datasets/yaemico/deteksi-judi-online
