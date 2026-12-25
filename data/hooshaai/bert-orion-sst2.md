# Hooshaai/bert-orion-sst2

## Resumen

`bert-orion-sst2` es un checkpoint derivado de `bert-base-uncased` (110 millones de parametros) en el que el autor, Hoosha AI (Mohammad Taha Majlesi), sustituye los bloques de atencion cuadratica softmax de las 12 capas del transformer por el mecanismo `orion` de la libreria NeuralOps, de complejidad subcuadratica O(N) u O(N log N). El modelo esta especializado en clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE y se distribuye en formato de pesos modulares: solo los pesos de atencion y la cabeza de clasificacion en FP16 (unos 55 MB), que se cargan sobre los pesos congelados de BERT-Base descargados aparte.

El entrenamiento se realizo mediante el protocolo de destilacion de representaciones en cache de NeuralOps, con alineacion de subespacios ocultos y destilacion KL de logits mas entropia cruzada de la tarea, en 101 pasos de optimizacion sobre una RTX 3090 de 24 GB. El resultado es un modelo que alcanza un 77,52 % de accuracy en SST-2, frente al 51,15 % del estudiante antes de destilar y el 91,63 % del profesor `bert-base-uncased` original. Es relevante como ejemplo reproducible de sustitucion de atencion cuadratica por atencion subcuadratica con destilacion eficiente en memoria, aunque su rendimiento queda lejos del profesor y su ambito de uso es muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base de 12 capas con atencion subcuadratica `orion` (sustitucion de MHA softmax) |
| Parametros totales | 110 millones (arquitectura base BERT-Base); pesos entrenados publicados: solo atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT-Base; no se especifica otra en la model card) |
| Tipos de cuantizacion | no disponible (los pesos se publican en FP16; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16) con codigo remoto `modeling_neuralops_bert.py`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` y reemplaza en las 12 capas la atencion multi-cabeza estandar (O(N^2)) por el mecanismo `orion`, que el autor describe como de complejidad efectiva O(N) u O(N log N). La serializacion es modular: el repositorio no incluye los pesos completos de BERT (unos 450 MB), sino unicamente los parametros de atencion entrenados y la cabeza de clasificacion en FP16 (~55 MB). El codigo remoto inicializa los pesos congelados de la base desde `bert-base-uncased` y aplica encima los parametros destilados.

El entrenamiento emplea el protocolo NeuralOps Cached Representation Distillation: una fase 1 de alineacion de estados ocultos en subespacios y una fase 2 de destilacion KL sobre logits combinada con entropia cruzada de la tarea. Se ejecuto en 101 pasos de optimizacion, con una duracion total de 56,3 segundos, un throughput efectivo de 14.685,8 tokens por segundo y un pico de VRAM de 10.282 MB en una NVIDIA GeForce RTX 3090 (24 GB). La destilacion se hizo sin asignar VRAM al profesor, mediante cache offline de representaciones. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre frases o textos cortos.
- Inferencia con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`, o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- Atencion subcuadratica `orion`, orientada a reducir el coste computacional frente a la atencion cuadratica en secuencias largas.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni uso como agente.
- No se documenta modo de razonamiento ni etiquetas think.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria por texto y puede integrarse en un pipeline de clasificacion por lotes con `AutoModelForSequenceClassification`; su tamano reducido (~55 MB de pesos entrenados mas BERT-Base congelado) facilita el despliegue en servicios ligeros.
- Moderacion de contenido basada en polaridad: clasificar mensajes negativos o positivos como primera senal en un sistema de triaje, combinado con reglas o un segundo modelo para decisiones sensibles.
- Investigacion sobre atencion subcuadratica: el checkpoint sirve como referencia reproducible para comparar el mecanismo `orion` frente a MHA estandar en una tarea GLUE concreta (SST-2), con metricas de destilacion publicadas.
- Experimentos de destilacion eficiente en memoria: el protocolo de cache offline de representaciones permite reproducir el entrenamiento en una unica GPU de 24 GB, util en entornos academicos con recursos limitados.
- Clasificacion de encuestas y formularios abiertos: procesar respuestas de texto libre en ingles para obtener polaridad agregada en paneles o estudios de satisfaccion.
- Filtrado previo en pipelines de anotacion: preetiquetar automaticamente ejemplos de sentimiento para reducir el coste de anotacion humana, revisando despues los casos de baja confianza.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante `orion` antes de destilar | Modelo destilado |
|---|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 51,15 % | 77,52 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,5747 |
| Delta de accuracy frente al estudiante | — | — | +26,38 % |

Telemetria de entrenamiento: 101 pasos, 56,3 s, 14.685,8 tokens/s, pico de VRAM de 10.282 MB en RTX 3090. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso un pico de 10.282 MB en una RTX 3090 de 24 GB. La inferencia con BERT-Base de 110 millones de parametros mas los pesos de atencion en FP16 deberia caber en GPUs consumer de 8 GB o menos, aunque no hay medicion publicada.
- GPU recomendadas: el autor solo reporta ejecucion en NVIDIA GeForce RTX 3090 (24 GB); no se documentan pruebas en A100, H100 ni otras GPUs.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 8 GB o superiores, pero sin datos medidos en la informacion disponible.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y la API de NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert` o `neuralops.hub.load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible para inferencia; solo se publica el throughput de entrenamiento (14.685,8 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-orion-sst2` (este modelo) | 110 M (base BERT-Base) | 512 tokens | 77,52 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face, Transformers estandar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 (heredada de BERT) | Hugging Face, Transformers estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, Transformers estandar |

La comparativa con los dos modelos fine-tuneados de SST-2 se incluye como referencia de categoria; sus cifras de accuracy no aparecen en la informacion proporcionada y no se han inventado.

## Limitaciones y advertencias

- Rendimiento muy inferior al profesor: 77,52 % frente a 91,63 % en SST-2, con una brecha de mas de 14 puntos porcentuales; no es adecuado para produccion con requisitos de precision altos sin validacion adicional.
- Entropia cruzada de validacion de 0,5747 frente a 0,2428 del profesor, lo que indica menor calibracion de las probabilidades.
- Ambito muy restringido: solo clasificacion binaria de sentimiento en ingles; no soporta generacion, razonamiento, codigo ni otras tareas.
- Solo ingles; no hay evaluacion multilingue.
- Requiere `trust_remote_code=True` y la libreria NeuralOps, lo que anade dependencia de codigo remoto y reduce la portabilidad frente a un checkpoint estandar de Transformers.
- Los pesos publicados son solo de atencion y cabeza de clasificacion (~55 MB); es necesario descargar `bert-base-uncased` aparte para reconstruir el modelo completo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos fuera de dominio o con sarcasmo, ironia o negaciones complejas.
- Sesgos conocidos: no se documentan analisis de sesgo en la informacion disponible; al heredar el vocabulario y los pesos congelados de `bert-base-uncased`, puede arrastrar los sesgos del corpus original.
- Licencia MIT, permisiva para uso comercial, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0, cuyos terminos deben respetarse al redistribuir.
- El repositorio tiene muy poca traccion (26 descargas, 0 likes) y el codigo de ejemplo de la model card referencia el espacio de nombres `tahamajs` en lugar de `Hooshaai`, lo que puede causar errores al copiar y pegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-orion-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Referencia en la model card al espacio `tahamajs/bert-orion-sst2`: https://huggingface.co/tahamajs/bert-orion-sst2
