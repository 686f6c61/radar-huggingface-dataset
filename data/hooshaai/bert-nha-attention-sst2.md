# Hooshaai/bert-nha-attention-sst2

## Resumen

`Hooshaai/bert-nha-attention-sst2` es un checkpoint de clasificacion de texto derivado de `google-bert/bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `nha_attention`, una atencion subcuadratica (O(N) o O(N log N) efectiva) de la libreria NeuralOps. El modelo se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento) mediante un protocolo de destilacion de representaciones en cache que evita reservar VRAM para el modelo profesor.

El repositorio no contiene los pesos completos de BERT-Base: solo serializa los pesos de atencion y la cabeza de clasificacion (`attention_weights.safetensors` en FP16, ~55 MB), que se aplican sobre los pesos congelados de `bert-base-uncased` cargados al vuelo por el codigo remoto. La ejecucion fisica de entrenamiento se hizo en una NVIDIA GeForce RTX 3090 de 24 GB, con 168 pasos de optimizacion en 48,4 segundos.

Su relevancia es acotada pero concreta: es un ejemplo reproducible y ligero de sustitucion modular de atencion cuadratica por atencion subcuadratica con destilacion, util para investigar eficiencia de atencion en modelos encoder de ~110 M de parametros, no como un modelo generalista de produccion. El autor reporta un 92,66 % de accuracy en la particion de validacion de SST-2 (872 muestras) frente al 91,63 % del profesor `bert-base-uncased`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas) con atencion `nha_attention` subcuadratica en lugar de MHA softmax |
| Parametros totales | ~110 M (base `bert-base-uncased`); el repo solo almacena los parametros de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, no se especifica en la model card) |
| Tipos de cuantizacion | FP16 para los pesos de atencion; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, serializacion `attention_only_fp16`) con codigo remoto (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (encoder transformer de 12 capas, ~110 M de parametros) y reemplaza en todas las capas el bloque de multi-head attention cuadratico O(N^2) por `nha_attention`, con complejidad operativa efectiva O(N) u O(N log N) segun la model card. Los pesos base de BERT se mantienen congelados y se inicializan desde el Hub; el repositorio solo distribuye los parametros de atencion especializados y la cabeza de clasificacion, aplicados mediante un shim de codigo remoto.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": alineamiento de subespacios ocultos en una primera etapa y, en una segunda, KL sobre logits del profesor junto con entropia cruzada de la tarea. Las representaciones del profesor se cachean offline, por lo que no se asigna VRAM al profesor durante la destilacion. Se ejecutaron 168 pasos de optimizacion en 48,4 s sobre una RTX 3090 (24 GB), con un throughput efectivo de 28 423,8 tokens/s y un pico de VRAM de 23 021 MB. No se detalla el volumen de tokens de entrenamiento ni la composicion completa del dataset mas alla de GLUE y SST-2.

## Capacidades

- Clasificacion binaria de texto en ingles (sentimiento positivo/negativo) sobre la tarea SST-2 de GLUE.
- Extraccion de representaciones de secuencia mediante el encoder BERT subyacente (uso indirecto, no documentado como API publica).
- Procesamiento de secuencias con atencion de complejidad subcuadratica, que reduce el coste asintotico frente a MHA.
- Carga mediante `transformers` con `trust_remote_code=True` y mediante la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling, agentes, razonamiento multi-paso ni modo de razonamiento explicito.

## Casos de uso

- Analisis de sentimiento en resenas y encuestas en ingles: clasificacion binaria directa con la cabeza entrenada sobre SST-2, adecuada para prototipado de pipelines de opinion mining con textos cortos.
- Filtrado de feedback de usuarios en soporte: discriminacion rapida entre comentarios positivos y negativos como paso previo de triaje, con un backbone de ~110 M parametros desplegable en una sola GPU consumer.
- Investigacion en atencion eficiente: banco de comparacion reproducible entre atencion cuadratica y `nha_attention` sobre una misma tarea y profesores, util para validar implementaciones de atencion subcuadratica.
- Destilacion modular y parametro-eficiente: referencia practica del protocolo de destilacion con representaciones cacheadas, donde el repo solo publica ~55 MB de pesos de atencion y reutiliza los pesos base congelados.
- Clasificacion de titulares y resumenes de prensa en ingles: deteccion de polaridad de encabezados para agregadores o sistemas de monitorizacion de medios.
- Evaluacion de robustez subcuadratica: pruebas controladas de precision y calibracion (cross-entropy de validacion reportada) frente a BERT-Base estandar en un split publico, para decidir si el cambio de atencion degrada la tarea.
- Docencia y laboratorio: ejemplo autocontenido de sustitucion de atencion con codigo remoto y carga ligera, apropiado para practicas sobre mecanismos de atencion alternativos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, evaluados sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`nha_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 91,86 % | 92,66 % | +0,80 % frente al profesor |
| Cross-entropy de validacion | 0,2428 | no disponible (sin calibrar) | 0,2643 | convergido |

Telemetria de entrenamiento: RTX 3090 24 GB, 48,4 s, 168 pasos, 28 423,8 tokens/s, pico de VRAM 23 021 MB.

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone BERT-Base completo (~110 M de parametros) cabe holgadamente en GPU consumer; en FP16 el uso de pesos ronda los 0,2-0,3 GB, mas las activaciones (no cuantificadas en la ficha del autor).
- GPU recomendadas para entrenamiento segun la propia telemetria del autor: NVIDIA GeForce RTX 3090 de 24 GB, con un pico de 23 021 MB durante la destilacion (carga cercana al limite del dispositivo).
- GPU consumer: si, cabe en tarjetas de 8 GB o superiores para inferencia (estimacion derivada del tamano del modelo, no reportada por el autor).
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification(..., trust_remote_code=True)`; API de NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert`, `neuralops.hub.load_surgeried_model`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible para inferencia; solo se publica el throughput de entrenamiento de 28 423,8 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Atencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Hooshaai/bert-nha-attention-sst2` | ~110 M (solo ~55 MB de pesos de atencion en repo) | no disponible | 92,66 % (validacion, autor) | `nha_attention` subcuadratica | MIT | Hugging Face (42 descargas, 0 likes; libreria neuralops) |
| `google-bert/bert-base-uncased` (usado como profesor) | 110 M | hasta 512 tokens (BERT estandar) | 91,63 % (segun el autor) | MHA softmax cuadratica | Apache 2.0 | Hugging Face, ampliamente desplegado |
| `textattack/bert-base-uncased-SST-2` | 110 M | hasta 512 tokens | no disponible en la informacion proporcionada | MHA softmax cuadratica | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | hasta 512 tokens | no disponible en la informacion proporcionada | MHA softmax cuadratica | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo especifico de tarea: solo clasificacion binaria de sentimiento en ingles (SST-2). No es un modelo generativo ni un encoder generalista afinado para otros usos.
- No se documenta la longitud de contexto soportada por `nha_attention`; asumirla igual a la de BERT-Base (512 tokens) es una inferencia no confirmada por el autor.
- Requiere `trust_remote_code=True` y depende del codigo remoto `modeling_neuralops_bert.py` junto con la libreria NeuralOps: el codigo ejecutado proviene del repositorio, con el riesgo de seguridad y de mantenimiento que ello implica.
- Los pesos publicados son solo de atencion y cabeza de clasificacion (~55 MB); hay que descargar ademas `bert-base-uncased` (repo de ~0,5 GB) para reconstruir el modelo, y la carga depende de que esa base siga disponible e inalterada.
- El checkpoint es reciente (creado en noviembre de 2026, actualizado en diciembre de 2026) y tiene muy poca traccion publica (42 descargas, 0 likes); no hay validacion independiente de los resultados.
- Las metricas provienen exclusivamente de la model card del autor (particion de validacion de SST-2 con 872 muestras); no consta evalucion en test held-out ni en dominios distintos.
- La cross-entropy de validacion del modelo destilado (0,2643) es peor que la del profesor (0,2428) pese a la mejora en accuracy, lo que indica calibracion ligeramente inferior.
- Riesgo de alucinacion no aplicable en sentido estricto (tarea discriminativa), pero si de clasificaciones erroneas en textos fuera de la distribucion de SST-2 (dominio de resenas de peliculas cortas).
- Sesgo linguistico: solo ingles; no se documenta comportamiento en castellano.
- La licencia MIT aplica al repositorio publicado; el modelo base `bert-base-uncased` se rige por Apache 2.0 y el uso conjunto debe respetar ambas.
- El README del autor mezcla identificadores (`tahamajs/...` en los ejemplos de codigo frente a `Hooshaai/...` en el ID del repo y en la citacion); conviene verificar el identificador correcto antes de integrarlo en pipelines.
- Documentacion incompleta: no se publican datos de cuantizacion, requisitos exactos de inferencia ni tiempos de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-nha-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia referenciada en el repositorio: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmark (referencia truncada en la model card): https://huggingface.co/Hooshaai/ne
