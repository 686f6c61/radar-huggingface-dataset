# cryptic-mortal/English-intent

## Resumen

English-intent es un clasificador multi-etiqueta de actos de habla (intent detection) para texto en ingles, afinado a partir de `microsoft/deberta-v3-base`. Lo desarrolla el usuario de Hugging Face cryptic-mortal en el contexto de Syrinx-3B (Inter IIT Tech Meet 15.0, Sarvam) y su funcion principal es servir como metrica de evaluacion en traduccion automatica de voz hindi→ingles: etiqueta tanto la referencia humana en ingles como la salida del sistema, y determina que la traduccion preserva la intencion del hablante cuando ambas comparten las mismas etiquetas.

El modelo predice siete cabezas independientes con activacion sigmoide: `question`, `request`, `refusal`, `confirmation`, `negation`, `condition` y `causative_passive`. Se entrena con etiquetas suaves generadas por el modelo hermano `cryptic-mortal/Hindi-intent` sobre 91.643 pares de frases alineadas hindi–ingles, sin necesidad de anotacion manual. Acepta texto de hasta 96 tokens, con o sin puntuacion (el 30 % del entrenamiento se lowercasa y elimina puntuacion para simular salida de ASR).

Es relevante porque sustituye heuristicas de palabras clave en ingles por un encoder afinado que captura intenciones expresadas por la forma oracional y no por lexico, con mejoras notables en recall de `request` (0,92 frente a 0,27) y `refusal` (0,67 frente a 0,17). El repositorio publica codigo y model card, pero no los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base encoder, mean pooling sobre tokens, dropout 0,1 y capa lineal con 7 logits |
| Parametros totales | no disponible (heredados de `microsoft/deberta-v3-base`, aproximadamente 184 M segun el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 tokens de entrada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | PyTorch `state_dict` (`fold0.pt`, `fold1.pt`, alrededor de 735 MB cada uno); los pesos no estan publicados en el repositorio |

## Arquitectura y entrenamiento

El modelo es un encoder transformer DeBERTa-v3-base con pooling por media sobre los tokens, seguido de dropout de 0,1 y una capa lineal que produce siete logits independientes. La salida se interpreta con sigmoide por cabeza y umbrales por intencion definidos en `config.json`: `question` 0,875, `request` 0,80, `refusal` 0,90, `confirmation` 0,90, `negation` 0,875, `condition` 0,90 y `causative_passive` 0,80.

El entrenamiento usa etiquetas suaves: `Hindi-intent` (media de sus 5 folds, umbral 0,5) etiqueta cada frase hindi de 91.643 pares alineados y esas probabilidades se transfieren a la frase inglesa correspondiente. La fuente es `cryptic-mortal/Final-Dataset` (55.905 clips de voz hindi con pares alineados, procedentes de IndicVoices, Vaani, sintetico, Rasa, GramVaani, Shrutilipi, ReSPIN, DISPLACE y SYSPIN). Se eliminan los 160 clips del hold-out sintetico Part A, frases presentes en referencias del test Hi_EN, duplicados en ingles y frases de menos de dos palabras. El split es por hablante: 82.243 pares de entrenamiento y 9.400 de validacion, divididos en dos folds por hablante.

La aumentacion incluye lowercasing sin puntuacion en el 30 % de las frases y ediciones controladas de negacion (se elimina en el 10 % de frases negadas con etiqueta 0 y se anade en el 5 % de las restantes con etiqueta 1), lo que lleva el conjunto a 85.745 frases. Se entrena con BCE ponderada por intencion (peso positivo recortado a 1–20), AdamW con lr 5e-5, weight decay 0,01, warm-up lineal del 6 % y decaimiento lineal, batch de 64 por GPU (128 en dos T4), 2 epocas por fold, fp16 mixto con pesos fp32, semilla 13 y 2 × NVIDIA T4 en Kaggle (10–15 minutos para ambos folds). El modelo registra en `config.json` el mapa `fold_of_clip` para puntuar clips de entrenamiento con el fold que nunca los vio, pensado para uso como recompensa RL.

## Capacidades

- Clasificacion multi-etiqueta de texto en ingles en siete actos de habla: `question`, `request`, `refusal`, `confirmation`, `negation`, `condition` y `causative_passive`.
- Deteccion de intenciones expresadas por forma oracional y no solo por palabras clave (mejoras grandes en `request` y `refusal`).
- Robustez a texto sin puntuacion y en minusculas, simulando transcripciones de ASR.
- Evaluacion de fidelidad de intencion en traduccion hindi→ingles comparando etiquetas de referencia y de salida.
- Suministro de etiquetas por fold para usar el modelo como recompensa en RL sin fuga de datos.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Evaluacion de sistemas de traduccion de voz hindi→ingles: se etiquetan la referencia humana en ingles y la hipotesis del sistema; si comparten etiquetas, la traduccion conserva la intencion. El modelo acierta el 79,6 % de las intenciones hindi en referencias humanas de un test no visto, frente al 67,3 % de las reglas por palabras clave que sustituye.
- Control de calidad en pipelines de ASR y traduccion: la ASR de grabaciones humanas en ingles conserva las etiquetas de intencion de la referencia en el 98,5 % de los clips, lo que permite fijar umbrales de aceptacion automatica.
- Filtrado de salidas en produccion de asistentes conversacionales: detectar si la respuesta del sistema contiene `refusal`, `negation` o `condition` coherentes con la peticion del usuario antes de mostrarla.
- Generacion de recompensas para RL: con `fold_of_clip` en `config.json` se puede puntuar cada clip de entrenamiento con el modelo del fold que nunca lo vio, evitando sobreajuste en la senal de recompensa.
- Analisis de intenciones en transcripciones sin puntuacion: al entrenarse con el 30 % de frases lowercasadas y sin puntuacion, es adecuado para texto crudo de ASR en ingles.
- Investigacion linguistica sobre actos de habla: clasificar corpus en ingles por las siete categorias y comparar distribuciones entre dominios o entre hablantes.
- Evaluacion de sistemas de traduccion en otros pares de idiomas con ingles como destino: reutilizar el modelo como metrica de intencion siempre que la salida sea inglesa.

## Benchmarks y rendimiento

| Metrica | English-intent | Reglas de palabras clave en ingles |
|---|---:|---:|
| Intenciones hindi recuperadas en referencias humanas en ingles (test no visto) | 79,6 % | 67,3 % |
| Clips de ASR de grabaciones humanas en ingles que conservan las etiquetas de la referencia | 98,5 % | no disponible |
| Recall `request` | 0,92 | 0,27 |
| Recall `refusal` | 0,67 | 0,17 |

La model card indica ademas que el modelo produce menos falsos positivos que las reglas en `question`, `confirmation`, `condition` y `causative/passive`. No se publican resultados completos de F1 por intencion ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 735 MB por checkpoint en fp32 (tamano de `fold0.pt`/`fold1.pt`); en fp16 aproximadamente la mitad, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo se entreno en 2 × NVIDIA T4 y cabe con holgura en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con 2 GB o mas de VRAM.
- Opciones de despliegue: PyTorch (`transformers` con `AutoModel`), exportacion a ONNX o TorchScript, y servidores de inferencia ligeros; los pesos no estan publicados, por lo que el despliegue requiere primero obtener los checkpoints.
- Latencia y throughput estimados: no disponible; el modelo es un encoder de 184 M de parametros con secuencias de hasta 96 tokens, por lo que la latencia esperada es de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| English-intent | no disponible (base DeBERTa-v3-base, aprox. 184 M) | 96 tokens | Clasificacion multi-etiqueta de 7 actos de habla en ingles | other | Codigo y model card publicos; pesos no publicados |
| `cryptic-mortal/Hindi-intent` | no disponible | no disponible | Clasificacion multi-etiqueta de los mismos 7 actos de habla en hindi | other | Modelo hermano; pesos no disponibles en la informacion proporcionada |
| `microsoft/deberta-v3-base` | aprox. 184 M | 512 tokens | Encoder generalista para clasificacion y NER | MIT | Pesos publicos en Hugging Face |

No se han publicado comparativas con otros clasificadores de actos de habla en la informacion disponible.

## Limitaciones y advertencias

- Los pesos no estan publicados en el repositorio: solo se publican el codigo de entrenamiento (notebook de Colab) y la model card. No es posible ejecutar el modelo sin obtener los checkpoints.
- La licencia es `other`, sin terminos concretos en la informacion disponible; hay que revisar el archivo de licencia antes de cualquier uso comercial.
- El modelo solo procesa ingles y entradas de hasta 96 tokens; frases mas largas se truncan.
- Las etiquetas de entrenamiento son suaves y provienen de `Hindi-intent`, por lo que los errores del modelo hindi se propagan al ingles.
- El recall de `refusal` es 0,67, inferior al de otras intenciones; las clases raras (`refusal` 1,2 %, `confirmation` 7,1 %) pueden tener menor fiabilidad.
- Riesgo de alucinacion no aplica como generador de texto, pero si hay riesgo de falsos positivos y negativos en la clasificacion, especialmente con entradas fuera de dominio o sin puntuacion.
- Los umbrales por intencion se ajustaron para el mejor F1 en la mitad del conjunto de validacion; pueden no transferir a otros dominios sin recalibracion.
- El modelo se diseno como metrica de evaluacion, no como clasificador de intenciones de usuario en produccion; su uso en otros contextos requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/cryptic-mortal/English-intent
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Modelo hermano Hindi-intent: https://huggingface.co/cryptic-mortal/Hindi-intent
- Syrinx-3B: https://huggingface.co/cryptic-mortal/syrinx-3B
- Dataset Final-Dataset: https://huggingface.co/datasets/cryptic-mortal/Final-Dataset
- Dataset training-pairs: https://huggingface.co/datasets/cryptic-mortal/training-pairs
- Paper referenciado en tags: https://arxiv.org/abs/2111.09543
