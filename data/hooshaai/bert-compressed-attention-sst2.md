# Hooshaai/bert-compressed-attention-sst2

## Resumen

`bert-compressed-attention-sst2` es un checkpoint de clasificacion de secuencias publicado por Hooshaai (Mohammad Taha Majlesi) que parte de `google-bert/bert-base-uncased` (110 M de parametros) y sustituye los bloques de atencion softmax cuadratica de sus 12 capas por el mecanismo `compressed_attention` de la libreria NeuralOps, con complejidad efectiva subcuadratica O(N) o O(N log N). El modelo se ha afinado y destilado para la tarea SST-2 del benchmark GLUE (analisis de sentimiento binario en ingles) mediante el protocolo de destilacion de representaciones en cache de NeuralOps, ejecutado en una unica NVIDIA GeForce RTX 3090 de 24 GB.

Su relevancia practica es doble. Por un lado, demuestra que es posible recuperar casi todo el rendimiento del profesor original tras sustituir la atencion cuadratica: la precision en la particion de validacion de SST-2 pasa del 67,32 % del estudiante sin destilar al 89,91 % tras la destilacion, frente al 91,63 % del `bert-base-uncased` de referencia. Por otro, el repositorio emplea una serializacion modular de solo pesos de atencion y cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), de modo que los pesos base congelados se reconstruyen al cargar desde `bert-base-uncased` mediante codigo remoto (`trust_remote_code=True`).

El modelo esta pensado exclusivamente para inferencia de clasificacion de texto en ingles con etiquetas binarias (0 = negativo, 1 = positivo), no como modelo generativo. La licencia es MIT y la libreria declarada es `neuralops`, con soporte tambien desde `transformers` mediante `AutoModelForSequenceClassification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atencion `compressed_attention` subcuadratica en lugar de MHA softmax |
| Parametros totales | 110 M (arquitectura base `bert-base-uncased`); el repositorio solo almacena los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, no especificada en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) mas pesos base congelados de `bert-base-uncased` cargados en tiempo de ejecucion |
| Tarea / pipeline | `text-classification` (SST-2, binaria) |
| Libreria | `neuralops` (tambien compatible con `transformers` con `trust_remote_code=True`) |
| Tamano del repositorio | 0,4 GB |
| Modelo base | `google-bert/bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo conserva el esqueleto de BERT-Base (12 capas de transformer, embeddings de 768 dimensiones, tokenizador WordPiece de `bert-base-uncased`) pero reemplaza la atencion multi-cabeza softmax estandar, de coste O(N^2) en la longitud de secuencia, por el mecanismo `compressed_attention` de NeuralOps, que reduce la complejidad operativa efectiva a O(N) o O(N log N). Los pesos base permanecen congelados y solo se entrenan los parametros de atencion y la cabeza de clasificacion, que se serializan de forma modular en FP16.

El entrenamiento sigue el protocolo de destilacion de representaciones en cache de NeuralOps, con dos etapas: una primera de alineamiento de subespacios ocultos y una segunda con perdida KL sobre logits mas entropia cruzada de la tarea. La destilacion se ejecuto en una RTX 3090 de 24 GB durante 49,9 s y 160 pasos de optimizacion, con un throughput efectivo de 26 275 tokens/s y un pico de VRAM de 8487 MB; el profesor no ocupa VRAM durante el proceso porque sus representaciones se cachean offline. El resultado es una recuperacion de +22,59 puntos porcentuales de precision en SST-2 respecto al estudiante previo a la destilacion.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (SST-2): devuelve logits para las clases 0 (negativo) y 1 (positivo).
- Inferencia de secuencias de texto con el tokenizador estandar de BERT (`AutoTokenizer`).
- Carga modular: reconstruye los pesos base congelados desde `bert-base-uncased` y aplica los pesos de atencion destilados mediante el shim `modeling_neuralops_bert.py`.
- Compatible con la API de zoo de NeuralOps (`load_pretrained_bert` con `attention_type="compressed_attention"`, `task="sequence-classification"`).
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, capacidades de agente, vision, audio ni modo de pensamiento: es un clasificador discriminativo.
- Soporte multilingue limitado al ingles, heredado del modelo base.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria por secuencia y puede procesar lotes en CPU o GPU consumer gracias a sus 110 M de parametros y a la atencion subcuadratica.
- Moderacion de contenido en pipelines de bajo coste: clasificar rapidamente mensajes como positivos o negativos permite priorizar revisiones humanas sin desplegar un modelo generativo.
- Monitorizacion de redes sociales o encuestas de satisfaccion: integrable en un flujo batch que tokeniza y clasifica miles de textos por segundo en una sola GPU.
- Clasificacion en entornos con VRAM limitada: al publicarse solo ~55 MB de pesos de atencion en FP16 y reconstruirse el resto desde `bert-base-uncased`, el checkpoint es adecuado para despliegues en dispositivos con poca memoria.
- Investigacion en atencion subcuadratica: sirve como punto de partida reproducible para comparar `compressed_attention` frente a MHA softmax en tareas GLUE con el mismo presupuesto de entrenamiento.
- Base para fine-tuning ligero en otras tareas de clasificacion de texto en ingles: al mantener la arquitectura BERT-Base y el tokenizador original, puede adaptarse a tareas similares con cabezas nuevas.
- Evaluacion de tecnicas de destilacion sin VRAM del profesor: el protocolo de cache offline permite reproducir el experimento en una unica GPU de 24 GB.

## Benchmarks y rendimiento

Datos publicados en la model card sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`compressed_attention`) | Modelo destilado |
|---|---:|---:|---:|
| Precision SST-2 | 91,63 % | 67,32 % | 89,91 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,2658 |
| Delta de precision | — | — | +22,59 pp |

Telemetria de entrenamiento: 49,9 s, 160 pasos de optimizacion, 26 275 tokens/s efectivos, pico de 8487 MB de VRAM en una RTX 3090 de 24 GB. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint descargable ocupa ~55 MB en FP16; al cargarse los pesos base de `bert-base-uncased` (110 M de parametros), el uso en FP32 ronda los 450 MB y en FP16 unos 220 MB, mas activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor uso una RTX 3090 para el entrenamiento, pero la inferencia cabe en GTX 1660, RTX 3060, RTX 4090, etc., y tambien en CPU.
- Cabe en GPU consumer: si, con amplio margen; incluso en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`, o la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registraron 26 275 tokens/s en una RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-compressed-attention-sst2` | 110 M (solo ~55 MB de pesos de atencion publicados) | No disponible | 89,91 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor, afinado en SST-2) | 110 M | 512 tokens (estandar BERT) | 91,63 % | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | ~92 % (referencia habitual en la literatura) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos BERT de clasificacion de sentimiento; no se dispone de datos de otros modelos con atencion subcuadratica equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo clasificacion binaria de sentimiento en ingles; no genera texto ni resuelve tareas fuera de SST-2 sin reentrenamiento.
- La precision es 1,72 puntos inferior a la del profesor `bert-base-uncased` (89,91 % frente a 91,63 %), por lo que en aplicaciones sensibles conviene validar el impacto de ese delta.
- La atencion subcuadratica puede degradar el rendimiento en secuencias muy largas o en tareas que requieran dependencias de largo alcance; no se han publicado evaluaciones fuera de SST-2.
- Requiere `trust_remote_code=True` y la libreria `neuralops` (o el shim remoto) para cargar los pesos de atencion; no es un checkpoint autonomo al uso con `transformers` estandar.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o fuera de dominio.
- Sesgos heredados de `bert-base-uncased` y del corpus de SST-2 (resenas de cine en ingles), no evaluados en la model card.
- El repositorio tiene muy pocas descargas (48) y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` se distribuye bajo Apache 2.0; conviene verificar el cumplimiento de ambas.
- No se documenta soporte para cuantizacion (GGUF, int8, etc.) ni para motores de inferencia de alto rendimiento como vLLM o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-compressed-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.su (enlace incompleto en la model card)
