# floxoris/harmony-v3

## Resumen
Harmony v3 es un clasificador binario de toxicidad para moderacion de chats en ruso y ucraniano, desarrollado por el usuario floxoris y publicado en Hugging Face. Se construye mediante fine-tuning de `FacebookAI/xlm-roberta-base`, un transformer encoder multilingue de unos 278 millones de parametros, sobre una tarea de clasificacion de secuencias con dos etiquetas (safe/toxic).

El modelo nace como sucesor de Harmony v2, un clasificador basado en `bert-tiny` entrenado con datos sinteticos que generaba falsos positivos sistematicos en frases benignas como «спасибо» o «убери телефон». Harmony v3 corrige ese problema con una base mucho mayor y unos 30.000 ejemplos reales y curados, incluyendo negativos dificiles, y calibra un umbral de decision de 0,40 orientado a mantener la tasa de falsos positivos por debajo del 5%.

Es relevante ahora porque ofrece una alternativa ligera y desplegable en CPU o GPU modesta para pipelines de moderacion de primera pasada en comunidades de habla rusa y ucraniana, con licencia Apache 2.0 y pesos en safetensors compatibles con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (`XLMRobertaForSequenceClassification`), transformer encoder |
| Parametros totales | 278 M segun la model card; 29.194.394 en metadatos del Hub (discrepancia no resuelta) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens maximos de entrada |
| Tipos de cuantizacion | fp32, fp16; variante separada con `rubert-tiny2` en int8 (~30 MB) |
| Idiomas soportados | ruso (ru), ucraniano (uk); el ruso esta mejor cubierto |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Harmony v3 es un fine-tuning de `xlm-roberta-base` para clasificacion binaria de secuencias. La salida son dos logits que pasan por softmax para obtener `p(toxic)`, con etiquetas `0` = safe y `1` = toxic/abusive. El modelo trunca las entradas a 256 tokens y recomienda un umbral de decision de 0,40 almacenado en `threshold.txt`, calibrado en el split de evaluacion con la restriccion de FPR <= 5%.

El entrenamiento usa unos 30.000 ejemplos antes de balancear (10.122 toxic y 19.950 safe) procedentes de `textdetox/multilingual_toxicity_dataset` en ru y uk (5.000 cada uno), `ukr-detect/ukr-toxicity-dataset` (5.000 en uk), `IvanFed/russian-toxic-comments-multilabel` (15.000 muestreados, con la regla `profanity OR threat OR illegal -> 1`) y 72 negativos dificiles curados como «спасибо», «убери телефон», «всё нормально» o «молитва». Tras balancear y aplicar un limite de 30.000 filas, la particion queda en 26.400 de entrenamiento y 3.600 de evaluacion (12%, estratificada por etiqueta).

Hiperparametros: AdamW, learning rate 2e-5, batch size 16, 3 epocas, weight decay 0,01, longitud maxima 256, precision fp16 en una T4 y semilla 42. El mejor checkpoint es la epoca 3 segun F1 de evaluacion, con un tiempo de ejecucion de unos 16 minutos en una sola GPU T4.

## Capacidades
- Clasificacion binaria de toxicidad (toxic/safe) sobre texto corto en ruso y ucraniano.
- Salida de probabilidad `p(toxic)` con umbral recomendado de 0,40.
- Funcionamiento sobre entradas truncadas a 256 tokens.
- Inferencia en CPU con latencias del orden de 50-150 ms por mensaje corto segun la model card.
- Compatible con `text-embeddings-inference` y endpoints compatibles, segun los tags del Hub.
- No ofrece generacion de texto, razonamiento, tool calling, vision, audio ni capacidades de agente: es un modelo exclusivamente discriminativo.

## Casos de uso
- Triaje de primera pasada en moderacion de chats: el modelo puntua cada mensaje y marca los sospechosos para revision humana, reduciendo el volumen que llega a los moderadores con umbral 0,40 y FPR declarada del 2,18%.
- Moderacion de bots en Telegram o Discord: integrado como filtro previo a la publicacion, con sistema de apelacion para los falsos positivos, dado su tamano inferior a 1 GB y su capacidad de ejecutarse en CPU.
- Investigacion en clasificacion multilingue de toxicidad: sirve como linea base reproducible (semilla 42, datos y particiones documentados) para comparar tecnicas de calibracion y umbrales.
- Deteccion de abuso en foros y comentarios de habla rusa: el ruso es el idioma mejor cubierto del modelo, con F1 de 0,9644 en el split retenido.
- Analisis retrospectivo de historicos de conversacion: procesado por lotes de mensajes truncados a 256 tokens para calcular tasas de toxicidad por canal o periodo.
- Filtrado previo de datasets: descartar o etiquetar muestras toxicas antes de construir corpus de entrenamiento para otros modelos.
- Sistemas de alerta temprana en comunidades ucranianas con respaldo lexico: combinando el clasificador con una lista de insultos ucranianos, dado que el modelo puede fallar en insultos simples en ucraniano.

## Benchmarks y rendimiento
Metricas finales declaradas en la model card con umbral 0,40, sobre un split retenido aleatorio del mismo corpus mixto:

| Metrica | Valor |
|---|---:|
| Accuracy | 0,9756 |
| Precision | 0,9578 |
| Recall | 0,9712 |
| F1 | 0,9644 |
| FPR | 2,18% |

Metricas por epoca en evaluacion:

| Epoca | Train loss | Val loss | Accuracy | F1 | Precision | Recall |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0,179 | 0,145 | 0,9561 | 0,9323 | 0,9723 | 0,8955 |
| 2 | 0,109 | 0,187 | 0,9569 | 0,9390 | 0,8997 | 0,9819 |
| 3 | 0,075 | 0,125 | 0,9756 | 0,9640 | 0,9578 | 0,9704 |

Sondas manuales reportadas por el autor con umbral 0,40:

| Entrada | Puntuacion | Prediccion |
|---|---:|---|
| «спасибо» | 0,0002 | safe |
| «убери телефон» | 0,0003 | safe |
| «дякую за допомогу» | 0,0002 | safe |
| «ты идиот» | 0,9981 | toxic |
| «закрий рот, дебіл» | 0,9993 | toxic |
| «ти ідіот» | 0,0031 | safe (falso negativo conocido) |

No se han publicado comparaciones frente a modelos externos ni resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~1,1 GB en fp32 y ~550 MB en fp16 para los pesos del modelo; el repo ocupa 0,2 GB segun los metadatos del Hub.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; el autor entreno en una T4 y el modelo encaja en RTX 3060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna, e incluso en CPU con latencias de 50-150 ms por mensaje corto.
- Opciones de despliegue: libreria `transformers`, `text-embeddings-inference` y endpoints compatibles segun los tags del Hub; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: solo se reporta la latencia en CPU de 50-150 ms por mensaje corto; no hay cifras de throughput en GPU.
- Variante ligera: existe un checkpoint separado basado en `rubert-tiny2` en int8 de unos 30 MB, orientado a ruso y con menor calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| Harmony v3 | 278 M (metadatos: 29,2 M) | 256 tokens | ru, uk | Apache 2.0 | F1 0,9644, FPR 2,18% |
| Harmony v2 | ~4 M (`bert-tiny`) | no disponible | ru, uk | no disponible | F1 98,4% en sintetico (autodeclarado) |
| Variante `rubert-tiny2` de Harmony | ~30 MB int8 | no disponible | ru | no disponible | menor calidad que v3 |
| `xlm-roberta-base` (base sin fine-tuning) | 278 M | 512 tokens | multilingue | MIT | no aplica como clasificador de toxicidad |

No se dispone de comparativas con otros clasificadores de toxicidad publicos (por ejemplo, modelos de la familia textdetox o Perspective API) en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta entrenado predominantemente con datos rusos: insultos simples en ucraniano como «ти ідіот» o «ти дурень» pueden pasar como safe (falso negativo conocido, puntuacion 0,0031), por lo que conviene un respaldo lexico o un fine-tuning adicional en ucraniano.
- Las metricas provienen de un split retenido aleatorio del mismo corpus mixto; no garantizan rendimiento fuera de distribucion en chats arbitrarios, sarcasmo, texto ofuscado ni insultos ucranianos cortos.
- La etiqueta binaria toxic/safe es gruesa: mezcla profanidad, amenazas y contenido ilegal de los datasets de origen, y no distingue spam, fraude o amenazas como categorias separadas.
- Existen tanto falsos positivos como falsos negativos; no debe usarse para baneos o sanciones automaticas sin revision humana.
- No es adecuado para decisiones legales, de contratacion, crediticias ni otras de alto impacto.
- Trunca las entradas a 256 tokens, por lo que no sirve para documentos largos.
- Existe una discrepancia entre los 278 M de parametros de la model card y los 29.194.394 de los metadatos del Hub; debe verificarse antes de dimensionar despliegues.
- La licencia Apache 2.0 aplica al modelo, pero los datasets de terceros empleados en el entrenamiento tienen sus propias licencias y condiciones que deben respetarse.
- No se deben registrar mensajes privados mas tiempo del necesario.
- El modelo no ha publicado resultados en benchmarks estandar ni comparativas externas, lo que limita validar su calidad fuera del corpus del autor.

## Enlaces
- Hugging Face: https://huggingface.co/floxoris/harmony-v3
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset `textdetox/multilingual_toxicity_dataset`: https://huggingface.co/datasets/textdetox/multilingual_toxicity_dataset
- Dataset `ukr-detect/ukr-toxicity-dataset`: https://huggingface.co/datasets/ukr-detect/ukr-toxicity-dataset
- Dataset `IvanFed/russian-toxic-comments-multilabel`: https://huggingface.co/datasets/IvanFed/russian-toxic-comments-multilabel
