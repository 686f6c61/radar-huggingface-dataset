# ExclusiveMoviesOfficial/mrex-camelbert-da-sentiment3-ft

## Resumen

`mrex-camelbert-da-sentiment3-ft` es un ajuste fino completo (full fine-tune) del encoder `CAMeL-Lab/bert-base-arabic-camelbert-da` para clasificacion de sentimiento en arabe con tres clases (NEG, NEU, POS). Lo publica la organizacion `ExclusiveMoviesOfficial` dentro de su proyecto "mrex" y sustituye a un artefacto anterior (`mrex-camelbert-da-sentiment3`) cuya clase POS colapsaba: emitia la etiqueta POS solo 19 veces sobre 575 filas de test POS y obtenia un F1 de 0,0404 en esa clase.

El modelo se entrena sobre el split completo de entrenamiento de ArSarcasm-v2 (12.548 filas, de las cuales 11.294 se usan para ajuste y 1.254 como dev estratificado) y se evalua sobre las 3.000 filas del split de test completo. Con una media de tres semillas, alcanza un macro-F1 de 0,5955 (sd 0,0206) y una accuracy de 0,6590 (sd 0,0095), frente a 0,4168 de un baseline naive Bayes de n-gramas de caracteres y 0,4022 del artefacto que reemplaza, medidos sobre las mismas filas.

Es relevante como referencia reproducible de un fine-tune pequeno (109 millones de parametros, 436 MB de safetensors) para analisis de sentimiento en arabe dialectal y sarcasmo, con evaluacion multi-semilla y comparaciones "like-for-like" documentadas. La licencia es propietaria (`proprietary-exclusive-movies-ltd`), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (CAMeL-BERT, variante dialectal arabe) con cabeza de clasificacion de 3 clases |
| Parametros totales | 109.083.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (max_length usado en entrenamiento e inferencia; el encoder base soporta hasta 512, pero el modelo se ajusta con truncado a 64) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | propietaria (`proprietary-exclusive-movies-ltd`, etiqueta `other` en el Hub) |
| Formato de pesos | safetensors (436.358.132 bytes) + tokenizer y config |

## Arquitectura y entrenamiento

El modelo parte de `CAMeL-Lab/bert-base-arabic-camelbert-da`, un encoder BERT-base preentrenado especificamente para arabe dialectal, y anade una cabeza de clasificacion de tres clases inicializada desde cero. El ajuste es completo (todos los pesos del encoder se actualizan), no un adaptador ni un head-only.

El entrenamiento usa entropia cruzada ponderada por clase con pesos 0,7645 / 0,6148 / 1,6207 para NEG / NEU / POS, calculados a partir de las frecuencias del split de entrenamiento. Se ejecutan 3 epocas con batch 32, learning rate 2e-5, AdamW con weight decay 0,01, gradient clipping 1,0 y longitud maxima 64. Se corren tres semillas (1, 2 y 3) con seleccion por macro-F1 en dev sobre un 10% estratificado reservado con semilla 13. El hardware empleado es una unica Kaggle Tesla T4. Los pesos publicados corresponden a la semilla 1, epoca 3 (macro-F1 individual 0,6174, el mas alto de las tres, aunque la cifra reportada como headline es la media de las tres semillas).

## Capacidades

- Clasificacion de sentimiento en arabe en tres clases: negativo (NEG), neutro (NEU) y positivo (POS).
- Entrada de texto corto (hasta 64 tokens), adecuada para frases de redes sociales, comentarios y resenas breves.
- Manejo de arabe dialectal y sarcasmo, gracias al preentrenamiento de CAMeL-BERT en dialectos arabes y al corpus ArSarcasm-v2.
- Inferencia por lotes con `AutoModelForSequenceClassification` y salida de logits por clase.
- Compatible con `text-embeddings-inference` y endpoints del Hub segun los tags del repositorio.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un clasificador puro.

## Casos de uso

- Moderacion de comentarios en redes sociales en arabe: el modelo clasifica cada comentario como NEG, NEU o POS en una sola pasada de 64 tokens, lo que permite filtrar toxicidad o sentimiento negativo en tiempo real con coste de computo minimo (109 M de parametros).
- Analisis de satisfaccion de cliente sobre resenas y tickets en arabe: agregando predicciones por lotes se obtiene la distribucion de sentimiento por producto, tienda o periodo, con la ventaja de que el modelo esta ajustado sobre texto dialectal y no solo arabe estandar.
- Monitorizacion de marca en redes: clasificar menciones en tiempo real para detectar picos de sentimiento negativo y activar alertas, aprovechando que el modelo cabe en una GPU consumer y puede servir cientos de peticiones por segundo.
- Investigacion sobre sarcasmo en arabe: el modelo sirve como baseline reproducible (tres semillas, mismo split, mismas filas de test) para comparar nuevas tecnicas de clasificacion de sentimiento en ArSarcasm-v2.
- Enrutamiento de tickets de soporte: usar la etiqueta NEG como senal para priorizar o escalar conversaciones con clientes insatisfechos antes de que las atienda un agente humano.
- Clasificacion de encuestas abiertas: procesar respuestas de texto libre en arabe para obtener un indicador de sentimiento por pregunta o segmento demografico, con la advertencia de que la clase NEU es debil (F1 0,4175) y conviene agruparla o recalibrarla.

## Benchmarks y rendimiento

Evaluacion sobre las 3.000 filas del split de test de ArSarcasm-v2 (`testing_data.csv`, sha256 `0f0a77ba8a4a0a9370846a42a93a63244092f1fb30a909595b70e17e299bcf6c`), media y desviacion estandar sobre tres semillas:

| Metrica | Media | SD | Valores por semilla |
|---|---|---|---|
| Macro-F1 (3 clases) | 0,5955 | 0,0206 | 0,6174 / 0,5766 / 0,5925 |
| Accuracy | 0,6590 | 0,0095 | 0,6690 / 0,6500 / 0,6580 |

Rendimiento por clase (media de tres semillas):

| Clase | F1 medio | F1 SD | Predicciones por semilla | Soporte en test |
|---|---|---|---|---|
| NEG | 0,7699 | 0,0028 | 1643 / 1672 / 1710 | 1677 |
| NEU | 0,4175 | 0,0453 | 548 / 306 / 461 | 748 |
| POS | 0,5992 | 0,0153 | 809 / 1022 / 829 | 575 |

Comparativa sobre las mismas 3.000 filas:

| Modelo | Macro-F1 | n | Like-for-like |
|---|---|---|---|
| Este modelo (media 3 semillas) | 0,5955 | 3.000 | - |
| Naive Bayes de n-gramas de caracteres (TF-IDF char 2-4 + MultinomialNB) | 0,4168 | 3.000 | si |
| `mrex-camelbert-da-sentiment3` (artefacto reemplazado, re-evaluado) | 0,4022 | 3.000 | si |
| Clase mayoritaria constante (siempre NEU) | 0,1330 | 3.000 | si |

El modelo supera al baseline de n-gramas en +0,1787 de macro-F1 y al artefacto anterior en +0,1933, y lleva el F1 de POS de 0,0404 a 0,5992.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos mas activaciones; en fp16/bf16 alrededor de 0,25 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, T4, A100, H100). El autor entreno en una unica Kaggle Tesla T4.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, incluidas integradas con soporte CUDA o incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` (via `AutoModelForSequenceClassification`), `text-embeddings-inference` (tag del repo), endpoints de Hugging Face; tambien es exportable a ONNX o cuantizable a int8 para CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (109 M de parametros) y la longitud maxima de 64 tokens, se espera inferencia por lotes en milisegundos por batch en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (ArSarcasm-v2 test, n=3.000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ExclusiveMoviesOfficial/mrex-camelbert-da-sentiment3-ft` | 109 M | 64 tokens (ajuste) | 0,5955 | Propietaria (EXCLUSIVE MOVIES LTD) | Publico en HF |
| `ExclusiveMoviesOfficial/mrex-camelbert-da-sentiment3` | 109 M (mismo encoder) | 64 tokens | 0,4022 | no disponible en la informacion | Publico en HF |
| Naive Bayes char n-gram (baseline del autor) | no aplica | no aplica | 0,4168 | no disponible | Baseline interno |
| `CAMeL-Lab/bert-base-arabic-camelbert-da` (modelo base, sin ajuste) | 109 M | 512 tokens | no disponible (no es clasificador) | no disponible en la informacion | Publico en HF |

No se dispone de comparativas con otros clasificadores de sentimiento en arabe (por ejemplo, variantes de AraBERT o MARBERT ajustadas a ArSarcasm-v2) en la informacion proporcionada.

## Limitaciones y advertencias

- La clase NEU es debil: F1 medio de 0,4175 con una desviacion estandar de 0,0453 entre semillas y un numero de predicciones que oscila entre 306 y 548 frente a 748 filas reales. En produccion conviene recalibrar umbrales o agrupar NEU con otra clase.
- El modelo trunca las entradas a 64 tokens; textos mas largos pierden informacion.
- Solo soporta arabe (`ar`); no se ha evaluado en otros idiomas ni en variantes no arabes.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de predicciones erroneas en textos ambiguos, sarcasticos o fuera de dominio.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse sobre ArSarcasm-v2 hereda los sesgos de ese corpus (redes sociales, dominios concretos).
- Restricciones de licencia: propietaria de EXCLUSIVE MOVIES LTD; el uso comercial requiere autorizacion explicita del titular. El codigo de carga se publica, pero la licencia de los pesos no es abierta.
- Los pesos publicados corresponden a la semilla 1 (macro-F1 0,6174), mientras que la cifra headline es la media de tres semillas (0,5955); hay que tener en cuenta esa diferencia al reproducir resultados.
- El repositorio se hizo publico porque el Hub rechazo la subida privada por limite de almacenamiento de la organizacion; esto no afecta al funcionamiento del modelo, pero explica el contexto de publicacion.
- El artefacto previo que reemplaza tenia la clase POS colapsada; asegurarse de cargar el repositorio correcto (`...-sentiment3-ft`, con sufijo `-ft`).

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-camelbert-da-sentiment3-ft
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-da
- Artefacto reemplazado: https://huggingface.co/ExclusiveMoviesOfficial/mrex-camelbert-da-sentiment3
- Baseline del autor (n=3.000): https://huggingface.co/midom80802000/mrex-sentiment-baselines-n3000
- Kernel de entrenamiento: https://www.kaggle.com/code/midom80802000/mrex-sentiment-finetune-camelbert
- Dataset ArSarcasm-v2 (MIT): no se proporciona URL en la informacion disponible.
