# Hooshaai/bert-adasplash-attention-sst2

## Resumen

`Hooshaai/bert-adasplash-attention-sst2` es un checkpoint de clasificacion de secuencias publicado por Hoosha AI (Mohammad Taha Majlesi) que parte de `google-bert/bert-base-uncased` y sustituye los bloques de atencion softmax cuadratica de sus 12 capas por el mecanismo `adasplash_attention`, una atencion subcuadratica de la libreria NeuralOps. El modelo se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE (analisis de sentimiento binario en ingles) mediante un protocolo de destilacion por representaciones en cache que evita mantener el profesor en VRAM durante el entrenamiento.

Su relevancia es fundamentalmente metodologica: demuestra que es posible reemplazar la atencion cuadratica de un transformer estandar por una variante de complejidad efectiva O(N) u O(N log N) y conservar el rendimiento de la tarea con una perdida de solo 0,46 puntos porcentuales de accuracy frente al profesor original (91,17 % frente a 91,63 %). Ademas, el repositorio emplea una serializacion modular de solo ~55 MB en FP16 con los pesos de atencion y la cabeza de clasificacion, en lugar de replicar los ~450 MB del BERT base congelado.

El modelo esta orientado exclusivamente a inferencia de clasificacion binaria de texto en ingles, no es un modelo generativo y su uso principal es la evaluacion de mecanismos de atencion eficientes y la experimentacion con la libreria NeuralOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion subcuadratica `adasplash_attention` en las 12 capas |
| Parametros totales | ~110 M (BERT-base) mas la cabeza de clasificacion; el repositorio solo almacena los pesos de atencion y la cabeza |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 en los pesos serializados; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) con codigo remoto `modeling_neuralops_bert.py`; el BERT base congelado se descarga por separado |

## Arquitectura y entrenamiento

El modelo mantiene la topologia de `bert-base-uncased` (12 capas, 12 cabezas, dimension oculta 768, ~110 M de parametros) pero reemplaza la atencion multi-cabeza softmax cuadratica por `adasplash_attention`, que reduce la complejidad efectiva de O(N^2) a O(N) u O(N log N) segun el autor. Los pesos base de BERT permanecen congelados y el repositorio solo publica los parametros de atencion y la cabeza de clasificacion en `attention_weights.safetensors` (FP16, ~55 MB); un shim de codigo remoto (`modeling_neuralops_bert.py`) inicializa los pesos base desde `bert-base-uncased` y aplica los parametros destilados en tiempo de carga.

El entrenamiento se realizo con el protocolo de destilacion de representaciones en cache de NeuralOps, en dos etapas: alineacion de subespacios ocultos (Stage 1) y luego KL sobre logits mas entropia cruzada de la tarea (Stage 2). Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB: 202 pasos de optimizacion, 47,4 s de duracion total, throughput efectivo de 34 901 tokens/s y un pico de VRAM de 8487 MB. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre la tarea SST-2.
- Inferencia de secuencias cortas a medias con la tokenizacion WordPiece de BERT-base.
- Atencion subcuadratica que reduce el coste asintotico para entradas largas, aunque no se documenta su comportamiento mas alla de la longitud de contexto de BERT.
- Integracion con `transformers` via `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Carga modular mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: es un modelo discriminativo de una sola tarea.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica textos en positivo o negativo con un 91,17 % de accuracy en la validacion de SST-2, suficiente para monitorizacion de opiniones a escala en ingles.
- Moderacion de comentarios y deteccion de tono negativo: puede filtrar menciones hostiles o criticas en foros y redes sociales antes de pasar a revision humana, con un coste de inferencia bajo al ser un modelo de 110 M de parametros.
- Investigacion sobre atencion eficiente: sirve como punto de partida reproducible para comparar `adasplash_attention` frente a atencion cuadratica en tareas de clasificacion, gracias a que el repositorio publica el protocolo de destilacion y las cifras de telemetria.
- Evaluacion de tecnicas de destilacion con representaciones en cache: el checkpoint es un ejemplo funcional del protocolo NeuralOps, util para replicar el flujo sin asignar VRAM al profesor.
- Clasificacion en entornos con recursos limitados: al almacenar solo ~55 MB de pesos de atencion y reutilizar el BERT base congelado, encaja en pipelines donde el espacio en disco o el ancho de banda de descarga son restrictivos.
- Prototipado rapido de clasificadores de texto en ingles: la carga en una linea mediante `load_surgeried_model` permite integrar el modelo en notebooks y scripts de evaluacion sin configurar manualmente la arquitectura.
- Analisis de resenas en lotes dentro de un pipeline de datos: el throughput de entrenamiento reportado (34 901 tokens/s en una RTX 3090) sugiere que la inferencia por lotes es viable en GPU consumer, aunque no se publican cifras de latencia en produccion.

## Benchmarks y rendimiento

Evaluacion en el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`adasplash_attention`) | Modelo destilado post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 91,63 % | 91,17 % | -0,46 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,3175 | convergido |

Telemetria de entrenamiento (RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 47,4 s |
| Pasos de optimizacion | 202 |
| Throughput efectivo | 34 901 tokens/s |
| Pico de VRAM | 8487 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ronda los 440 MB de pesos (110 M de parametros); en FP16, unos 220 MB, mas activaciones. El repositorio solo descarga ~55 MB de pesos de atencion y cabeza, pero el BERT base congelado se carga aparte.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor lo entreno en una RTX 3090 de 24 GB con un pico de 8487 MB durante la destilacion.
- Cabe en GPU consumer: si, en tarjetas como GTX 1660, RTX 3060, RTX 4060 o superiores; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub` (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estas herramientas no aplican directamente.
- Latencia y throughput: no se publican cifras de latencia de inferencia; el unico dato de throughput es el de entrenamiento (34 901 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-adasplash-attention-sst2` | ~110 M | no disponible (heredado de BERT-base) | 91,17 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor, fine-tuned SST-2) | ~110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | ~110 M | 512 tokens | ~92 % (referencia habitual en la literatura) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos BERT de clasificacion de sentimiento en ingles; no se dispone de datos de otros modelos con atencion subcuadratica en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y una unica tarea (clasificacion binaria de sentimiento); no es un modelo generativo ni multilingue.
- La model card no documenta sesgos conocidos, pero al derivar de `bert-base-uncased` y SST-2 hereda los sesgos del corpus de resenas de peliculas y del preentrenamiento en ingles.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si hay riesgo de clasificaciones erroneas en dominios alejados de SST-2 (resenas de peliculas); no se han publicado evaluaciones de robustez fuera de dominio.
- La longitud de contexto no se especifica en la model card; se asume la de BERT-base (512 tokens) pero no esta confirmado.
- Requiere `trust_remote_code=True` y la libreria `neuralops`, lo que anade una dependencia de codigo remoto y un riesgo de seguridad en produccion si no se audita el shim `modeling_neuralops_bert.py`.
- El repositorio no incluye los pesos completos: la carga depende de descargar `bert-base-uncased` por separado, lo que puede fallar en entornos sin acceso a Hugging Face Hub.
- Licencia MIT permisiva para uso comercial, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0, que debe respetarse tambien.
- El modelo tiene 37 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente de los resultados reportados.
- La model card mezcla referencias a `tahamajs/bert-adasplash-attention-sst2` y `Hooshaai/bert-adasplash-attention-sst2`, lo que puede causar confusion al cargar el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-adasplash-attention-sst2
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Blog de investigacion: https://hooshaai.substack.com (URL truncada en la model card)
