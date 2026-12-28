# l0c4lh0s7/English-intent

## Resumen

English-intent es un clasificador multi-etiqueta de intenciones (speech acts) para texto en ingles, desarrollado por el usuario l0c4lh0s7. Se obtiene mediante fine-tuning de `microsoft/deberta-v3-base` y predice siete etiquetas independientes: `question`, `request`, `refusal`, `confirmation`, `negation`, `condition` y `causative_passive`. Su proposito original es servir como metrica de evaluacion en un sistema de traduccion de voz hindi-ingles (asociado a Syrinx-3B): etiqueta tanto la referencia humana en ingles como la salida del sistema, de modo que una traduccion conserva la intencion del hablante cuando ambas coinciden en etiquetas.

La relevancia del modelo reside en su metodo de supervision: no requiere etiquetas manuales, ya que las etiquetas suaves en ingles se generan con el modelo hermano `l0c4lh0s7/Hindi-intent` sobre 91.643 pares de frases alineadas hindi-ingles. El modelo acepta texto sin puntuacion (simulando salida de ASR) y esta entrenado en dos folds separados por hablante.

Advertencia importante: la model card indica que los pesos no estan publicados en el repositorio. Solo se publican el codigo (notebook de entrenamiento) y la documentacion, por lo que las instrucciones de carga de los snippets no funcionan sin los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DeBERTa-v3-base, mean pooling sobre tokens, dropout 0.1 y capa lineal con 7 logits |
| Parametros totales | No disponible (el modelo base `microsoft/deberta-v3-base` ronda los 184 M, pero no se indica cifra explicita) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 96 tokens de entrada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | PyTorch `state_dict` (`fold0.pt`, `fold1.pt`, unos 735 MB cada uno) y `tokenizer/`; pesos no publicados en el repositorio |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-base con una cabeza de clasificacion multi-etiqueta: pooling por media sobre los tokens, dropout de 0.1 y una capa lineal que produce 7 logits con sigmoides independientes. Los umbrales de decision por intencion estan definidos en `config.json`: question 0.875, request 0.80, refusal 0.90, confirmation 0.90, negation 0.875, condition 0.90 y causative_passive 0.80.

El entrenamiento utiliza 91.643 pares de frases procedentes de `l0c4lh0s7/Final-Dataset` (55.905 clips de voz en hindi con transcripcion y traduccion alineadas, provenientes de IndicVoices, Vaani, sintetico, Rasa, GramVaani, Shrutilipi, ReSPIN, DISPLACE y SYSPIN), divididos en 82.243 frases de entrenamiento y 9.400 de validacion, con split por hablante. Las etiquetas suaves en ingles se generan con el modelo `l0c4lh0s7/Hindi-intent` (media de 5 folds, umbral 0.5). Se aplica data augmentation: 30 % de las frases en minusculas y sin puntuacion, y ediciones controladas de negacion (eliminacion en el 10 % de frases negadas y anadido en el 5 % del resto), lo que eleva el conjunto de entrenamiento a 85.745 frases. El entrenamiento usa BCE binaria ponderada por intencion (peso positivo limitado entre 1 y 20), AdamW con learning rate 5e-5, weight decay 0.01, warm-up lineal del 6 % y decaimiento lineal, 2 epocas por fold, fp16 con pesos en fp32, semilla 13 y 2 x NVIDIA T4 en Kaggle (10-15 minutos para ambos folds). Los folds se dividen por hablante, y el mapa `fold_of_clip` en `config.json` identifica 55.731 clips (fold 0: 29.172, fold 1: 21.492, validacion -1: 5.067).

## Capacidades

- Clasificacion multi-etiqueta de siete intenciones: question, request, refusal, confirmation, negation, condition y causative_passive.
- Procesamiento de texto en ingles aceptando entrada con o sin puntuacion (adaptado a transcripciones ASR).
- Evaluacion de fidelidad de intencion en traduccion hindi-ingles: comparar etiquetas de referencia y de salida.
- Generacion de senales de recompensa para RL, gracias a los folds por hablante que permiten puntuar clips de entrenamiento con el fold que no los vio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.

## Casos de uso

- Metricas de evaluacion de traduccion de voz: el modelo etiqueta la referencia humana y la salida del sistema; un resultado conserva la intencion cuando ambos comparten las mismas etiquetas, lo que permite medir fidelidad de speech acts tanto como BLEU o COMET.
- Recompensa en aprendizaje por refuerzo: los folds separados por hablante permiten puntuar clips de entrenamiento con el modelo del fold que no participo en su entrenamiento, evitando fuga de datos.
- Analisis de transcripciones ASR sin puntuacion: el modelo fue entrenado con un 30 % de frases en minusculas sin puntuacion, por lo que tolera la salida tipica de un sistema de reconocimiento de voz.
- Deteccion de preguntas y peticiones en interfaces conversacionales: las cabezas question y request permiten enrutar utterances a flujos de FAQ o de ejecucion de acciones.
- Deteccion de negaciones y condiciones en dialogue systems: las cabezas negation y condition permiten identificar restricciones en la peticion del usuario antes de procesarla.
- Filtrado de rechazos en agentes dialogicos: la cabeza refusal, pese a su baja prevalencia (1,2 %), permite identificar respuestas negativas del usuario.
- Investigacion linguistica sobre speech acts en corpus paralelos: comparar la distribucion de intenciones entre hindi e ingles en los 91.643 pares alineados.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Metrica | Resultado |
|---|---|
| Recuperacion de intenciones hindi en referencias humanas en ingles (test no visto) | 79,6 % (frente a 67,3 % de las reglas por palabras clave que sustituye) |
| Conservacion de etiquetas de intencion de la referencia en ASR de grabaciones humanas en ingles | 98,5 % de los clips |
| Recall de request | 0,92 frente a 0,27 de las reglas |
| Recall de refusal | 0,67 frente a 0,17 de las reglas |
| Falsos positivos | Menores que las reglas en question, confirmation, condition y causative/passive |

No se han publicado cifras completas de F1, precision ni resultados por intencion mas alla de los datos anteriores.

## Requisitos de hardware

- Peso de cada checkpoint (`fold0.pt`, `fold1.pt`): aproximadamente 735 MB en fp32; en fp16 rondaria 370 MB (no confirmado en la model card).
- Inferencia en consumer GPU: el tamano de un DeBERTa-v3-base permite inferencia en GPU con 8 GB de VRAM o menos; no se publican cifras exactas.
- GPU recomendadas: el entrenamiento se realizo en 2 x NVIDIA T4; se desconoce el rendimiento en A100, H100 o RTX 4090.
- Longitud maxima de entrada de 96 tokens, lo que limita el coste computacional por inferencia.
- Opciones de despliegue: no se documenta exportacion a ONNX, GGUF ni integracion con vLLM o TGI. El formato es PyTorch `state_dict`; seria necesaria una carga manual con la arquitectura del base model.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| l0c4lh0s7/English-intent | No disponible (~184M base) | 96 tokens | Clasificacion multi-etiqueta de 7 speech acts en ingles | other | Pesos no publicados; solo codigo y model card |
| l0c4lh0s7/Hindi-intent | No disponible | No disponible | Las mismas 7 cabezas sobre hindi | No disponible | Referenciado en la model card |
| microsoft/deberta-v3-base | ~184M | 512 tokens (estandar) | Modelo base encoder | MIT (segun el repositorio de Microsoft) | Publico en Hugging Face |

No se dispone de comparativas frente a otros clasificadores de intencion de proposito general en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no estan publicados: el repositorio contiene solo codigo y model card, por lo que no es posible reproducir la inferencia sin entrenar desde cero.
- El modelo solo soporta ingles y entradas de hasta 96 tokens.
- La licencia es "other" sin terminos explicitos documentados; antes de uso comercial es necesario consultar al autor.
- Las etiquetas de entrenamiento son suaves y generadas por otro modelo (Hindi-intent), no verificadas por anotadores humanos; esto puede propagar sesgos o errores del modelo etiquetador.
- Datos de entrenamiento de dominios limitados: los corpus son mayoritariamente conversacionales y transcritos de voz (IndicVoices, Vaani, GramVaani, etc.), lo que puede limitar la generalizacion a otros registros.
- Intenciones raras: `refusal` aparece en el 1,2 % de las frases, por lo que la precision en esa cabeza puede ser inferior a la de cabezas con mas precedente.
- Responsabilidad etica y sesgos: no se documentan analisis de sesgo por demografia, genero o dialecto.
- Los umbrales de decision fueron ajustados en la mitad del conjunto de validacion; su transferencia a otros dominios puede requerir recalibracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/l0c4lh0s7/English-intent
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Modelo hermano Hindi-intent: https://huggingface.co/l0c4lh0s7/Hindi-intent
- Dataset Final-Dataset: https://huggingface.co/datasets/l0c4lh0s7/Final-Dataset
- Modelo asociado Syrinx-3B: https://huggingface.co/l0c4lh0s7/syrinx-3B
- Referencia arXiv indicada en los tags: arxiv:2111.09543
